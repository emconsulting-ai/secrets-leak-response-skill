# Secrets Leak Response Skill · Resposta a Vazamento de Segredos

Skill para Claude (formato Agent Skill) que conduz a **resposta a incidente quando um segredo vaza**: um `.env` enviado por WhatsApp ou e-mail, uma chave de API que subiu para o GitHub, um token que apareceu num log, um arquivo de credenciais repassado por um agente de IA. Ela guia triagem, contenção, inventário dos segredos expostos (com scanner local que **mascara os valores**), rotação priorizada, relatório do incidente e a política preventiva de gestão de segredos com cofre.

> **English summary.** An Agent Skill for Claude that runs incident response when secrets leak (.env files, API keys, tokens, database passwords, cloud credentials) through the wrong channel: chat apps, email, Git, logs or AI agents. It covers triage, containment, a local secret scanner that masks output, a prioritized rotation checklist, an incident report template and a secrets-management policy (ephemeral encrypted transfer, vault-only storage, apps read from a secrets manager). Content is in Brazilian Portuguese and mentions LGPD (Brazil's data protection law).

## Para que serve

- Primeira resposta a um vazamento de `.env`/credenciais, com passos claros e prazos por severidade
- Inventariar rapidamente o que foi exposto sem copiar valores para lugar nenhum
- Organizar a rotação por risco (nuvem → financeiro → banco → APIs pagas → assinatura → dev)
- Produzir o relatório do incidente e a política de segredos para evitar repetição

## Como usar como skill no Claude

1. Baixe este repositório e compacte-o em `.zip` com o `SKILL.md` na raiz.
2. No Claude, vá em **Configurações → Capacidades → Skills** e envie o `.zip` (ou, no Claude Code, copie a pasta para `~/.claude/skills/secrets-leak-response/`).
3. Diga, por exemplo: *"Um dev mandou o .env de homologação num grupo de WhatsApp com um fornecedor. O que faço agora?"*

### Uso direto do scanner

```bash
python scripts/scan_secrets.py caminho/do/arquivo_ou_pasta --csv inventario.csv
```

- Roda 100% local, sem dependências externas (Python 3.8+).
- Detecta padrões comuns (chaves de nuvem, chaves privadas, gateways de pagamento, URLs de banco com senha, tokens de LLM, GitHub, Slack, SendGrid, JWT) e variáveis com nomes sensíveis (`*_PASSWORD`, `*_SECRET`, `*_TOKEN`, `*_KEY`...).
- **Nunca imprime o valor completo**: mostra `abcd…wxyz (N chars)`.
- Código de saída `1` quando há achados, útil em pre-commit/CI.

## Arquivos

| Arquivo | Descrição |
|---|---|
| `SKILL.md` | Playbook da skill: triagem, contenção, inventário, rotação, investigação, prevenção |
| `scripts/scan_secrets.py` | Scanner local de segredos com saída mascarada (texto/CSV) |
| `references/severity.md` | Matriz de severidade, prazos e agravantes |
| `references/secret-types.md` | Tipos de segredo, risco e como rotacionar |
| `templates/rotation-checklist.csv` | Checklist de rotação (linhas de exemplo fictícias) |
| `templates/incident-report.md` | Modelo de relatório de incidente |
| `templates/secrets-policy.md` | Modelo de política de gestão de segredos |

## Privacidade

Este material foi generalizado a partir de experiência prática e não contém nomes de empresas, pessoas, sistemas internos, segredos reais ou detalhes de incidentes reais. As linhas do checklist e os campos dos modelos são fictícios/placeholder. O repositório não inclui nenhum arquivo `.env` ou credencial; os padrões de detecção no scanner são formatos públicos.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) ajuda empresas a adotar IA com segurança: governança, segurança de agentes, treinamentos e skills sob medida.
Precisa estruturar segurança de segredos e de agentes de IA no seu time? [Agende uma conversa de 30 minutos](https://calendly.com/eniomoraes/30min).

## Licença

MIT. Veja [LICENSE](LICENSE).
