#!/usr/bin/env python3
"""
6.101 Lab:
Mice-sleeper
"""

# import typing  # optional import
# import pprint  # optional import
import doctest

# NO ADDITIONAL IMPORTS ALLOWED!


def dump(game, all_keys=False):
    """
    Prints a human-readable version of a game (provided as a dictionary)

    By default uses only "board", "dimensions", "state", "visible" keys (used
    by doctests). Setting all_keys=True shows all game keys.
    """
    if all_keys:
        keys = sorted(game)
    else:
        keys = ("board", "dimensions", "state", "visible")
        # Use only default game keys. If you modify this you will need
        # to update the docstrings in other functions!

    for key in keys:
        val = game[key]
        if isinstance(val, list) and val and isinstance(val[0], list):
            print(f"{key}:")
            for inner in val:
                print(f"    {inner}")
        else:
            print(f"{key}:", val)


# 2-D IMPLEMENTATION


def new_game_2d(nrows, ncolumns, mice):
    """
    Start a new game.

    Return a game state dictionary, with the 'dimensions', 'state', 'board' and
    'visible' fields adequately initialized.

    Parameters:
       nrows (int): Number of rows
       ncolumns (int): Number of columns
       mice (list): List of mouse locations as (row, column) tuples

    Returns:
       A game state dictionary

    >>> dump(new_game_2d(2, 4, [(0, 0), (1, 0), (1, 1)]))
    board:
        ['m', 3, 1, 0]
        ['m', 'm', 1, 0]
    dimensions: (2, 4)
    state: ongoing
    visible:
        [False, False, False, False]
        [False, False, False, False]
    """
    dimensions = (nrows, ncolumns)
    return new_game_nd(dimensions, mice)

def reveal_2d(game, row, col):
    """
    Reveal the cell at (row, col), and, in some cases, recursively reveal its
    neighboring squares.

    Update game['visible'] to reveal (row, col).  Then, if (row, col) has no
    adjacent mice (including diagonally), then recursively reveal its eight
    neighbors.  Return an integer indicating how many new squares were revealed
    in total, including neighbors, and neighbors of neighbors, and so on.

    The state of the game should be changed to 'lost' when at least one mouse
    is visible on the board, 'won' when all safe squares (squares that do not
    contain a mouse) and no mice are visible, and 'ongoing' otherwise.

    If the game is not ongoing, or if the given square has already been
    revealed, reveal_2d should not reveal any squares.

    Parameters:
       game (dict): Game state
       row (int): Where to start revealing cells (row)
       col (int): Where to start revealing cells (col)

    Returns:
       int: the number of new squares revealed

    >>> game = new_game_2d(2, 4, [(0,0), (1, 0), (1, 1)])
    >>> reveal_2d(game, 0, 3)
    4
    >>> dump(game)
    board:
        ['m', 3, 1, 0]
        ['m', 'm', 1, 0]
    dimensions: (2, 4)
    state: ongoing
    visible:
        [False, False, True, True]
        [False, False, True, True]
    >>> reveal_2d(game, 0, 1)
    1
    >>> dump(game)
    board:
        ['m', 3, 1, 0]
        ['m', 'm', 1, 0]
    dimensions: (2, 4)
    state: won
    visible:
        [False, True, True, True]
        [False, False, True, True]

    >>> game = new_game_2d(2, 4, [(0,0), (1, 0), (1, 1)])  # restart game
    >>> reveal_2d(game, 0, 3)
    4
    >>> reveal_2d(game, 0, 0)
    1
    >>> dump(game)
    board:
        ['m', 3, 1, 0]
        ['m', 'm', 1, 0]
    dimensions: (2, 4)
    state: lost
    visible:
        [True, False, True, True]
        [False, False, True, True]
    """
    coordinates = (row, col)
    return reveal_nd(game, coordinates)


