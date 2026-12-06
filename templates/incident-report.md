# Relatório de Incidente: Exposição de Segredos

> Modelo. Substitua os campos entre colchetes. **Nunca** inclua valores completos de segredos; use apenas nomes de variáveis e valores mascarados.

| Campo | Valor |
|---|---|
| ID do incidente | [INC-AAAA-NNN] |
| Severidade | [Crítica / Alta / Média / Baixa] |
| Status | [Aberto / Contido / Rotacionado / Encerrado] |
| Responsável pela resposta | [Seu Nome · Cargo, Sua Empresa] |
| Data/hora da exposição | [AAAA-MM-DD HH:MM] |
| Data/hora da detecção | [AAAA-MM-DD HH:MM] |
| Data/hora da contenção | [AAAA-MM-DD HH:MM] |
| Data/hora da última rotação crítica | [AAAA-MM-DD HH:MM] |

## 1. Resumo executivo
[2 a 4 frases: o que foi exposto, onde, por quanto tempo, impacto confirmado ou não, e situação atual.]

## 2. Linha do tempo
| Data/hora | Evento | Fonte/evidência |
|---|---|---|
| [ ] | Arquivo enviado no canal [tipo de canal] | [print mascarado / log] |
| [ ] | Exposição detectada por [função] | |
| [ ] | Mensagem/arquivo removido | |
| [ ] | Início das rotações | |
| [ ] | Rotações críticas concluídas | |

## 3. Escopo da exposição
- **Canal:** [mensageria / e-mail / repositório / log / ferramenta de IA / outro]
- **Pessoas com acesso ao canal:** [quantidade e se há externos]
- **Ambientes afetados:** [produção / homologação / desenvolvimento]
- **Reuso de valores entre ambientes:** [sim/não/em apuração]

## 4. Inventário de segredos e rotação
Anexe `inventario.csv` (scanner) e `rotation-checklist.csv`.

| Prioridade | Variável | Tipo | Ambiente | Rotacionado? | Uso indevido? |
|---|---|---|---|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## 5. Análise de impacto
- Uso indevido identificado nos logs: [sim/não, detalhes]
- Dados pessoais potencialmente acessíveis: [sim/não; se sim, categorias]
- Necessidade de comunicação à ANPD/titulares (LGPD, art. 48): [avaliação do DPO]
- Impacto financeiro: [ex.: consumo anômalo de API]

## 6. Causa raiz
[Ex.: segredos compartilhados por mensageria por falta de cofre; agente de IA com acesso ao arquivo .env; .env versionado por ausência de .gitignore.]

## 7. Ações corretivas e preventivas
| Ação | Responsável | Prazo | Status |
|---|---|---|---|
| Adotar cofre de senhas para todos os times e consultores | [ ] | [ ] | [ ] |
| Aplicação ler segredos do gerenciador de segredos | [ ] | [ ] | [ ] |
| Pre-commit com scanner de segredos nos repositórios | [ ] | [ ] | [ ] |
| Bloquear acesso de agentes de IA a arquivos de segredos | [ ] | [ ] | [ ] |
| Treinamento rápido sobre a política de segredos | [ ] | [ ] | [ ] |

## 8. Lições aprendidas
[O que funcionou, o que atrasou a resposta, o que muda a partir de agora.]
