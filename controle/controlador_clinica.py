from datetime import time
from typing import Optional
from entidade.clinica import Clinica
from limite.tela_clinica import TelaClinica
from persistencia.clinica_dao import ClinicaDAO
from excecoes.clinica_ja_cadastrada_exception import ClinicaJaCadastradaException
from excecoes.clinica_nao_encontrada_exception import ClinicaNaoEncontradaException
from excecoes.horario_invalido_exception import HorarioInvalidoException
from excecoes.dado_invalido_exception import DadoInvalidoException


class ControladorClinica:
    def __init__(self, controlador_sistema=None):
        self.__controlador_sistema = controlador_sistema
        self.__clinica_dao = ClinicaDAO()
        self.__tela_clinica = TelaClinica()

    @property
    def controlador_sistema(self):
        return self.__controlador_sistema

    @property
    def clinicas(self) -> list[Clinica]:
        return list(self.__clinica_dao.listar_todos())

    @property
    def tela_clinica(self) -> TelaClinica:
        return self.__tela_clinica

    def retornar(self) -> None:
        pass

    def buscar_clinica(self, nome: Optional[str] = None) -> Optional[Clinica]:
        """
        Busca clínica por nome. Se o nome não for fornecido, solicita através da tela,
        mantendo compatibilidade com a assinatura sem parâmetros do diagrama UML.
        """
        if nome is None:
            nome = self.__tela_clinica.buscar_clinica()

        if not nome:
            return None

        return self.__clinica_dao.buscar(nome)

    def cadastrar_clinica(
        self,
        nome: str,
        cidade: str,
        descricao: str,
        hora_abertura: time,
        hora_fechamento: time,
    ) -> Clinica:
        if self.buscar_clinica(nome) is not None:
            raise ClinicaJaCadastradaException(nome)

        nova_clinica = Clinica(
            nome=nome,
            cidade=cidade,
            descricao=descricao,
            hora_abertura=hora_abertura,
            hora_fechamento=hora_fechamento,
        )
        self.__clinica_dao.adicionar(nova_clinica)
        self.__tela_clinica.mostrar_mensagem("Clínica cadastrada com sucesso!")
        return nova_clinica

    def excluir_clinica(self, nome: Optional[str] = None) -> None:
        """
        Exclui uma clínica cadastrada. Aceita nome como parâmetro ou solicita via tela,
        respeitando a assinatura do diagrama e garantindo flexibilidade.
        """
        if nome is None:
            nome = self.__tela_clinica.buscar_clinica()

        clinica = self.buscar_clinica(nome)
        if clinica is None:
            raise ClinicaNaoEncontradaException(nome)

        # Desvincula profissionais associados a esta clínica
        for profissional in list(clinica.profissionais):
            clinica.remover_profissional(profissional)

        self.__clinica_dao.remover(clinica.nome)
        self.__tela_clinica.mostrar_mensagem(f"Clínica '{clinica.nome}' excluída com sucesso!")

    def alterar_clinica(self, nome: str, novos_dados: dict) -> None:
        clinica = self.buscar_clinica(nome)
        if clinica is None:
            raise ClinicaNaoEncontradaException(nome)

        nome_antigo = clinica.nome
        cidade_antiga = clinica.cidade
        descricao_antiga = clinica.descricao
        abertura_antiga = clinica.hora_abertura
        fechamento_antigo = clinica.hora_fechamento

        try:
            novo_nome = novos_dados.get("nome")
            if novo_nome and novo_nome.strip().lower() != clinica.nome.strip().lower():
                if self.buscar_clinica(novo_nome) is not None:
                    raise ClinicaJaCadastradaException(novo_nome)
                clinica.nome = novo_nome

            if "cidade" in novos_dados and novos_dados["cidade"]:
                clinica.cidade = novos_dados["cidade"]

            if "descricao" in novos_dados and novos_dados["descricao"] is not None:
                clinica.descricao = novos_dados["descricao"]

            nova_abertura = novos_dados.get("hora_abertura")
            novo_fechamento = novos_dados.get("hora_fechamento")

            # Se ambos os horários foram alterados juntos
            if nova_abertura is not None and novo_fechamento is not None:
                if not isinstance(nova_abertura, time) or not isinstance(novo_fechamento, time):
                    raise HorarioInvalidoException("Os horários de abertura e fechamento devem ser do tipo datetime.time.")
                if nova_abertura >= novo_fechamento:
                    raise HorarioInvalidoException("A nova hora de abertura deve ser anterior ao novo fechamento.")
                if nova_abertura < clinica.hora_fechamento:
                    clinica.hora_abertura = nova_abertura
                    clinica.hora_fechamento = novo_fechamento
                else:
                    clinica.hora_fechamento = novo_fechamento
                    clinica.hora_abertura = nova_abertura
            elif nova_abertura is not None:
                clinica.hora_abertura = nova_abertura
            elif novo_fechamento is not None:
                clinica.hora_fechamento = novo_fechamento
        except Exception:
            clinica.nome = nome_antigo
            clinica.cidade = cidade_antiga
            clinica.descricao = descricao_antiga
            if abertura_antiga < clinica.hora_fechamento:
                clinica.hora_abertura = abertura_antiga
                clinica.hora_fechamento = fechamento_antigo
            else:
                clinica.hora_fechamento = fechamento_antigo
                clinica.hora_abertura = abertura_antiga
            raise

        if nome_antigo.strip().lower() != clinica.nome.strip().lower():
            self.__clinica_dao.remover(nome_antigo)
            self.__clinica_dao.adicionar(clinica)
        else:
            self.__clinica_dao.atualizar(clinica)

        if self.__controlador_sistema is not None and hasattr(self.__controlador_sistema, "controlador_atendimento"):
            self.__controlador_sistema.controlador_atendimento.sincronizar_referencias(
                clinica=clinica,
                nome_clinica_antigo=nome_antigo,
            )

        self.__tela_clinica.mostrar_mensagem("Clínica atualizada com sucesso!")

    def atualizar_clinica(self, clinica: Clinica) -> None:
        self.__clinica_dao.atualizar(clinica)

    def listar_clinica(self) -> list[Clinica]:
        """
        Lista todas as clínicas cadastradas.
        Mantém o nome do diagrama (listar_clinica) e provê o plural como alias.
        """
        clinicas = self.clinicas
        if not clinicas:
            self.__tela_clinica.mostrar_mensagem("Nenhuma clínica cadastrada no sistema.")
            return clinicas

        dados_lista = [
            {
                "nome": clinica.nome,
                "cidade": clinica.cidade,
                "descricao": clinica.descricao,
                "hora_abertura": clinica.hora_abertura,
                "hora_fechamento": clinica.hora_fechamento,
                "profissionais": clinica.profissionais,
                "atendimentos": clinica.atendimentos,
            }
            for clinica in clinicas
        ]
        self.__tela_clinica.mostra_lista_clinicas(dados_lista)
        return clinicas

    def listar_clinicas(self) -> list[Clinica]:
        return self.listar_clinica()

    # Fluxos de tela (interações com o usuário)
    def __incluir_clinica_fluxo(self) -> None:
        try:
            dados = self.__tela_clinica.coletar_dados()
            if dados is None:
                return
            self.cadastrar_clinica(
                nome=dados["nome"],
                cidade=dados["cidade"],
                descricao=dados["descricao"],
                hora_abertura=dados["hora_abertura"],
                hora_fechamento=dados["hora_fechamento"],
            )
        except (ClinicaJaCadastradaException, HorarioInvalidoException, DadoInvalidoException) as e:
            self.__tela_clinica.mostrar_mensagem(f"Erro ao cadastrar clínica: {e}")

    def __excluir_clinica_fluxo(self) -> None:
        try:
