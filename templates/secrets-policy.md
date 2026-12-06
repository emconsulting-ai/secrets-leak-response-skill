# Política de Gestão de Segredos

> Modelo para adaptar. Versão [1.0] · Vigência a partir de [AAAA-MM-DD] · Dono: [Seu Nome · Cargo, Sua Empresa]

## 1. Objetivo
Garantir que senhas, chaves de API, tokens, certificados e strings de conexão ("segredos") sejam criados, transferidos, armazenados, usados e descartados de forma segura.

## 2. Abrangência
Vale para colaboradores, prestadores de serviço, consultores, fornecedores com acesso a sistemas e **agentes/automações de IA** operados pela empresa.

## 3. Regras de ouro

1. **Transferir só por canal seguro e efêmero.** Use o compartilhamento do próprio cofre, um link de uso único com expiração ou uma ferramenta de transferência criptografada ponta a ponta (tipo wormhole). É proibido enviar segredos por mensageria, e-mail, ticket, documento compartilhado, print ou chamada gravada.
2. **Armazenar só no cofre.** Todo segredo vive no cofre de senhas/gerenciador de segredos aprovado. Após armazenar, apague arquivos locais, anexos, downloads e mensagens que contenham o valor.
3. **Consumir direto do gerenciador.** Aplicações leem segredos do gerenciador de segredos da nuvem ou do cofre em tempo de execução. Arquivos `.env` com valores reais não são copiados entre pessoas nem versionados.

## 4. Regras complementares

- `.env` e similares sempre no `.gitignore`; publique apenas `.env.example` sem valores.
- Scanner de segredos em pre-commit e no pipeline de CI.
- Menor privilégio: cada sistema/pessoa recebe apenas o acesso necessário; credenciais separadas por ambiente (nunca reutilizar valores de dev em produção).
- Rotação periódica: credenciais críticas a cada [90] dias e imediatamente quando alguém com acesso deixa o projeto.
- MFA obrigatório no cofre e nos consoles de nuvem.
- **Agentes de IA:** não recebem acesso de leitura a arquivos de segredos; ferramentas de envio (mensageria, e-mail) de agentes bloqueiam anexos com padrões de segredo; logs de agentes não registram valores de variáveis de ambiente.
- Não colar segredos em ferramentas de IA de terceiros, tradutores ou formatadores online.

## 5. Em caso de exposição
Qualquer pessoa que perceber um segredo exposto deve **avisar imediatamente** [canal de segurança], sem reencaminhar o segredo. A exposição é tratada pelo playbook de resposta a vazamento de segredos; a correção é sempre a rotação.

## 6. Responsabilidades
| Papel | Responsabilidade |
|---|---|
| Segurança da informação | Manter a política, o cofre e o playbook; conduzir incidentes |
| Líderes técnicos | Garantir que sistemas leiam do gerenciador de segredos e que o pre-commit esteja ativo |
| Todos | Seguir as regras de ouro e reportar exposições |

## 7. Exceções
Exceções são temporárias, registradas e aprovadas por [função], com prazo de fim definido.
