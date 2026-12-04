from typing import Optional
import FreeSimpleGUI as sg


class TelaTipoAtendimento:
    def __init__(self):
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("GERENCIAR TIPOS DE ATENDIMENTO", font=("Helvetica", 14, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Cadastrar Tipo de Atendimento", key=1, size=(34, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Excluir Tipo de Atendimento", key=2, size=(34, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Alterar Tipo de Atendimento", key=3, size=(34, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Listar Tipos de Atendimento", key=4, size=(34, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Buscar Tipo de Atendimento", key=5, size=(34, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(34, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Tipos de Atendimento",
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
        self.init_components()
        button, _ = self.open()
        self.close()
        if button in (None, sg.WIN_CLOSED):
            return 0
        return int(button)

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Tipos de Atendimento") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def seleciona_tipo_atendimento(self, opcoes: Optional[list[str]] = None) -> Optional[str]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="nome_tipo", size=(32, 1), readonly=False)
            if opcoes
            else sg.InputText(key="nome_tipo", size=(34, 1))
        )
        layout = [
            [sg.Text("Selecionar Tipo de Atendimento", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("Nome do Tipo:", size=(14, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Selecionar Tipo de Atendimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = str(values["nome_tipo"]).strip()
                    if not nome:
                        self.mostrar_mensagem("Informe ou selecione o tipo de atendimento.", "Aviso")
                        continue
                    return nome
        finally:
            self.close()

    def coletar_dados(self) -> Optional[dict]:
        sg.theme("Reddit")
        layout = [
            [sg.Text("Cadastro de Tipo de Atendimento", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome do Tipo (ex: Consulta, Exame):", size=(26, 1)), sg.InputText(key="nome_tipo", size=(28, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Cadastrar Tipo de Atendimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = values["nome_tipo"].strip()
                    if not nome:
                        self.mostrar_mensagem("Informe o nome do tipo de atendimento.", "Dados Inválidos")
                        continue
                    return {"nome_tipo": nome}
        finally:
            self.close()

    def coletar_novos_dados(self, nome_atual: str = "") -> Optional[str]:
        sg.theme("Reddit")
        layout = [
            [sg.Text("Alteração de Tipo de Atendimento", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Novo Nome:", size=(14, 1)), sg.InputText(nome_atual, key="nome_tipo", size=(32, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Salvar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Alterar Tipo de Atendimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    novo_nome = values["nome_tipo"].strip()
                    if not novo_nome:
                        self.mostrar_mensagem("O nome não pode ficar vazio.", "Dados Inválidos")
                        continue
                    return novo_nome
        finally:
            self.close()

    def mostra_cabecalho_lista(self) -> None:
        pass

    def mostra_tipo_atendimento(self, dados: dict) -> None:
        self.mostrar_mensagem(f"Tipo de Atendimento: {dados.get('nome_tipo')}", "Dados do Tipo de Atendimento")

    def mostra_lista_tipos(self, dados_lista: list[dict]) -> None:
        sg.theme("Reddit")
        linhas = [[item.get("nome_tipo", "")] for item in dados_lista]
        layout = [
            [sg.Text("Tipos de Atendimento Cadastrados", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=["Tipo de Atendimento"],
                auto_size_columns=False,
                col_widths=[36],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Lista de Tipos de Atendimento", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()
