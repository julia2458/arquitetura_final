# 1. Contexto

## O problema e para quem

Um pronto-socorro recebe pacientes em ordem de chegada, mas precisa atendê-los por gravidade,
não por ordem de chegada. A triagem manual (papel, planilha ou conversa entre plantonistas) erra
a priorização sob pressão de fila grande, perde o histórico de quem foi reclassificado e quando, e
não avisa automaticamente o setor de destino quando um paciente muda de prioridade.

Este sistema resolve a parte de **classificação de risco e encaminhamento**: dado um paciente que
chega e seus sintomas/sinais vitais, o sistema atribui uma prioridade (protocolo de risco), guarda
o histórico de mudanças de estado do atendimento (aguardando triagem → triado → aguardando
atendimento → em atendimento → encerrado) e notifica o setor responsável quando a prioridade ou o
estado muda.

Para quem: equipe de triagem (enfermagem) que classifica o paciente, e equipe dos setores
(emergência, consultório, observação) que recebe a notificação de encaminhamento.

## Escopo

**Entra:**
- Cadastro do paciente e registro da triagem inicial (sintomas, sinais vitais, classificação de risco).
- Cálculo da prioridade por protocolo de risco (ex.: Manchester), com estratégias de classificação
  que podem ser trocadas sem alterar o restante do sistema.
- Ciclo de vida do atendimento como máquina de estados explícita.
- Encaminhamento entre setores e notificação dos interessados quando o estado ou a prioridade
  muda.
- API HTTP para registrar triagens e consultar a fila priorizada.

**Fica de fora:**
- Prontuário eletrônico completo (histórico médico, prescrições, exames).
- Autenticação/autorização de usuários reais (fora do escopo desta disciplina).
- Integração com sistemas hospitalares externos (HIS/PACS) ou dispositivos de monitoramento.
- Interface gráfica (o consumo é via API).

## Projeto novo

Este não é um projeto do Projeto Integrador do grupo — é um sistema novo, criado especificamente
para este trabalho.
