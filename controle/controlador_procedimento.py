from entidade.procedimento import Procedimento
from limite.tela_procedimento import TelaProcedimento
from persistencia.procedimento_dao import ProcedimentoDAO
from excecoes.procedimento_ja_cadastrado_exception import ProcedimentoJaCadastradoException
from excecoes.procedimento_nao_encontrado_exception import ProcedimentoNaoEncontradoException
from excecoes.profissional_nao_encontrado_exception import ProfissionalNaoEncontradoException
from excecoes.dado_invalido_exception import DadoInvalidoException


class ControladorProcedimento:
    def __init__(self, controlador_profissionais=None, controlador_sistema=None):
        if hasattr(controlador_profissionais, "buscar_profissional"):
            self.__controlador_profissionais = controlador_profissionais
            self.__controlador_sistema = controlador_sistema
        else:
            self.__controlador_sistema = controlador_profissionais or controlador_sistema
            self.__controlador_profissionais = None
        self.__procedimento_dao = ProcedimentoDAO()
        self.__tela_procedimento = TelaProcedimento()

    @property
    def controlador_profissionais(self):
        if self.__controlador_profissionais is not None:
            return self.__controlador_profissionais
        if self.__controlador_sistema is not None:
            return getattr(self.__controlador_sistema, "controlador_profissional", None) or getattr(self.__controlador_sistema, "controlador_profissionais", None)
        return None

    @property
    def controlador_sistema(self):
        return self.__controlador_sistema

    @property
    def procedimentos(self):
        return list(self.__procedimento_dao.listar_todos())

    @property
    def tela_procedimento(self):
        return self.__tela_procedimento

    def retornar(self) -> None:
        pass

    def buscar_procedimento(self, nome: str):
        if not nome:
            return None
        return self.__procedimento_dao.buscar(nome)

    def cadastrar_procedimento(self, nome: str, descricao: str, custo: float, profissional_responsavel):
        if self.buscar_procedimento(nome) is not None:
            raise ProcedimentoJaCadastradoException(nome)

        novo_procedimento = Procedimento(nome, descricao, custo, profissional_responsavel)
        self.__procedimento_dao.adicionar(novo_procedimento)
        self.__tela_procedimento.mostrar_mensagem("Procedimento cadastrado com sucesso!")
        return novo_procedimento

    def excluir_procedimento(self, nome: str):
        procedimento = self.buscar_procedimento(nome)
        if procedimento is None:
            raise ProcedimentoNaoEncontradoException(nome)

        self.__procedimento_dao.remover(procedimento.nome)
        self.__tela_procedimento.mostrar_mensagem("Procedimento excluído com sucesso!")

    def alterar_procedimento(self, nome: str, novos_dados: dict):
        procedimento = self.buscar_procedimento(nome)
        if procedimento is None:
            raise ProcedimentoNaoEncontradoException(nome)

        nome_antigo = procedimento.nome
        descricao_antiga = procedimento.descricao
        custo_antigo = procedimento.custo
        profissional_antigo = procedimento.profissional_responsavel

        try:
            if "nome" in novos_dados and novos_dados["nome"]:
                novo_nome = novos_dados["nome"]
                outro = self.buscar_procedimento(novo_nome)
                if outro is not None and outro != procedimento:
                    raise ProcedimentoJaCadastradoException(novo_nome)
                procedimento.nome = novo_nome

            if "descricao" in novos_dados and novos_dados["descricao"]:
                procedimento.descricao = novos_dados["descricao"]

            if "custo" in novos_dados and novos_dados["custo"] is not None:
                procedimento.custo = novos_dados["custo"]

            if "profissional_responsavel" in novos_dados and novos_dados["profissional_responsavel"] is not None:
                procedimento.profissional_responsavel = novos_dados["profissional_responsavel"]
        except Exception:
            procedimento.nome = nome_antigo
            procedimento.descricao = descricao_antiga
            procedimento.custo = custo_antigo
            procedimento.profissional_responsavel = profissional_antigo
            raise

        if nome_antigo.strip().lower() != procedimento.nome.strip().lower():
            self.__procedimento_dao.remover(nome_antigo)
            self.__procedimento_dao.adicionar(procedimento)
        else:
            self.__procedimento_dao.atualizar(procedimento)

        if self.__controlador_sistema is not None and hasattr(self.__controlador_sistema, "controlador_atendimento"):
            self.__controlador_sistema.controlador_atendimento.sincronizar_referencias(
                procedimento=procedimento,
                nome_procedimento_antigo=nome_antigo,
            )

        self.__tela_procedimento.mostrar_mensagem("Procedimento alterado com sucesso!")

    def sincronizar_profissional(self, registro_antigo: str, profissional) -> None:
        if not registro_antigo or profissional is None:
            return
        alvo = registro_antigo.strip().lower()
        for proc in self.procedimentos:
            resp = proc.profissional_responsavel
            if hasattr(resp, "registro_profissional") and resp.registro_profissional.strip().lower() == alvo:
                proc.profissional_responsavel = profissional
                self.__procedimento_dao.atualizar(proc)

    def listar_procedimentos(self):
        procedimentos = self.procedimentos
        if not procedimentos:
            self.__tela_procedimento.mostrar_mensagem("Nenhum procedimento cadastrado no sistema.")
            return procedimentos

        dados_lista = [
            {
                "nome": proc.nome,
                "descricao": proc.descricao,
                "custo": proc.custo,
                "profissional_responsavel": proc.profissional_responsavel,
            }
            for proc in procedimentos
        ]
        self.__tela_procedimento.mostra_lista_procedimentos(dados_lista)
        return procedimentos

    # Fluxos de tela
    def __incluir_procedimento_fluxo(self):
        try:
