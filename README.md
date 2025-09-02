# Sistema Bancário Completo

Uma aplicação bancária completa desenvolvida em Python usando Tkinter, simulando todas as funcionalidades de um banco real.

## 🏦 Funcionalidades Principais

### **Contas Bancárias**
- **Múltiplas Contas**: Criar e gerenciar várias contas
- **Tipos de Conta**: Corrente, Poupança, Salário
- **Números de Conta**: Geração automática de números únicos
- **Titulares**: Personalização de nomes dos titulares

### **Operações Básicas**
- **💰 Depósito**: Adicionar dinheiro à conta
- **💸 Saque**: Retirar dinheiro (com verificação de saldo)
- **🔄 Transferência**: Transferir entre contas
- **💳 Pagamento de Contas**: Pagar contas de luz, água, internet, etc.

### **Cartão de Crédito**
- **Limite de Crédito**: Controle de limite disponível
- **Compras**: Realizar compras no cartão
- **Pagamento de Fatura**: Quitar fatura do cartão
- **Controle de Saldo**: Acompanhamento da fatura atual

### **Extrato e Relatórios**
- **📊 Extrato Detalhado**: Histórico completo de transações
- **Filtros por Período**: 7, 15, 30, 60, 90 dias
- **Descrições**: Detalhamento de cada operação
- **Saldo por Transação**: Saldo após cada operação
- **Exportação**: Funcionalidade para exportar dados

### **Interface Avançada**
- **Sistema de Abas**: Organização por funcionalidades
- **Janelas Modais**: Operações em janelas separadas
- **Design Moderno**: Interface intuitiva e responsiva
- **Persistência de Dados**: Salvamento automático em JSON

## 🚀 Como Executar

1. Certifique-se de ter Python instalado (versão 3.6 ou superior)
2. Execute o arquivo principal:

```bash
python conta_bancaria_grafica.py
```

## 📋 Como Usar

### **Aba Principal (🏠)**
- **Informações da Conta**: Visualizar dados da conta atual
- **Saldos**: Saldo em conta e fatura do cartão
- **Operações Rápidas**: Acesso direto às principais funções

### **Aba Contas (🏦)**
- **Criar Nova Conta**: Adicionar novas contas ao sistema
- **Listar Contas**: Visualizar todas as contas
- **Selecionar Conta**: Trocar entre contas ativas

### **Aba Cartão de Crédito (💳)**
- **Informações do Cartão**: Limite disponível
- **Fazer Compras**: Usar o cartão de crédito
- **Pagar Fatura**: Quitar a fatura do cartão

### **Aba Extrato (📊)**
- **Histórico Completo**: Todas as transações
- **Filtros**: Filtrar por período
- **Detalhes**: Descrições e valores de cada operação

## 🔧 Operações Disponíveis

### **Depósito**
1. Clique em "💰 Depositar" na aba principal
2. Digite o valor desejado
3. Confirme a operação

### **Saque**
1. Clique em "💸 Sacar" na aba principal
2. Digite o valor desejado
3. Confirme a operação (verificação de saldo)

### **Transferência**
1. Clique em "🔄 Transferir" na aba principal
2. Digite o número da conta de destino
3. Informe o valor e descrição
4. Confirme a transferência

### **Pagamento de Contas**
1. Clique em "💳 Pagar Conta" na aba principal
2. Selecione o tipo de conta
3. Digite o valor e código de barras (opcional)
4. Confirme o pagamento

### **Cartão de Crédito**
1. Vá para a aba "💳 Cartão de Crédito"
2. Para compras: Digite valor e descrição
3. Para pagar fatura: Digite o valor a pagar

## 📁 Arquivos do Sistema

- `conta_bancaria_grafica.py`: Aplicação principal
- `banco_dados.json`: Dados das contas criadas
- `conta_XXXX.json`: Dados individuais de cada conta
- `README.md`: Documentação completa

## 🛠️ Características Técnicas

### **Arquitetura**
- **Programação Orientada a Objetos**: Classes bem estruturadas
- **Separação de Responsabilidades**: Cada classe tem função específica
- **Modularidade**: Funcionalidades organizadas em módulos

### **Persistência de Dados**
- **JSON**: Armazenamento em formato legível
- **Arquivos Separados**: Cada conta tem seu próprio arquivo
- **Backup Automático**: Salvamento após cada operação

### **Interface**
- **Tkinter**: Interface gráfica nativa do Python
- **Sistema de Abas**: Organização eficiente
- **Janelas Modais**: Operações específicas
- **Validação**: Verificação de dados de entrada

### **Segurança**
- **Validação de Saldo**: Verificação antes de saques
- **Limite de Crédito**: Controle de gastos no cartão
- **Verificação de Conta**: Validação de contas de destino

## 📊 Funcionalidades Avançadas

### **Extrato Detalhado**
- **Filtros Temporais**: Filtrar por período
- **Descrições Completas**: Detalhamento de cada transação
- **Saldo por Operação**: Saldo após cada transação
- **Histórico de Crédito**: Acompanhamento da fatura

### **Gerenciamento de Contas**
- **Múltiplas Contas**: Suporte a várias contas
- **Tipos Diferentes**: Corrente, Poupança, Salário
- **Números Únicos**: Geração automática de números
- **Titulares Personalizados**: Nomes customizados

### **Sistema de Transferências**
- **Entre Contas**: Transferir entre contas próprias
- **Validação**: Verificação de conta de destino
- **Descrições**: Personalização das transferências
- **Histórico Duplo**: Registro em ambas as contas

## 🔍 Requisitos

- **Python 3.6+**: Versão mais recente recomendada
- **Tkinter**: Geralmente incluído com Python
- **Bibliotecas Padrão**: json, datetime, os, random, string

## 💡 Dicas de Uso

1. **Primeira Execução**: Uma conta padrão será criada automaticamente
2. **Múltiplas Contas**: Crie várias contas para testar transferências
3. **Cartão de Crédito**: Disponível apenas para contas correntes
4. **Extrato**: Use os filtros para visualizar períodos específicos
5. **Dados Persistidos**: Todas as operações são salvas automaticamente

## 🎯 Exemplos de Uso

### **Cenário 1: Conta Básica**
1. Abra a aplicação
2. Faça um depósito de R$ 1000
3. Realize um saque de R$ 200
4. Verifique o extrato

### **Cenário 2: Múltiplas Contas**
1. Crie uma conta poupança
2. Transfira R$ 500 da conta corrente
3. Verifique os extratos de ambas as contas

### **Cenário 3: Cartão de Crédito**
1. Faça uma compra de R$ 150 no cartão
2. Verifique o limite disponível
3. Pague R$ 100 da fatura
4. Acompanhe o saldo devedor

## 🔮 Funcionalidades Futuras

- **Exportação PDF**: Geração de extratos em PDF
- **Investimentos**: Aplicações em CDB, ações, etc.
- **Empréstimos**: Simulação de empréstimos
- **PIX**: Transferências instantâneas
- **Notificações**: Alertas de transações
- **Backup**: Sistema de backup automático

---

**Desenvolvido com ❤️ em Python usando Tkinter**