<<<<<<< HEAD
            opcoes = [c.nome for c in self.clinicas]
            nome = self.__tela_clinica.buscar_clinica(opcoes=opcoes)
            if not nome:
=======
            nome = self.__tela_clinica.buscar_clinica()
            if nome is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            self.excluir_clinica(nome)
        except ClinicaNaoEncontradaException as e:
            self.__tela_clinica.mostrar_mensagem(f"Erro ao excluir clínica: {e}")

    def __alterar_clinica_fluxo(self) -> None:
        try:
<<<<<<< HEAD
            opcoes = [c.nome for c in self.clinicas]
            nome = self.__tela_clinica.buscar_clinica(opcoes=opcoes)
            if not nome:
=======
            nome = self.__tela_clinica.buscar_clinica()
            if nome is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
                return
            clinica = self.buscar_clinica(nome)
            if clinica is None:
                raise ClinicaNaoEncontradaException(nome)

            novos_dados = self.__tela_clinica.coletar_novos_dados({
                "nome": clinica.nome,
                "cidade": clinica.cidade,
                "descricao": clinica.descricao,
                "hora_abertura": clinica.hora_abertura,
                "hora_fechamento": clinica.hora_fechamento,
            })
<<<<<<< HEAD
            if not novos_dados:
                return
            self.alterar_clinica(nome, novos_dados)
=======
            novos_dados = self.__tela_clinica.coletar_novos_dados()
            if novos_dados:
                self.alterar_clinica(nome, novos_dados)
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
        except (ClinicaNaoEncontradaException, ClinicaJaCadastradaException, HorarioInvalidoException, DadoInvalidoException) as e:
            self.__tela_clinica.mostrar_mensagem(f"Erro ao alterar clínica: {e}")

    def __buscar_clinica_fluxo(self) -> None:
<<<<<<< HEAD
        opcoes = [c.nome for c in self.clinicas]
        nome = self.__tela_clinica.buscar_clinica(opcoes=opcoes)
        if not nome:
=======
        nome = self.__tela_clinica.buscar_clinica()
        if nome is None:
>>>>>>> 2a69a9b (ajusta controladores para funcionamento da interface gráfica)
            return
        clinica = self.buscar_clinica(nome)
        if clinica is not None:
            self.__tela_clinica.mostra_clinica({
                "nome": clinica.nome,
                "cidade": clinica.cidade,
                "descricao": clinica.descricao,
                "hora_abertura": clinica.hora_abertura,
                "hora_fechamento": clinica.hora_fechamento,
                "profissionais": clinica.profissionais,
                "atendimentos": clinica.atendimentos,
            })
        else:
            self.__tela_clinica.mostrar_mensagem(f"Clínica '{nome}' não encontrada.")

    def abre_tela(self) -> None:
        opcoes = {
            1: self.__incluir_clinica_fluxo,
            2: self.__excluir_clinica_fluxo,
            3: self.__alterar_clinica_fluxo,
            4: self.listar_clinica,
            5: self.__buscar_clinica_fluxo,
            0: self.retornar,
        }

        while True:
            opcao_escolhida = self.__tela_clinica.opcoes_tela()
            funcao_escolhida = opcoes.get(opcao_escolhida)
            if funcao_escolhida:
                funcao_escolhida()
            if opcao_escolhida == 0:
                break