<<<<<<< HEAD
            ctrl_prof = self.controlador_profissionais
            opcoes_prof = (
                [f"{p.registro_profissional} - {p.nome}" for p in ctrl_prof.profissionais]
                if ctrl_prof is not None
                else []
            )
            dados = self.__tela_procedimento.coletar_dados(opcoes_profissionais=opcoes_prof)
=======
            dados = self.__tela_procedimento.coletar_dados()
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
            if dados is None:
                return
            registro = dados["registro_profissional"]

            profissional = None
            if ctrl_prof is not None:
                profissional = ctrl_prof.buscar_profissional(registro)

            if profissional is None:
                raise ProfissionalNaoEncontradoException(registro)

            self.cadastrar_procedimento(
                dados["nome"],
                dados["descricao"],
                dados["custo"],
                profissional,
            )
        except (ProcedimentoJaCadastradoException, ProfissionalNaoEncontradoException, DadoInvalidoException, ValueError) as e:
            self.__tela_procedimento.mostrar_mensagem(f"Erro ao cadastrar procedimento: {e}")

    def __excluir_procedimento_fluxo(self):
        try:
<<<<<<< HEAD
            opcoes = [p.nome for p in self.procedimentos]
            nome = self.__tela_procedimento.seleciona_procedimento(opcoes=opcoes)
            if not nome:
=======
            nome = self.__tela_procedimento.seleciona_procedimento()
            if nome is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            self.excluir_procedimento(nome)
        except ProcedimentoNaoEncontradoException as e:
            self.__tela_procedimento.mostrar_mensagem(f"Erro ao excluir procedimento: {e}")

    def __alterar_procedimento_fluxo(self):
        try:
<<<<<<< HEAD
            opcoes = [p.nome for p in self.procedimentos]
            nome = self.__tela_procedimento.seleciona_procedimento(opcoes=opcoes)
            if not nome:
=======
            nome = self.__tela_procedimento.seleciona_procedimento()
            if nome is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            procedimento = self.buscar_procedimento(nome)
            if procedimento is None:
                raise ProcedimentoNaoEncontradoException(nome)

<<<<<<< HEAD
            ctrl_prof = self.controlador_profissionais
            opcoes_prof = (
                [f"{p.registro_profissional} - {p.nome}" for p in ctrl_prof.profissionais]
                if ctrl_prof is not None
                else []
            )
            novos_dados = self.__tela_procedimento.coletar_novos_dados(
                dados_atuais={
                    "nome": procedimento.nome,
                    "descricao": procedimento.descricao,
                    "custo": procedimento.custo,
                    "profissional_responsavel": procedimento.profissional_responsavel,
                },
                opcoes_profissionais=opcoes_prof,
            )
=======
            self.__tela_procedimento.mostra_procedimento({
                "nome": procedimento.nome,
                "descricao": procedimento.descricao,
                "custo": procedimento.custo,
                "profissional_responsavel": procedimento.profissional_responsavel,
            })
            novos_dados = self.__tela_procedimento.coletar_novos_dados()
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
            if not novos_dados:
                return

            if "registro_profissional" in novos_dados:
                registro = novos_dados["registro_profissional"]
                profissional = None
                if ctrl_prof is not None:
                    profissional = ctrl_prof.buscar_profissional(registro)

                if profissional is None:
                    raise ProfissionalNaoEncontradoException(registro)
                novos_dados["profissional_responsavel"] = profissional

            self.alterar_procedimento(nome, novos_dados)
        except (
            ProcedimentoNaoEncontradoException,
            ProcedimentoJaCadastradoException,
            ProfissionalNaoEncontradoException,
            DadoInvalidoException,
            ValueError,
        ) as e:
            self.__tela_procedimento.mostrar_mensagem(f"Erro ao alterar procedimento: {e}")

    def __buscar_procedimento_fluxo(self):
        try:
<<<<<<< HEAD
            opcoes = [p.nome for p in self.procedimentos]
            nome = self.__tela_procedimento.seleciona_procedimento(opcoes=opcoes)
            if not nome:
=======
            nome = self.__tela_procedimento.seleciona_procedimento()
            if nome is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            procedimento = self.buscar_procedimento(nome)
            if procedimento is None:
                raise ProcedimentoNaoEncontradoException(nome)

            self.__tela_procedimento.mostra_procedimento({
                "nome": procedimento.nome,
                "descricao": procedimento.descricao,
                "custo": procedimento.custo,
                "profissional_responsavel": procedimento.profissional_responsavel,
            })
        except ProcedimentoNaoEncontradoException as e:
            self.__tela_procedimento.mostrar_mensagem(f"Erro na busca: {e}")

    def abre_tela(self):
        opcoes = {
            1: self.__incluir_procedimento_fluxo,
            2: self.__excluir_procedimento_fluxo,
            3: self.__alterar_procedimento_fluxo,
            4: self.listar_procedimentos,
            5: self.__buscar_procedimento_fluxo,
            0: self.retornar,
        }

        while True:
            opcao_escolhida = self.__tela_procedimento.opcoes_tela()
            funcao_escolhida = opcoes.get(opcao_escolhida)
            if funcao_escolhida:
                funcao_escolhida()
            if opcao_escolhida == 0:
                break
