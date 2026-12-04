from typing import Optional
import FreeSimpleGUI as sg


class TelaProcedimento:
    def __init__(self):
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("GERENCIAR PROCEDIMENTOS", font=("Helvetica", 15, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Cadastrar Procedimento", key=1, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Excluir Procedimento", key=2, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Alterar Procedimento", key=3, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Listar Procedimentos", key=4, size=(30, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Buscar Procedimento", key=5, size=(30, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(30, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Procedimentos",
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

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Procedimentos") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def seleciona_procedimento(self, opcoes: Optional[list[str]] = None) -> Optional[str]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="nome", size=(34, 1), readonly=False)
            if opcoes
            else sg.InputText(key="nome", size=(36, 1))
        )
        layout = [
            [sg.Text("Selecionar Procedimento", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("Nome:", size=(10, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Selecionar Procedimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = str(values["nome"]).strip()
                    if not nome:
                        self.mostrar_mensagem("Informe ou selecione o nome do procedimento.", "Aviso")
                        continue
                    return nome
        finally:
            self.close()

    def coletar_dados(self, opcoes_profissionais: Optional[list[str]] = None) -> Optional[dict]:
        sg.theme("Reddit")
        campo_prof = (
            sg.Combo(opcoes_profissionais, key="registro_profissional", size=(32, 1), readonly=False)
            if opcoes_profissionais
            else sg.InputText(key="registro_profissional", size=(34, 1))
        )
        layout = [
            [sg.Text("Cadastro de Procedimento", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome:", size=(24, 1)), sg.InputText(key="nome", size=(34, 1))],
            [sg.Text("Descrição:", size=(24, 1)), sg.InputText(key="descricao", size=(34, 1))],
            [sg.Text("Custo (R$):", size=(24, 1)), sg.InputText(key="custo", size=(16, 1))],
            [sg.Text("Profissional Responsável:", size=(24, 1)), campo_prof],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Cadastrar Procedimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome = values["nome"].strip()
                    descricao = values["descricao"].strip()
                    custo_str = values["custo"].strip().replace(",", ".")
                    reg_str = str(values["registro_profissional"]).strip()

                    if not nome or not descricao or not reg_str:
                        self.mostrar_mensagem("Preencha Nome, Descrição e Profissional Responsável.", "Dados Inválidos")
                        continue
                    try:
                        custo = float(custo_str)
                        if custo < 0:
                            raise ValueError
                    except ValueError:
                        self.mostrar_mensagem("Custo inválido! Informe um valor numérico maior ou igual a zero.", "Valor Inválido")
                        continue

                    registro = reg_str.split(" - ", 1)[0].strip()
                    return {
                        "nome": nome,
                        "descricao": descricao,
                        "custo": custo,
                        "registro_profissional": registro,
                    }
        finally:
            self.close()

    def coletar_novos_dados(
        self,
        dados_atuais: Optional[dict] = None,
        opcoes_profissionais: Optional[list[str]] = None,
    ) -> Optional[dict]:
        sg.theme("Reddit")
        dados_atuais = dados_atuais or {}
        custo_atual = dados_atuais.get("custo")
        custo_str_atual = f"{custo_atual:.2f}" if isinstance(custo_atual, (int, float)) else ""
        prof_atual = dados_atuais.get("profissional_responsavel")
        prof_default = (
            f"{prof_atual.registro_profissional} - {prof_atual.nome}"
            if prof_atual is not None and hasattr(prof_atual, "registro_profissional")
            else ""
        )

        campo_prof = (
            sg.Combo(opcoes_profissionais, default_value=prof_default, key="registro_profissional", size=(32, 1), readonly=False)
            if opcoes_profissionais
            else sg.InputText(prof_default.split(" - ", 1)[0], key="registro_profissional", size=(34, 1))
        )
        layout = [
            [sg.Text("Alteração de Procedimento", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Nome:", size=(24, 1)), sg.InputText(dados_atuais.get("nome", ""), key="nome", size=(34, 1))],
            [sg.Text("Descrição:", size=(24, 1)), sg.InputText(dados_atuais.get("descricao", ""), key="descricao", size=(34, 1))],
            [sg.Text("Custo (R$):", size=(24, 1)), sg.InputText(custo_str_atual, key="custo", size=(16, 1))],
            [sg.Text("Profissional Responsável:", size=(24, 1)), campo_prof],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Salvar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Alterar Procedimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    novos_dados = {}
                    nome = values["nome"].strip()
                    descricao = values["descricao"].strip()
                    custo_str = values["custo"].strip().replace(",", ".")
                    reg_str = str(values["registro_profissional"]).strip()

                    if nome:
                        novos_dados["nome"] = nome
                    if descricao:
                        novos_dados["descricao"] = descricao
                    if custo_str:
                        try:
                            novo_custo = float(custo_str)
                            if novo_custo < 0:
                                raise ValueError
                            novos_dados["custo"] = novo_custo
                        except ValueError:
                            self.mostrar_mensagem("Custo inválido! Informe um valor numérico >= 0.", "Valor Inválido")
                            continue
                    if reg_str:
                        novos_dados["registro_profissional"] = reg_str.split(" - ", 1)[0].strip()

                    return novos_dados
        finally:
            self.close()

    def mostra_cabecalho_lista(self) -> None:
        pass

    def mostra_procedimento(self, dados: dict) -> None:
        prof = dados.get("profissional_responsavel")
        prof_str = (
            f"{prof.nome} (Registro: {prof.registro_profissional})"
            if prof is not None and hasattr(prof, "nome")
            else "Não informado"
        )
        texto = (
            f"Nome: {dados.get('nome')}\n"
            f"Descrição: {dados.get('descricao')}\n"
            f"Custo: R$ {dados.get('custo', 0.0):.2f}\n"
            f"Profissional Responsável: {prof_str}"
        )
        self.mostrar_mensagem(texto, "Dados do Procedimento")

    def mostra_lista_procedimentos(self, dados_lista: list[dict]) -> None:
        sg.theme("Reddit")
        linhas = []
        for item in dados_lista:
            prof = item.get("profissional_responsavel")
            prof_str = (
                f"{prof.nome} ({prof.registro_profissional})"
                if prof is not None and hasattr(prof, "nome")
                else "Não informado"
            )
            linhas.append([
                item.get("nome", ""),
                item.get("descricao", ""),
                f"R$ {item.get('custo', 0.0):.2f}",
                prof_str,
            ])

        cabecalhos = ["Nome", "Descrição", "Custo", "Profissional Responsável"]
        layout = [
            [sg.Text("Procedimentos Cadastrados", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[20, 28, 12, 26],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                expand_x=True,
                expand_y=True,
            )],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        self.__window = sg.Window("Lista de Procedimentos", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            self.close()
