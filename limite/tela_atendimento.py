from datetime import date, datetime, time
<<<<<<< HEAD
from typing import Optional
=======
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
import FreeSimpleGUI as sg


class TelaAtendimento:
    def __init__(self):
<<<<<<< HEAD
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("GERENCIAR ATENDIMENTOS E PAGAMENTOS", font=("Helvetica", 14, "bold"), justification="center", expand_x=True, pad=((10, 10), (10, 12)))],
            [sg.Button("1 - Agendar Atendimento", key=1, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Excluir Atendimento", key=2, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Alterar Atendimento", key=3, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Listar Atendimentos", key=4, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Buscar Atendimento", key=5, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("6 - Registrar Procedimento no Atendimento", key=6, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("7 - Realizar Pagamento", key=7, size=(36, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (10, 8)))],
            [sg.Button("Retornar", key=0, size=(36, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window(
            "Atendimentos e Pagamentos",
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

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Atendimentos") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def __parse_data(self, texto: str) -> Optional[date]:
        try:
            return datetime.strptime(texto.strip(), "%d/%m/%Y").date()
        except ValueError:
            return None

    def __parse_horario(self, texto: str) -> Optional[time]:
        try:
            partes = texto.strip().split(":")
            if len(partes) != 2:
                return None
            return time(hour=int(partes[0]), minute=int(partes[1]))
        except (ValueError, TypeError):
            return None

    def buscar_atendimento(self, opcoes: Optional[list[str]] = None) -> Optional[int]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="id_atend", size=(40, 1), readonly=False)
            if opcoes
            else sg.InputText(key="id_atend", size=(20, 1))
        )
        layout = [
            [sg.Text("Selecionar Atendimento", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("Atendimento (ID):", size=(16, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Selecionar Atendimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    bruto = str(values["id_atend"]).strip()
                    if not bruto:
                        self.mostrar_mensagem("Informe ou selecione o atendimento.", "Aviso")
                        continue
                    token = bruto.split(" - ", 1)[0].strip().lstrip("#")
                    try:
                        return int(token)
                    except ValueError:
                        self.mostrar_mensagem("ID inválido! Informe um número inteiro ou selecione um item da lista.", "Valor Inválido")
                        continue
        finally:
            self.close()

    def perguntar_se_menor_esta_acompanhado(self) -> bool:
        sg.theme("Reddit")
        resposta = sg.popup_yes_no(
            "O paciente selecionado é menor de 18 anos.\n\n"
            "O paciente estará acompanhado de um responsável legal?",
            title="Atenção - Paciente Menor de Idade",
            font=("Helvetica", 10),
        )
        return resposta == "Yes"

    def coletar_dados(
        self,
        opcoes_clinicas: Optional[list[str]] = None,
        opcoes_pacientes: Optional[list[str]] = None,
        opcoes_profissionais: Optional[list[str]] = None,
        opcoes_tipos: Optional[list[str]] = None,
    ) -> Optional[dict]:
        sg.theme("Reddit")
        campo_clinica = (
            sg.Combo(opcoes_clinicas, key="nome_clinica", size=(34, 1), readonly=False)
            if opcoes_clinicas
            else sg.InputText(key="nome_clinica", size=(36, 1))
        )
        campo_paciente = (
            sg.Combo(opcoes_pacientes, key="cpf_paciente", size=(34, 1), readonly=False)
            if opcoes_pacientes
            else sg.InputText(key="cpf_paciente", size=(36, 1))
        )
        campo_prof = (
            sg.Combo(opcoes_profissionais, key="registro_profissional", size=(34, 1), readonly=False)
            if opcoes_profissionais
            else sg.InputText(key="registro_profissional", size=(36, 1))
        )
        campo_tipo = (
            sg.Combo(opcoes_tipos, key="nome_tipo", size=(34, 1), readonly=False)
            if opcoes_tipos
            else sg.InputText(key="nome_tipo", size=(36, 1))
        )

        layout = [
            [sg.Text("Agendamento de Atendimento", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Clínica:", size=(24, 1)), campo_clinica],
            [sg.Text("Paciente (CPF):", size=(24, 1)), campo_paciente],
            [sg.Text("Profissional (Registro):", size=(24, 1)), campo_prof],
            [sg.Text("Tipo de Atendimento:", size=(24, 1)), campo_tipo],
            [sg.Text("Data (DD/MM/AAAA):", size=(24, 1)), sg.InputText(date.today().strftime("%d/%m/%Y"), key="data", size=(16, 1))],
            [sg.Text("Horário de Início (HH:MM):", size=(24, 1)), sg.InputText("09:00", key="horario_inicio", size=(12, 1))],
            [sg.Text("Horário de Término (HH:MM):", size=(24, 1)), sg.InputText("10:00", key="horario_fim", size=(12, 1))],
            [sg.Text("Valor Base (R$):", size=(24, 1)), sg.InputText("0.00", key="valor_total", size=(16, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Agendar Atendimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    nome_clinica = str(values["nome_clinica"]).strip()
                    cpf_paciente = str(values["cpf_paciente"]).strip().split(" - ", 1)[0].strip()
                    registro_prof = str(values["registro_profissional"]).strip().split(" - ", 1)[0].strip()
                    nome_tipo = str(values["nome_tipo"]).strip()

                    if not nome_clinica or not cpf_paciente or not registro_prof or not nome_tipo:
                        self.mostrar_mensagem("Preencha Clínica, Paciente, Profissional e Tipo de Atendimento.", "Dados Inválidos")
                        continue

                    data_obj = self.__parse_data(values["data"])
                    if data_obj is None:
                        self.mostrar_mensagem("Data inválida! Use o formato DD/MM/AAAA.", "Data Inválida")
                        continue

                    h_inicio = self.__parse_horario(values["horario_inicio"])
                    h_fim = self.__parse_horario(values["horario_fim"])
                    if h_inicio is None or h_fim is None:
                        self.mostrar_mensagem("Horário inválido! Use o formato HH:MM.", "Horário Inválido")
                        continue

                    try:
                        valor = float(values["valor_total"].strip().replace(",", "."))
                        if valor < 0:
                            raise ValueError
                    except ValueError:
                        self.mostrar_mensagem("Valor inválido! Informe um número >= 0.", "Valor Inválido")
                        continue

                    return {
                        "nome_clinica": nome_clinica,
                        "cpf_paciente": cpf_paciente,
                        "registro_profissional": registro_prof,
                        "nome_tipo": nome_tipo,
                        "data": data_obj,
                        "horario_inicio": h_inicio,
                        "horario_fim": h_fim,
                        "valor_total": valor,
                    }
        finally:
            self.close()

    def coletar_novos_dados(self, dados_atuais: Optional[dict] = None) -> Optional[dict]:
        sg.theme("Reddit")
        dados_atuais = dados_atuais or {}
        valor_atual = dados_atuais.get("valor_base")
        valor_str = f"{valor_atual:.2f}" if isinstance(valor_atual, (int, float)) else ""

        layout = [
            [sg.Text(f"Alteração do Atendimento #{dados_atuais.get('id_atendimento', '')}", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Text("Data (DD/MM/AAAA):", size=(24, 1)), sg.InputText(dados_atuais.get("data", ""), key="data", size=(16, 1))],
            [sg.Text("Horário de Início (HH:MM):", size=(24, 1)), sg.InputText(dados_atuais.get("horario_inicio", ""), key="horario_inicio", size=(12, 1))],
            [sg.Text("Horário de Término (HH:MM):", size=(24, 1)), sg.InputText(dados_atuais.get("horario_fim", ""), key="horario_fim", size=(12, 1))],
            [sg.Text("Valor Base (R$):", size=(24, 1)), sg.InputText(valor_str, key="valor_total", size=(16, 1))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Salvar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Alterar Atendimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    novos_dados = {}
                    data_str = values["data"].strip()
                    if data_str:
                        data_obj = self.__parse_data(data_str)
                        if data_obj is None:
                            self.mostrar_mensagem("Data inválida! Use DD/MM/AAAA.", "Data Inválida")
                            continue
                        novos_dados["data"] = data_obj

                    inicio_str = values["horario_inicio"].strip()
                    fim_str = values["horario_fim"].strip()
                    if inicio_str or fim_str:
                        h_inicio = self.__parse_horario(inicio_str)
                        h_fim = self.__parse_horario(fim_str)
                        if h_inicio is None or h_fim is None:
                            self.mostrar_mensagem("Informe ambos os horários no formato HH:MM.", "Horário Inválido")
                            continue
                        novos_dados["horario_inicio"] = h_inicio
                        novos_dados["horario_fim"] = h_fim

                    val_str = values["valor_total"].strip().replace(",", ".")
                    if val_str:
                        try:
                            val = float(val_str)
                            if val < 0:
                                raise ValueError
                            novos_dados["valor_total"] = val
                        except ValueError:
                            self.mostrar_mensagem("Valor inválido! Informe um número >= 0.", "Valor Inválido")
                            continue

                    return novos_dados
        finally:
            self.close()

    def coletar_nome_procedimento(self, opcoes: Optional[list[str]] = None) -> Optional[str]:
        sg.theme("Reddit")
        campo = (
            sg.Combo(opcoes, key="nome_proc", size=(36, 1), readonly=False)
            if opcoes
            else sg.InputText(key="nome_proc", size=(36, 1))
        )
        layout = [
            [sg.Text("Registrar Procedimento no Atendimento", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Text("Procedimento:", size=(14, 1)), campo],
            [sg.Push(), sg.Button("Confirmar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Registrar Procedimento", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    selecao = str(values["nome_proc"]).strip()
                    if not selecao:
                        self.mostrar_mensagem("Informe ou selecione o procedimento.", "Aviso")
                        continue
                    return selecao.split(" - R$", 1)[0].strip()
        finally:
            self.close()

    def perguntar_forma_pagamento(self) -> int:
        sg.theme("Reddit")
        layout = [
            [sg.Text("Selecione a Forma de Pagamento", font=("Helvetica", 13, "bold"), pad=((0, 0), (0, 10)))],
            [sg.Radio("Dinheiro", "FORMA_PAG", default=True, key="dinheiro", font=("Helvetica", 11))],
            [sg.Radio("PIX", "FORMA_PAG", key="pix", font=("Helvetica", 11))],
            [sg.Radio("Cartão de Crédito", "FORMA_PAG", key="cartao", font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((0, 0), (10, 8)))],
            [sg.Push(), sg.Button("Continuar", key="confirmar", size=(12, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Forma de Pagamento", layout, margins=(20, 16), finalize=True)

        try:
            event, values = self.open()
            if event in (None, sg.WIN_CLOSED, "cancelar"):
                return 0
            if values.get("dinheiro"):
                return 1
            if values.get("pix"):
                return 2
            if values.get("cartao"):
                return 3
            return 0
        finally:
            self.close()

    def coletar_dados_pagamento(
        self,
        forma_pagamento: int,
        valor_restante: float,
        data_atendimento: date,
    ) -> Optional[dict]:
        sg.theme("Reddit")
        nomes_forma = {1: "Dinheiro", 2: "PIX", 3: "Cartão de Crédito"}
        titulo_forma = nomes_forma.get(forma_pagamento, "Pagamento")

        layout = [
            [sg.Text(f"Realizar Pagamento ({titulo_forma})", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 6)))],
            [sg.Text(f"Saldo restante: R$ {valor_restante:.2f}  |  Data limite: {data_atendimento.strftime('%d/%m/%Y')}", font=("Helvetica", 10, "bold"), text_color="#0d6efd", pad=((0, 0), (0, 10)))],
            [sg.Text("Valor a Pagar (R$):", size=(22, 1)), sg.InputText(f"{valor_restante:.2f}", key="valor_pago", size=(16, 1))],
            [sg.Text("Data do Pagamento (DD/MM/AAAA):", size=(22, 1)), sg.InputText(data_atendimento.strftime("%d/%m/%Y"), key="data_pagamento", size=(16, 1))],
        ]

        if forma_pagamento == 2:
            layout.append([sg.Text("CPF do Pagador (PIX):", size=(22, 1)), sg.InputText(key="cpf_pagador", size=(24, 1))])
        elif forma_pagamento == 3:
            layout.append([sg.Text("Número do Cartão:", size=(22, 1)), sg.InputText(key="numero_cartao", size=(24, 1))])
            layout.append([sg.Text("Bandeira (ex: Visa, Master):", size=(22, 1)), sg.InputText(key="bandeira", size=(24, 1))])

        layout.append([sg.HorizontalSeparator(pad=((0, 0), (10, 8)))])
        layout.append([sg.Push(), sg.Button("Confirmar Pagamento", key="confirmar", size=(18, 1)), sg.Button("Cancelar", key="cancelar", size=(12, 1), button_color=("white", "#6c757d"))])

        self.__window = sg.Window(f"Pagamento - {titulo_forma}", layout, margins=(20, 16), finalize=True)

        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "cancelar"):
                    return None
                if event == "confirmar":
                    try:
                        valor_pago = float(values["valor_pago"].strip().replace(",", "."))
                        if valor_pago <= 0:
                            raise ValueError
                    except ValueError:
                        self.mostrar_mensagem("Valor inválido! Informe um número maior que zero.", "Valor Inválido")
                        continue

                    data_pag = self.__parse_data(values["data_pagamento"])
                    if data_pag is None:
                        self.mostrar_mensagem("Data inválida! Utilize o formato DD/MM/AAAA.", "Data Inválida")
                        continue

                    dados = {
                        "valor_pago": valor_pago,
                        "data_pagamento": data_pag,
                    }
                    if forma_pagamento == 2:
                        dados["cpf_pagador"] = values["cpf_pagador"].strip()
                    elif forma_pagamento == 3:
                        numero = values["numero_cartao"].strip()
                        bandeira = values["bandeira"].strip()
                        if not numero or not bandeira:
                            self.mostrar_mensagem("Informe o número do cartão e a bandeira.", "Dados Inválidos")
                            continue
                        dados["numero_cartao"] = numero
                        dados["bandeira"] = bandeira

                    return dados
        finally:
            self.close()

    def mostra_cabecalho_lista(self) -> None:
        pass
=======
        self.__em_listagem = False
        self.__itens_lista = []

    def __converter_horario(self, entrada: str) -> time:
        partes = entrada.strip().split(":")
        if len(partes) != 2:
            raise ValueError
        return time(hour=int(partes[0]), minute=int(partes[1]))

    def __formatar_atendimento(self, dados: dict) -> str:
        linhas = [
            f"ATENDIMENTO #{dados.get('id_atendimento')}",
            f"Clínica: {dados.get('clinica')}",
            f"Paciente: {dados.get('paciente')} (CPF: {dados.get('cpf_paciente')})",
            f"Profissional: {dados.get('profissional')} ({dados.get('registro_profissional')})",
            f"Tipo: {dados.get('tipo_atendimento')}",
            f"Data: {dados.get('data')}",
            f"Horário: {dados.get('horario_inicio')} às {dados.get('horario_fim')}",
            f"Valor Base: R$ {dados.get('valor_base', 0.0):.2f}",
        ]
>>>>>>> 4a1e6a1 (adiciona interface gráfica)

    def __formatar_texto_atendimento(self, dados: dict) -> str:
        status_pag = "QUITADO" if dados.get("saldo_restante", 0) <= 0 else "PENDENTE"
        linhas = [
            f"ATENDIMENTO #{dados.get('id_atendimento')}",
            "=" * 48,
            f"Clínica: {dados.get('clinica')}",
            f"Paciente: {dados.get('paciente')} (CPF: {dados.get('cpf_paciente')})",
            f"Profissional: {dados.get('profissional')} ({dados.get('registro_profissional')})",
            f"Tipo: {dados.get('tipo_atendimento')}",
            f"Data: {dados.get('data')}   |   Horário: {dados.get('horario_inicio')} às {dados.get('horario_fim')}",
            f"Valor Base: R$ {dados.get('valor_base', 0.0):.2f}",
            "",
            "Procedimentos Realizados:",
        ]
        procedimentos = dados.get("procedimentos", [])
        if procedimentos:
<<<<<<< HEAD
=======
            linhas.append("Procedimentos Realizados:")
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
            for proc in procedimentos:
                linhas.append(f"  - {proc.get('nome')}: R$ {proc.get('custo', 0.0):.2f} (Resp: {proc.get('responsavel')})")
            linhas.append(f"Custo Total Procedimentos: R$ {dados.get('custo_procedimentos', 0.0):.2f}")
        else:
<<<<<<< HEAD
            linhas.append("  Nenhum procedimento registrado.")

        linhas.extend([
            "",
            f"Valor Total Geral: R$ {dados.get('valor_total_geral', 0.0):.2f}",
            f"Total Pago: R$ {dados.get('total_pago', 0.0):.2f}",
            f"Saldo Restante: R$ {dados.get('saldo_restante', 0.0):.2f}",
            f"Status do Pagamento: {status_pag}",
            "",
            "Histórico de Pagamentos:",
=======
            linhas.append("Procedimentos Realizados: Nenhum procedimento registrado")

        saldo_restante = dados.get("saldo_restante", 0.0)
        status_pag = "QUITADO" if saldo_restante <= 0 else "PENDENTE"
        linhas.extend([
            f"Valor Total Geral: R$ {dados.get('valor_total_geral', 0.0):.2f}",
            f"Total Pago: R$ {dados.get('total_pago', 0.0):.2f}",
            f"Saldo Restante: R$ {saldo_restante:.2f}",
            f"Status do Pagamento: {status_pag}",
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
        ])

        pagamentos = dados.get("pagamentos", [])
        if pagamentos:
<<<<<<< HEAD
            for pag in pagamentos:
                linhas.append(f"  - {pag.get('tipo')}: R$ {pag.get('valor', 0.0):.2f} em {pag.get('data')} ({pag.get('detalhes')})")
        else:
            linhas.append("  Nenhum pagamento registrado.")

        return "\n".join(linhas)

    def mostra_atendimento(self, dados: dict) -> None:
        sg.theme("Reddit")
        texto = self.__formatar_texto_atendimento(dados)
        layout = [
            [sg.Text(f"Detalhes do Atendimento #{dados.get('id_atendimento')}", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Multiline(texto, size=(62, 20), disabled=True, font=("Courier New", 10), expand_x=True, expand_y=True)],
            [sg.Push(), sg.Button("Fechar", key="fechar", size=(12, 1))],
        ]
        janela = sg.Window(f"Atendimento #{dados.get('id_atendimento')}", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, _ = janela.read()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
        finally:
            janela.close()

    def mostra_lista_atendimentos(self, dados_lista: list[dict]) -> None:
        sg.theme("Reddit")
        linhas = []
        for item in dados_lista:
            status = "Quitado" if item.get("saldo_restante", 0.0) <= 0 else "Pendente"
            linhas.append([
                f"#{item.get('id_atendimento')}",
                item.get("data", ""),
                f"{item.get('horario_inicio', '')}-{item.get('horario_fim', '')}",
                item.get("clinica", ""),
                item.get("paciente", ""),
                item.get("profissional", ""),
                item.get("tipo_atendimento", ""),
                f"R$ {item.get('valor_total_geral', 0.0):.2f}",
                f"R$ {item.get('total_pago', 0.0):.2f}",
                status,
            ])

        cabecalhos = ["ID", "Data", "Horário", "Clínica", "Paciente", "Profissional", "Tipo", "Total", "Pago", "Status"]
        layout = [
            [sg.Text("Atendimentos Cadastrados", font=("Helvetica", 14, "bold"), pad=((0, 0), (0, 8)))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                key="tabela_atendimentos",
                auto_size_columns=False,
                col_widths=[6, 11, 12, 16, 16, 16, 13, 11, 11, 9],
                justification="left",
                num_rows=min(max(len(linhas), 5), 15),
                alternating_row_color="#f2f6fc",
                select_mode=sg.TABLE_SELECT_MODE_BROWSE,
                expand_x=True,
                expand_y=True,
            )],
            [sg.Text("Selecione uma linha e clique em 'Ver Detalhes' para consultar procedimentos e pagamentos.", font=("Helvetica", 9))],
            [sg.Push(), sg.Button("Ver Detalhes", key="detalhes", size=(14, 1)), sg.Button("Fechar", key="fechar", size=(12, 1), button_color=("white", "#6c757d"))],
        ]
        self.__window = sg.Window("Lista de Atendimentos", layout, margins=(16, 14), resizable=True, finalize=True)
        try:
            while True:
                event, values = self.open()
                if event in (None, sg.WIN_CLOSED, "fechar"):
                    break
                if event == "detalhes":
                    selecionados = values.get("tabela_atendimentos", [])
                    if not selecionados:
                        self.mostrar_mensagem("Selecione um atendimento na tabela primeiro.", "Aviso")
                        continue
                    self.mostra_atendimento(dados_lista[selecionados[0]])
        finally:
            self.close()
=======
            linhas.append("Histórico de Pagamentos:")
            for pag in pagamentos:
                linhas.append(f"  - {pag.get('tipo')}: R$ {pag.get('valor', 0.0):.2f} em {pag.get('data')} ({pag.get('detalhes')})")

        return "\n".join(linhas)

    def opcoes_tela(self) -> int:
        if self.__em_listagem:
            self.__exibir_lista()

        layout = [
            [sg.Text("ATENDIMENTOS", font=("Helvetica", 13, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("Agendar Atendimento", size=(34, 1))],
            [sg.Button("Excluir Atendimento", size=(34, 1))],
            [sg.Button("Alterar Atendimento", size=(34, 1))],
            [sg.Button("Listar Atendimentos", size=(34, 1))],
            [sg.Button("Buscar Atendimento", size=(34, 1))],
            [sg.Button("Registrar Procedimento no Atendimento", size=(34, 1))],
            [sg.Button("Realizar Pagamento", size=(34, 1))],
            [sg.HorizontalSeparator()],
            [sg.Button("Retornar", size=(34, 1))],
        ]

        opcoes = {
            "Agendar Atendimento": 1,
            "Excluir Atendimento": 2,
            "Alterar Atendimento": 3,
            "Listar Atendimentos": 4,
            "Buscar Atendimento": 5,
            "Registrar Procedimento no Atendimento": 6,
            "Realizar Pagamento": 7,
            "Retornar": 0,
        }

        window = sg.Window("Atendimentos", layout, element_justification="center")
        event, _ = window.read()
        window.close()

        return opcoes.get(event, 0)

    def mostrar_mensagem(self, mensagem: str) -> None:
        sg.popup(mensagem, title="Atendimentos")

    def buscar_atendimento(self) -> int:
        layout = [
            [sg.Text("Selecionar Atendimento", font=("Helvetica", 12, "bold"))],
            [sg.Text("Código (ID) do atendimento:", size=(29, 1)), sg.Input(key="id", size=(15, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Selecionar Atendimento", layout)
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Cancelar"):
                window.close()
                return None

            try:
                valor = int(values["id"].strip())
                window.close()
                return valor
            except ValueError:
                sg.popup_error("Valor inválido! Digite apenas números inteiros.", title="Erro")

    def perguntar_se_menor_esta_acompanhado(self) -> bool:
        layout = [
            [sg.Text("O paciente selecionado é menor de 18 anos.")],
            [sg.Text("O paciente estará acompanhado de um responsável legal?")],
            [sg.Button("Sim"), sg.Button("Não")],
        ]

        window = sg.Window("Atenção", layout, element_justification="center")
        event, _ = window.read()
        window.close()
        return event == "Sim"

    def coletar_dados(self) -> dict:
        layout = [
            [sg.Text("Agendamento de Atendimento", font=("Helvetica", 12, "bold"))],
            [sg.Text("Nome da Clínica:", size=(35, 1)), sg.Input(key="nome_clinica", size=(30, 1))],
            [sg.Text("CPF do Paciente:", size=(35, 1)), sg.Input(key="cpf_paciente", size=(30, 1))],
            [sg.Text("Registro do Profissional (CRM):", size=(35, 1)), sg.Input(key="registro_profissional", size=(30, 1))],
            [sg.Text("Tipo de Atendimento:", size=(35, 1)), sg.Input(key="nome_tipo", size=(30, 1))],
            [sg.Text("Data do Atendimento (DD/MM/AAAA):", size=(35, 1)), sg.Input(key="data", size=(30, 1))],
            [sg.Text("Horário de Início (HH:MM):", size=(35, 1)), sg.Input(key="horario_inicio", size=(30, 1))],
            [sg.Text("Horário de Término (HH:MM):", size=(35, 1)), sg.Input(key="horario_fim", size=(30, 1))],
            [sg.Text("Valor Base (R$):", size=(35, 1)), sg.Input(key="valor_total", size=(30, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Agendar Atendimento", layout)
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Cancelar"):
                window.close()
                return None

            try:
                data_atendimento = datetime.strptime(values["data"].strip(), "%d/%m/%Y").date()
            except ValueError:
                sg.popup_error("Formato de data inválido! Utilize DD/MM/AAAA (ex: 20/10/2026).", title="Erro")
                continue

            try:
                hora_inicio = self.__converter_horario(values["horario_inicio"])
                hora_fim = self.__converter_horario(values["horario_fim"])
            except (ValueError, TypeError):
                sg.popup_error("Horário inválido! Utilize o formato HH:MM (ex: 09:30).", title="Erro")
                continue

            try:
                valor = float(values["valor_total"].strip().replace(",", "."))
                if valor < 0.0:
                    sg.popup_error("O valor não pode ser negativo!", title="Erro")
                    continue
            except ValueError:
                sg.popup_error("Valor inválido! Digite um número decimal válido (ex: 150.00).", title="Erro")
                continue

            window.close()
            return {
                "nome_clinica": values["nome_clinica"].strip(),
                "cpf_paciente": values["cpf_paciente"].strip(),
                "registro_profissional": values["registro_profissional"].strip(),
                "nome_tipo": values["nome_tipo"].strip(),
                "data": data_atendimento,
                "horario_inicio": hora_inicio,
                "horario_fim": hora_fim,
                "valor_total": valor,
            }

    def coletar_novos_dados(self) -> dict:
        layout = [
            [sg.Text("Alteração de Atendimento", font=("Helvetica", 12, "bold"))],
            [sg.Text("Deixe em branco os campos que não deseja alterar")],
            [sg.Text("Nova Data (DD/MM/AAAA):", size=(34, 1)), sg.Input(key="data", size=(25, 1))],
            [sg.Text("Novo Horário de Início (HH:MM):", size=(34, 1)), sg.Input(key="horario_inicio", size=(25, 1))],
            [sg.Text("Novo Horário de Término (HH:MM):", size=(34, 1)), sg.Input(key="horario_fim", size=(25, 1))],
            [sg.Text("Novo Valor Base (R$):", size=(34, 1)), sg.Input(key="valor_total", size=(25, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Alterar Atendimento", layout)
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Cancelar"):
                window.close()
                return None

            novos_dados = {}

            data_str = values["data"].strip()
            if data_str:
                try:
                    novos_dados["data"] = datetime.strptime(data_str, "%d/%m/%Y").date()
                except ValueError:
                    sg.popup_error("Data inválida! Utilize o formato DD/MM/AAAA.", title="Erro")
                    continue

            inicio_str = values["horario_inicio"].strip()
            fim_str = values["horario_fim"].strip()
            if inicio_str or fim_str:
                if not inicio_str or not fim_str:
                    sg.popup_error("Informe ambos os horários (início e término) para alterar o horário.", title="Erro")
                    continue
                try:
                    novos_dados["horario_inicio"] = self.__converter_horario(inicio_str)
                    novos_dados["horario_fim"] = self.__converter_horario(fim_str)
                except (ValueError, TypeError):
                    sg.popup_error("Horário inválido! Utilize o formato HH:MM.", title="Erro")
                    continue

            valor_str = values["valor_total"].strip().replace(",", ".")
            if valor_str:
                try:
                    novo_valor = float(valor_str)
                    if novo_valor < 0.0:
                        sg.popup_error("O valor não pode ser negativo!", title="Erro")
                        continue
                    novos_dados["valor_total"] = novo_valor
                except ValueError:
                    sg.popup_error("Valor inválido! Digite um número decimal válido.", title="Erro")
                    continue

            window.close()
            return novos_dados

    def coletar_nome_procedimento(self) -> str:
        layout = [
            [sg.Text("Registrar Procedimento no Atendimento", font=("Helvetica", 12, "bold"))],
            [sg.Text("Nome do procedimento:", size=(23, 1)), sg.Input(key="nome", size=(28, 1))],
            [sg.Button("Confirmar"), sg.Button("Cancelar")],
        ]

        window = sg.Window("Registrar Procedimento", layout)
        event, values = window.read()
        window.close()

        if event in (sg.WIN_CLOSED, "Cancelar"):
            return None
        return values["nome"].strip()

    def perguntar_forma_pagamento(self) -> int:
        layout = [
            [sg.Text("Forma de Pagamento", font=("Helvetica", 12, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("Dinheiro", size=(24, 1))],
            [sg.Button("PIX", size=(24, 1))],
            [sg.Button("Cartão de Crédito", size=(24, 1))],
            [sg.HorizontalSeparator()],
            [sg.Button("Cancelar", size=(24, 1))],
        ]

        opcoes = {
            "Dinheiro": 1,
            "PIX": 2,
            "Cartão de Crédito": 3,
            "Cancelar": 0,
        }

        window = sg.Window("Forma de Pagamento", layout, element_justification="center")
        event, _ = window.read()
        window.close()

        return opcoes.get(event, 0)

    def coletar_dados_pagamento(self, forma_pagamento: int, valor_restante: float, data_atendimento: date) -> dict:
        data_max_str = data_atendimento.strftime("%d/%m/%Y")
        layout = [
            [sg.Text("Dados do Pagamento", font=("Helvetica", 12, "bold"))],
            [sg.Text(f"Valor restante a pagar: R$ {valor_restante:.2f}")],
            [sg.Text(f"Data máxima permitida: {data_max_str}")],
            [sg.Text("Valor a pagar (R$):", size=(34, 1)), sg.Input(f"{valor_restante:.2f}", key="valor_pago", size=(25, 1))],
            [sg.Text("Data do pagamento (DD/MM/AAAA):", size=(34, 1)), sg.Input(data_max_str, key="data_pagamento", size=(25, 1))],
        ]

        if forma_pagamento == 2:
            layout.append([sg.Text("CPF do Pagador:", size=(34, 1)), sg.Input(key="cpf_pagador", size=(25, 1))])
        elif forma_pagamento == 3:
            layout.append([sg.Text("Número do Cartão:", size=(34, 1)), sg.Input(key="numero_cartao", size=(25, 1))])
            layout.append([sg.Text("Bandeira (ex: Visa, Mastercard):", size=(34, 1)), sg.Input(key="bandeira", size=(25, 1))])

        layout.append([sg.Button("Confirmar"), sg.Button("Cancelar")])

        window = sg.Window("Realizar Pagamento", layout)
        while True:
            event, values = window.read()
            if event in (sg.WIN_CLOSED, "Cancelar"):
                window.close()
                return None

            try:
                valor_pago = float(values["valor_pago"].strip().replace(",", "."))
                if valor_pago < 0.01:
                    sg.popup_error("O valor a pagar deve ser maior que zero!", title="Erro")
                    continue
            except ValueError:
                sg.popup_error("Valor inválido! Digite um número decimal válido.", title="Erro")
                continue

            try:
                data_pagamento = datetime.strptime(values["data_pagamento"].strip(), "%d/%m/%Y").date()
            except ValueError:
                sg.popup_error("Formato de data inválido! Utilize DD/MM/AAAA.", title="Erro")
                continue

            dados = {
                "valor_pago": valor_pago,
                "data_pagamento": data_pagamento,
            }
            if forma_pagamento == 2:
                dados["cpf_pagador"] = values["cpf_pagador"].strip()
            elif forma_pagamento == 3:
                dados["numero_cartao"] = values["numero_cartao"].strip()
                dados["bandeira"] = values["bandeira"].strip()

            window.close()
            return dados

    def mostra_cabecalho_lista(self) -> None:
        self.__em_listagem = True
        self.__itens_lista = []

    def mostra_atendimento(self, dados: dict) -> None:
        texto = self.__formatar_atendimento(dados)
        if self.__em_listagem:
            self.__itens_lista.append(texto)
            return

        layout = [
            [sg.Text("Detalhes do Atendimento", font=("Helvetica", 12, "bold"))],
            [sg.Multiline(texto, size=(65, 20), disabled=True)],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Detalhes do Atendimento", layout)
        window.read()
        window.close()

    def __exibir_lista(self) -> None:
        self.__em_listagem = False
        separador = "\n" + ("-" * 55) + "\n"
        texto_completo = separador.join(self.__itens_lista)
        self.__itens_lista = []

        layout = [
            [sg.Text("Lista de Atendimentos Cadastrados", font=("Helvetica", 12, "bold"))],
            [sg.Multiline(texto_completo, size=(70, 24), disabled=True)],
            [sg.Button("Fechar")],
        ]

        window = sg.Window("Lista de Atendimentos", layout)
        window.read()
        window.close()
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
