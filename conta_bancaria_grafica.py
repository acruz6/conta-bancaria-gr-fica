import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import json
from datetime import datetime, timedelta
import os
import random
import string

class ContaBancaria:
    def __init__(self, numero_conta=None, tipo="Corrente", titular="Cliente"):
        self.numero_conta = numero_conta or self.gerar_numero_conta()
        self.tipo = tipo  # Corrente, Poupança, Salário
        self.titular = titular
        self.saldo = 0.0
        self.limite_credito = 1000.0 if tipo == "Corrente" else 0.0
        self.saldo_credito = 0.0
        self.historico = []
        self.carregar_dados()
    
    def gerar_numero_conta(self):
        return ''.join(random.choices(string.digits, k=8))
    
    def depositar(self, valor, descricao="Depósito"):
        if valor > 0:
            self.saldo += valor
            self.adicionar_transacao("Depósito", valor, descricao)
            return True
        return False
    
    def sacar(self, valor, descricao="Saque"):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            self.adicionar_transacao("Saque", -valor, descricao)
            return True
        return False
    
    def transferir(self, conta_destino, valor, descricao="Transferência"):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            conta_destino.saldo += valor
            self.adicionar_transacao("Transferência Enviada", -valor, f"Para: {conta_destino.numero_conta} - {descricao}")
            conta_destino.adicionar_transacao("Transferência Recebida", valor, f"De: {self.numero_conta} - {descricao}")
            return True
        return False
    
    def pagar_fatura_cartao(self, valor):
        if valor > 0 and valor <= self.saldo_credito:
            self.saldo -= valor
            self.saldo_credito -= valor
            self.adicionar_transacao("Pagamento Cartão", -valor, "Pagamento de fatura")
            return True
        return False
    
    def usar_cartao_credito(self, valor, descricao="Compra Cartão"):
        if valor > 0 and (self.saldo_credito + valor) <= self.limite_credito:
            self.saldo_credito += valor
            self.adicionar_transacao("Compra Cartão", valor, descricao)
            return True
        return False
    
    def pagar_conta(self, valor, descricao="Pagamento de Conta"):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            self.adicionar_transacao("Pagamento", -valor, descricao)
            return True
        return False
    
    def adicionar_transacao(self, tipo, valor, descricao=""):
        transacao = {
            "tipo": tipo,
            "valor": valor,
            "descricao": descricao,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "saldo_apos": self.saldo,
            "saldo_credito_apos": self.saldo_credito
        }
        self.historico.append(transacao)
        self.salvar_dados()
    
    def obter_extrato(self, dias=30):
        data_limite = datetime.now() - timedelta(days=dias)
        extrato = []
        for transacao in self.historico:
            data_transacao = datetime.strptime(transacao['data'], "%d/%m/%Y %H:%M:%S")
            if data_transacao >= data_limite:
                extrato.append(transacao)
        return extrato
    
    def salvar_dados(self):
        dados = {
            "numero_conta": self.numero_conta,
            "tipo": self.tipo,
            "titular": self.titular,
            "saldo": self.saldo,
            "limite_credito": self.limite_credito,
            "saldo_credito": self.saldo_credito,
            "historico": self.historico
        }
        with open(f"conta_{self.numero_conta}.json", "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    
    def carregar_dados(self):
        try:
            if os.path.exists(f"conta_{self.numero_conta}.json"):
                with open(f"conta_{self.numero_conta}.json", "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    self.saldo = dados.get("saldo", 0.0)
                    self.limite_credito = dados.get("limite_credito", 1000.0)
                    self.saldo_credito = dados.get("saldo_credito", 0.0)
                    self.historico = dados.get("historico", [])
        except:
            self.saldo = 0.0
            self.limite_credito = 1000.0 if self.tipo == "Corrente" else 0.0
            self.saldo_credito = 0.0
            self.historico = []

class Banco:
    def __init__(self):
        self.contas = {}
        self.carregar_contas()
    
    def criar_conta(self, tipo="Corrente", titular="Cliente"):
        conta = ContaBancaria(tipo=tipo, titular=titular)
        self.contas[conta.numero_conta] = conta
        self.salvar_contas()
        return conta
    
    def obter_conta(self, numero_conta):
        return self.contas.get(numero_conta)
    
    def listar_contas(self):
        return list(self.contas.values())
    
    def salvar_contas(self):
        dados = {"contas": {}}
        for numero, conta in self.contas.items():
            dados["contas"][numero] = {
                "tipo": conta.tipo,
                "titular": conta.titular
            }
        with open("banco_dados.json", "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    
    def carregar_contas(self):
        try:
            if os.path.exists("banco_dados.json"):
                with open("banco_dados.json", "r", encoding="utf-8") as f:
                    dados = json.load(f)
                    for numero, info in dados.get("contas", {}).items():
                        conta = ContaBancaria(numero, info["tipo"], info["titular"])
                        self.contas[numero] = conta
        except:
            pass

class JanelaExtrato:
    def __init__(self, parent, conta):
        self.window = tk.Toplevel(parent)
        self.window.title(f"Extrato - Conta {conta.numero_conta}")
        self.window.geometry("800x600")
        self.window.configure(bg="#f0f0f0")
        
        self.conta = conta
        self.criar_interface()
    
    def criar_interface(self):
        # Frame principal
        main_frame = ttk.Frame(self.window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Cabeçalho
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(header_frame, text=f"🏦 Extrato Bancário", 
                 font=('Arial', 16, 'bold')).pack()
        
        info_frame = ttk.Frame(header_frame)
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Label(info_frame, text=f"Conta: {self.conta.numero_conta}").pack(side=tk.LEFT)
        ttk.Label(info_frame, text=f"Tipo: {self.conta.tipo}").pack(side=tk.LEFT, padx=(20, 0))
        ttk.Label(info_frame, text=f"Titular: {self.conta.titular}").pack(side=tk.LEFT, padx=(20, 0))
        
        # Filtros
        filtros_frame = ttk.LabelFrame(main_frame, text="Filtros", padding="10")
        filtros_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(filtros_frame, text="Período:").pack(side=tk.LEFT)
        self.periodo_var = tk.StringVar(value="30")
        periodo_combo = ttk.Combobox(filtros_frame, textvariable=self.periodo_var, 
                                   values=["7", "15", "30", "60", "90"], width=10)
        periodo_combo.pack(side=tk.LEFT, padx=(10, 20))
        
        ttk.Button(filtros_frame, text="Filtrar", 
                  command=self.filtrar_extrato).pack(side=tk.LEFT)
        
        ttk.Button(filtros_frame, text="Exportar PDF", 
                  command=self.exportar_pdf).pack(side=tk.RIGHT)
        
        # Treeview para extrato
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        colunas = ("Data", "Tipo", "Descrição", "Valor", "Saldo", "Crédito")
        self.tree = ttk.Treeview(tree_frame, columns=colunas, show="headings", height=20)
        
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Carregar dados iniciais
        self.filtrar_extrato()
    
    def filtrar_extrato(self):
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Obter extrato filtrado
        dias = int(self.periodo_var.get())
        extrato = self.conta.obter_extrato(dias)
        
        # Adicionar transações ao treeview
        for transacao in reversed(extrato):
            valor_str = f"R$ {transacao['valor']:.2f}"
            if transacao['valor'] < 0:
                valor_str = f"-R$ {abs(transacao['valor']):.2f}"
            
            self.tree.insert("", "end", values=(
                transacao['data'],
                transacao['tipo'],
                transacao['descricao'][:30] + "..." if len(transacao['descricao']) > 30 else transacao['descricao'],
                valor_str,
                f"R$ {transacao['saldo_apos']:.2f}",
                f"R$ {transacao['saldo_credito_apos']:.2f}"
            ))
    
    def exportar_pdf(self):
        messagebox.showinfo("Exportar", "Funcionalidade de exportação será implementada!")

class JanelaTransferencia:
    def __init__(self, parent, banco, conta_origem):
        self.window = tk.Toplevel(parent)
        self.window.title("Transferência")
        self.window.geometry("400x300")
        self.window.configure(bg="#f0f0f0")
        
        self.banco = banco
        self.conta_origem = conta_origem
        self.criar_interface()
    
    def criar_interface(self):
        main_frame = ttk.Frame(self.window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="💸 Transferência", 
                 font=('Arial', 16, 'bold')).pack(pady=(0, 20))
        
        # Conta destino
        ttk.Label(main_frame, text="Conta de Destino:").pack(anchor=tk.W)
        self.conta_destino_var = tk.StringVar()
        self.conta_destino_entry = ttk.Entry(main_frame, textvariable=self.conta_destino_var, width=20)
        self.conta_destino_entry.pack(pady=(5, 15))
        
        # Valor
        ttk.Label(main_frame, text="Valor:").pack(anchor=tk.W)
        self.valor_var = tk.StringVar()
        self.valor_entry = ttk.Entry(main_frame, textvariable=self.valor_var, width=20)
        self.valor_entry.pack(pady=(5, 15))
        
        # Descrição
        ttk.Label(main_frame, text="Descrição:").pack(anchor=tk.W)
        self.descricao_var = tk.StringVar()
        self.descricao_entry = ttk.Entry(main_frame, textvariable=self.descricao_var, width=30)
        self.descricao_entry.pack(pady=(5, 20))
        
        # Botões
        botoes_frame = ttk.Frame(main_frame)
        botoes_frame.pack()
        
        ttk.Button(botoes_frame, text="Transferir", 
                  command=self.realizar_transferencia).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botoes_frame, text="Cancelar", 
                  command=self.window.destroy).pack(side=tk.LEFT)
    
    def realizar_transferencia(self):
        try:
            conta_destino_num = self.conta_destino_var.get()
            valor = float(self.valor_var.get().replace(',', '.'))
            descricao = self.descricao_var.get() or "Transferência"
            
            conta_destino = self.banco.obter_conta(conta_destino_num)
            if not conta_destino:
                messagebox.showerror("Erro", "Conta de destino não encontrada!")
                return
            
            if self.conta_origem.transferir(conta_destino, valor, descricao):
                messagebox.showinfo("Sucesso", f"Transferência de R$ {valor:.2f} realizada com sucesso!")
                self.window.destroy()
            else:
                messagebox.showerror("Erro", "Saldo insuficiente ou valor inválido!")
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um valor válido!")

class JanelaPagamento:
    def __init__(self, parent, conta):
        self.window = tk.Toplevel(parent)
        self.window.title("Pagamento de Contas")
        self.window.geometry("500x400")
        self.window.configure(bg="#f0f0f0")
        
        self.conta = conta
        self.criar_interface()
    
    def criar_interface(self):
        main_frame = ttk.Frame(self.window, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="💳 Pagamento de Contas", 
                 font=('Arial', 16, 'bold')).pack(pady=(0, 20))
        
        # Tipo de pagamento
        ttk.Label(main_frame, text="Tipo de Pagamento:").pack(anchor=tk.W)
        self.tipo_pagamento_var = tk.StringVar(value="Conta de Luz")
        tipos = ["Conta de Luz", "Conta de Água", "Internet", "Telefone", "Cartão de Crédito", "Outros"]
        tipo_combo = ttk.Combobox(main_frame, textvariable=self.tipo_pagamento_var, values=tipos, width=20)
        tipo_combo.pack(pady=(5, 15))
        
        # Valor
        ttk.Label(main_frame, text="Valor:").pack(anchor=tk.W)
        self.valor_var = tk.StringVar()
        self.valor_entry = ttk.Entry(main_frame, textvariable=self.valor_var, width=20)
        self.valor_entry.pack(pady=(5, 15))
        
        # Código de barras
        ttk.Label(main_frame, text="Código de Barras (opcional):").pack(anchor=tk.W)
        self.codigo_var = tk.StringVar()
        self.codigo_entry = ttk.Entry(main_frame, textvariable=self.codigo_var, width=30)
        self.codigo_entry.pack(pady=(5, 20))
        
        # Botões
        botoes_frame = ttk.Frame(main_frame)
        botoes_frame.pack()
        
        ttk.Button(botoes_frame, text="Pagar", 
                  command=self.realizar_pagamento).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botoes_frame, text="Cancelar", 
                  command=self.window.destroy).pack(side=tk.LEFT)
    
    def realizar_pagamento(self):
        try:
            valor = float(self.valor_var.get().replace(',', '.'))
            tipo = self.tipo_pagamento_var.get()
            codigo = self.codigo_var.get()
            
            descricao = f"{tipo}"
            if codigo:
                descricao += f" - Código: {codigo}"
            
            if self.conta.pagar_conta(valor, descricao):
                messagebox.showinfo("Sucesso", f"Pagamento de R$ {valor:.2f} realizado com sucesso!")
                self.window.destroy()
            else:
                messagebox.showerror("Erro", "Saldo insuficiente ou valor inválido!")
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um valor válido!")

class InterfaceBancaria:
    def __init__(self, root):
        self.root = root
        self.root.title("🏦 Sistema Bancário Completo")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        # Inicializar banco
        self.banco = Banco()
        
        # Criar conta padrão se não existir
        if not self.banco.listar_contas():
            self.conta_atual = self.banco.criar_conta("Corrente", "João Silva")
        else:
            self.conta_atual = self.banco.listar_contas()[0]
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Criar interface
        self.criar_interface()
        
        # Atualizar display
        self.atualizar_display()
    
    def configurar_estilo(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10, 'bold'))
        style.configure('Header.TLabel', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        style.configure('Saldo.TLabel', font=('Arial', 14, 'bold'), foreground='#27ae60')
        style.configure('Credito.TLabel', font=('Arial', 12, 'bold'), foreground='#e74c3c')
    
    def criar_interface(self):
        # Notebook para abas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Aba Principal
        self.criar_aba_principal()
        
        # Aba Contas
        self.criar_aba_contas()
        
        # Aba Cartão de Crédito
        self.criar_aba_cartao()
        
        # Aba Extrato
        self.criar_aba_extrato()
    
    def criar_aba_principal(self):
        aba_principal = ttk.Frame(self.notebook)
        self.notebook.add(aba_principal, text="🏠 Principal")
        
        # Frame principal
        main_frame = ttk.Frame(aba_principal, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Cabeçalho
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(header_frame, text="🏦 Sistema Bancário Completo", 
                 style='Header.TLabel').pack()
        
        # Informações da conta
        info_frame = ttk.LabelFrame(main_frame, text="Informações da Conta", padding="15")
        info_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.info_conta_label = ttk.Label(info_frame, text="", font=('Arial', 12))
        self.info_conta_label.pack()
        
        # Saldos
        saldos_frame = ttk.LabelFrame(main_frame, text="Saldos", padding="15")
        saldos_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.saldo_label = ttk.Label(saldos_frame, text="", style='Saldo.TLabel')
        self.saldo_label.pack()
        
        self.credito_label = ttk.Label(saldos_frame, text="", style='Credito.TLabel')
        self.credito_label.pack()
        
        # Operações rápidas
        operacoes_frame = ttk.LabelFrame(main_frame, text="Operações Rápidas", padding="15")
        operacoes_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Grid de botões
        botoes_frame = ttk.Frame(operacoes_frame)
        botoes_frame.pack()
        
        botoes = [
            ("💰 Depositar", self.abrir_deposito),
            ("💸 Sacar", self.abrir_saque),
            ("💳 Pagar Conta", lambda: JanelaPagamento(self.root, self.conta_atual)),
            ("📊 Extrato", lambda: JanelaExtrato(self.root, self.conta_atual)),
            ("🔄 Transferir", lambda: JanelaTransferencia(self.root, self.banco, self.conta_atual)),
            ("💳 Cartão", self.abrir_cartao)
        ]
        
        for i, (texto, comando) in enumerate(botoes):
            btn = ttk.Button(botoes_frame, text=texto, command=comando, width=15)
            btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    
    def criar_aba_contas(self):
        aba_contas = ttk.Frame(self.notebook)
        self.notebook.add(aba_contas, text="🏦 Contas")
        
        main_frame = ttk.Frame(aba_contas, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Cabeçalho
        ttk.Label(main_frame, text="Gerenciamento de Contas", 
                 style='Header.TLabel').pack(pady=(0, 20))
        
        # Frame para criar nova conta
        nova_conta_frame = ttk.LabelFrame(main_frame, text="Nova Conta", padding="15")
        nova_conta_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(nova_conta_frame, text="Titular:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.titular_var = tk.StringVar()
        ttk.Entry(nova_conta_frame, textvariable=self.titular_var, width=30).grid(row=0, column=1, padx=(10, 10), pady=5)
        
        ttk.Label(nova_conta_frame, text="Tipo:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.tipo_conta_var = tk.StringVar(value="Corrente")
        ttk.Combobox(nova_conta_frame, textvariable=self.tipo_conta_var, 
                    values=["Corrente", "Poupança", "Salário"], width=15).grid(row=1, column=1, padx=(10, 10), pady=5)
        
        ttk.Button(nova_conta_frame, text="Criar Conta", 
                  command=self.criar_nova_conta).grid(row=2, column=0, columnspan=2, pady=10)
        
        # Lista de contas
        contas_frame = ttk.LabelFrame(main_frame, text="Suas Contas", padding="15")
        contas_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview para contas
        colunas = ("Número", "Tipo", "Titular", "Saldo", "Limite Crédito")
        self.tree_contas = ttk.Treeview(contas_frame, columns=colunas, show="headings", height=10)
        
        for col in colunas:
            self.tree_contas.heading(col, text=col)
            self.tree_contas.column(col, width=120, anchor="center")
        
        scrollbar = ttk.Scrollbar(contas_frame, orient=tk.VERTICAL, command=self.tree_contas.yview)
        self.tree_contas.configure(yscrollcommand=scrollbar.set)
        
        self.tree_contas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Botões de ação
        botoes_frame = ttk.Frame(contas_frame)
        botoes_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(botoes_frame, text="Selecionar Conta", 
                  command=self.selecionar_conta).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(botoes_frame, text="Atualizar", 
                  command=self.atualizar_contas).pack(side=tk.LEFT)
    
    def criar_aba_cartao(self):
        aba_cartao = ttk.Frame(self.notebook)
        self.notebook.add(aba_cartao, text="💳 Cartão de Crédito")
        
        main_frame = ttk.Frame(aba_cartao, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="Cartão de Crédito", 
                 style='Header.TLabel').pack(pady=(0, 20))
        
        # Informações do cartão
        info_cartao_frame = ttk.LabelFrame(main_frame, text="Informações do Cartão", padding="15")
        info_cartao_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.info_cartao_label = ttk.Label(info_cartao_frame, text="", font=('Arial', 12))
        self.info_cartao_label.pack()
        
        # Operações do cartão
        operacoes_cartao_frame = ttk.LabelFrame(main_frame, text="Operações", padding="15")
        operacoes_cartao_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Compra
        ttk.Label(operacoes_cartao_frame, text="Valor da compra:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.valor_compra_var = tk.StringVar()
        ttk.Entry(operacoes_cartao_frame, textvariable=self.valor_compra_var, width=15).grid(row=0, column=1, padx=(10, 10), pady=5)
        
        ttk.Label(operacoes_cartao_frame, text="Descrição:").grid(row=0, column=2, sticky=tk.W, pady=5)
        self.descricao_compra_var = tk.StringVar()
        ttk.Entry(operacoes_cartao_frame, textvariable=self.descricao_compra_var, width=20).grid(row=0, column=3, padx=(10, 10), pady=5)
        
        ttk.Button(operacoes_cartao_frame, text="💳 Fazer Compra", 
                  command=self.fazer_compra_cartao).grid(row=0, column=4, pady=5)
        
        # Pagamento
        ttk.Label(operacoes_cartao_frame, text="Valor para pagar:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.valor_pagamento_var = tk.StringVar()
        ttk.Entry(operacoes_cartao_frame, textvariable=self.valor_pagamento_var, width=15).grid(row=1, column=1, padx=(10, 10), pady=5)
        
        ttk.Button(operacoes_cartao_frame, text="💰 Pagar Fatura", 
                  command=self.pagar_fatura).grid(row=1, column=2, pady=5)
    
    def criar_aba_extrato(self):
        aba_extrato = ttk.Frame(self.notebook)
        self.notebook.add(aba_extrato, text="📊 Extrato")
        
        main_frame = ttk.Frame(aba_extrato, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="Extrato de Transações", 
                 style='Header.TLabel').pack(pady=(0, 20))
        
        # Filtros
        filtros_frame = ttk.LabelFrame(main_frame, text="Filtros", padding="10")
        filtros_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(filtros_frame, text="Período:").pack(side=tk.LEFT)
        self.periodo_extrato_var = tk.StringVar(value="30")
        ttk.Combobox(filtros_frame, textvariable=self.periodo_extrato_var, 
                    values=["7", "15", "30", "60", "90"], width=10).pack(side=tk.LEFT, padx=(10, 20))
        
        ttk.Button(filtros_frame, text="Filtrar", 
                  command=self.filtrar_extrato_aba).pack(side=tk.LEFT)
        
        # Treeview para extrato
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        colunas = ("Data", "Tipo", "Descrição", "Valor", "Saldo", "Crédito")
        self.tree_extrato = ttk.Treeview(tree_frame, columns=colunas, show="headings", height=15)
        
        for col in colunas:
            self.tree_extrato.heading(col, text=col)
            self.tree_extrato.column(col, width=120, anchor="center")
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree_extrato.yview)
        self.tree_extrato.configure(yscrollcommand=scrollbar.set)
        
        self.tree_extrato.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def abrir_deposito(self):
        valor = tk.simpledialog.askfloat("Depósito", "Digite o valor para depósito:")
        if valor and valor > 0:
            if self.conta_atual.depositar(valor):
                messagebox.showinfo("Sucesso", f"Depósito de R$ {valor:.2f} realizado!")
                self.atualizar_display()
            else:
                messagebox.showerror("Erro", "Valor inválido!")
    
    def abrir_saque(self):
        valor = tk.simpledialog.askfloat("Saque", "Digite o valor para saque:")
        if valor and valor > 0:
            if self.conta_atual.sacar(valor):
                messagebox.showinfo("Sucesso", f"Saque de R$ {valor:.2f} realizado!")
                self.atualizar_display()
            else:
                messagebox.showerror("Erro", "Saldo insuficiente!")
    
    def abrir_cartao(self):
        self.notebook.select(2)  # Selecionar aba do cartão
    
    def criar_nova_conta(self):
        titular = self.titular_var.get()
        tipo = self.tipo_conta_var.get()
        
        if titular:
            nova_conta = self.banco.criar_conta(tipo, titular)
            messagebox.showinfo("Sucesso", f"Nova conta criada: {nova_conta.numero_conta}")
            self.titular_var.set("")
            self.atualizar_contas()
        else:
            messagebox.showerror("Erro", "Digite o nome do titular!")
    
    def selecionar_conta(self):
        selection = self.tree_contas.selection()
        if selection:
            item = self.tree_contas.item(selection[0])
            numero_conta = item['values'][0]
            self.conta_atual = self.banco.obter_conta(numero_conta)
            self.atualizar_display()
            messagebox.showinfo("Conta Selecionada", f"Conta {numero_conta} selecionada!")
    
    def fazer_compra_cartao(self):
        try:
            valor = float(self.valor_compra_var.get().replace(',', '.'))
            descricao = self.descricao_compra_var.get() or "Compra"
            
            if self.conta_atual.usar_cartao_credito(valor, descricao):
                messagebox.showinfo("Sucesso", f"Compra de R$ {valor:.2f} realizada!")
                self.valor_compra_var.set("")
                self.descricao_compra_var.set("")
                self.atualizar_display()
            else:
                messagebox.showerror("Erro", "Limite insuficiente!")
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido!")
    
    def pagar_fatura(self):
        try:
            valor = float(self.valor_pagamento_var.get().replace(',', '.'))
            
            if self.conta_atual.pagar_fatura_cartao(valor):
                messagebox.showinfo("Sucesso", f"Pagamento de R$ {valor:.2f} realizado!")
                self.valor_pagamento_var.set("")
                self.atualizar_display()
            else:
                messagebox.showerror("Erro", "Valor inválido ou saldo insuficiente!")
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido!")
    
    def filtrar_extrato_aba(self):
        # Limpar treeview
        for item in self.tree_extrato.get_children():
            self.tree_extrato.delete(item)
        
        # Obter extrato filtrado
        dias = int(self.periodo_extrato_var.get())
        extrato = self.conta_atual.obter_extrato(dias)
        
        # Adicionar transações ao treeview
        for transacao in reversed(extrato):
            valor_str = f"R$ {transacao['valor']:.2f}"
            if transacao['valor'] < 0:
                valor_str = f"-R$ {abs(transacao['valor']):.2f}"
            
            self.tree_extrato.insert("", "end", values=(
                transacao['data'],
                transacao['tipo'],
                transacao['descricao'][:30] + "..." if len(transacao['descricao']) > 30 else transacao['descricao'],
                valor_str,
                f"R$ {transacao['saldo_apos']:.2f}",
                f"R$ {transacao['saldo_credito_apos']:.2f}"
            ))
    
    def atualizar_display(self):
        # Atualizar informações da conta
        self.info_conta_label.config(
            text=f"Conta: {self.conta_atual.numero_conta} | Tipo: {self.conta_atual.tipo} | Titular: {self.conta_atual.titular}"
        )
        
        # Atualizar saldos
        self.saldo_label.config(text=f"Saldo: R$ {self.conta_atual.saldo:.2f}")
        self.credito_label.config(text=f"Fatura Cartão: R$ {self.conta_atual.saldo_credito:.2f} | Limite: R$ {self.conta_atual.limite_credito:.2f}")
        
        # Atualizar informações do cartão
        self.info_cartao_label.config(
            text=f"Limite Disponível: R$ {self.conta_atual.limite_credito - self.conta_atual.saldo_credito:.2f}"
        )
        
        # Atualizar extrato
        self.filtrar_extrato_aba()
    
    def atualizar_contas(self):
        # Limpar treeview
        for item in self.tree_contas.get_children():
            self.tree_contas.delete(item)
        
        # Adicionar contas ao treeview
        for conta in self.banco.listar_contas():
            self.tree_contas.insert("", "end", values=(
                conta.numero_conta,
                conta.tipo,
                conta.titular,
                f"R$ {conta.saldo:.2f}",
                f"R$ {conta.limite_credito:.2f}"
            ))

def main():
    root = tk.Tk()
    app = InterfaceBancaria(root)
    root.mainloop()

if __name__ == "__main__":
    main()