def render_2d(game, all_visible=False):
    """
    Prepare a game for display.

    Returns a two-dimensional array (list of lists) of '_' (hidden squares),
    'm' (mice), ' ' (empty squares), or '1', '2', etc. (squares neighboring
    mice).  game['visible'] indicates which squares should be visible.  If
    all_visible is True (the default is False), game['visible'] is ignored and
    all cells are shown.

    Parameters:
       game (dict): Game state
       all_visible (bool): Whether to reveal all tiles or just the ones allowed
                    by game['visible']

    Returns:
       A 2D array (list of lists)

    >>> game = new_game_2d(2, 4, [(0,0), (1, 0), (1, 1)])
    >>> render_2d(game, False)
    [['_', '_', '_', '_'], ['_', '_', '_', '_']]
    >>> render_2d(game, True)
    [['m', '3', '1', ' '], ['m', 'm', '1', ' ']]
    >>> reveal_2d(game, 0, 3)
    4
    >>> render_2d(game, False)
    [['_', '_', '1', ' '], ['_', '_', '1', ' ']]
    """
    return render_nd(game, all_visible)


# N-D IMPLEMENTATION

def set_value(board, loc, value):
    """
    sets the item at loc in board to value, returns nothing
    """
    sub_board = board
    for i in loc[:-1]:
        sub_board = sub_board[i]
    sub_board[loc[-1]] = value

def get_value(board, loc):
    """
    gets the value of the item at loc in board and returns it
    """
    sub_board = board
    for i in loc[:-1]:
        sub_board = sub_board[i]
    return sub_board[loc[-1]]

def make_directions(dim):
    """
    make list containing alll direction change sin nth dimension
    """
    if dim == 0:
        return [()]     
    sub_directions = make_directions(dim-1)
    result = []
    for d_step in [-1,0,1]:
        for sub_d_tuple in sub_directions:
            result.append((d_step,)+sub_d_tuple)
    return list(result)

def new_game_nd(dimensions, mice):
    """
    Start a new game.

    Return a game state dictionary, with the 'dimensions', 'state', 'board' and
    'visible' fields adequately initialized.

    Parameters:
       dimensions (tuple): Dimensions of the board
       mice (list): mouse locations as a list of tuples, each an
                    N-dimensional coordinate

    Returns:
       A game state dictionary

    >>> g = new_game_nd((2, 4, 2), [(0, 0, 1), (1, 0, 0), (1, 1, 1)])
    >>> dump(g)
    board:
        [[3, 'm'], [3, 3], [1, 1], [0, 0]]
        [['m', 3], [3, 'm'], [1, 1], [0, 0]]
    dimensions: (2, 4, 2)
    state: ongoing
    visible:
        [[False, False], [False, False], [False, False], [False, False]]
        [[False, False], [False, False], [False, False], [False, False]]
    """
    n_dimension = len(dimensions)
    def make_board(current_dim, value):
        if current_dim == n_dimension-1:
            return [value] * dimensions[current_dim]
        dim_list = []
        for _ in range(dimensions[current_dim]):
            dim_list.append(make_board(current_dim+1, value))
        return dim_list
    board = make_board(0, 0)
    visible = make_board(0, False)
    bed = make_board(0, False)
    for mice_loc in mice:
        set_value(board, mice_loc, 'm')
    directions = make_directions(n_dimension)
    def set_mouse_neighbors(m_loc):
        for direction in directions:
            m_neighbor = []
            bound_check = True
            for i in range(n_dimension):
                neighbor_coord = m_loc[i]+direction[i]
                if not 0<=neighbor_coord<dimensions[i]:
                    bound_check = False
                    break
                m_neighbor.append(neighbor_coord)
            if not bound_check:
                continue
            if get_value(board, m_neighbor) != 'm':
                set_value(board, m_neighbor, get_value(board, m_neighbor)+1)
    for m_loc in mice:
        set_mouse_neighbors(m_loc)
    return {
        'board': board,
        'dimensions': dimensions,
        'state': 'ongoing',
        'visible': visible,
        'moves': 0,
        'mice': mice,
        'bed': bed
    }


