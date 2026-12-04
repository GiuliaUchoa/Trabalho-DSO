from datetime import time
from typing import Optional
import FreeSimpleGUI as sg


class TelaClinica:
    def __init__(self):
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("GERENCIAR CLÍNICAS", font=("Helvetica", 15, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Cadastrar Clínica", key=1, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Excluir Clínica", key=2, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Alterar Clínica", key=3, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Listar Clínicas", key=4, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Buscar Clínica", key=5, size=(30, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(30, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Clínicas",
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

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Clínicas") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def __parse_horario(self, texto: str) -> Optional[time]:
        try:
            partes = texto.strip().split(":")
            if len(partes) != 2:
                return None
            return time(hour=int(partes[0]), minute=int(partes[1]))
        except (ValueError, TypeError):
            return None

    def coletar_dados(self) -> Optional[dict]:
        sg.theme("Reddit")
        layout = [
            [sg.Text("Cadastro de Clínica", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome da Clínica:", size=(20, 1)), sg.InputText(key="nome", size=(34, 1))],
            [sg.Text("Cidade:", size=(20, 1)), sg.InputText(key="cidade", size=(34, 1))],
            [sg.Text("Descrição:", size=(20, 1)), sg.InputText(key="descricao", size=(34, 1))],
            [sg.Text("Hora de Abertura (HH:MM):", size=(20, 1)), sg.InputText("08:00", key="hora_abertura", size=(12, 1))],
            [sg.Text("Hora de Fechamento (HH:MM):", size=(20, 1)), sg.InputText("18:00", key="hora_fechamento", size=(12, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Cadastrar Clínica", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = values["nome"].strip()
                    cidade = values["cidade"].strip()
                    descricao = values["descricao"].strip()
                    abertura = self.__parse_horario(values["hora_abertura"])
                    fechamento = self.__parse_horario(values["hora_fechamento"])

                    if not nome or not cidade:
                        self.mostrar_mensagem("Nome e Cidade são obrigatórios.", "Dados Inválidos")
                        continue
                    if abertura is None or fechamento is None:
                        self.mostrar_mensagem("Horário inválido! Utilize o formato HH:MM (ex: 08:00).", "Horário Inválido")
                        continue
                    return {
                        "nome": nome,
                        "cidade": cidade,
                        "descricao": descricao,
                        "hora_abertura": abertura,
                        "hora_fechamento": fechamento,
                    }
        finally:
            self.close()

    def buscar_clinica(self, opcoes: Optional[list[str]] = None) -> Optional[str]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="nome", size=(34, 1), readonly=False)
            if opcoes
            else sg.InputText(key="nome", size=(36, 1))
        )
        layout = [
            [sg.Text("Selecionar Clínica", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("Nome da Clínica:", size=(16, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Selecionar Clínica", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = str(values["nome"]).strip()
                    if not nome:
                        self.mostrar_mensagem("Informe ou selecione o nome da clínica.", "Aviso")
                        continue
                    return nome
        finally:
            self.close()

    def buscar_profissional(self) -> Optional[str]:
        return self.buscar_clinica()

    def coletar_novos_dados(self, dados_atuais: Optional[dict] = None) -> Optional[dict]:
        sg.theme("Reddit")
        dados_atuais = dados_atuais or {}
        abertura_atual = dados_atuais.get("hora_abertura")
        fechamento_atual = dados_atuais.get("hora_fechamento")
        abertura_str = abertura_atual.strftime("%H:%M") if hasattr(abertura_atual, "strftime") else ""
        fechamento_str = fechamento_atual.strftime("%H:%M") if hasattr(fechamento_atual, "strftime") else ""

        layout = [
            [sg.Text("Alteração de Clínica", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome:", size=(22, 1)), sg.InputText(dados_atuais.get("nome", ""), key="nome", size=(34, 1))],
            [sg.Text("Cidade:", size=(22, 1)), sg.InputText(dados_atuais.get("cidade", ""), key="cidade", size=(34, 1))],
            [sg.Text("Descrição:", size=(22, 1)), sg.InputText(dados_atuais.get("descricao", ""), key="descricao", size=(34, 1))],
            [sg.Text("Hora de Abertura (HH:MM):", size=(22, 1)), sg.InputText(abertura_str, key="hora_abertura", size=(12, 1))],
            [sg.Text("Hora de Fechamento (HH:MM):", size=(22, 1)), sg.InputText(fechamento_str, key="hora_fechamento", size=(12, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Salvar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Alterar Clínica", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    novos_dados = {}
                    nome = values["nome"].strip()
                    cidade = values["cidade"].strip()
                    descricao = values["descricao"].strip()
                    if nome:
                        novos_dados["nome"] = nome
                    if cidade:
                        novos_dados["cidade"] = cidade
                    novos_dados["descricao"] = descricao

                    abertura_txt = values["hora_abertura"].strip()
                    fechamento_txt = values["hora_fechamento"].strip()
                    if abertura_txt:
                        abertura = self.__parse_horario(abertura_txt)
                        if abertura is None:
                            self.mostrar_mensagem("Hora de abertura inválida! Use HH:MM.", "Horário Inválido")
                            continue
                        novos_dados["hora_abertura"] = abertura
                    if fechamento_txt:
                        fechamento = self.__parse_horario(fechamento_txt)
                        if fechamento is None:
                            self.mostrar_mensagem("Hora de fechamento inválida! Use HH:MM.", "Horário Inválido")
                            continue
                        novos_dados["hora_fechamento"] = fechamento

                    return novos_dados
        finally:
            self.close()

    def mostra_cabecalho_lista(self) -> None:
        pass

    def mostra_clinica(self, dados: dict) -> None:
        abertura = dados.get("hora_abertura")
        fechamento = dados.get("hora_fechamento")
        str_abertura = abertura.strftime("%H:%M") if hasattr(abertura, "strftime") else str(abertura)
        str_fechamento = fechamento.strftime("%H:%M") if hasattr(fechamento, "strftime") else str(fechamento)
        profissionais = dados.get("profissionais", [])
        profs_str = ", ".join(p.nome for p in profissionais) if profissionais else "Nenhum profissional vinculado"
        atendimentos = dados.get("atendimentos", [])

        texto = (
            f"Nome: {dados.get('nome')}\n"
            f"Cidade: {dados.get('cidade')}\n"
            f"Descrição: {dados.get('descricao')}\n"
            f"Horário de Funcionamento: {str_abertura} às {str_fechamento}\n"
            f"Profissionais: {profs_str}\n"
            f"Atendimentos registrados: {len(atendimentos)}"
        )
        self.mostrar_mensagem(texto, "Dados da Clínica")

    def mostra_lista_clinicas(self, dados_lista: list[dict]) -> None:
        sg.theme("Reddit")
        linhas = []
        for item in dados_lista:
            ab = item.get("hora_abertura")
            fe = item.get("hora_fechamento")
            horario = (
                f"{ab.strftime('%H:%M')} às {fe.strftime('%H:%M')}"
                if hasattr(ab, "strftime") and hasattr(fe, "strftime")
                else f"{ab} às {fe}"
            )
            linhas.append([
                item.get("nome", ""),
                item.get("cidade", ""),
                horario,
                len(item.get("atendimentos", [])),
                item.get("descricao", ""),
            ])

        cabecalhos = ["Nome", "Cidade", "Horário", "Atendimentos", "Descrição"]
        layout = [
            [sg.Text("Clínicas Cadastradas", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[22, 16, 15, 13, 28],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Lista de Clínicas", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()
