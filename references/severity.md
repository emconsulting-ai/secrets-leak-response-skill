# Matriz de severidade

| Severidade | Critério (qualquer um) | Prazo para rotação | Quem acionar |
|---|---|---|---|
| **Crítica** | Credencial de produção com acesso administrativo, financeiro ou a dados pessoais; exposição em local público (repositório público, grupo com externos, ferramenta de terceiros sem contrato) | Imediato (até 1 h) | Responsável de segurança, líder técnico, DPO se houver dados pessoais |
| **Alta** | Credencial de produção com escopo limitado; exposição em canal interno amplo; valores de dev reutilizados em produção | Até 4 h | Responsável de segurança, dono do sistema |
| **Média** | Credenciais de homologação/dev isoladas com dados fictícios; exposição a poucas pessoas internas identificadas | Até 24 h | Dono do sistema |
| **Baixa** | Segredo já expirado/revogado, ou placeholder sem valor real | Registrar e encerrar | Dono do sistema |

## Agravantes (suba um nível)

- Não se sabe quem teve acesso ao canal.
- O envio foi feito por automação/agente de IA (pode se repetir sem ninguém notar).
- O mesmo segredo é usado em mais de um ambiente ou sistema.
- Não há logs no provedor para verificar uso indevido.

## Perguntas de triagem

1. Qual o ambiente? Os valores existem também em produção?
2. O canal tem pessoas externas à empresa? Houve encaminhamento ou download?
3. Há quanto tempo o segredo está exposto?
4. O provedor permite ver logs de uso da credencial?
5. Algum dado pessoal pode ser acessado com essas credenciais?
