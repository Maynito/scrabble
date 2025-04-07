from scrabble.Model.Tile import Tile
from scrabble.Model.Letter import Letter


class Board:
    """This class represents the game board. It contains all the tiles for place the letters.

    :param width: The width of the board, must be greater than 0
    :type width: int
    :param height: The height of the board, must be greater than 0
    :type height: int
    """

    def __init__(self, width: int, height: int):
        """Constructor method"""
        assert isinstance(width, int) and isinstance(
            height, int), "width and height must be integers"
        assert width > 0, "The width must be greater than 0"
        assert height > 0, "The height must be greater than 0"
        self._width = width
        self._height = height
        self._tiles: list[list[Tile | None]] = [
            [None for _ in range(width)] for _ in range(height)]

    def is_init(self) -> bool:
        """This method checks if the board is initialized.

        :return: True if the board is initialized, False otherwise
        :rtype: bool
        """
        for row in self._tiles:
            for tile in row:
                if tile is None:
                    return False
        return True

    def is_blank(self):
        """This method checks if the board is blank.

        Board must be initialized before calling this method.

        :return: True if the board is blank, False otherwise
        :rtype: bool"""

        assert self.is_init(), "Board must be initialized before calling this method"

        for row in self._tiles:
            for tile in row:
                if tile.get_letter() is not None:
                    return False
        return True

    def is_valid_coordinate(self, x: int, y: int):
        return 0 <= x < self.get_width() and 0 <= y < self.get_height()

    def set_tile(self, x: int, y: int, tile: Tile) -> None:
        """This method sets the tile at the given position.

        :param x: The x position of the tile, must be in the range [0, width[
        :type x: int
        :param y: The y position of the tile, must be in the range [0, height[
        :type y: int
        :param tile: The tile to set
        :type tile: Tile
        :return: None
        """
        assert isinstance(x, int) and isinstance(
            y, int), "x and y must be integers"
        assert isinstance(tile, Tile), "tile must be a Tile object"
        self._tiles[y][x] = tile

    def fill_tile(self, x: int, y: int, letter: Letter | None) -> None:
        """This method fills the tile at the given position with the given letter.

        :param x: The x position of the tile, must be in the range [0, width[
        :type x: int
        :param y: The y position of the tile, must be in the range [0, height[
        :type y: int
        :param letter: The letter to set or None to empty the tile
        :type letter: Letter | None
        :return: None
        """
        assert isinstance(x, int) and isinstance(
            y, int), "x and y must be integers"
        assert isinstance(letter, Letter) or (
            letter is None), "letter must be a Letter object or None"
        self._tiles[y][x].set_letter(letter)

    def get_width(self) -> int:
        """This method returns the width of the board.

        :return: The width of the board
        :rtype: int
        """
        return self._width

    def get_height(self) -> int:
        """This method returns the height of the board.

        :return: The height of the board
        :rtype: int
        """
        return self._height

    def get_tile(self, x: int, y: int) -> Tile | None:
        """This method returns the tile at the given position.

        :param x: The x position of the tile, must be in the range [0, width[
        :type x: int
        :param y: The y position of the tile, must be in the range [0, height[
        :type y: int
        :return: The tile at the given position, or None if the position is empty
        :rtype: Tile
        """
        assert isinstance(x, int) and isinstance(
            y, int), "x and y must be integers"
        return self._tiles[y][x]

    def __str__(self):
        msg = "Board(" + str(self._width) + ", " + str(self._height) + "\n"
        for row in self._tiles:
            for tile in row:
                if tile is None:
                    msg += "  None"
                else:
                    msg += "  " + str(tile)
            msg += "\n"
        return msg + ")"

    def __eq__(self, other):
        if isinstance(other, Board):
            same_tiles = True
            for i in range(self._height):
                for j in range(self._width):
                    if self._tiles[i][j] != other.get_tile(j, i):
                        same_tiles = False
                        break

            return self._width == other.get_width() and self._height == other.get_height() and same_tiles
        return False

    def __ne__(self, other):
        return not self.__eq__(other)
