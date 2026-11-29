"""
ChampPy - Sistema de Gerenciamento de Campeonatos Esportivos
Desafio 2 - Lógica de Programação - Tema 4 (Etapas 1 e 2)

Campeonato de futebol no formato de pontos corridos:
    Vitória = 3 pontos | Empate = 1 ponto | Derrota = 0 ponto

Requer Python 3.10+ (uso de match ... case).

Estruturas de dados (tudo em memória):
    equipes  -> lista de dicionários (uma por equipe, na ordem de cadastro)
    partidas -> lista de dicionários (uma por partida registrada)
    matrizes -> listas aninhadas construídas a partir das partidas (Req. 11)
"""

# ======================================================================
# DADOS EM MEMÓRIA E CONSTANTES
# ======================================================================
equipes = []
partidas = []

PONTOS_VITORIA = 3
PONTOS_EMPATE = 1
PONTOS_DERROTA = 0


# ======================================================================
# FUNÇÕES AUXILIARES DE ENTRADA E FORMATAÇÃO
# ======================================================================
def ler_inteiro(mensagem, permitir_vazio=False):
    """Lê um número inteiro >= 0, repetindo a pergunta até ser válido.

    Parâmetros:
        mensagem (str): texto exibido ao usuário.
        permitir_vazio (bool): se True, ENTER vazio devolve None.
    Retorno:
        int ou None (somente se permitir_vazio=True e nada for digitado).
    """
    while True:
        texto = input(mensagem).strip()
        if texto == "" and permitir_vazio:
            return None
        # "-1".isdecimal() é False, então valores negativos são rejeitados
        if texto.isdecimal():
            return int(texto)
        print("Erro: informe um número inteiro maior ou igual a zero.")


def ler_texto_obrigatorio(mensagem, nome_campo):
    """Lê um texto que não pode ficar vazio.

    Parâmetros:
        mensagem (str): texto exibido ao usuário.
        nome_campo (str): nome do campo, usado na mensagem de erro.
    Retorno:
        str: texto digitado (sem espaços nas pontas).
    """
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print(f"Erro: {nome_campo} é obrigatório.")


def ler_confirmacao(mensagem):
    """Pergunta S/N até receber uma resposta válida.

    Retorno:
        bool: True para 'S', False para 'N'.
    """
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta == "S":
            return True
        if resposta == "N":
            return False
        print("Erro: responda com S (sim) ou N (não).")


def formatar_saldo(saldo):
    """Formata o saldo de gols com sinal (+4, -2); zero aparece como 0."""
    if saldo > 0:
        return f"+{saldo}"
    return str(saldo)


def nome_ja_existe(nome, codigo_ignorado=None):
    """Verifica se já existe equipe com o nome (sem diferenciar maiúsculas).

    Parâmetros:
        nome (str): nome a verificar.
        codigo_ignorado (int): código de uma equipe a ignorar na comparação
            (usado na alteração, para a equipe poder manter o próprio nome).
    Retorno:
        bool: True se o nome já está em uso por outra equipe.
    """
    for equipe in equipes:
        if (equipe["codigo"] != codigo_ignorado
                and equipe["nome"].casefold() == nome.casefold()):
            return True
    return False


def ler_nome_unico(codigo_ignorado=None):
    """Lê o nome da equipe: obrigatório e sem repetição de nomes."""
    while True:
        nome = ler_texto_obrigatorio("Nome da equipe: ", "o nome da equipe")
        if nome_ja_existe(nome, codigo_ignorado):
            print("Erro: já existe uma equipe com esse nome.")
        else:
            return nome


def nome_da_equipe(codigo):
    """Devolve o nome da equipe de um código (ou '?' se não existir)."""
    equipe = buscar_equipe(codigo)
    if equipe is None:
        return "?"
    return equipe["nome"]


# ======================================================================
# REQUISITO 01 / 17 - MENU PRINCIPAL
# ======================================================================
def exibir_menu():
    """Apresenta o menu principal (versão final, com as opções da Etapa 2)."""
    print()
    print("CHAMPPY")
    print("1 - Cadastrar equipe")
    print("2 - Listar equipes")
    print("3 - Registrar partida")
    print("4 - Consultar equipe")
    print("5 - Consultar resultados")
    print("6 - Exibir classificação")
    print("7 - Consultar resumo do campeonato")
    print("8 - Alterar cadastro de equipe")
    print("9 - Excluir equipe")
    print("10 - Visualizar matriz de confrontos")
    print("11 - Consultar análise estatística")
    print("12 - Consultar ranking de aproveitamento")
    print("13 - Realizar busca recursiva")
    print("14 - Calcular total de gols por recursão")
    print("15 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")


