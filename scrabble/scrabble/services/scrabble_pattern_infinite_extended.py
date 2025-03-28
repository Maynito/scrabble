from typing import List


def get_scrabble_board(N: int) -> List[List[str]]:
    """
    Generate a Scrabble board of size N x N with special multiplier squares.

    The board is constructed by first creating a quarter-board, then applying
    symmetry operations to create the full board.

    :param N: Board dimension (must be an odd integer >= 1)
    :return: Complete Scrabble board with multiplier squares
    :raises AssertionError: If N is not an odd integer >= 1
    """
    assert isinstance(N, int), "N must be an integer"
    assert N % 2 == 1 and N >= 1, "N must be an odd integer >= 1"

    original_N = N
    N = N // 2 + 1  # Quarter board size calculation

    quarter_board = _initialize_main_diagonal(N)
    empty_quarter = [["--" for _ in range(N)] for _ in range(N)]
    _add_letter_multipliers(empty_quarter, N)
    print_board(empty_quarter)
    _add_word_multipliers(quarter_board, N)

    half_board = _mirror_vertical(quarter_board)
    full_board = _mirror_horizontal(half_board)

    assert len(full_board) == original_N, "Final board dimension mismatch"
    return full_board


def _initialize_main_diagonal(N: int) -> List[List[str]]:
    """
    Create the initial quarter-board with main diagonal multipliers.

    :param N: Quarter-board dimension
    :return: Initialized quarter-board
    :raises AssertionError: If N is not a positive integer


    7W -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    -- 5W -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    -- -- 5W -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    -- -- -- 6W -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    -- -- -- -- 4W -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    -- -- -- -- -- 4W -- -- -- -- -- -- -- -- -- -- -- -- -- --
    -- -- -- -- -- -- 5W -- -- -- -- -- -- -- -- -- -- -- -- --
    -- -- -- -- -- -- -- 3W -- -- -- -- -- -- -- -- -- -- -- --
    -- -- -- -- -- -- -- -- 3W -- -- -- -- -- -- -- -- -- -- --
    -- -- -- -- -- -- -- -- -- 4W -- -- -- -- -- -- -- -- -- --
    -- -- -- -- -- -- -- -- -- -- 2W -- -- -- -- -- -- -- -- --
    -- -- -- -- -- -- -- -- -- -- -- 2W -- -- -- -- -- -- -- --
    -- -- -- -- -- -- -- -- -- -- -- -- 3W -- -- -- -- -- -- --
    -- -- -- -- -- -- -- -- -- -- -- -- -- 2W -- -- -- -- -- --
    -- -- -- -- -- -- -- -- -- -- -- -- -- -- 2W -- -- -- -- --
    -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 2W -- -- -- --
    -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 2W -- -- --
    -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 3L -- --
    -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 2L --
    -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 2W

    """
    assert isinstance(N, int) and N > 0, "N must be a positive integer"

    board = [["--" for _ in range(N)] for _ in range(N)]
    coef = 1

    for i in range(N):
        x = y = N - 1 - i  # Diagonal coordinates

        if i == 0:
            board[y][x] = "2W"
        elif i == 1:
            board[y][x] = "2L"
        elif i == 2:
            board[y][x] = "3L"
        elif i < 7:
            board[y][x] = "2W"
        else:
            k = (i - 7) % 3
            if k == 0:
                coef += 2
            elif k == 1:
                coef -= 1

            board[y][x] = f"{coef}W"

    return board


