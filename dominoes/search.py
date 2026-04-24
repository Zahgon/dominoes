import copy
import dominoes
import operator

def make_moves(game, player=dominoes.players.identity):
    '''
    For each of a Game object's valid moves, yields
    a tuple containing the move and the Game object
    obtained by playing the move on the original Game
    object. The original Game object will be modified.

    :param Game game: the game to make moves on
    :param callable player: a player to call on the
                            game before making any
                            moves, to determine the
                            order in which they get
                            made. The identity
                            player is the default.
    '''
    pass

def alphabeta(game, alpha_beta=(-float('inf'), float('inf')),
              player=dominoes.players.identity):
    '''
    Runs minimax search with alpha-beta pruning on the provided game.

    :param Game game: game to search
    :param tuple alpha_beta: a tuple of two floats that indicate
                             the initial values of alpha and beta,
                             respectively. The default is (-inf, inf).
    :param callable player: player used to sort moves to be explored.
                            Ordering better moves first may significantly
                            reduce the amount of moves that need to be
                            explored. The identity player is the default.
    '''
    pass
