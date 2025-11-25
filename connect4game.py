# -*- coding: utf-8 -*-

class Connect4Game:
    """
    Represents a state in the Connect 4 game, with a given board and a player. There are
    two players in the game: 'R' (red player) and 'B' (blue player). A whitespace ' ' in
    the board indicates a free space. The board is represented by a matrix, where the
    rows are numbered up to down (0 corresponds to the upper row).
    """

    def __init__(self, rows, cols, board=None, turn='R'):
        self.rows = rows
        self.cols = cols
        if board:
            self.board = [[board[i][j] for j in range(cols)] for i in range(rows)]
        else:
            self.board = [[' ' for i in range(cols)] for j in range(rows)]
        self.is_terminal = False
        self.winner = None
        self.current_player = turn
        
    def __str__(self):
        to_str = ""
        for i in range(self.cols + 2):
            to_str += "- "
        to_str += '\n'
        for row in self.board:
            to_str += '|'
            for piece in row:
                if piece == 'R':
                    to_str += 'O'
                elif piece == 'B':
                    to_str += 'X'
                else:
                    to_str += ' '
                to_str += ' '
            to_str += ' |\n'
        for i in range(self.cols + 2):
            to_str += "- "
        to_str += '\n  '
        for i in range(self.cols):
            to_str += "%d " % i
        return to_str
    
    # Returns a list with the different actions possible given the state of the board
    def possible_actions(self):
        return [col for col in range(self.cols) if self.board[0][col] == ' ']
    
    # Returns a new state after an action of the game
    def result_state(self, action):
        """
        Completar con el codigo necesario para generar un nuevo estado del juego cuando
        se ejecuta la accion indicada (correpondiente a la insercion de una ficha en la
        columna indicada por <action>). Esta funcion tambien debe indicar si el estado es
        terminal (cuando ya no quedan acciones o cuando hay un ganador) mediante un booleano
        en el atributo <is_terminal>, y si hay un ganador debe indicarse cual es en el 
        atributo <winner>.
        """
        # Crear una nueva instancia del juego con los mismos valores que el estado actual
        new_state = Connect4Game(self.rows, self.cols, self.board, self.current_player)
        
        # Buscar la fila más baja disponible en la columna indicada por action
        row = -1
        for i in range(self.rows - 1, -1, -1):
            if new_state.board[i][action] == ' ':
                row = i
                break
        
        # Si encontramos una fila disponible, colocar la ficha
        if row != -1:
            new_state.board[row][action] = new_state.current_player
            
            # Comprobar si esta acción provoca una victoria
            if new_state.check_win(row, action):
                new_state.is_terminal = True
            # Comprobar si el tablero está lleno (empate)
            elif not new_state.possible_actions():
                new_state.is_terminal = True
            else:
                # Cambiar el turno al siguiente jugador
                new_state.next_player()
        
        return new_state
    
    # Returns the list of (action, new_state) possible given the current state
    def successors(self):
        """
        Completar con el codigo necesario para generar una lista con los pares
        (accion, nuevo_estado) que serian accesibles desde el estado actual
        """
        successors_list = []
        
        # Obtener todas las acciones posibles
        actions = self.possible_actions()
        
        # Para cada acción posible, generar el nuevo estado
        for action in actions:
            new_state = self.result_state(action)
            successors_list.append((action, new_state))
        
        return successors_list
    
    # Returns the utility of the given state
    def utility(self, player):
        if self.winner == player:
            return 1
        elif self.winner:
            return -1
        else:
            return 0
    
    # Changes the turn of the player to play
    def next_player(self):
        if self.current_player == 'R':
            self.current_player = 'B'
        else:
            self.current_player = 'R'
    
    # Checks if the action played on (row, col) position provokes a win of
    # the current player
    def check_win(self, row, col):
        if (self.four_in_row(row, col, 1, 0) or 
            self.four_in_row(row, col, 0, 1) or 
            self.four_in_row(row, col, 1, 1) or 
            self.four_in_row(row, col, -1, 1)):
            self.winner = self.board[row][col]
            return True
        else:
            return False
    
    # Auxiliar function to check if there is a winning action on (row, col) given
    # a direction (delta_x, delta_y)
    def four_in_row(self, row, col, delta_x, delta_y):
        player = self.board[row][col]
        counter = 1
        x, y = row + delta_x, col + delta_y
        while 0 <= x < self.rows and 0 <= y < self.cols and self.board[x][y] == player:
            counter += 1
            x, y = x + delta_x, y + delta_y
        x, y = row - delta_x, col - delta_y
        while 0 <= x < self.rows and 0 <= y < self.cols and self.board[x][y] == player:
            counter += 1
            x, y = x - delta_x, y - delta_y
            
        if counter >= 4:
            return True