# ======================================================================
# REQUISITO 02 - CADASTRO DE EQUIPES
# ======================================================================
def buscar_equipe(codigo):
    """Busca convencional (com repetição) de uma equipe pelo código.

    Retorno:
        dict com a equipe, ou None se não existir.
    """
    for equipe in equipes:
        if equipe["codigo"] == codigo:
            return equipe
    return None


def cadastrar_equipe():
    """Cadastra uma equipe validando código único, nome único e campos
    obrigatórios. Os indicadores começam zerados."""
    print("\n--- CADASTRAR EQUIPE ---")

    # Código único (ENTER vazio cancela o cadastro)
    while True:
        codigo = ler_inteiro("Código da equipe (ENTER para cancelar): ",
                             permitir_vazio=True)
        if codigo is None:
            print("Cadastro cancelado.")
            return
        if buscar_equipe(codigo) is not None:
            print("Erro: já existe uma equipe com esse código.")
        else:
            break

    nome = ler_nome_unico()
    cidade = ler_texto_obrigatorio("Cidade de origem: ", "a cidade de origem")
    treinador = ler_texto_obrigatorio("Nome do treinador: ", "o nome do treinador")

    equipe = {
        "codigo": codigo,
        "nome": nome,
        "cidade": cidade,
        "treinador": treinador,
        # Indicadores de desempenho, inicialmente zerados
        "indicadores": {
            "PJ": 0, "V": 0, "E": 0, "D": 0,
            "GP": 0, "GC": 0, "SG": 0, "PTS": 0,
        },
    }
    equipes.append(equipe)
    print(f"Equipe '{nome}' cadastrada com sucesso!")


# ======================================================================
# REQUISITO 03 - LISTAGEM DE EQUIPES
# ======================================================================
def listar_equipes():
    """Lista as equipes na ordem em que foram cadastradas."""
    print("\n--- EQUIPES CADASTRADAS ---")
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return

    for equipe in equipes:
        print(f"Código: {equipe['codigo']} | Equipe: {equipe['nome']} | "
              f"Cidade: {equipe['cidade']} | Treinador: {equipe['treinador']}")


# ======================================================================
# REQUISITOS 04 E 05 - REGISTRO DE PARTIDAS E ESTATÍSTICAS
# ======================================================================
def confronto_ja_registrado(cod_mandante, cod_visitante):
    """Verifica se já existe partida com essa combinação mandante x visitante."""
    for partida in partidas:
        if (partida["mandante"] == cod_mandante
                and partida["visitante"] == cod_visitante):
            return True
    return False


def atualizar_estatisticas(mandante, visitante, gols_mandante, gols_visitante):
    """Atualiza os indicadores (PJ, V, E, D, GP, GC, SG, PTS) das duas equipes.

    Parâmetros:
        mandante, visitante (dict): equipes envolvidas.
        gols_mandante, gols_visitante (int): placar da partida.
    """
    ind_m = mandante["indicadores"]
    ind_v = visitante["indicadores"]

    ind_m["PJ"] += 1
    ind_v["PJ"] += 1
    ind_m["GP"] += gols_mandante
    ind_m["GC"] += gols_visitante
    ind_v["GP"] += gols_visitante
    ind_v["GC"] += gols_mandante

    # Identifica automaticamente vitória, empate ou derrota
    if gols_mandante > gols_visitante:
        ind_m["V"] += 1
        ind_m["PTS"] += PONTOS_VITORIA
        ind_v["D"] += 1
        ind_v["PTS"] += PONTOS_DERROTA
    elif gols_mandante < gols_visitante:
        ind_v["V"] += 1
        ind_v["PTS"] += PONTOS_VITORIA
        ind_m["D"] += 1
        ind_m["PTS"] += PONTOS_DERROTA
    else:
        ind_m["E"] += 1
        ind_v["E"] += 1
        ind_m["PTS"] += PONTOS_EMPATE
        ind_v["PTS"] += PONTOS_EMPATE

    # Saldo de gols: SG = GP - GC
    ind_m["SG"] = ind_m["GP"] - ind_m["GC"]
    ind_v["SG"] = ind_v["GP"] - ind_v["GC"]


