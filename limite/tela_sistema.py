import FreeSimpleGUI as sg


class TelaSistema:
    def __init__(self):
<<<<<<< HEAD
        self.__window = None

    def init_components(self) -> None:
        sg.theme("Reddit")
        layout = [
            [sg.Text("SISTEMA DE GESTÃO DE CLÍNICAS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True, pad=((10, 10), (12, 4)))],
            [sg.Text("Selecione o módulo desejado:", font=("Helvetica", 11), justification="center", expand_x=True, pad=((10, 10), (0, 12)))],
            [sg.Button("1 - Gerenciar Clínicas", key=1, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("2 - Gerenciar Pacientes", key=2, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("3 - Gerenciar Profissionais de Saúde", key=3, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("4 - Gerenciar Procedimentos", key=4, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("5 - Gerenciar Tipos de Atendimento", key=5, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("6 - Gerenciar Atendimentos e Pagamentos", key=6, size=(36, 1), font=("Helvetica", 11))],
            [sg.Button("7 - Relatórios do Sistema", key=7, size=(36, 1), font=("Helvetica", 11))],
            [sg.HorizontalSeparator(pad=((10, 10), (12, 10)))],
            [sg.Button("Finalizar Sistema", key=0, size=(36, 1), font=("Helvetica", 11, "bold"), button_color=("white", "#b02a37"))],
        ]
        self.__window = sg.Window(
            "Sistema de Clínicas",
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
=======
        sg.theme("LightBlue2")

    def opcoes_tela(self) -> int:
        layout = [
            [sg.Text("SISTEMA DE CLÍNICAS", font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
            [sg.Button("Gerenciar Clínicas", size=(34, 1))],
            [sg.Button("Gerenciar Pacientes", size=(34, 1))],
            [sg.Button("Gerenciar Profissionais de Saúde", size=(34, 1))],
            [sg.Button("Gerenciar Procedimentos", size=(34, 1))],
            [sg.Button("Gerenciar Tipos de Atendimento", size=(34, 1))],
            [sg.Button("Gerenciar Atendimentos e Pagamentos", size=(34, 1))],
            [sg.Button("Relatórios do Sistema", size=(34, 1))],
            [sg.HorizontalSeparator()],
            [sg.Button("Finalizar Sistema", size=(34, 1))],
        ]

        opcoes = {
            "Gerenciar Clínicas": 1,
            "Gerenciar Pacientes": 2,
            "Gerenciar Profissionais de Saúde": 3,
            "Gerenciar Procedimentos": 4,
            "Gerenciar Tipos de Atendimento": 5,
            "Gerenciar Atendimentos e Pagamentos": 6,
            "Relatórios do Sistema": 7,
            "Finalizar Sistema": 0,
        }

        window = sg.Window("Sistema de Clínicas", layout, element_justification="center")
        event, _ = window.read()
        window.close()

        return opcoes.get(event, 0)
>>>>>>> 4a1e6a1 (adiciona interface gráfica)

    def tela_opcoes(self) -> int:
        return self.opcoes_tela()

    def mostrar_mensagem(self, mensagem: str, titulo: str = "Sistema de Clínicas") -> None:
        sg.theme("Reddit")
        sg.popup(mensagem, title=titulo, font=("Helvetica", 10))

    def mostra_mensagem(self, mensagem: str) -> None:
<<<<<<< HEAD
        self.mostrar_mensagem(mensagem)
=======
        sg.popup(mensagem, title="Sistema de Clínicas")

    def mostrar_mensagem(self, mensagem: str) -> None:
        self.mostra_mensagem(mensagem)
>>>>>>> 4a1e6a1 (adiciona interface gráfica)