def reveal_nd(game, coordinates):
    """
    Recursively reveal square at coords and neighboring squares.

    Update the visible to reveal square at the given coordinates; then
    recursively reveal its neighbors, as long as coords does not contain and is
    not adjacent to a mouse.  Return a number indicating how many squares were
    revealed.  No action should be taken (and 0 should be returned) if the
    incoming state of the game is not 'ongoing', or if the given square has
    already been revealed.

    The updated state is 'lost' when at least one mouse is visible on the
    board, 'won' when all safe squares (squares that do not contain a mouse)
    and no mice are visible, and 'ongoing' otherwise.

    Parameters:
       coordinates (tuple): Where to start revealing squares

    Returns:
       int: number of squares revealed

    >>> g = new_game_nd((2, 4, 2), [(0, 0, 1), (1, 0, 0), (1, 1, 1)])
    >>> reveal_nd(g, (0, 3, 0))
    8
    >>> dump(g)
    board:
        [[3, 'm'], [3, 3], [1, 1], [0, 0]]
        [['m', 3], [3, 'm'], [1, 1], [0, 0]]
    dimensions: (2, 4, 2)
    state: ongoing
    visible:
        [[False, False], [False, False], [True, True], [True, True]]
        [[False, False], [False, False], [True, True], [True, True]]
    >>> reveal_nd(g, (0, 0, 1))
    1
    >>> dump(g)
    board:
        [[3, 'm'], [3, 3], [1, 1], [0, 0]]
        [['m', 3], [3, 'm'], [1, 1], [0, 0]]
    dimensions: (2, 4, 2)
    state: lost
    visible:
        [[False, True], [False, False], [True, True], [True, True]]
        [[False, False], [False, False], [True, True], [True, True]]
    """
    if game['state'] != 'ongoing':
        return 0
    if coordinates in game["bed"]:
        return 0
    board = game['board']
    visible = game['visible']
    mice = game['mice']
    bed = game['bed']
    directions = make_directions(len(game['dimensions']))
    coord_gen = random_coordinates(game['dimensions'])
    if game['moves'] == 0:
        neighbor_locs = set()
        #check neighbors for mice
        for direction in directions:
            neighbor_coord = []
            bound_check = True
            for i,d_i in enumerate(direction):
                if not 0<=coordinates[i]+d_i<game['dimensions'][i]:
                    bound_check = False
                    break
                neighbor_coord.append(coordinates[i]+direction[i])
            if bound_check:
                neighbor_locs.add(tuple(neighbor_coord))
        mice_set = set(mice)-neighbor_locs
        while len(mice_set) < len(mice):
            new_loc = next(coord_gen)
            if new_loc not in neighbor_locs and new_loc not in mice_set:
                mice_set.add(new_loc)
        mice = list(mice_set)
        new_game = new_game_nd(game['dimensions'], mice)
        game['mice'] = new_game['mice']
        game['board'] = new_game['board']
        board = game['board']
    if get_value(board, coordinates) == 'm':
        game['state'] = 'lost'
        set_value(visible, coordinates, True)
        return 1
    directions = make_directions(len(game['dimensions']))
    num_revealed = 0
    def show_cell(coord):
        #recursively show the cells that should be revealed after
        #clicking the mouse at location coordinates
        nonlocal num_revealed
        for i,coord_i in enumerate(coord):
            if not 0<=coord_i<game['dimensions'][i]:
                return
        if get_value(visible, coord):
            return
        if get_value(bed, coord):
            return
        set_value(visible, coord, True)
        num_revealed+=1
        if get_value(board, coord) == 0:
            for direction in directions:
                new_coord = []
                for j,dir_j in enumerate(direction):
                    new_coord.append(coord[j]+dir_j)
                show_cell(new_coord)
    show_cell(coordinates)
    game['moves'] +=1
    num_cells = 1
    for dim in game['dimensions']:
        num_cells *= dim
    def count_num_instance(board, value):
        #count how many times an item in board equals value
        total = 0
        for sub_board in board:
            if isinstance(sub_board, list):
                total += count_num_instance(sub_board, value)
            elif sub_board == value:
                total += 1
        return total
    num_mice = len(mice)
    num_visible = count_num_instance(visible, True)
    if num_mice+num_visible == num_cells: #victory check
        game['state'] = "won"
    return num_revealed


