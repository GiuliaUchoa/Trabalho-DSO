from entidade.tipo_atendimento import TipoAtendimento
from limite.tela_tipo_atendimento import TelaTipoAtendimento
from persistencia.tipo_atendimento_dao import TipoAtendimentoDAO
from excecoes.tipo_atendimento_ja_cadastrado_exception import TipoAtendimentoJaCadastradoException
from excecoes.tipo_atendimento_nao_encontrado_exception import TipoAtendimentoNaoEncontradoException
from excecoes.dado_invalido_exception import DadoInvalidoException


class ControladorTipoAtendimento:
    def __init__(self, controlador_sistema=None):
        self.__controlador_sistema = controlador_sistema
        self.__tipo_atendimento_dao = TipoAtendimentoDAO()
        self.__tela_tipo_atendimento = TelaTipoAtendimento()

    @property
    def controlador_sistema(self):
        return self.__controlador_sistema

    @property
    def tipos_atendimentos(self):
        return list(self.__tipo_atendimento_dao.listar_todos())

    @property
    def tela_tipo_atendimento(self):
        return self.__tela_tipo_atendimento

    def retornar(self) -> None:
        pass

    def buscar_tipo_atendimento(self, nome_tipo: str):
        if not nome_tipo:
            return None
        return self.__tipo_atendimento_dao.buscar(nome_tipo)

    def cadastrar_tipo_atendimento(self, nome_tipo: str):
        if self.buscar_tipo_atendimento(nome_tipo) is not None:
            raise TipoAtendimentoJaCadastradoException(nome_tipo)

        novo_tipo = TipoAtendimento(nome_tipo)
        self.__tipo_atendimento_dao.adicionar(novo_tipo)
        self.__tela_tipo_atendimento.mostrar_mensagem("Tipo de atendimento cadastrado com sucesso!")
        return novo_tipo

    def excluir_tipo_atendimento(self, nome_tipo: str):
        tipo = self.buscar_tipo_atendimento(nome_tipo)
        if tipo is None:
            raise TipoAtendimentoNaoEncontradoException(nome_tipo)

        self.__tipo_atendimento_dao.remover(tipo.nome_tipo)
        self.__tela_tipo_atendimento.mostrar_mensagem("Tipo de atendimento excluído com sucesso!")

    def alterar_tipo_atendimento(self, nome_tipo: str, novo_nome: str):
        tipo = self.buscar_tipo_atendimento(nome_tipo)
        if tipo is None:
            raise TipoAtendimentoNaoEncontradoException(nome_tipo)

        if not novo_nome or not novo_nome.strip():
            raise DadoInvalidoException("nome_tipo", "deve ser um texto não vazio")

        outro = self.buscar_tipo_atendimento(novo_nome)
        if outro is not None and outro != tipo:
            raise TipoAtendimentoJaCadastradoException(novo_nome)

        nome_antigo = tipo.nome_tipo
        tipo.nome_tipo = novo_nome

        if nome_antigo.strip().lower() != tipo.nome_tipo.strip().lower():
            self.__tipo_atendimento_dao.remover(nome_antigo)
            self.__tipo_atendimento_dao.adicionar(tipo)
        else:
            self.__tipo_atendimento_dao.atualizar(tipo)

        if self.__controlador_sistema is not None and hasattr(self.__controlador_sistema, "controlador_atendimento"):
            self.__controlador_sistema.controlador_atendimento.sincronizar_referencias(
                tipo_atendimento=tipo,
                nome_tipo_antigo=nome_antigo,
            )

        self.__tela_tipo_atendimento.mostrar_mensagem("Tipo de atendimento alterado com sucesso!")

    def listar_tipos(self):
        tipos = self.tipos_atendimentos
        if not tipos:
            self.__tela_tipo_atendimento.mostrar_mensagem("Nenhum tipo de atendimento cadastrado no sistema.")
            return tipos

        dados_lista = [{"nome_tipo": tipo.nome_tipo} for tipo in tipos]
        self.__tela_tipo_atendimento.mostra_lista_tipos(dados_lista)
        return tipos

    listar_tipos_atendimento = listar_tipos

    # Fluxos de tela
    def __incluir_tipo_atendimento_fluxo(self):
        try:
            dados = self.__tela_tipo_atendimento.coletar_dados()
            if dados is None:
                return
            self.cadastrar_tipo_atendimento(dados["nome_tipo"])
        except (TipoAtendimentoJaCadastradoException, DadoInvalidoException) as e:
            self.__tela_tipo_atendimento.mostrar_mensagem(f"Erro ao cadastrar tipo de atendimento: {e}")

    def __excluir_tipo_atendimento_fluxo(self):
        try:
<<<<<<< HEAD
            opcoes = [t.nome_tipo for t in self.tipos_atendimentos]
            nome_tipo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento(opcoes=opcoes)
            if not nome_tipo:
=======
            nome_tipo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento()
            if nome_tipo is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            self.excluir_tipo_atendimento(nome_tipo)
        except TipoAtendimentoNaoEncontradoException as e:
            self.__tela_tipo_atendimento.mostrar_mensagem(f"Erro ao excluir tipo de atendimento: {e}")

    def __alterar_tipo_atendimento_fluxo(self):
        try:
<<<<<<< HEAD
            opcoes = [t.nome_tipo for t in self.tipos_atendimentos]
            nome_tipo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento(opcoes=opcoes)
            if not nome_tipo:
=======
            nome_tipo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento()
            if nome_tipo is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            tipo = self.buscar_tipo_atendimento(nome_tipo)
            if tipo is None:
                raise TipoAtendimentoNaoEncontradoException(nome_tipo)

            novo_nome = self.__tela_tipo_atendimento.coletar_novos_dados(nome_atual=tipo.nome_tipo)
            if novo_nome:
                self.alterar_tipo_atendimento(nome_tipo, novo_nome)
        except (TipoAtendimentoNaoEncontradoException, TipoAtendimentoJaCadastradoException, DadoInvalidoException) as e:
            self.__tela_tipo_atendimento.mostrar_mensagem(f"Erro ao alterar tipo de atendimento: {e}")

    def __buscar_tipo_atendimento_fluxo(self):
        try:
<<<<<<< HEAD
            opcoes = [t.nome_tipo for t in self.tipos_atendimentos]
            nome_tipo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento(opcoes=opcoes)
            if not nome_tipo:
=======
            nome_tipo = self.__tela_tipo_atendimento.seleciona_tipo_atendimento()
            if nome_tipo is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            tipo = self.buscar_tipo_atendimento(nome_tipo)
            if tipo is None:
                raise TipoAtendimentoNaoEncontradoException(nome_tipo)

            self.__tela_tipo_atendimento.mostra_tipo_atendimento({"nome_tipo": tipo.nome_tipo})
        except TipoAtendimentoNaoEncontradoException as e:
            self.__tela_tipo_atendimento.mostrar_mensagem(f"Erro na busca: {e}")

    def abre_tela(self):
        opcoes = {
            1: self.__incluir_tipo_atendimento_fluxo,
            2: self.__excluir_tipo_atendimento_fluxo,
            3: self.__alterar_tipo_atendimento_fluxo,
            4: self.listar_tipos,
            5: self.__buscar_tipo_atendimento_fluxo,
            0: self.retornar,
        }

        while True:
            opcao_escolhida = self.__tela_tipo_atendimento.opcoes_tela()
            funcao_escolhida = opcoes.get(opcao_escolhida)
            if funcao_escolhida:
                funcao_escolhida()
            if opcao_escolhida == 0:
                break
