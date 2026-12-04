from datetime import date, datetime
<<<<<<< HEAD
from typing import Optional
=======
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
import FreeSimpleGUI as sg


class TelaPaciente:
    def __init__(self):
<<<<<<< HEAD
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("GERENCIAR PACIENTES", font=("Helvetica", 15, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Cadastrar Paciente", key=1, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Excluir Paciente", key=2, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Alterar Paciente", key=3, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Listar Pacientes", key=4, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Buscar Paciente", key=5, size=(30, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(30, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Pacientes",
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

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Pacientes") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def __validar_data(self, texto: str) -> Optional[str]:
        try:
            data_obj = datetime.strptime(texto.strip(), "%d/%m/%Y").date()
            if data_obj > date.today():
                self.mostrar_mensagem("A data de nascimento não pode estar no futuro!", "Data Inválida")
                return None
            return texto.strip()
        except ValueError:
            self.mostrar_mensagem("Formato de data inválido! Digite no padrão DD/MM/AAAA (ex: 15/06/2006).", "Data Inválida")
            return None

    def coletar_dados(self) -> Optional[dict]:
        sg.theme("Reddit")
        layout = [
            [sg.Text("Cadastro de Paciente", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome:", size=(24, 1)), sg.InputText(key="nome", size=(32, 1))],
            [sg.Text("Celular:", size=(24, 1)), sg.InputText(key="celular", size=(32, 1))],
            [sg.Text("CPF:", size=(24, 1)), sg.InputText(key="cpf", size=(32, 1))],
            [sg.Text("Data de Nascimento (DD/MM/AAAA):", size=(24, 1)), sg.InputText(key="data_nascimento", size=(16, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Cadastrar Paciente", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = values["nome"].strip()
                    celular = values["celular"].strip()
                    cpf = values["cpf"].strip()
                    data_str = values["data_nascimento"].strip()

                    if not nome or not celular or not cpf:
                        self.mostrar_mensagem("Preencha Nome, Celular e CPF.", "Dados Inválidos")
                        continue
                    data_valida = self.__validar_data(data_str)
                    if data_valida is None:
                        continue
                    return {
                        "nome": nome,
                        "celular": celular,
                        "cpf": cpf,
                        "data_nascimento": data_valida,
                    }
        finally:
            self.close()

    def buscar_paciente(self, opcoes: Optional[list[str]] = None) -> Optional[str]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="cpf", size=(36, 1), readonly=False)
            if opcoes
            else sg.InputText(key="cpf", size=(36, 1))
        )
        layout = [
            [sg.Text("Selecionar Paciente", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("CPF do Paciente:", size=(16, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Selecionar Paciente", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    selecao = str(values["cpf"]).strip()
                    if not selecao:
                        self.mostrar_mensagem("Informe ou selecione o CPF do paciente.", "Aviso")
                        continue
                    return selecao.split(" - ", 1)[0].strip()
        finally:
            self.close()

    def coletar_novos_dados(self, dados_atuais: Optional[dict] = None) -> Optional[dict]:
        sg.theme("Reddit")
        dados_atuais = dados_atuais or {}
        data_atual = dados_atuais.get("data_nascimento")
        data_str_atual = data_atual.strftime("%d/%m/%Y") if isinstance(data_atual, date) else (str(data_atual) if data_atual else "")

        layout = [
            [sg.Text("Alteração de Paciente", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("CPF:", size=(24, 1)), sg.Text(dados_atuais.get("cpf", ""), font=("Helvetica", 10, "bold"))],
            [sg.Text("Nome:", size=(24, 1)), sg.InputText(dados_atuais.get("nome", ""), key="nome", size=(32, 1))],
            [sg.Text("Celular:", size=(24, 1)), sg.InputText(dados_atuais.get("celular", ""), key="celular", size=(32, 1))],
            [sg.Text("Data de Nascimento (DD/MM/AAAA):", size=(24, 1)), sg.InputText(data_str_atual, key="data_nascimento", size=(16, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Salvar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Alterar Paciente", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    novos_dados = {}
                    nome = values["nome"].strip()
                    celular = values["celular"].strip()
                    data_str = values["data_nascimento"].strip()
                    if nome:
                        novos_dados["nome"] = nome
                    if celular:
                        novos_dados["celular"] = celular
                    if data_str:
                        data_valida = self.__validar_data(data_str)
                        if data_valida is None:
                            continue
                        novos_dados["data_nascimento"] = data_valida
                    return novos_dados
        finally:
            self.close()

    def mostra_cabecalho_lista(self) -> None:
        pass

    def mostra_paciente(self, dados: dict) -> None:
        data_nasc = dados.get("data_nascimento")
        data_formatada = data_nasc.strftime("%d/%m/%Y") if isinstance(data_nasc, date) else str(data_nasc)
        texto = (
            f"Nome: {dados.get('nome')}\n"
            f"CPF: {dados.get('cpf')}\n"
            f"Celular: {dados.get('celular')}\n"
            f"Data de Nascimento: {data_formatada}"
        )
        self.mostrar_mensagem(texto, "Dados do Paciente")

    def mostra_lista_pacientes(self, dados_lista: list[dict]) -> None:
        sg.theme("Reddit")
        linhas = []
        for item in dados_lista:
            data_nasc = item.get("data_nascimento")
            data_fmt = data_nasc.strftime("%d/%m/%Y") if isinstance(data_nasc, date) else str(data_nasc)
            linhas.append([
                item.get("nome", ""),
                item.get("cpf", ""),
                item.get("celular", ""),
                data_fmt,
            ])

        cabecalhos = ["Nome", "CPF", "Celular", "Data de Nascimento"]
        layout = [
            [sg.Text("Pacientes Cadastrados", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[26, 16, 16, 18],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Lista de Pacientes", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()
=======
        self.__em_listagem = False
        self.__itens_lista = []

    def opcoes_tela(self) -> int:
        if self.__em_listagem:
            self.__exibir_lista()

        layout = [
            [sg.Text("PACIENTES", font=("Helvetica", 13, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("Cadastrar Paciente", size=(28, 1))],
            [sg.Button("Excluir Paciente", size=(28, 1))],
            [sg.Button("Alterar Paciente", size=(28, 1))],
            [sg.Button("Listar Pacientes", size=(28, 1))],
            [sg.Button("Buscar Paciente", size=(28, 1))],
            [sg.HorizontalSeparator()],
            [sg.Button("Retornar", size=(28, 1))],
        ]

        opcoes = {
            "Cadastrar Paciente": 1,
            "Excluir Paciente": 2,
            "Alterar Paciente": 3,
            "Listar Pacientes": 4,
            "Buscar Paciente": 5,
            "Retornar": 0,
        }

        window = sg.Window("Pacientes", layout, element_justification="center")
        event, _ = window.read()
        window.close()

        return opcoes.get(event, 0)

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Pacientes")

    def coletar_dados(self) -> dict:
        layout = [
            [sg.Text("Cadastro de Paciente", font=("Helvetica", 12, "bold"))],
            [sg.Text("Nome:", size=(34, 1)), sg.Input(key="nome", size=(30, 1))],
            [sg.Text("Celular:", size=(34, 1)), sg.Input(key="celular", size=(30, 1))],
            [sg.Text("CPF:", size=(34, 1)), sg.Input(key="cpf", size=(30, 1))],
            [sg.Text("Data de Nascimento (DD/MM/AAAA):", size=(34, 1)), sg.Input(key="data_nascimento", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Cadastro de Paciente", layout)
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Cancelar"):
                window.close()
                return None

            data_str = values["data_nascimento"].strip()
            try:
                data_obj = datetime.strptime(data_str, "%d/%m/%Y").date()
                if data_obj > date.today():
                    sg.popup_error("A data de nascimento não pode estar no futuro!", title="Erro")
                    continue
            except ValueError:
                sg.popup_error("Formato de data inválido! Digite no padrão DD/MM/AAAA (ex: 15/06/2006).", title="Erro")
                continue

            window.close()
            return {
                "nome": values["nome"].strip(),
                "celular": values["celular"].strip(),
                "cpf": values["cpf"].strip(),
                "data_nascimento": data_str,
            }

    def buscar_paciente(self) -> str:
        layout = [
            [sg.Text("Busca de Paciente", font=("Helvetica", 12, "bold"))],
            [sg.Text("CPF do paciente:", size=(16, 1)), sg.Input(key="cpf", size=(25, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Buscar Paciente", layout)
        event, values = window.read()
        window.close()

        if event in (sg.WIN_CLOSED, "Cancelar"):
            return None
        return values["cpf"].strip()

    def coletar_novos_dados(self) -> dict:
        layout = [
            [sg.Text("Atualização de Paciente", font=("Helvetica", 12, "bold"))],
            [sg.Text("Deixe em branco os campos que não deseja alterar")],
            [sg.Text("Novo Nome:", size=(39, 1)), sg.Input(key="nome", size=(30, 1))],
            [sg.Text("Novo Celular:", size=(39, 1)), sg.Input(key="celular", size=(30, 1))],
            [sg.Text("Nova Data de Nascimento (DD/MM/AAAA):", size=(39, 1)), sg.Input(key="data_nascimento", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Alterar Paciente", layout)
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Cancelar"):
                window.close()
                return None

            novos_dados = {}
            nome = values["nome"].strip()
            celular = values["celular"].strip()
            data_str = values["data_nascimento"].strip()

            if data_str:
                try:
                    data_obj = datetime.strptime(data_str, "%d/%m/%Y").date()
                    if data_obj > date.today():
                        sg.popup_error("A data de nascimento não pode estar no futuro!", title="Erro")
                        continue
                    novos_dados["data_nascimento"] = data_str
                except ValueError:
                    sg.popup_error("Formato de data inválido! Digite no padrão DD/MM/AAAA.", title="Erro")
                    continue

            if nome:
                novos_dados["nome"] = nome
            if celular:
                novos_dados["celular"] = celular

            window.close()
            return novos_dados

    def mostra_cabecalho_lista(self) -> None:
        self.__em_listagem = True
        self.__itens_lista = []

    def mostra_paciente(self, dados: dict) -> None:
        data_nasc = dados.get("data_nascimento")
        if isinstance(data_nasc, date):
            data_formatada = data_nasc.strftime("%d/%m/%Y")
        else:
            data_formatada = str(data_nasc)

        if self.__em_listagem:
            self.__itens_lista.append([
                dados.get("nome", ""),
                dados.get("cpf", ""),
                dados.get("celular", ""),
                data_formatada,
            ])
            return

        layout = [
            [sg.Text("Dados do Paciente", font=("Helvetica", 12, "bold"))],
            [sg.Text(f"Nome: {dados.get('nome')}")],
            [sg.Text(f"CPF: {dados.get('cpf')}")],
            [sg.Text(f"Celular: {dados.get('celular')}")],
            [sg.Text(f"Data de Nascimento: {data_formatada}")],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Dados do Paciente", layout)
        window.read()
        window.close()

    def __exibir_lista(self) -> None:
        self.__em_listagem = False
        linhas = self.__itens_lista
        self.__itens_lista = []

        layout = [
            [sg.Text("Lista de Pacientes", font=("Helvetica", 12, "bold"))],
            [sg.Table(
                values=linhas,
                headings=["Nome", "CPF", "Celular", "Data de Nascimento"],
                auto_size_columns=True,
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                expand_x=True,
            )],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Lista de Pacientes", layout)
        window.read()
        window.close()
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