def registrar_partida():
    """Registra uma partida após validar equipes, confronto e placar, e
    após a confirmação do usuário."""
    print("\n--- REGISTRAR PARTIDA ---")
    if len(equipes) < 2:
        print("É necessário ter pelo menos duas equipes cadastradas.")
        return

    cod_mandante = ler_inteiro("Código da equipe mandante: ")
    mandante = buscar_equipe(cod_mandante)
    if mandante is None:
        print("Erro: equipe mandante não encontrada.")
        return

    cod_visitante = ler_inteiro("Código da equipe visitante: ")
    visitante = buscar_equipe(cod_visitante)
    if visitante is None:
        print("Erro: equipe visitante não encontrada.")
        return

    if cod_mandante == cod_visitante:
        print("Erro: uma equipe não pode enfrentar a si mesma.")
        return

    if confronto_ja_registrado(cod_mandante, cod_visitante):
        print("Erro: esse confronto (com esse mando de campo) já foi registrado.")
        return

    gols_mandante = ler_inteiro(f"Gols de {mandante['nome']} (mandante): ")
    gols_visitante = ler_inteiro(f"Gols de {visitante['nome']} (visitante): ")

    print(f"\nResultado: {mandante['nome']} {gols_mandante} x "
          f"{gols_visitante} {visitante['nome']}")
    if not ler_confirmacao("Confirmar registro? (S/N): "):
        print("Registro cancelado.")
        return

    partidas.append({
        "mandante": cod_mandante,
        "visitante": cod_visitante,
        "gols_mandante": gols_mandante,
        "gols_visitante": gols_visitante,
    })
    atualizar_estatisticas(mandante, visitante, gols_mandante, gols_visitante)
    print("Partida registrada e estatísticas atualizadas!")


