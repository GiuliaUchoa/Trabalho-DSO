from typing import Optional
from entidade.paciente import Paciente
from limite.tela_paciente import TelaPaciente
from persistencia.paciente_dao import PacienteDAO
from excecoes.paciente_ja_cadastrado import PacienteJaCadastradoException
from excecoes.paciente_nao_encontrado import PacienteNaoEncontradoException
from excecoes.dado_invalido_exception import DadoInvalidoException


class ControladorPaciente:
    def __init__(self, controlador_sistema=None):
        self.__controlador_sistema = controlador_sistema
        self.__paciente_dao = PacienteDAO()
        self.__tela_paciente = TelaPaciente()

    @property
    def controlador_sistema(self):
        return self.__controlador_sistema

    @property
    def pacientes(self) -> list[Paciente]:
        return list(self.__paciente_dao.listar_todos())

    @property
    def tela_paciente(self) -> TelaPaciente:
        return self.__tela_paciente

    def retornar(self) -> None:
        pass

    def buscar_paciente_por_cpf(self, cpf: str) -> Optional[Paciente]:
        if not cpf:
            return None
        return self.__paciente_dao.buscar(str(cpf))

    def buscar_paciente(self, cpf: Optional[str] = None) -> Optional[Paciente]:
        if cpf is None:
            cpf = self.__tela_paciente.buscar_paciente()
        return self.buscar_paciente_por_cpf(cpf)

    def cadastrar_paciente(self, nome: str, celular: str, cpf: str, data_nascimento) -> Paciente:
        if self.buscar_paciente_por_cpf(cpf) is not None:
            raise PacienteJaCadastradoException(cpf)

        novo_paciente = Paciente(nome, celular, cpf, data_nascimento)
        self.__paciente_dao.adicionar(novo_paciente)
        self.__tela_paciente.mostrar_mensagem("Paciente cadastrado com sucesso!")
        return novo_paciente

    def excluir_paciente(self, cpf: str) -> None:
        paciente = self.buscar_paciente_por_cpf(cpf)
        if paciente is None:
            raise PacienteNaoEncontradoException(cpf)
        self.__paciente_dao.remover(paciente.cpf)
        self.__tela_paciente.mostrar_mensagem(f"Paciente com CPF '{cpf}' excluído com sucesso!")

    def alterar_paciente(self, cpf: str, dados: dict) -> None:
        paciente = self.buscar_paciente_por_cpf(cpf)
        if paciente is None:
            raise PacienteNaoEncontradoException(cpf)

        nome_antigo = paciente.nome
        celular_antigo = paciente.celular
        data_nasc_antiga = paciente.data_nascimento

        try:
            if dados.get("nome"):
                paciente.nome = dados["nome"]
            if dados.get("celular"):
                paciente.celular = dados["celular"]
            if dados.get("data_nascimento"):
                paciente.data_nascimento = dados["data_nascimento"]
        except Exception:
            paciente.nome = nome_antigo
            paciente.celular = celular_antigo
            paciente.data_nascimento = data_nasc_antiga
            raise

        self.__paciente_dao.atualizar(paciente)
        if self.__controlador_sistema is not None and hasattr(self.__controlador_sistema, "controlador_atendimento"):
            self.__controlador_sistema.controlador_atendimento.sincronizar_referencias(paciente=paciente)
        self.__tela_paciente.mostrar_mensagem("Paciente atualizado com sucesso!")

    def listar_pacientes(self) -> list[Paciente]:
        return self.pacientes

    def listar_pacientes_tela(self) -> list[Paciente]:
        pacientes = self.pacientes
        if not pacientes:
            self.__tela_paciente.mostrar_mensagem("Nenhum paciente cadastrado no sistema.")
            return pacientes

        dados_lista = [
            {
                "nome": paciente.nome,
                "cpf": paciente.cpf,
                "celular": paciente.celular,
                "data_nascimento": paciente.data_nascimento,
            }
            for paciente in pacientes
        ]
        self.__tela_paciente.mostra_lista_pacientes(dados_lista)
        return pacientes

    # Fluxos de tela
    def __incluir_paciente_fluxo(self) -> None:
        try:
            dados = self.__tela_paciente.coletar_dados()
            if dados is None:
                return
            self.cadastrar_paciente(
                nome=dados["nome"],
                celular=dados["celular"],
                cpf=dados["cpf"],
                data_nascimento=dados["data_nascimento"],
            )
        except (PacienteJaCadastradoException, Exception) as e:
            self.__tela_paciente.mostrar_mensagem(f"Erro ao cadastrar paciente: {e}")

    def __excluir_paciente_fluxo(self) -> None:
        try:
