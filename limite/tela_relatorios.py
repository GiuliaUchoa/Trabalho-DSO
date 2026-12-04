import FreeSimpleGUI as sg


class TelaRelatorios:
    def __init__(self):
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("RELATÓRIOS DO SISTEMA", font=("Helvetica", 15, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Clínicas com maior número de atendimentos", key=1, size=(42, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Atendimentos mais caros e mais baratos", key=2, size=(42, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Procedimentos mais realizados (populares)", key=3, size=(42, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Procedimentos mais caros e mais baratos", key=4, size=(42, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(42, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Relatórios do Sistema",
            layout,
            element_justification="center",
            margins=(24, 16),
            finalize=True,
        )

    def open(self):
        button, values = self.__window.read()
        return button, values

    def close(self) -> None:
        if self.__window is not None:
            self.__window.close()
            self.__window = None

    def opcoes_tela(self) -> int:
<<<<<<< HEAD
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED):
            return 0
        return int(button)

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Relatórios") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def mostra_relatorio_clinicas(self, dados: list[dict]) -> None:
        sg.theme("Reddit")
        if not dados:
            self.mostrar_mensagem("Nenhuma clínica ou atendimento cadastrado para gerar o relatório.", "Relatório de Clínicas")
            return

        linhas = [
            [
=======
        layout = [
            [sg.Text("RELATÓRIOS DO SISTEMA", font=("Helvetica", 13, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("Clínicas com maior número de atendimentos", size=(38, 1))],
            [sg.Button("Atendimentos mais caros e mais baratos", size=(38, 1))],
            [sg.Button("Procedimentos mais realizados (populares)", size=(38, 1))],
            [sg.Button("Procedimentos mais caros e mais baratos", size=(38, 1))],
            [sg.HorizontalSeparator()],
            [sg.Button("Retornar", size=(38, 1))],
        ]

        opcoes = {
            "Clínicas com maior número de atendimentos": 1,
            "Atendimentos mais caros e mais baratos": 2,
            "Procedimentos mais realizados (populares)": 3,
            "Procedimentos mais caros e mais baratos": 4,
            "Retornar": 0,
        }

        window = sg.Window("Relatórios do Sistema", layout, element_justification="center")
        event, _ = window.read()
        window.close()

        return opcoes.get(event, 0)

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Relatórios")

    def mostra_relatorio_clinicas(self, dados: list[dict]) -> None:
        if not dados:
            sg.popup("Nenhuma clínica ou atendimento cadastrado para gerar o relatório.", title="Relatório de Clínicas")
            return

        linhas = []
        for i, item in enumerate(dados, start=1):
            linhas.append([
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
                i,
                item.get("nome", ""),
                item.get("cidade", ""),
                item.get("total_atendimentos", 0),
<<<<<<< HEAD
                f"R$ {item.get('faturamento_total', 0.0):.2f}",
            ]
            for i, item in enumerate(dados, start=1)
        ]
        total_geral = sum(item.get("total_atendimentos", 0) for item in dados)

        layout = [
            [sg.Text("Relatório: Clínicas com Maior Número de Atendimentos", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=["Pos.", "Clínica", "Cidade", "Atendimentos", "Faturamento Total"],
                auto_size_columns=False,
                col_widths=[6, 24, 18, 14, 18],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Text(f"Total geral de atendimentos registrados no sistema: {total_geral}", font=("Helvetica", 11, "bold"), pad=((0, 0), (8, 4)))],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Relatório - Clínicas", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()

    def mostra_relatorio_atendimentos(self, dados: dict) -> None:
        sg.theme("Reddit")
        lista = dados.get("mais_caros", [])
        if not lista:
            self.mostrar_mensagem("Nenhum atendimento cadastrado para gerar o relatório.", "Relatório de Atendimentos")
=======
            ])

        total_geral = sum(item.get("total_atendimentos", 0) for item in dados)

        layout = [
            [sg.Text("Clínicas com Maior Número de Atendimentos", font=("Helvetica", 12, "bold"))],
            [sg.Table(
                values=linhas,
                headings=["Pos.", "Clínica", "Cidade", "Atendimentos"],
                auto_size_columns=True,
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                expand_x=True,
            )],
            [sg.Text(f"Total geral de atendimentos registrados: {total_geral}")],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Relatório de Clínicas", layout)
        window.read()
        window.close()

    def mostra_relatorio_atendimentos(self, dados: dict) -> None:
        lista = dados.get("mais_caros", [])
        if not lista:
            sg.popup("Nenhum atendimento cadastrado para gerar o relatório.", title="Relatório de Atendimentos")
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
            return

        mais_caro = dados.get("destaque_mais_caro")
        mais_barato = dados.get("destaque_mais_barato")

<<<<<<< HEAD
        frame_caro = [
            [sg.Text(f"ID #{mais_caro['id']}  |  Data: {mais_caro['data']}  |  Valor: R$ {mais_caro['valor_total']:.2f}", font=("Helvetica", 10, "bold"))],
            [sg.Text(f"Paciente: {mais_caro['paciente']}  |  Profissional: {mais_caro['profissional']}")],
            [sg.Text(f"Clínica: {mais_caro['clinica']}  |  Tipo: {mais_caro['tipo']}")],
        ] if mais_caro else [[sg.Text("-")]]

        frame_barato = [
            [sg.Text(f"ID #{mais_barato['id']}  |  Data: {mais_barato['data']}  |  Valor: R$ {mais_barato['valor_total']:.2f}", font=("Helvetica", 10, "bold"))],
            [sg.Text(f"Paciente: {mais_barato['paciente']}  |  Profissional: {mais_barato['profissional']}")],
            [sg.Text(f"Clínica: {mais_barato['clinica']}  |  Tipo: {mais_barato['tipo']}")],
        ] if mais_barato else [[sg.Text("-")]]

        linhas = [
            [
                f"#{item['id']}",
                item.get("data", ""),
                item.get("paciente", ""),
                item.get("clinica", ""),
                f"R$ {item.get('valor_total', 0.0):.2f}",
                "Quitado" if item.get("saldo_restante", 0.0) == 0 else "Pendente",
            ]
            for item in lista
        ]

        layout = [
            [sg.Text("Relatório: Atendimentos Mais Caros e Mais Baratos", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [
                sg.Frame("Atendimento Mais Caro", frame_caro, expand_x=True, pad=((0, 8), (0, 8))),
                sg.Frame("Atendimento Mais Barato", frame_barato, expand_x=True, pad=((8, 0), (0, 8))),
            ],
            [sg.Table(
                values=linhas,
                headings=["ID", "Data", "Paciente", "Clínica", "Valor Total", "Status"],
                auto_size_columns=False,
                col_widths=[7, 12, 22, 20, 14, 10],
                justification="left",
                num_rows=min(max(len(linhas), 5), 14),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Text(
                f"Total analisados: {dados.get('total_atendimentos', 0)}   |   "
                f"Valor médio: R$ {dados.get('valor_medio', 0.0):.2f}   |   "
                f"Faturamento total: R$ {dados.get('valor_total_acumulado', 0.0):.2f}",
                font=("Helvetica", 10, "bold"),
                pad=((0, 0), (8, 4)),
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Relatório - Atendimentos", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()

    def mostra_relatorio_procedimentos_populares(self, dados: list[dict]) -> None:
        sg.theme("Reddit")
        if not dados:
            self.mostrar_mensagem("Nenhum procedimento cadastrado ou realizado para gerar o relatório.", "Relatório de Procedimentos")
            return

        linhas = [
            [
=======
        layout = [
            [sg.Text("Atendimentos Mais Caros e Mais Baratos", font=("Helvetica", 12, "bold"))],
        ]

        if mais_caro:
            layout.append([sg.Text(
                f"Mais caro: #{mais_caro['id']} | {mais_caro['data']} | R$ {mais_caro['valor_total']:.2f} | "
                f"Paciente: {mais_caro['paciente']} | Clínica: {mais_caro['clinica']}"
            )])

        if mais_barato:
            layout.append([sg.Text(
                f"Mais barato: #{mais_barato['id']} | {mais_barato['data']} | R$ {mais_barato['valor_total']:.2f} | "
                f"Paciente: {mais_barato['paciente']} | Clínica: {mais_barato['clinica']}"
            )])

        linhas = []
        for item in lista:
            status_str = "Quitado" if item.get("saldo_restante", 0.0) == 0 else "Pendente"
            linhas.append([
                f"#{item['id']}",
                item.get("data", ""),
                item.get("paciente", ""),
                item.get("clinica", ""),
                f"R$ {item.get('valor_total', 0.0):.2f}",
                status_str,
            ])

        layout.extend([
            [sg.Table(
                values=linhas,
                headings=["ID", "Data", "Paciente", "Clínica", "Valor Total", "Status"],
                auto_size_columns=True,
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                expand_x=True,
            )],
            [sg.Text(
                f"Total analisado: {dados.get('total_atendimentos', 0)} | "
                f"Valor médio: R$ {dados.get('valor_medio', 0.0):.2f} | "
                f"Faturamento total: R$ {dados.get('valor_total_acumulado', 0.0):.2f}"
            )],
            [sg.Button("Fechar")],
        ])

        window = sg.Window("Relatório de Atendimentos", layout)
        window.read()
        window.close()

    def mostra_relatorio_procedimentos_populares(self, dados: list[dict]) -> None:
        if not dados:
            sg.popup("Nenhum procedimento cadastrado ou realizado para gerar o relatório.", title="Relatório de Procedimentos")
            return

        linhas = []
        for i, item in enumerate(dados, start=1):
            linhas.append([
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
                i,
                item.get("nome", ""),
                f"R$ {item.get('custo', 0.0):.2f}",
                item.get("quantidade_realizada", 0),
                f"R$ {item.get('valor_total_gerado', 0.0):.2f}",
<<<<<<< HEAD
            ]
            for i, item in enumerate(dados, start=1)
        ]
=======
            ])

>>>>>>> 4a1e6a1 (adiciona interface gráfica)
        total_procs = sum(item.get("quantidade_realizada", 0) for item in dados)
        total_faturado = sum(item.get("valor_total_gerado", 0.0) for item in dados)

        layout = [
<<<<<<< HEAD
            [sg.Text("Relatório: Procedimentos Mais Realizados (Populares)", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=["Pos.", "Procedimento", "Custo Unit.", "Qtd Realizada", "Total Gerado"],
                auto_size_columns=False,
                col_widths=[6, 26, 14, 14, 16],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Text(
                f"Total de execuções: {total_procs}   |   Faturamento total em procedimentos: R$ {total_faturado:.2f}",
                font=("Helvetica", 10, "bold"),
                pad=((0, 0), (8, 4)),
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Relatório - Procedimentos Populares", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()

    def mostra_relatorio_procedimentos_valores(self, dados: dict) -> None:
        sg.theme("Reddit")
        lista = dados.get("mais_caros", [])
        if not lista:
            self.mostrar_mensagem("Nenhum procedimento cadastrado para gerar o relatório.", "Relatório de Procedimentos")
=======
            [sg.Text("Procedimentos Mais Realizados (Populares)", font=("Helvetica", 12, "bold"))],
            [sg.Table(
                values=linhas,
                headings=["Pos.", "Procedimento", "Custo Unit.", "Qtd Realizada", "Total Gerado"],
                auto_size_columns=True,
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                expand_x=True,
            )],
            [sg.Text(f"Total de execuções: {total_procs} | Faturamento total em procedimentos: R$ {total_faturado:.2f}")],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Relatório de Procedimentos Populares", layout)
        window.read()
        window.close()

    def mostra_relatorio_procedimentos_valores(self, dados: dict) -> None:
        lista = dados.get("mais_caros", [])
        if not lista:
            sg.popup("Nenhum procedimento cadastrado para gerar o relatório.", title="Relatório de Procedimentos")
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
            return

        mais_caro = dados.get("destaque_mais_caro")
        mais_barato = dados.get("destaque_mais_barato")

<<<<<<< HEAD
        frame_caro = [
            [sg.Text(f"{mais_caro['nome']}  —  R$ {mais_caro['custo']:.2f}", font=("Helvetica", 10, "bold"))],
            [sg.Text(f"Descrição: {mais_caro['descricao']}")],
            [sg.Text(f"Profissional: {mais_caro['profissional']}")],
        ] if mais_caro else [[sg.Text("-")]]

        frame_barato = [
            [sg.Text(f"{mais_barato['nome']}  —  R$ {mais_barato['custo']:.2f}", font=("Helvetica", 10, "bold"))],
            [sg.Text(f"Descrição: {mais_barato['descricao']}")],
            [sg.Text(f"Profissional: {mais_barato['profissional']}")],
        ] if mais_barato else [[sg.Text("-")]]

        linhas = [
            [
                i,
                item.get("nome", ""),
                f"R$ {item.get('custo', 0.0):.2f}",
                item.get("profissional", ""),
            ]
            for i, item in enumerate(lista, start=1)
        ]

        layout = [
            [sg.Text("Relatório: Procedimentos Mais Caros e Mais Baratos", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [
                sg.Frame("Procedimento Mais Caro", frame_caro, expand_x=True, pad=((0, 8), (0, 8))),
                sg.Frame("Procedimento Mais Barato", frame_barato, expand_x=True, pad=((8, 0), (0, 8))),
            ],
            [sg.Table(
                values=linhas,
                headings=["Pos.", "Nome", "Custo (R$)", "Profissional Responsável"],
                auto_size_columns=False,
                col_widths=[6, 26, 15, 28],
                justification="left",
                num_rows=min(max(len(linhas), 5), 14),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Text(
                f"Total de procedimentos: {dados.get('total_procedimentos', 0)}   |   "
                f"Custo médio: R$ {dados.get('custo_medio', 0.0):.2f}",
                font=("Helvetica", 10, "bold"),
                pad=((0, 0), (8, 4)),
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Relatório - Valores de Procedimentos", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()
=======
        layout = [
            [sg.Text("Procedimentos Mais Caros e Mais Baratos", font=("Helvetica", 12, "bold"))],
        ]

        if mais_caro:
            layout.append([sg.Text(
                f"Mais caro: {mais_caro['nome']} | R$ {mais_caro['custo']:.2f} | "
                f"Profissional: {mais_caro['profissional']}"
            )])

        if mais_barato:
            layout.append([sg.Text(
                f"Mais barato: {mais_barato['nome']} | R$ {mais_barato['custo']:.2f} | "
                f"Profissional: {mais_barato['profissional']}"
            )])

        linhas = []
        for i, item in enumerate(lista, start=1):
            linhas.append([
                i,
                item.get("nome", ""),
                f"R$ {item.get('custo', 0.0):.2f}",
                item.get("profissional", ""),
            ])

        layout.extend([
            [sg.Table(
                values=linhas,
                headings=["Pos.", "Nome", "Custo (R$)", "Profissional Responsável"],
                auto_size_columns=True,
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                expand_x=True,
            )],
            [sg.Text(
                f"Total de procedimentos: {dados.get('total_procedimentos', 0)} | "
                f"Custo médio: R$ {dados.get('custo_medio', 0.0):.2f}"
            )],
            [sg.Button("Fechar")],
        ])

        window = sg.Window("Relatório de Valores de Procedimentos", layout)
        window.read()
        window.close()
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
