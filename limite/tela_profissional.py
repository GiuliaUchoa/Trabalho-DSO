<<<<<<< HEAD
from typing import Optional
=======
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
import FreeSimpleGUI as sg


class TelaProfissional:
    def __init__(self):
<<<<<<< HEAD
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
=======
        self.__em_listagem = False
        self.__itens_lista = []

    def opcoes_tela(self) -> int:
        if self.__em_listagem:
            self.__exibir_lista()

        layout = [
            [sg.Text("PROFISSIONAIS DE SAÚDE", font=("Helvetica", 13, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("Cadastrar Profissional", size=(28, 1))],
            [sg.Button("Excluir Profissional", size=(28, 1))],
            [sg.Button("Alterar Profissional", size=(28, 1))],
            [sg.Button("Listar Profissionais", size=(28, 1))],
            [sg.Button("Buscar Profissional", size=(28, 1))],
            [sg.HorizontalSeparator()],
            [sg.Button("Retornar", size=(28, 1))],
        ]

        opcoes = {
            "Cadastrar Profissional": 1,
            "Excluir Profissional": 2,
            "Alterar Profissional": 3,
            "Listar Profissionais": 4,
            "Buscar Profissional": 5,
            "Retornar": 0,
        }

        window = sg.Window("Profissionais de Saúde", layout, element_justification="center")
        event, _ = window.read()
        window.close()

        return opcoes.get(event, 0)

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Profissionais de Saúde")

    def coletar_dados(self) -> dict:
        layout = [
            [sg.Text("Cadastro de Profissional de Saúde", font=("Helvetica", 12, "bold"))],
            [sg.Text("Nome:", size=(40, 1)), sg.Input(key="nome", size=(30, 1))],
            [sg.Text("Celular:", size=(40, 1)), sg.Input(key="celular", size=(30, 1))],
            [sg.Text("CPF:", size=(40, 1)), sg.Input(key="cpf", size=(30, 1))],
            [sg.Text("Especialidade:", size=(40, 1)), sg.Input(key="especialidade", size=(30, 1))],
            [sg.Text("Registro Profissional (ex: CRM 12345):", size=(40, 1)), sg.Input(key="registro", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Cadastro de Profissional", layout)
        event, values = window.read()
        window.close()

        if event in (sg.WIN_CLOSED, "Cancelar"):
            return None

        return {
            "nome": values["nome"].strip(),
            "celular": values["celular"].strip(),
            "cpf": values["cpf"].strip(),
            "especialidade": values["especialidade"].strip(),
            "registro": values["registro"].strip(),
        }

    def buscar_profissional(self) -> str:
        layout = [
            [sg.Text("Busca de Profissional", font=("Helvetica", 12, "bold"))],
            [sg.Text("Registro Profissional:", size=(24, 1)), sg.Input(key="registro", size=(25, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Buscar Profissional", layout)
        event, values = window.read()
        window.close()

        if event in (sg.WIN_CLOSED, "Cancelar"):
            return None
        return values["registro"].strip()

    def coletar_novos_dados(self) -> dict:
        layout = [
            [sg.Text("Atualização de Profissional", font=("Helvetica", 12, "bold"))],
            [sg.Text("Deixe em branco os campos que não deseja alterar")],
            [sg.Text("Novo Nome:", size=(29, 1)), sg.Input(key="nome", size=(30, 1))],
            [sg.Text("Novo Celular:", size=(29, 1)), sg.Input(key="celular", size=(30, 1))],
            [sg.Text("Nova Especialidade:", size=(29, 1)), sg.Input(key="especialidade", size=(30, 1))],
            [sg.Text("Novo Registro Profissional:", size=(29, 1)), sg.Input(key="registro", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Alterar Profissional", layout)
        event, values = window.read()
        window.close()

        if event in (sg.WIN_CLOSED, "Cancelar"):
            return None

        novos_dados = {}
        if values["nome"].strip():
            novos_dados["nome"] = values["nome"].strip()
        if values["celular"].strip():
            novos_dados["celular"] = values["celular"].strip()
        if values["especialidade"].strip():
            novos_dados["especialidade"] = values["especialidade"].strip()
        if values["registro"].strip():
            novos_dados["registro"] = values["registro"].strip()
>>>>>>> 4a1e6a1 (adiciona interface gráfica)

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
<<<<<<< HEAD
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
=======
        self.__em_listagem = True
        self.__itens_lista = []

    def mostra_profissional(self, dados: dict) -> None:
        if self.__em_listagem:
            self.__itens_lista.append([
                dados.get("nome", ""),
                dados.get("cpf", ""),
                dados.get("celular", ""),
                dados.get("especialidade", ""),
                dados.get("registro_profissional", ""),
            ])
            return

        layout = [
            [sg.Text("Dados do Profissional", font=("Helvetica", 12, "bold"))],
            [sg.Text(f"Nome: {dados.get('nome')}")],
            [sg.Text(f"CPF: {dados.get('cpf')}")],
            [sg.Text(f"Celular: {dados.get('celular')}")],
            [sg.Text(f"Especialidade: {dados.get('especialidade')}")],
            [sg.Text(f"Registro Profissional: {dados.get('registro_profissional')}")],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Dados do Profissional", layout)
        window.read()
        window.close()

    def __exibir_lista(self) -> None:
        self.__em_listagem = False
        linhas = self.__itens_lista
        self.__itens_lista = []

        layout = [
            [sg.Text("Lista de Profissionais de Saúde", font=("Helvetica", 12, "bold"))],
            [sg.Table(
                values=linhas,
                headings=["Nome", "CPF", "Celular", "Especialidade", "Registro Profissional"],
                auto_size_columns=True,
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                expand_x=True,
            )],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Lista de Profissionais", layout)
        window.read()
        window.close()
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
