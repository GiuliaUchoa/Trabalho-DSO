from typing import Optional
import FreeSimpleGUI as sg


class TelaProfissional:
    def __init__(self):
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("GERENCIAR PROFISSIONAIS DE SAÚDE", font=("Helvetica", 14, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Cadastrar Profissional", key=1, size=(32, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Excluir Profissional", key=2, size=(32, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Alterar Profissional", key=3, size=(32, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Listar Profissionais", key=4, size=(32, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Buscar Profissional", key=5, size=(32, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(32, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Profissionais de Saúde",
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

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Profissionais de Saúde") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def coletar_dados(self) -> Optional[dict]:
        sg.theme("Reddit")
        layout = [
            [sg.Text("Cadastro de Profissional de Saúde", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome:", size=(22, 1)), sg.InputText(key="nome", size=(32, 1))],
            [sg.Text("Celular:", size=(22, 1)), sg.InputText(key="celular", size=(32, 1))],
            [sg.Text("CPF:", size=(22, 1)), sg.InputText(key="cpf", size=(32, 1))],
            [sg.Text("Especialidade:", size=(22, 1)), sg.InputText(key="especialidade", size=(32, 1))],
            [sg.Text("Registro Profissional:", size=(22, 1)), sg.InputText(key="registro", size=(32, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Cadastrar Profissional", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    dados = {
                        "nome": values["nome"].strip(),
                        "celular": values["celular"].strip(),
                        "cpf": values["cpf"].strip(),
                        "especialidade": values["especialidade"].strip(),
                        "registro": values["registro"].strip(),
                    }
                    if not all(dados.values()):
                        self.mostrar_mensagem("Preencha todos os campos obrigatórios.", "Dados Inválidos")
                        continue
                    return dados
        finally:
            self.close()

    def buscar_profissional(self, opcoes: Optional[list[str]] = None) -> Optional[str]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="registro", size=(36, 1), readonly=False)
            if opcoes
            else sg.InputText(key="registro", size=(36, 1))
        )
        layout = [
            [sg.Text("Selecionar Profissional", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("Registro Profissional:", size=(18, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Selecionar Profissional", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    selecao = str(values["registro"]).strip()
                    if not selecao:
                        self.mostrar_mensagem("Informe ou selecione o registro profissional.", "Aviso")
                        continue
                    return selecao.split(" - ", 1)[0].strip()
        finally:
            self.close()

    def coletar_novos_dados(self, dados_atuais: Optional[dict] = None) -> Optional[dict]:
        sg.theme("Reddit")
        dados_atuais = dados_atuais or {}
        layout = [
            [sg.Text("Alteração de Profissional", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome:", size=(22, 1)), sg.InputText(dados_atuais.get("nome", ""), key="nome", size=(32, 1))],
            [sg.Text("Celular:", size=(22, 1)), sg.InputText(dados_atuais.get("celular", ""), key="celular", size=(32, 1))],
            [sg.Text("CPF:", size=(22, 1)), sg.InputText(dados_atuais.get("cpf", ""), key="cpf", size=(32, 1))],
            [sg.Text("Especialidade:", size=(22, 1)), sg.InputText(dados_atuais.get("especialidade", ""), key="especialidade", size=(32, 1))],
            [sg.Text("Registro Profissional:", size=(22, 1)), sg.InputText(dados_atuais.get("registro_profissional", ""), key="registro", size=(32, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Salvar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Alterar Profissional", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    novos_dados = {}
                    for campo in ("nome", "celular", "cpf", "especialidade", "registro"):
                        val = values[campo].strip()
                        if val:
                            novos_dados[campo] = val
                    return novos_dados
        finally:
            self.close()

    def mostra_cabecalho_lista(self) -> None:
        pass

    def mostra_profissional(self, dados: dict) -> None:
        texto = (
            f"Nome: {dados.get('nome')}\n"
            f"CPF: {dados.get('cpf')}\n"
            f"Celular: {dados.get('celular')}\n"
            f"Especialidade: {dados.get('especialidade')}\n"
            f"Registro Profissional: {dados.get('registro_profissional')}"
        )
        self.mostrar_mensagem(texto, "Dados do Profissional")

    def mostra_lista_profissionais(self, dados_lista: list[dict]) -> None:
        sg.theme("Reddit")
        linhas = [
            [
                item.get("nome", ""),
                item.get("registro_profissional", ""),
                item.get("especialidade", ""),
                item.get("cpf", ""),
                item.get("celular", ""),
            ]
            for item in dados_lista
        ]

        cabecalhos = ["Nome", "Registro", "Especialidade", "CPF", "Celular"]
        layout = [
            [sg.Text("Profissionais de Saúde Cadastrados", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[24, 15, 20, 16, 15],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Lista de Profissionais", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()