def _add_letter_multipliers(quarter_board: List[List[str]], N: int) -> None:
    """
    Add letter multiplier (L) diagonals to the quarter-board.

    :param quarter_board: Quarter-board to modify
    :param N: Quarter-board dimension
    :raises AssertionError: For invalid input types or dimensions

    -- -- -- 5L -- -- -- -- -- 4L -- -- -- -- -- -- 4L -- -- --
    -- -- -- -- 4L -- -- -- -- -- 3L -- -- -- -- -- -- 4L -- --
    -- -- -- -- -- 5L -- -- -- -- -- 4L -- -- -- -- -- -- 3L --
    5L -- -- -- -- -- 6L -- -- -- -- -- 5L -- -- -- -- -- -- 3L
    -- 4L -- -- -- -- -- 4L -- -- -- -- -- 3L -- -- -- -- -- --
    -- -- 5L -- -- -- -- -- 3L -- -- -- -- -- -- 4L -- -- -- --
    -- -- -- 6L -- -- -- -- -- 4L -- -- -- -- -- -- 3L -- -- --
    -- -- -- -- 4L -- -- -- -- -- 5L -- -- -- -- -- -- 3L -- --
    -- -- -- -- -- 3L -- -- -- -- -- 3L -- -- -- -- -- -- 2L --
    4L -- -- -- -- -- 4L -- -- -- -- -- 2L -- -- -- -- -- -- 2L
    -- 3L -- -- -- -- -- 5L -- -- -- -- -- 3L -- -- -- -- -- --
    -- -- 4L -- -- -- -- -- 3L -- -- -- -- -- 4L -- -- -- -- --
    -- -- -- 5L -- -- -- -- -- 2L -- -- -- -- -- 2L -- -- -- --
    -- -- -- -- 3L -- -- -- -- -- 3L -- -- -- -- -- -- 3L -- --
    -- -- -- -- -- -- -- -- -- -- -- 4L -- -- -- -- -- -- 2L --
    -- -- -- -- -- 4L -- -- -- -- -- -- 2L -- -- -- -- -- -- 2L
    4L -- -- -- -- -- 3L -- -- -- -- -- -- -- -- -- -- -- -- --
    -- 4L -- -- -- -- -- 3L -- -- -- -- -- 3L -- -- -- -- -- --
    -- -- 3L -- -- -- -- -- 2L -- -- -- -- -- 2L -- -- -- -- --
    -- -- -- 3L -- -- -- -- -- 2L -- -- -- -- -- 2L -- -- -- --
    """
    assert isinstance(quarter_board, list) and all(isinstance(row, list) for row in quarter_board), \
        "quarter_board must be a 2D list"
    assert len(quarter_board) == N and all(len(row) == N for row in quarter_board), \
        "Invalid quarter_board dimensions"
    assert isinstance(N, int) and N > 0, "N must be a positive integer"

    num_diagonals = (N + 2) // 6

    def _get_first_diag_coord(i: int) -> int:
        return N - (4 + i * 6) - 1

    def _get_first_diag_size(i: int) -> int:
        return 3 + 2 * i

    def _get_starting_coefficient(i: int) -> int:
        return 2 + i // 2

    def _draw_diagonal(x: int, y: int, start_coef: int, size: int, is_bottom: bool) -> None:
        dx = dy = -1  # Diagonal direction (up-left)
        count = 0
        current_coef = start_coef

        # Finite diagonal segment
        while _is_inside_board(x, y, quarter_board) and count < size:
            quarter_board[y][x] = f"{current_coef}L"
            x += dx
            y += dy
            count += 1
            current_coef = start_coef + count // 2

        # Infinite diagonal continuation
        y += -1 if is_bottom else 0
        x += 0 if is_bottom else -1
        count = 0
        current_coef -= 2

        while _is_inside_board(x, y, quarter_board):
            match count % 4:
                case 0: current_coef += 1
                case 1: current_coef += 2
                case _: current_coef -= 1

            quarter_board[y][x] = f"{current_coef}L"
            x += dx
            y += dy
            count += 1

    for i in range(num_diagonals):
        coord = _get_first_diag_coord(i)
        size = _get_first_diag_size(i)
        start_coef = _get_starting_coefficient(i)
        _draw_diagonal(coord, N-1, start_coef, size, True)
        _draw_diagonal(N-1, coord, start_coef, size, False)


