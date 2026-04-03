# Modelagem de dados

## 1. Usuário
Responsável pela autenticação e pelo nível de acesso.

Campos:
- nome
- sobrenome
- email
- senha
- telefone
- tipo_usuario: superadmin, admin, paciente
- ativo
- datas de controle

## 2. Paciente
Relacionamento 1:1 com usuário.

Campos:
- data_nascimento
- sexo
- telefone
- cpf
- cep
- rua
- número
- complemento
- bairro
- cidade
- estado

### Idade
A idade **não é armazenada** diretamente.  
Ela é calculada dinamicamente a partir da `data_nascimento`.

## 3. Especialidade
Campos:
- nome
- descrição
- ativo

## 4. Médico
Campos:
- nome
- crm
- telefone
- email
- especialidade
- ativo
- observações

## 5. Agenda do médico
Campos:
- médico
- dia da semana
- hora inicial
- hora final
- intervalo em minutos
- ativo

## 6. Agendamento
Campos:
- paciente
- médico
- especialidade
- data
- horário
- status
- observações

## Regras importantes
- um médico não pode ter dois agendamentos ativos no mesmo horário
- o paciente só pode ver e editar seus próprios agendamentos
- especialidade do agendamento deve corresponder à especialidade do médico
