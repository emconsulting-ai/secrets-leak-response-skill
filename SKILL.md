---
name: secrets-leak-response
description: Conduz a resposta a incidente de vazamento de segredos (arquivo .env, chaves de API, tokens, senhas de banco, credenciais de nuvem) enviados por canal indevido (WhatsApp, e-mail, chat, ticket, repositório Git, log ou agente de IA), do primeiro atendimento à política preventiva. Gera inventário de segredos expostos, plano de rotação priorizado, relatório de incidente e política de gestão de segredos com cofre. Use quando alguém disser que um .env, senha, token ou chave "vazou", "foi enviado por engano", "subiu no GitHub", "apareceu no log", ou pedir um playbook/política de segredos.
---

# Secrets Leak Response (Resposta a Vazamento de Segredos)

Playbook para quem precisa agir rápido quando um segredo sai do lugar. Objetivo: **conter em minutos, rotacionar em horas, documentar em dias e evitar que se repita.**

> Princípio: um segredo exposto é um segredo comprometido. Apagar a mensagem não "desvaza". A única correção é **rotacionar** (revogar e emitir outro).

## Fluxo

### 1. Triagem (primeiros 15 minutos)
Colete, sem copiar os valores dos segredos para o chat:
- **O quê**: qual arquivo/segredo (ex.: `.env` de desenvolvimento, chave de API de pagamento).
- **Onde**: canal de exposição (mensageria, e-mail, repositório público/privado, log, ferramenta de IA de terceiros, ticket).
- **Quem**: quem enviou, quem recebeu, se o canal tem membros externos, se houve encaminhamento.
- **Quando**: horário da exposição e de quando foi notado.
- **Ambiente**: produção, homologação ou desenvolvimento; e se valores de dev são reutilizados em produção (acontece com frequência).

Classifique a severidade com `references/severity.md`.

### 2. Contenção imediata
- Remova/oculte a mensagem ou arquivo onde for possível (reduz exposição futura, **não** resolve).
- Repositório Git: torne privado se público, mas considere o segredo comprometido mesmo assim (clones e caches existem). Reescrever histórico é opcional e vem depois da rotação.
- Restrinja o acesso ao canal e preserve evidências (print com valores mascarados, horário, IDs).
- Se um agente/automação enviou o arquivo, **pause a automação** até entender a causa.

### 3. Inventário dos segredos expostos
Rode o scanner no material exposto (cópia local, nunca reenvie o arquivo):

```bash
python scripts/scan_secrets.py caminho/do/arquivo_ou_pasta --csv inventario.csv
```

O scanner identifica tipos prováveis (nuvem, banco, gateway de pagamento, e-mail, LLM, JWT, chaves privadas, URLs com senha) e **mostra os valores mascarados**. Complete à mão o que ele não reconhecer (variáveis `*_PASSWORD`, `*_SECRET`, `*_TOKEN`, `*_KEY` genéricas são sinalizadas por nome).

### 4. Rotação priorizada
Use `templates/rotation-checklist.csv`. Ordem recomendada:
1. Credenciais de nuvem e chaves com permissão administrativa
2. Gateways de pagamento e credenciais financeiras
3. Bancos de dados de produção e strings de conexão
4. Chaves de LLM/APIs pagas (risco de custo) e serviços de e-mail/SMS (risco de abuso)
5. Segredos de assinatura (JWT, webhooks, sessões) — rotacionar invalida sessões; planeje a janela
6. Credenciais de desenvolvimento/homologação

Para cada item: revogar a antiga, emitir a nova, atualizar onde é usada (preferencialmente direto no cofre), reiniciar serviços, **verificar logs de uso indevido** entre a exposição e a revogação.

### 5. Investigação e comunicação
- Revise logs do provedor (acessos, IPs, chamadas fora do padrão, custos anômalos).
- Avalie se houve dado pessoal afetado; se sim, envolva o encarregado (DPO) para avaliar comunicação à ANPD e aos titulares (LGPD, art. 48).
- Registre tudo no `templates/incident-report.md`.

### 6. Prevenção
Entregue a política `templates/secrets-policy.md` adaptada, com três regras centrais:
1. **Transferência** só por canal efêmero e criptografado ponta a ponta (link de uso único, ferramenta tipo wormhole, compartilhamento do próprio cofre). Nunca por mensageria, e-mail ou ticket.
2. **Armazenamento** só no cofre de senhas/gerenciador de segredos; apague cópias locais, anexos e mensagens após armazenar.
3. **Consumo** pela aplicação lendo direto do gerenciador de segredos (ex.: secret manager da nuvem), não de arquivos `.env` copiados entre pessoas.

Complementos: pre-commit com scanner de segredos, `.env` no `.gitignore`, `.env.example` sem valores, princípio do menor privilégio, rotação periódica, e regras explícitas para agentes de IA (não ler nem enviar arquivos de segredos).

## Regras para o Claude durante o atendimento

- Nunca peça para o usuário colar o valor de um segredo no chat. Trabalhe com nomes de variáveis e valores mascarados.
- Nunca reproduza valores completos em relatórios; use o mascaramento do scanner (`abcd…wxyz`).
- Não diga que o incidente está resolvido antes de todas as rotações críticas estarem confirmadas.
- Seja direto sobre o que não se sabe (ex.: "não há como garantir que ninguém copiou").

## Arquivos

- `scripts/scan_secrets.py` — scanner local de segredos com saída mascarada (texto ou CSV).
- `references/severity.md` — matriz de severidade e prazos.
- `references/secret-types.md` — tipos comuns de segredo, risco e como rotacionar.
- `templates/rotation-checklist.csv` — checklist de rotação.
- `templates/incident-report.md` — relatório de incidente.
- `templates/secrets-policy.md` — política de gestão de segredos.
