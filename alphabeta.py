# -*- coding: utf-8 -*-

# AlphaBeta Partial Search

infinity = 1.0e400


def terminal_test(state, depth):
    return depth <= 0 or state.is_terminal

def max_value(state, player, max_depth, alpha, beta, eval_function):
    """
    Completar con el codigo correspondiente a la funcion <max_value> de la
    version del algoritmo minimax con poda alfa-beta
    """
    # Comprobar si hemos llegado a un estado terminal o al límite de profundidad
    if terminal_test(state, max_depth):
        # Usar la función de evaluación para estados no terminales
        if state.is_terminal:
            return state.utility(player)
        else:
            return eval_function(state, player)
    
    # Inicializar el valor a -infinito
    v = -infinity
    
    # Explorar todos los sucesores
    for (action, successor) in state.successors():
        # Tomar el máximo entre el valor actual y el valor mínimo del sucesor
        v = max(v, min_value(successor, player, max_depth - 1, alpha, beta, eval_function))
        
        # Poda beta: si v >= beta, podemos podar el resto de sucesores
        if v >= beta:
            return v
        
        # Actualizar alpha
        alpha = max(alpha, v)
    
    return v

def min_value(state, player, max_depth, alpha, beta, eval_function):
    """
    Completar con el codigo correspondiente a la funcion <min_value> de la
    version del algoritmo minimax con poda alfa-beta
    """
    # Comprobar si hemos llegado a un estado terminal o al límite de profundidad
    if terminal_test(state, max_depth):
        # Usar la función de evaluación para estados no terminales
        if state.is_terminal:
            return state.utility(player)
        else:
            return eval_function(state, player)
    
    # Inicializar el valor a +infinito
    v = infinity
    
    # Explorar todos los sucesores
    for (action, successor) in state.successors():
        # Tomar el mínimo entre el valor actual y el valor máximo del sucesor
        v = min(v, max_value(successor, player, max_depth - 1, alpha, beta, eval_function))
        
        # Poda alpha: si v <= alpha, podemos podar el resto de sucesores
        if v <= alpha:
            return v
        
        # Actualizar beta
        beta = min(beta, v)
    
    return v


def alphabeta_search(game, max_depth, eval_function):
    """
    Search game to determine best action; use alpha-beta pruning.
    This version cuts off search and uses an evaluation function.
    """

    player = game.current_player

    # Searches for the action leading to the sucessor state with the highest min score
    successors = game.successors()
    best_score, best_action = -infinity, successors[0][0]
    for (action, state) in successors:
        score = min_value(state, player, max_depth, -infinity, infinity, eval_function)
        if score > best_score:
            best_score, best_action = score, action
    
    return best_action