# ======================================================================
# REQUISITO 06 - CONSULTA INDIVIDUAL DE EQUIPE
# ======================================================================
def consultar_equipe():
    """Mostra os dados cadastrais e os indicadores de uma equipe."""
    print("\n--- CONSULTAR EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    equipe = buscar_equipe(codigo)

    if equipe is None:
        print("Erro: nenhuma equipe encontrada com esse código.")
        return

    ind = equipe["indicadores"]
    print()
    print("=" * 36)
    print("DESEMPENHO DA EQUIPE")
    print("=" * 36)
    print(f"Código: {equipe['codigo']}")
    print(f"Equipe: {equipe['nome']}")
    print(f"Cidade: {equipe['cidade']}")
    print(f"Treinador: {equipe['treinador']}")
    print()
    print(f"Partidas jogadas: {ind['PJ']}")
    print(f"Vitórias: {ind['V']}")
    print(f"Empates: {ind['E']}")
    print(f"Derrotas: {ind['D']}")
    print()
    print(f"Gols marcados: {ind['GP']}")
    print(f"Gols sofridos: {ind['GC']}")
    print(f"Saldo de gols: {formatar_saldo(ind['SG'])}")
    print()
    print(f"Pontos conquistados: {ind['PTS']}")
    print("=" * 36)


# ======================================================================
# REQUISITO 07 - CONSULTA DE RESULTADOS
# ======================================================================
def descrever_partida(partida):
    """Devolve o texto 'Mandante X x Y Visitante' de uma partida."""
    return (f"{nome_da_equipe(partida['mandante'])} {partida['gols_mandante']} x "
            f"{partida['gols_visitante']} {nome_da_equipe(partida['visitante'])}")


def listar_resultados():
    """Exibe todas as partidas registradas."""
    print("\nRESULTADOS REGISTRADOS")
    if len(partidas) == 0:
        print("Nenhuma partida foi registrada ainda.")
        return

    for partida in partidas:
        print(descrever_partida(partida))


# ======================================================================
# REQUISITO 08 - TABELA DE CLASSIFICAÇÃO
# ======================================================================
def chave_classificacao(equipe):
    """Chave de ordenação da classificação: pontos, vitórias, saldo e gols
    marcados (do maior para o menor) e nome em ordem alfabética."""
    ind = equipe["indicadores"]
    return (-ind["PTS"], -ind["V"], -ind["SG"], -ind["GP"], equipe["nome"].casefold())


def gerar_classificacao():
    """Devolve uma NOVA lista de equipes ordenada, sem alterar a original."""
    return sorted(equipes, key=chave_classificacao)


def exibir_classificacao():
    """Mostra a tabela de classificação formatada."""
    print("\n--- CLASSIFICAÇÃO ---")
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return

    tabela = gerar_classificacao()

    largura = len("Equipe")
    for equipe in tabela:
        if len(equipe["nome"]) > largura:
            largura = len(equipe["nome"])

    cabecalho = (f"{'Pos.':<5}{'Equipe':<{largura}}  {'PJ':>3} {'V':>3} {'E':>3} "
                 f"{'D':>3} {'GP':>3} {'GC':>3} {'SG':>4} {'PTS':>4}")
    print(cabecalho)
    print("-" * len(cabecalho))

    posicao = 1
    for equipe in tabela:
        ind = equipe["indicadores"]
        print(f"{str(posicao) + 'º':<5}{equipe['nome']:<{largura}}  "
              f"{ind['PJ']:>3} {ind['V']:>3} {ind['E']:>3} {ind['D']:>3} "
              f"{ind['GP']:>3} {ind['GC']:>3} {formatar_saldo(ind['SG']):>4} "
              f"{ind['PTS']:>4}")
        posicao += 1


# ======================================================================
# FUNÇÕES DE CÁLCULO COMPARTILHADAS (usadas nos relatórios das Etapas 1 e 2)
# ======================================================================
def lista_gols_por_partida():
    """Devolve uma lista com o total de gols (mandante + visitante) de cada
    partida registrada, na ordem de registro."""
    totais = []
    for partida in partidas:
        totais.append(partida["gols_mandante"] + partida["gols_visitante"])
    return totais


def somar_gols_iterativo(lista):
    """Soma os elementos de uma lista usando repetição convencional (for)."""
    total = 0
    for valor in lista:
        total += valor
    return total


def contar_resultados():
    """Conta vitórias de mandantes, vitórias de visitantes e empates.

    Retorno:
        tuple: (vitorias_mandantes, vitorias_visitantes, empates)
    """
    vit_mandantes = 0
    vit_visitantes = 0
    empates = 0
    for partida in partidas:
        if partida["gols_mandante"] > partida["gols_visitante"]:
            vit_mandantes += 1
        elif partida["gols_mandante"] < partida["gols_visitante"]:
            vit_visitantes += 1
        else:
            empates += 1
    return vit_mandantes, vit_visitantes, empates


def calcular_aproveitamento(equipe):
    """Aproveitamento percentual: A = PTS / (PJ x 3) x 100.
    Equipes sem partidas têm 0% (evita divisão por zero)."""
    ind = equipe["indicadores"]
    if ind["PJ"] == 0:
        return 0.0
    return ind["PTS"] / (ind["PJ"] * 3) * 100


def equipes_que_jogaram():
    """Devolve uma nova lista apenas com as equipes que têm PJ >= 1."""
    jogaram = []
    for equipe in equipes:
        if equipe["indicadores"]["PJ"] > 0:
            jogaram.append(equipe)
    return jogaram


# --- Chaves de ordenação (menor chave = melhor equipe; desempate = nome) ---
def chave_ataque(equipe):
    return (-equipe["indicadores"]["GP"], equipe["nome"].casefold())


def chave_defesa(equipe):
    ind = equipe["indicadores"]
    return (ind["GC"] / ind["PJ"], equipe["nome"].casefold())


def chave_saldo(equipe):
    return (-equipe["indicadores"]["SG"], equipe["nome"].casefold())


def chave_aproveitamento(equipe):
    return (-calcular_aproveitamento(equipe), equipe["nome"].casefold())


def chave_ranking(equipe):
    """Ranking: aproveitamento, vitórias, saldo de gols e nome."""
    ind = equipe["indicadores"]
    return (-calcular_aproveitamento(equipe), -ind["V"], -ind["SG"],
            equipe["nome"].casefold())


def escolher_melhor(lista, chave):
    """Devolve o elemento de menor chave da lista, ou None se ela for vazia."""
    if len(lista) == 0:
        return None
    return min(lista, key=chave)


def encontrar_melhor_ataque():
    """Equipe com mais gols marcados (apenas quem já jogou)."""
    return escolher_melhor(equipes_que_jogaram(), chave_ataque)


def encontrar_melhor_defesa():
    """Equipe com menor média de gols sofridos por jogo (apenas quem já jogou)."""
    return escolher_melhor(equipes_que_jogaram(), chave_defesa)


def encontrar_maior_saldo():
    """Equipe com maior saldo de gols positivo; None se ninguém tiver saldo > 0."""
    equipe = escolher_melhor(equipes_que_jogaram(), chave_saldo)
    if equipe is None or equipe["indicadores"]["SG"] <= 0:
        return None
    return equipe


def encontrar_maior_aproveitamento():
    """Equipe com maior percentual de aproveitamento (apenas quem já jogou)."""
    return escolher_melhor(equipes_que_jogaram(), chave_aproveitamento)


# --- Partidas ---
def chave_diferenca_gols(partida):
    diferenca = abs(partida["gols_mandante"] - partida["gols_visitante"])
    return (-diferenca, nome_da_equipe(partida["mandante"]).casefold(),
            nome_da_equipe(partida["visitante"]).casefold())


def chave_total_gols(partida):
    total = partida["gols_mandante"] + partida["gols_visitante"]
    return (-total, nome_da_equipe(partida["mandante"]).casefold(),
            nome_da_equipe(partida["visitante"]).casefold())


def texto_maior_diferenca():
    """Texto da partida com maior diferença absoluta de gols (goleada)."""
    partida = escolher_melhor(partidas, chave_diferenca_gols)
    if partida is None:
        return "Sem dados suficientes (nenhuma partida registrada)."
    diferenca = abs(partida["gols_mandante"] - partida["gols_visitante"])
    if diferenca == 0:
        return "Nenhuma (todas as partidas terminaram empatadas)."
    return f"{descrever_partida(partida)} (diferença de {diferenca} gols)"


def texto_maior_total_gols():
    """Texto da partida com maior quantidade de gols."""
    partida = escolher_melhor(partidas, chave_total_gols)
    if partida is None:
        return "Sem dados suficientes (nenhuma partida registrada)."
    total = partida["gols_mandante"] + partida["gols_visitante"]
    return f"{descrever_partida(partida)} ({total} gols)"


def texto_equipe_com(equipe, descricao):
    """Texto 'Nome (descrição)' ou mensagem de dados insuficientes."""
    if equipe is None:
        return "Sem dados suficientes para determinar."
    return f"{equipe['nome']} ({descricao})"


def descrever_ataque(equipe):
    if equipe is None:
        return texto_equipe_com(None, "")
    return texto_equipe_com(equipe, f"{equipe['indicadores']['GP']} gols marcados")


def descrever_defesa(equipe):
    if equipe is None:
        return texto_equipe_com(None, "")
    ind = equipe["indicadores"]
    media = ind["GC"] / ind["PJ"]
    return texto_equipe_com(equipe, f"{media:.2f} gols sofridos por jogo")


def descrever_aproveitamento(equipe):
    if equipe is None:
        return texto_equipe_com(None, "")
    return texto_equipe_com(equipe, f"{calcular_aproveitamento(equipe):.1f}%")


# ======================================================================
# REQUISITO 09 - RESUMO GERAL DO CAMPEONATO
# ======================================================================
def resumo_campeonato():
    """Apresenta os indicadores gerais do campeonato (Etapa 1)."""
    total_partidas = len(partidas)

    print("\n--- RESUMO DO CAMPEONATO ---")
    print(f"Equipes cadastradas: {len(equipes)}")
    print(f"Partidas realizadas: {total_partidas}")

    if total_partidas == 0:
        print("Ainda não existem dados suficientes para calcular as demais "
              "estatísticas (nenhuma partida registrada).")
        return

    total_gols = somar_gols_iterativo(lista_gols_por_partida())
    _, _, empates = contar_resultados()

    print(f"Total de gols marcados: {total_gols}")
    print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    print(f"Partidas terminadas em empate: {empates}")
    print(f"Partidas com vencedor: {total_partidas - empates}")


# ======================================================================
# REQUISITO 10 - ALTERAÇÃO E EXCLUSÃO DE EQUIPES
# ======================================================================
def equipe_tem_partidas(codigo):
    """True se a equipe já participou (como mandante ou visitante) de alguma
    partida registrada."""
    for partida in partidas:
        if partida["mandante"] == codigo or partida["visitante"] == codigo:
            return True
    return False


def alterar_equipe():
    """Altera nome, cidade e/ou treinador de uma equipe.

    O código não pode ser alterado e as estatísticas não são editáveis
    (são calculadas a partir das partidas). As validações do cadastro
    continuam valendo (campos obrigatórios e nome sem repetição)."""
    print("\n--- ALTERAR CADASTRO DE EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    equipe = buscar_equipe(codigo)

    if equipe is None:
        print("Erro: nenhuma equipe encontrada com esse código.")
        return

    opcao = ""
    while opcao != "0":
        print(f"\nEquipe {equipe['codigo']} (o código não pode ser alterado)")
        print(f"1 - Nome: {equipe['nome']}")
        print(f"2 - Cidade: {equipe['cidade']}")
        print(f"3 - Treinador: {equipe['treinador']}")
        print("0 - Concluir alterações")
        opcao = input("Qual informação deseja modificar? ").strip()

        match opcao:
            case "1":
                equipe["nome"] = ler_nome_unico(codigo)
                print("Nome atualizado.")
            case "2":
                equipe["cidade"] = ler_texto_obrigatorio(
                    "Nova cidade de origem: ", "a cidade de origem")
                print("Cidade atualizada.")
            case "3":
                equipe["treinador"] = ler_texto_obrigatorio(
                    "Novo nome do treinador: ", "o nome do treinador")
                print("Treinador atualizado.")
            case "0":
                print("Alterações concluídas.")
            case _:
                print("Opção inválida! Escolha 1, 2, 3 ou 0.")


def excluir_equipe():
    """Exclui uma equipe, desde que ela não tenha partidas registradas e
    mediante confirmação do usuário."""
    print("\n--- EXCLUIR EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")
    equipe = buscar_equipe(codigo)

    if equipe is None:
        print("Erro: nenhuma equipe encontrada com esse código.")
        return

    if equipe_tem_partidas(codigo):
        print("Erro: a equipe já participou de partidas e não pode ser excluída.")
        return

    if ler_confirmacao(f"Confirma a exclusão de '{equipe['nome']}'? (S/N): "):
        equipes.remove(equipe)
        print("Equipe excluída com sucesso.")
    else:
        print("Exclusão cancelada.")


# ======================================================================
# REQUISITO 11 - MATRIZ DE CONFRONTOS (listas aninhadas)
# ======================================================================
def indice_equipe(codigos, codigo):
    """Posição de um código na lista de códigos (ou -1 se não existir)."""
    for i in range(len(codigos)):
        if codigos[i] == codigo:
            return i
    return -1


def construir_matrizes():
    """Constrói as matrizes de confrontos a partir das partidas registradas.

    Linhas = equipe mandante; colunas = equipe visitante, ambas na ordem de
    cadastro (a mesma da lista 'codigos'). -1 indica confronto não realizado
    (incluindo a diagonal principal).

    Retorno:
        tuple: (codigos, gols_marcados, gols_sofridos)
            codigos        -> lista com os códigos das equipes
            gols_marcados  -> gols do mandante (linha) no confronto
            gols_sofridos  -> gols sofridos pelo mandante (= gols do visitante)
    """
    codigos = []
    for equipe in equipes:
        codigos.append(equipe["codigo"])

    n = len(codigos)
    gols_marcados = []
    gols_sofridos = []
    for _ in range(n):
        gols_marcados.append([-1] * n)
        gols_sofridos.append([-1] * n)

    for partida in partidas:
        i = indice_equipe(codigos, partida["mandante"])
        j = indice_equipe(codigos, partida["visitante"])
        gols_marcados[i][j] = partida["gols_mandante"]
        gols_sofridos[i][j] = partida["gols_visitante"]

    return codigos, gols_marcados, gols_sofridos


def exibir_matriz(titulo, matriz, codigos):
    """Imprime uma matriz de confrontos com os códigos nas linhas e colunas."""
    largura = 4
    for codigo in codigos:
        if len(str(codigo)) > largura:
            largura = len(str(codigo))
    for linha in matriz:
        for valor in linha:
            if len(str(valor)) > largura:
                largura = len(str(valor))
    largura += 2

    print(f"\n{titulo}")
    rotulo = "Mand\\Vis"  # canto da tabela: mandante (linha) x visitante (coluna)
    cabecalho = f"{rotulo:>{largura + 4}}"
    for codigo in codigos:
        cabecalho += f"{codigo:>{largura}}"
    print(cabecalho)
    print("-" * len(cabecalho))

    for i in range(len(matriz)):
        linha_texto = f"{codigos[i]:>{largura + 4}}"
        for j in range(len(matriz[i])):
            linha_texto += f"{matriz[i][j]:>{largura}}"
        print(linha_texto)


def visualizar_matriz_confrontos():
    """Exibe as duas matrizes (gols marcados e gols sofridos pelo mandante)."""
    print("\n--- MATRIZ DE CONFRONTOS ---")
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada.")
        return

    codigos, marcados, sofridos = construir_matrizes()

    print("Legenda (código -> equipe):")
    for equipe in equipes:
        print(f"  {equipe['codigo']} -> {equipe['nome']}")
    print("Linha = mandante | Coluna = visitante | -1 = sem resultado registrado")

    exibir_matriz("MATRIZ 1 - GOLS MARCADOS PELO MANDANTE", marcados, codigos)
    exibir_matriz("MATRIZ 2 - GOLS SOFRIDOS PELO MANDANTE", sofridos, codigos)


# ======================================================================
# REQUISITO 12 - ANÁLISE ESTATÍSTICA DE DESEMPENHO
# ======================================================================
def exibir_analise_estatistica():
    """Relatório estatístico: média de gols, maior goleada, melhor ataque,
    melhor defesa, maior saldo, maior aproveitamento, % de empates e total
    de gols."""
    print("\n--- ANÁLISE ESTATÍSTICA ---")
    total_partidas = len(partidas)
    if total_partidas == 0:
        print("Ainda não existem dados suficientes (nenhuma partida registrada).")
        return

    total_gols = somar_gols_iterativo(lista_gols_por_partida())
    _, _, empates = contar_resultados()

    print(f"Total de gols: {total_gols}")
    print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    print(f"Percentual de empates: {empates / total_partidas * 100:.1f}%")
    print(f"Maior goleada: {texto_maior_diferenca()}")
    print(f"Melhor ataque: {descrever_ataque(encontrar_melhor_ataque())}")
    print(f"Melhor defesa: {descrever_defesa(encontrar_melhor_defesa())}")

    maior_saldo = encontrar_maior_saldo()
    if maior_saldo is None:
        print("Maior saldo de gols: nenhuma equipe com saldo positivo.")
    else:
        saldo = formatar_saldo(maior_saldo["indicadores"]["SG"])
        print(f"Maior saldo de gols: {maior_saldo['nome']} ({saldo})")

    print("Maior aproveitamento: "
          f"{descrever_aproveitamento(encontrar_maior_aproveitamento())}")


# ======================================================================
# REQUISITO 13 - RANKING DE APROVEITAMENTO
# ======================================================================
def gerar_ranking_aproveitamento():
    """Devolve uma NOVA lista com as equipes que já jogaram, ordenada por
    aproveitamento (desempates: vitórias, saldo de gols, nome)."""
    return sorted(equipes_que_jogaram(), key=chave_ranking)


def exibir_ranking_aproveitamento():
    """Mostra o ranking de aproveitamento."""
    print("\n--- RANKING DE APROVEITAMENTO ---")
    ranking = gerar_ranking_aproveitamento()
    if len(ranking) == 0:
        print("Nenhuma equipe disputou partidas ainda.")
        return

    largura = len("Equipe")
    for equipe in ranking:
        if len(equipe["nome"]) > largura:
            largura = len(equipe["nome"])

    cabecalho = (f"{'Pos.':<5}{'Cód.':>5}  {'Equipe':<{largura}}  "
                 f"{'PJ':>3} {'PTS':>4} {'Aprov.':>8}")
    print(cabecalho)
    print("-" * len(cabecalho))

    posicao = 1
    for equipe in ranking:
        ind = equipe["indicadores"]
        aproveitamento = f"{calcular_aproveitamento(equipe):.1f}%"
        print(f"{str(posicao) + 'º':<5}{equipe['codigo']:>5}  "
              f"{equipe['nome']:<{largura}}  {ind['PJ']:>3} {ind['PTS']:>4} "
              f"{aproveitamento:>8}")
        posicao += 1


# ======================================================================
# REQUISITOS 14 E 15 - FUNÇÕES RECURSIVAS
# ======================================================================
def buscar_equipe_recursivo(lista_equipes, codigo, indice=0):
    """Busca recursiva de uma equipe pelo código.

    Parâmetros:
        lista_equipes (list): lista de equipes (dicionários).
        codigo (int): código procurado.
        indice (int): posição atual da busca (começa em 0).
    Retorno:
        dict com a equipe encontrada, ou None se não existir.
    """
    # Caso-base 1: passou do final da lista -> não encontrou
    if indice >= len(lista_equipes):
        return None
    # Caso-base 2: encontrou a equipe na posição atual
    if lista_equipes[indice]["codigo"] == codigo:
        return lista_equipes[indice]
    # Chamada recursiva: examina a próxima posição
    return buscar_equipe_recursivo(lista_equipes, codigo, indice + 1)


def somar_gols_recursivo(lista_gols):
    """Soma recursivamente uma lista numérica (gols totais de cada partida).

    Parâmetros:
        lista_gols (list): total de gols de cada partida.
    Retorno:
        int: soma de todos os elementos.
    """
    # Caso-base: lista vazia -> soma é zero
    if len(lista_gols) == 0:
        return 0
    # Processa UM elemento (o primeiro) e acumula com a soma do restante
    return lista_gols[0] + somar_gols_recursivo(lista_gols[1:])


def realizar_busca_recursiva():
    """Executa a busca recursiva e compara com a busca convencional."""
    print("\n--- BUSCA RECURSIVA DE EQUIPE ---")
    codigo = ler_inteiro("Código da equipe: ")

    encontrada_rec = buscar_equipe_recursivo(equipes, codigo)
    encontrada_conv = buscar_equipe(codigo)

    if encontrada_rec is None:
        print("Busca recursiva: None (equipe não encontrada)")
    else:
        print(f"Busca recursiva: {encontrada_rec['codigo']} - {encontrada_rec['nome']}")

    if encontrada_conv is None:
        print("Busca convencional: None (equipe não encontrada)")
    else:
        print(f"Busca convencional: {encontrada_conv['codigo']} - "
              f"{encontrada_conv['nome']}")

    if encontrada_rec is encontrada_conv:
        print("Comparação: os dois métodos retornaram o mesmo resultado.")
    else:
        print("Comparação: os métodos retornaram resultados diferentes!")


def calcular_gols_recursivo():
    """Calcula o total de gols por recursão e compara com a repetição."""
    print("\n--- TOTAL DE GOLS POR RECURSÃO ---")
    if len(partidas) == 0:
        print("Nenhuma partida registrada: o total de gols é 0.")
        return

    lista = lista_gols_por_partida()
    total_repeticao = somar_gols_iterativo(lista)
    total_recursivo = somar_gols_recursivo(lista)

    print(f"Gols por partida: {lista}")
    print(f"Total de gols do campeonato (recursão): {total_recursivo}")
    print(f"Total de gols (repetição convencional): {total_repeticao}")
    if total_recursivo == total_repeticao:
        print("Comparação: os dois totais são iguais.")
    else:
        print("Comparação: os totais são diferentes!")


# ======================================================================
# REQUISITO 16 - RELATÓRIO GERENCIAL CONSOLIDADO
# ======================================================================
def relatorio_consolidado():
    """Relatório consolidado com os principais indicadores do campeonato."""
    print("\n" + "=" * 44)
    print("RELATÓRIO GERENCIAL CONSOLIDADO")
    print("=" * 44)

    total_partidas = len(partidas)
    print(f"Equipes cadastradas: {len(equipes)}")
    print(f"Partidas realizadas: {total_partidas}")

    if total_partidas == 0:
        print("Ainda não existem dados suficientes para os demais indicadores "
              "(nenhuma partida registrada).")
        print("=" * 44)
        return

    total_gols = somar_gols_iterativo(lista_gols_por_partida())
    vit_mandantes, vit_visitantes, empates = contar_resultados()

    print(f"Total de gols marcados: {total_gols}")
    print(f"Média de gols por partida: {total_gols / total_partidas:.2f}")
    print(f"Vitórias dos mandantes: {vit_mandantes}")
    print(f"Vitórias dos visitantes: {vit_visitantes}")
    print(f"Empates: {empates}")

    lider = gerar_classificacao()[0]
    print(f"Líder da classificação: {lider['nome']} "
          f"({lider['indicadores']['PTS']} pontos)")
    print(f"Melhor ataque: {descrever_ataque(encontrar_melhor_ataque())}")
    print(f"Melhor defesa: {descrever_defesa(encontrar_melhor_defesa())}")
    print("Maior aproveitamento: "
          f"{descrever_aproveitamento(encontrar_maior_aproveitamento())}")
    print(f"Partida com mais gols: {texto_maior_total_gols()}")
    print(f"Partida com maior diferença de gols: {texto_maior_diferenca()}")
    print("=" * 44)


# ======================================================================
# PROGRAMA PRINCIPAL
# ======================================================================
def main():
    """Laço principal: exibe o menu e executa a opção escolhida."""
    opcao = ""
    while opcao != "0":
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_equipe()
            case "2":
                listar_equipes()
            case "3":
                registrar_partida()
            case "4":
                consultar_equipe()
            case "5":
                listar_resultados()
            case "6":
                exibir_classificacao()
            case "7":
                resumo_campeonato()
            case "8":
                alterar_equipe()
            case "9":
                excluir_equipe()
            case "10":
                visualizar_matriz_confrontos()
            case "11":
                exibir_analise_estatistica()
            case "12":
                exibir_ranking_aproveitamento()
            case "13":
                realizar_busca_recursiva()
            case "14":
                calcular_gols_recursivo()
            case "15":
                relatorio_consolidado()
            case "0":
                print("\nEncerrando o ChampPy. Até logo!")
            case _:
                print("Opção inválida! Escolha uma das opções do menu.")


if __name__ == "__main__":
    main()