def _add_word_multipliers(quarter_board: List[List[str]], N: int) -> None:
    """
    Add word multiplier (W) diagonals to the quarter-board.

    :param quarter_board: Quarter-board to modify
    :param N: Quarter-board dimension
    :raises AssertionError: For invalid input types or dimensions

    -- -- -- -- -- -- -- 6W -- -- -- -- -- 3W -- -- -- -- -- 4W
    -- -- -- -- -- -- -- -- 5W -- -- -- -- -- 3W -- -- -- -- --
    -- -- -- -- -- -- -- -- -- 4W -- -- -- -- -- 4W -- -- -- --
    -- -- -- -- -- -- -- -- -- -- 4W -- -- -- -- -- 3W -- -- --
    -- -- -- -- -- -- -- -- -- -- -- 5W -- -- -- -- -- 2W -- --
    -- -- -- -- -- -- -- -- -- -- -- -- 4W -- -- -- -- -- 2W --
    -- -- -- -- -- -- -- -- -- -- -- -- -- 3W -- -- -- -- -- 3W
    6W -- -- -- -- -- -- -- -- -- -- -- -- -- 3W -- -- -- -- --
    -- 5W -- -- -- -- -- -- -- -- -- -- -- -- -- 4W -- -- -- --
    -- -- 4W -- -- -- -- -- -- -- -- -- -- -- -- -- 3W -- -- --
    -- -- -- 4W -- -- -- -- -- -- -- -- -- -- -- -- -- 2W -- --
    -- -- -- -- 5W -- -- -- -- -- -- -- -- -- -- -- -- -- 2W --
    -- -- -- -- -- 4W -- -- -- -- -- -- -- -- -- -- -- -- -- 3W
    3W -- -- -- -- -- 3W -- -- -- -- -- -- -- -- -- -- -- -- --
    -- 3W -- -- -- -- -- 3W -- -- -- -- -- -- -- -- -- -- -- --
    -- -- 4W -- -- -- -- -- 4W -- -- -- -- -- -- -- -- -- -- --
    -- -- -- 3W -- -- -- -- -- 3W -- -- -- -- -- -- -- -- -- --
    -- -- -- -- 2W -- -- -- -- -- 2W -- -- -- -- -- -- -- -- --
    -- -- -- -- -- 2W -- -- -- -- -- 2W -- -- -- -- -- -- -- --
    4W -- -- -- -- -- 3W -- -- -- -- -- 3W -- -- -- -- -- -- --
    """
    assert isinstance(quarter_board, list) and all(isinstance(row, list) for row in quarter_board), \
        "quarter_board must be a 2D list"
    assert len(quarter_board) == N and all(len(row) == N for row in quarter_board), \
        "Invalid quarter_board dimensions"
    assert isinstance(N, int) and N > 0, "N must be a positive integer"

    num_diagonals = (N - 1) // 6

    def _get_first_diag_coord(i: int) -> int:
        return N - (7 + i * 6) - 1

    def _get_starting_coefficient(i: int) -> int:
        return 3 + i // 2

    def _draw_diagonal(x: int, y: int, start_coef: int) -> None:
        dx = dy = -1  # Diagonal direction (up-left)
        count = 0
        current_coef = start_coef - 1

        while _is_inside_board(x, y, quarter_board):
            match count % 4:
                case 0: current_coef += 1
                case 1: current_coef -= 1
                case 2: pass  # No change
                case 3: current_coef += 1

            quarter_board[y][x] = f"{current_coef}W"
            x += dx
            y += dy
            count += 1

    for i in range(num_diagonals):
        coord = _get_first_diag_coord(i)
        start_coef = _get_starting_coefficient(i)
        _draw_diagonal(coord, N-1, start_coef)
        _draw_diagonal(N-1, coord, start_coef)


def _is_inside_board(x: int, y: int, board: List[List[str]]) -> bool:
    """
    Check if coordinates are within board boundaries.

    :param x: Column index
    :param y: Row index
    :param board: Board to check
    :return: True if coordinates are valid
    :raises AssertionError: For invalid input types
    """
    assert isinstance(x, int), "x must be an integer"
    assert isinstance(y, int), "y must be an integer"
    assert isinstance(board, list) and all(isinstance(row, list) for row in board), \
        "board must be a 2D list"

    if not board or not board[0]:
        return False
    return 0 <= x < len(board[0]) and 0 <= y < len(board)


def _mirror_vertical(table: List[List[str]]) -> List[List[str]]:
    """
    Create vertical mirror image of the board.

    :param table: Half-board to mirror
    :return: Vertically mirrored board
    :raises AssertionError: For invalid input format
    """
    assert isinstance(table, list) and all(isinstance(row, list) for row in table), \
        "table must be a 2D list"
    assert len(table) > 0, "table cannot be empty"
    width = len(table[0])
    assert all(len(row) == width for row in table), "All rows must have equal length"

    return [row + row[-2::-1] for row in table]


def _mirror_horizontal(table: List[List[str]]) -> List[List[str]]:
    """
    Create horizontal mirror image of the board.

    :param table: Half-board to mirror
    :return: Horizontally mirrored board
    :raises AssertionError: For invalid input format
    """
    assert isinstance(table, list) and all(isinstance(row, list) for row in table), \
        "table must be a 2D list"
    assert len(table) > 0, "table cannot be empty"
    width = len(table[0])
    assert all(len(row) == width for row in table), "All rows must have equal length"

    return table + table[-2::-1]


def print_board(board: List[List[str]]) -> None:
    """
    Print the board to console with formatted output.

    :param board: Board to display
    """
    for row in board:
        print(" ".join(f"{cell:2}" for cell in row))
    print()


if __name__ == "__main__":
    # Example usage
    N = 39  # Size of the board
    scrabble_board = get_scrabble_board(N)
    print_board(scrabble_board)