<<<<<<< HEAD
            opcoes = [f"{p.cpf} - {p.nome}" for p in self.pacientes]
            cpf = self.__tela_paciente.buscar_paciente(opcoes=opcoes)
            if not cpf:
=======
            cpf = self.__tela_paciente.buscar_paciente()
            if cpf is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            self.excluir_paciente(cpf)
        except PacienteNaoEncontradoException as e:
            self.__tela_paciente.mostrar_mensagem(f"Erro ao excluir paciente: {e}")

    def __alterar_paciente_fluxo(self) -> None:
        try:
<<<<<<< HEAD
            opcoes = [f"{p.cpf} - {p.nome}" for p in self.pacientes]
            cpf = self.__tela_paciente.buscar_paciente(opcoes=opcoes)
            if not cpf:
=======
            cpf = self.__tela_paciente.buscar_paciente()
            if cpf is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            paciente = self.buscar_paciente_por_cpf(cpf)
            if paciente is None:
                raise PacienteNaoEncontradoException(cpf)

            novos_dados = self.__tela_paciente.coletar_novos_dados({
                "nome": paciente.nome,
                "cpf": paciente.cpf,
                "celular": paciente.celular,
                "data_nascimento": paciente.data_nascimento,
            })
            if novos_dados:
                self.alterar_paciente(cpf, novos_dados)
<<<<<<< HEAD
        except (PacienteNaoEncontradoException, Exception) as e:
            self.__tela_paciente.mostrar_mensagem(f"Erro ao alterar paciente: {e}")

    def __buscar_paciente_fluxo(self) -> None:
        opcoes = [f"{p.cpf} - {p.nome}" for p in self.pacientes]
        cpf = self.__tela_paciente.buscar_paciente(opcoes=opcoes)
        if not cpf:
=======
        except (PacienteNaoEncontradoException, DadoInvalidoException) as e:
            self.__tela_paciente.mostrar_mensagem(f"Erro ao alterar paciente: {e}")

    def __buscar_paciente_fluxo(self) -> None:
        cpf = self.__tela_paciente.buscar_paciente()
        if cpf is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
            return
        paciente = self.buscar_paciente_por_cpf(cpf)
        if paciente is not None:
            self.__tela_paciente.mostra_paciente({
                "nome": paciente.nome,
                "cpf": paciente.cpf,
                "celular": paciente.celular,
                "data_nascimento": paciente.data_nascimento,
            })
        else:
            self.__tela_paciente.mostrar_mensagem(f"Paciente com CPF '{cpf}' não encontrado.")

    def abre_tela(self) -> None:
        opcoes = {
            1: self.__incluir_paciente_fluxo,
            2: self.__excluir_paciente_fluxo,
            3: self.__alterar_paciente_fluxo,
            4: self.listar_pacientes_tela,
            5: self.__buscar_paciente_fluxo,
            0: self.retornar,
        }

        while True:
            opcao_escolhida = self.__tela_paciente.opcoes_tela()
            funcao_escolhida = opcoes.get(opcao_escolhida)
            if funcao_escolhida:
                funcao_escolhida()
            if opcao_escolhida == 0:
                break