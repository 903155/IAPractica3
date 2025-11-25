# -*- coding: utf-8 -*-

# Minimax Search

infinity = 1.0e400


def terminal_test(state, depth):
    return depth <= 0 or state.is_terminal

def max_value(state, player, max_depth):
    """
    Completar con el codigo correspondiente a la funcion <max_value> del
    algoritmo minimax
    """
    # Comprobar si hemos llegado a un estado terminal o al límite de profundidad
    if terminal_test(state, max_depth):
        return state.utility(player)
    
    # Inicializar el valor a -infinito
    v = -infinity
    
    # Explorar todos los sucesores
    for (action, successor) in state.successors():
        # Tomar el máximo entre el valor actual y el valor mínimo del sucesor
        v = max(v, min_value(successor, player, max_depth - 1))
    
    return v

def min_value(state, player, max_depth):
    """
    Completar con el codigo correspondiente a la funcion <min_value> del
    algoritmo minimax
    """
    # Comprobar si hemos llegado a un estado terminal o al límite de profundidad
    if terminal_test(state, max_depth):
        return state.utility(player)
    
    # Inicializar el valor a +infinito
    v = infinity
    
    # Explorar todos los sucesores
    for (action, successor) in state.successors():
        # Tomar el mínimo entre el valor actual y el valor máximo del sucesor
        v = min(v, max_value(successor, player, max_depth - 1))
    
    return v


def minimax_search(game, max_depth=infinity):
    """
    Given a state in a game, calculate the best move by searching
    forward all the way to the terminal states, or until max_depth
    levels are explored
    """

    player = game.current_player

    # Searches for the action leading to the sucessor state with the highest min score
    successors = game.successors()
    best_score, best_action = -infinity, successors[0][0]
    for (action, state) in successors:
        score = min_value(state, player, max_depth)
        if score > best_score:
            best_score, best_action = score, action
    
    return best_action