# Evaluation function for the alpha-beta search

infinity = 1.0e400

def eval_board(state, player):

    if state.winner:
        if player == state.winner:
            score = infinity
        else:
            score = -infinity
        
    else:
        """
        Completar con el codigo para evaluar un estado intermedio del
        tablero del juego (<state>), segun sea mas o menos beneficioso para el
        jugador <player>
        """
        # Matriz de pesos basada en la importancia estratégica de cada posición
        # Las posiciones centrales y las que participan en más líneas ganadoras tienen mayor peso
        weights = [
            [3, 4, 5, 7, 5, 4, 3],
            [4, 6, 8, 10, 8, 6, 4],
            [5, 8, 11, 13, 11, 8, 5],
            [5, 8, 11, 13, 11, 8, 5],
            [4, 6, 8, 10, 8, 6, 4],
            [3, 4, 5, 7, 5, 4, 3]
        ]
        
        score = 0
        
        # Determinar quién es el oponente
        opponent = 'B' if player == 'R' else 'R'
        
        # Recorrer el tablero
        for i in range(state.rows):
            for j in range(state.cols):
                if state.board[i][j] == player:
                    # Sumar el peso si la posición está ocupada por el jugador
                    score += weights[i][j]
                elif state.board[i][j] == opponent:
                    # Restar el peso si está ocupada por el oponente
                    score -= weights[i][j]
                # Si está vacía, no hacer nada
        
        # Evaluar ventajas estratégicas adicionales
        # Bonus por controlar el centro
        center_col = state.cols // 2
        for i in range(state.rows):
            if state.board[i][center_col] == player:
                score += 3
            elif state.board[i][center_col] == opponent:
                score -= 3
        
        # Evaluar amenazas de victoria (3 en línea)
        score += evaluate_threats(state, player, 3) * 5
        score -= evaluate_threats(state, opponent, 3) * 5
        
        # Evaluar pares (2 en línea)
        score += evaluate_threats(state, player, 2) * 2
        score -= evaluate_threats(state, opponent, 2) * 2
                    
    return score


def evaluate_threats(state, player, length):
    """
    Evalúa las amenazas potenciales (líneas de 2 o 3 fichas que podrían convertirse en 4)
    """
    threats = 0
    
    # Direcciones: horizontal, vertical, diagonal /, diagonal \
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    
    for row in range(state.rows):
        for col in range(state.cols):
            if state.board[row][col] == player:
                for dx, dy in directions:
                    count = 1
                    spaces = 0
                    
                    # Contar en dirección positiva
                    x, y = row + dx, col + dy
                    for _ in range(3):
                        if 0 <= x < state.rows and 0 <= y < state.cols:
                            if state.board[x][y] == player:
                                count += 1
                            elif state.board[x][y] == ' ':
                                spaces += 1
                            else:
                                break
                            x, y = x + dx, y + dy
                        else:
                            break
                    
                    # Si tenemos una línea de longitud deseada con espacios para completar
                    if count == length and spaces > 0:
                        threats += 1
    
    return threats