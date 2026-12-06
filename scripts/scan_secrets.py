#!/usr/bin/env python3
"""Scanner local de segredos com saída MASCARADA.

Uso:
  python scan_secrets.py <arquivo_ou_pasta> [--csv saida.csv] [--max-bytes 2000000]

Nunca imprime o valor completo de um segredo: mostra só o início e o fim.
Não envia nada para a rede. Códigos de saída: 0 = nada encontrado, 1 = achados.
"""
import argparse
import csv
import math
import os
import re
import sys

# (tipo, categoria/prioridade, regex). Os padrões são públicos e genéricos.
PATTERNS = [
    ("AWS Access Key ID", "1-nuvem", r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    ("Google API Key", "1-nuvem", r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    ("Chave privada (PEM)", "1-nuvem", r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----"),
    ("Azure Storage connection string", "1-nuvem", r"DefaultEndpointsProtocol=https;AccountName=[^;]+;AccountKey=[^;\s]+"),
    ("Stripe secret key", "2-financeiro", r"\b(?:sk|rk)_live_[0-9A-Za-z]{16,}\b"),
    ("URL de banco com senha", "3-banco", r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp|mssql)://[^:\s/]+:[^@\s]+@[^\s'\"]+"),
    ("OpenAI-style API key", "4-api-paga", r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_\-]{20,}\b"),
    ("GitHub token", "4-api-paga", r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    ("Slack token", "4-api-paga", r"\bxox[abprs]-[A-Za-z0-9\-]{10,}\b"),
    ("SendGrid API key", "4-api-paga", r"\bSG\.[A-Za-z0-9_\-]{16,}\.[A-Za-z0-9_\-]{16,}\b"),
    ("Twilio Account SID", "4-api-paga", r"\bAC[0-9a-f]{32}\b"),
    ("JWT", "5-assinatura", r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\b"),
]

# Variáveis cujo NOME sugere segredo (formato KEY=valor ou KEY: valor)
NAME_HINT = re.compile(
    r"^\s*(?:export\s+)?([A-Za-z0-9_.\-]*(?:PASSWORD|PASSWD|PWD|SECRET|TOKEN|API_?KEY|PRIVATE_?KEY|ACCESS_?KEY|CREDENTIAL|AUTH)[A-Za-z0-9_.\-]*)\s*[=:]\s*['\"]?([^'\"\s#]+)",
    re.IGNORECASE,
)
PLACEHOLDERS = {"", "changeme", "xxx", "xxxx", "your_key_here", "<secret>", "null", "none", "true", "false", "example", "placeholder"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def mask(value: str) -> str:
    v = value.strip()
    if len(v) <= 8:
        return "*" * len(v)
    return f"{v[:4]}…{v[-4:]} ({len(v)} chars)"


def entropy(s: str) -> float:
    if not s:
        return 0.0
    freq = {c: s.count(c) for c in set(s)}
    return -sum(n / len(s) * math.log2(n / len(s)) for n in freq.values())


def scan_text(text, path):
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        hit_spans = []
        for kind, prio, rx in PATTERNS:
            for m in re.finditer(rx, line):
                hit_spans.append(m.span())
                findings.append({"arquivo": path, "linha": lineno, "tipo": kind,
                                 "prioridade": prio, "variavel": "", "valor_mascarado": mask(m.group(0))})
        m = NAME_HINT.match(line)
        if m:
            name, val = m.group(1), m.group(2)
            covered = any(s <= m.start(2) < e for s, e in hit_spans)
            if not covered and val.lower() not in PLACEHOLDERS and not val.startswith("${"):
                prio = "6-generico" if entropy(val) < 3.0 else "5-assinatura"
                if re.search(r"AWS|AZURE|GCP|GOOGLE", name, re.I):
                    prio = "1-nuvem"
                elif re.search(r"DB_|DATABASE|POSTGRES|MYSQL|MONGO|REDIS", name, re.I):
                    prio = "3-banco"
                findings.append({"arquivo": path, "linha": lineno, "tipo": "Variável sensível (por nome)",
                                 "prioridade": prio, "variavel": name, "valor_mascarado": mask(val)})
            elif hit_spans:
                for f in findings[-len(hit_spans):]:
                    f["variavel"] = name
    return findings


def iter_files(root):
    if os.path.isfile(root):
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            yield os.path.join(dirpath, fn)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target")
    ap.add_argument("--csv")
    ap.add_argument("--max-bytes", type=int, default=2_000_000)
    args = ap.parse_args()

    all_findings = []
    for path in iter_files(args.target):
        try:
            if os.path.getsize(path) > args.max_bytes:
                continue
            with open(path, "rb") as fh:
                raw = fh.read()
            if b"\x00" in raw[:4096]:
                continue  # binário
            all_findings += scan_text(raw.decode("utf-8", errors="replace"), path)
        except OSError as exc:
            print(f"aviso: não foi possível ler {path}: {exc}", file=sys.stderr)

    all_findings.sort(key=lambda f: (f["prioridade"], f["arquivo"], f["linha"]))
    if not all_findings:
        print("Nenhum segredo provável encontrado.")
        return 0
    print(f"{len(all_findings)} achado(s) — valores mascarados:\n")
    for f in all_findings:
        var = f" [{f['variavel']}]" if f["variavel"] else ""
        print(f"{f['prioridade']:<13} {f['tipo']}{var}  {f['arquivo']}:{f['linha']}  {f['valor_mascarado']}")
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(all_findings[0].keys()))
            w.writeheader()
            w.writerows(all_findings)
        print(f"\nCSV salvo em {args.csv}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