def render_nd(game, all_visible=False):
    """
    Prepare the game for display.

    Returns an N-dimensional array (nested lists) of '_' (hidden squares), 'm'
    (mice), ' ' (empty squares), or '1', '2', etc. (squares neighboring mice).
    The game['visible'] array indicates which squares should be visible.  If
    all_visible is True (the default is False), the game['visible'] array is
    ignored and all cells are shown.

    Parameters:
       all_visible (bool): Whether to reveal all tiles or just the ones allowed
                           by game['visible']

    Returns:
       An n-dimensional array of strings (nested lists)

    >>> g = new_game_nd((2, 4, 2), [(0, 0, 1), (1, 0, 0), (1, 1, 1)])
    >>> reveal_nd(g, (0, 3, 0))
    8
    >>> render_nd(g, False)
    [[['_', '_'], ['_', '_'], ['1', '1'], [' ', ' ']],
     [['_', '_'], ['_', '_'], ['1', '1'], [' ', ' ']]]

    >>> render_nd(g, True)
    [[['3', 'm'], ['3', '3'], ['1', '1'], [' ', ' ']],
     [['m', '3'], ['3', 'm'], ['1', '1'], [' ', ' ']]]
    """
    bed = game['bed']
    board = game['board']
    visible = game['visible']
    def render_helper(sub_board, sub_visible, sub_bed):
        if not isinstance(sub_board, list):
            if all_visible or sub_visible: #eventually get to bool value
                if sub_board == 0:
                    return ' '
                elif sub_board == 'm':
                    return 'm'
                else:
                    return str(sub_board)
            else:
                return 'B' if (sub_bed and not all_visible) else '_'
        return [render_helper(sub_b, sub_v, sub_be) for sub_b, sub_v, sub_be in zip(sub_board, sub_visible, sub_bed)]
    return render_helper(board, visible, bed)

def random_coordinates(dimensions):
    """
    Given a tuple representing the dimensions of a game board, return an
    infinite generator that yields pseudo-random coordinates within the board.
    For a given tuple of dimensions, the output sequence will always be the
    same.
    """

    def prng(state):
        # see https://en.wikipedia.org/wiki/Lehmer_random_number_generator
        while True:
            yield (state := state * 48271 % 0x7FFFFFFF) / 0x7FFFFFFF

    prng_gen = prng(sum(dimensions) + 61016101)
    for _ in zip(range(1), prng_gen):
        pass
    while True:
        yield tuple(int(dim * val) for val, dim in zip(prng_gen, dimensions))

def toggle_bed_2d(game, row, col):
    """
    implementation of toggle_bed_2d function, works by calling 
    toggle_bed_nd
    """
    coords = (row, col)
    return toggle_bed_nd(game, coords)

def toggle_bed_nd(game, coordinates):
    """
    implementation of toggle_bed_nd function
    """
    if get_value(game['visible'], coordinates) or game['state']!='ongoing':
        return None
    if get_value(game['bed'], coordinates):
        set_value(game['bed'], coordinates, False)
        return False
    else:
        set_value(game['bed'], coordinates, True)
        return True


if __name__ == "__main__":
    # Test with doctests. Helpful to debug individual lab.py functions.
    _doctest_flags = doctest.NORMALIZE_WHITESPACE | doctest.ELLIPSIS
    doctest.testmod(optionflags=_doctest_flags)  # runs ALL doctests

    # Alternatively, can run the doctests JUST for specified function/methods,
    # e.g., for render_2d or any other function you might want.  To do so,
    # comment out the above line, and uncomment the below line of code.  This
    # may be useful as you write/debug individual doctests or functions.  Also,
    # the verbose flag can be set to True to see all test results, including
    # those that pass.
    #
    # doctest.run_docstring_examples(
    #    render_2d,
    #    globals(),
    #    optionflags=_doctest_flags,
    #    verbose=False
    # )