# Tipos comuns de segredo: risco e rotação

| Tipo | Risco se vazar | Como rotacionar (visão geral) | O que verificar depois |
|---|---|---|---|
| Credenciais de nuvem (chave de acesso, service account, connection string de storage) | Controle de infraestrutura, mineração de cripto, exfiltração de dados | Criar nova chave, atualizar consumidores, desativar e então excluir a antiga | Logs de auditoria do provedor (chamadas de API, regiões incomuns), faturamento |
| Chave privada (SSH, TLS, assinatura) | Acesso a servidores, falsificação de identidade | Gerar novo par, substituir em `authorized_keys`/certificados, revogar a antiga | Logins SSH, emissão de certificados |
| String de conexão de banco | Leitura/alteração/exclusão de dados | Trocar a senha do usuário (ou criar novo usuário), atualizar app, restringir IPs | Logs de conexão, consultas fora do padrão |
| Gateway de pagamento / bancário | Fraude, estornos, vazamento de dados de clientes | Regenerar chave no painel do provedor, revisar webhooks | Transações, transferências e webhooks recentes |
| API de LLM / APIs pagas | Custo inesperado, uso abusivo em seu nome | Revogar e emitir nova chave, definir limite de gasto | Consumo diário, projetos/organizações |
| E-mail / SMS (SMTP, APIs de envio) | Spam ou phishing usando seu domínio | Nova chave/senha, revisar remetentes autorizados | Volume de envios, bounces, reputação do domínio |
| Token de repositório de código / CI | Acesso a código-fonte e a outros segredos do pipeline | Revogar token, revisar segredos do CI, rodar varredura no histórico | Clones, pushes, execuções de pipeline |
| Mensageria corporativa (tokens de bot) | Leitura de conversas, envio de mensagens | Regenerar token do app/bot | Logs de acesso do app |
| Segredos de assinatura (JWT, sessão, webhook) | Falsificação de sessões e de chamadas | Trocar o segredo (invalida sessões; avise os usuários), suportar dois segredos durante a transição se possível | Sessões ativas, chamadas de webhook rejeitadas |
| Senhas de usuário/serviço | Acesso à conta | Troca de senha, ativar MFA, encerrar sessões | Logins recentes |

## Dicas

- Revogue primeiro o que dá mais poder a um atacante, não o que é mais fácil.
- Rotação sem atualização do consumidor derruba o sistema: combine com o dono do serviço.
- Depois de rotacionar, guarde o novo valor **somente** no cofre.
