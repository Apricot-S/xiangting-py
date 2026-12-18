# SPDX-FileCopyrightText: 2024 Apricot S.
# SPDX-License-Identifier: MIT
# This file is part of https://github.com/Apricot-S/xiangting-py

"""Python bindings for `xiangting <https://crates.io/crates/xiangting>`_.

See also `xiangting <https://crates.io/crates/xiangting>`_ for
more information.

The hand is represented as an array of ``list[int]``, where each
element represents the count of a specific tile. The correspondence
between the index and the tile is shown in the table below.

+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Index | 0   | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   |
+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Tile  | 1m  | 2m  | 3m  | 4m  | 5m  | 6m  | 7m  | 8m  | 9m  |
+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+

+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Index | 9   | 10  | 11  | 12  | 13  | 14  | 15  | 16  | 17  |
+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Tile  | 1p  | 2p  | 3p  | 4p  | 5p  | 6p  | 7p  | 8p  | 9p  |
+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+

+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Index | 18  | 19  | 20  | 21  | 22  | 23  | 24  | 25  | 26  |
+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+
| Tile  | 1s  | 2s  | 3s  | 4s  | 5s  | 6s  | 7s  | 8s  | 9s  |
+-------+-----+-----+-----+-----+-----+-----+-----+-----+-----+

+-------+-----------+------------+-----------+------------+------------+------------+----------+
| Index | 27        | 28         | 29        | 30         | 31         | 32         | 33       |
+-------+-----------+------------+-----------+------------+------------+------------+----------+
| Tile  | East (1z) | South (2z) | West (3z) | North (4z) | White (5z) | Green (6z) | Red (7z) |
+-------+-----------+------------+-----------+------------+------------+------------+----------+

Example:
    >>> # 123m456p789s11222z
    >>> hand = [
    ...     1, 1, 1, 0, 0, 0, 0, 0, 0, # m
    ...     0, 0, 0, 1, 1, 1, 0, 0, 0, # p
    ...     0, 0, 0, 0, 0, 0, 1, 1, 1, # s
    ...     2, 3, 0, 0, 0, 0, 0, # z
    ... ]
    >>> calculate_replacement_number(hand, PlayerCount.FOUR).overall
    0
"""

from typing import Generic, TypeVar

_T = TypeVar("_T")

class ByHandType(Generic[_T]):
    """Overall and per-hand-type values for a single hand.

    Each value is a replacement number or a pair of a replacement number
    and tile flags.

    Attributes:
        overall (T): Minimum replacement number and, when present, the
            union of tile flags for all hand types that attain that minimum.
        standard (T): Value for a standard hand.
        qiduizi (T | None): 七対子: Value for seven pairs, or ``None`` for
            fewer than 13 concealed tiles.
        shisanyao (T | None): 十三幺 (国士無双): Value for thirteen orphans,
            or ``None`` for fewer than 13 concealed tiles.
    """

    def __init__(
        self,
        overall: _T,
        standard: _T,
        qiduizi: _T | None,
        shisanyao: _T | None,
    ) -> None: ...
    @property
    def overall(self) -> _T: ...
    @property
    def standard(self) -> _T: ...
    @property
    def qiduizi(self) -> _T | None: ...
    @property
    def shisanyao(self) -> _T | None: ...

def to_array(tile_flags: int) -> list[bool]:
    """Converts the bit flag set into a boolean array.

    Args:
        tile_flags (int): Bitmask representing the set of tiles.
            Each bit corresponds to a tile index (0-33).
            The least significant bit (bit 0) represents 1m,
            bit 1 represents 2m, …, and bit 33 represents Red (7z).

    Returns:
        list[bool]: A boolean array of length 34, where ``True`` means
        the tile is present.

    Raises:
        OverflowError: If ``tile_flags`` is greater than ``2**64 - 1``.

    Examples:
        >>> # 1m456p789s12z
        >>> flags = 0b0000011_111000000_000111000_000000001
        >>> arr = to_array(flags)
        >>> len(arr)
        34
        >>> arr[0]  # 1m
        True
        >>> arr[12] # 4p
        True
        >>> arr[28] # 2z (South)
        True
        >>> arr[4]  # 5m not in the set
        False
    """

class PlayerCount:
    """The number of players.

    Attributes:
        FOUR: Four-player mahjong (the standard rules).
        THREE: Three-player mahjong.

            - Tiles from 2m (二萬) to 8m (八萬) are not used.
    """

    FOUR: PlayerCount
    THREE: PlayerCount

def calculate_replacement_number(
    bingpai: list[int],
    player_count: PlayerCount,
) -> ByHandType[int]:
    """Calculates the replacement number (= xiàngtīng number + 1) for a given hand.

    Args:
        bingpai (list[int]): 兵牌: A hand excluding melds
            (a.k.a. pure hand, 純手牌).
        player_count (PlayerCount): The number of players.

    Returns:
        ByHandType[int]: The overall replacement number and the
        replacement number for each hand type.

    Raises:
        ValueError: If the hand is invalid.

    Examples:
        >>> # 123m456p789s11222z
        >>> hand = [
        ...     1, 1, 1, 0, 0, 0, 0, 0, 0, # m
        ...     0, 0, 0, 1, 1, 1, 0, 0, 0, # p
        ...     0, 0, 0, 0, 0, 0, 1, 1, 1, # s
        ...     2, 3, 0, 0, 0, 0, 0, # z
        ... ]
        >>> calculate_replacement_number(hand, PlayerCount.FOUR).overall
        0

        In three-player mahjong, the tiles from 2m (二萬) to 8m (八萬) are not used.

        >>> # 1111m111122233z
        >>> hand = [
        ...     4, 0, 0, 0, 0, 0, 0, 0, 0, # m
        ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # p
        ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # s
        ...     4, 3, 2, 0, 0, 0, 0, # z
        ... ]
        >>> calculate_replacement_number(hand, PlayerCount.FOUR).overall
        2
        >>> calculate_replacement_number(hand, PlayerCount.THREE).overall
        3
    """

def calculate_necessary_tiles(
    bingpai: list[int],
    player_count: PlayerCount,
) -> ByHandType[tuple[int, int]]:
    """Calculates the replacement number (= xiàngtīng number + 1) and necessary tiles for a given hand.

    Args:
        bingpai (list[int]): 兵牌: A hand excluding melds
            (a.k.a. pure hand, 純手牌).
        player_count (PlayerCount): The number of players.

    Returns:
        ByHandType[tuple[int, int]]: The overall value and the value
        for each hand type. Each value is a pair of the replacement
        number and a bit flag set representing necessary tiles.

    Raises:
        ValueError: If the hand is invalid.

    Examples:
        >>> # 199m146779p12s246z
        >>> hand = [
        ...     1, 0, 0, 0, 0, 0, 0, 0, 2, # m
        ...     1, 0, 0, 1, 0, 1, 2, 0, 1, # p
        ...     1, 1, 0, 0, 0, 0, 0, 0, 0, # s
        ...     0, 1, 0, 1, 0, 1, 0, # z
        ... ]
        >>> rn, nt = calculate_necessary_tiles(hand, PlayerCount.FOUR).overall
        >>> rn
        5
        >>> # 1239m123456789p1239s1234567z
        >>> nt == 0b1111111_100000111_111111111_100000111
        True

        In three-player mahjong, the tiles from 2m (二萬) to 8m (八萬) are not used.

        >>> # 1111m111122233z
        >>> hand = [
        ...     4, 0, 0, 0, 0, 0, 0, 0, 0, # m
        ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # p
        ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # s
        ...     4, 3, 2, 0, 0, 0, 0, # z
        ... ]
        >>> rn_4p, nt_4p = calculate_necessary_tiles(hand, PlayerCount.FOUR).overall
        >>> rn_4p
        2
        >>> # 23m
        >>> nt_4p == 0b0000000_000000000_000000000_000000110
        True
        >>> rn_3p, nt_3p = calculate_necessary_tiles(hand, PlayerCount.THREE).overall
        >>> rn_3p
        3
        >>> # 9m123456789p123456789s34567z
        >>> nt_3p == 0b1111100_111111111_111111111_100000000
        True
    """

def calculate_unnecessary_tiles(
    bingpai: list[int],
    player_count: PlayerCount,
) -> ByHandType[tuple[int, int]]:
    """Calculates the replacement number (= xiàngtīng number + 1) and unnecessary tiles for a given hand.

    Args:
        bingpai (list[int]): 兵牌: A hand excluding melds
            (a.k.a. pure hand, 純手牌).
        player_count (PlayerCount): The number of players.

    Returns:
        ByHandType[tuple[int, int]]: The overall value and the value
        for each hand type. Each value is a pair of the replacement
        number and a bit flag set representing unnecessary tiles.

    Raises:
        ValueError: If the hand is invalid.

    Examples:
        >>> # 199m146779p12s246z
        >>> hand = [
        ...     1, 0, 0, 0, 0, 0, 0, 0, 2, # m
        ...     1, 0, 0, 1, 0, 1, 2, 0, 1, # p
        ...     1, 1, 0, 0, 0, 0, 0, 0, 0, # s
        ...     0, 1, 0, 1, 0, 1, 0, # z
        ... ]
        >>> rn, ut = calculate_unnecessary_tiles(hand, PlayerCount.FOUR).overall
        >>> rn
        5
        >>> # 1m14679p12s246z
        >>> ut == 0b0101010_000000011_101101001_000000001
        True

        In three-player mahjong, the tiles from 2m (二萬) to 8m (八萬) are not used.

        >>> # 1111m111122233z
        >>> hand = [
        ...     4, 0, 0, 0, 0, 0, 0, 0, 0, # m
        ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # p
        ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # s
        ...     4, 3, 2, 0, 0, 0, 0, # z
        ... ]
        >>> rn_4p, ut_4p = calculate_unnecessary_tiles(hand, PlayerCount.FOUR).overall
        >>> rn_4p
        2
        >>> # 1z
        >>> ut_4p == 0b0000001_000000000_000000000_000000000
        True
        >>> rn_3p, ut_3p = calculate_unnecessary_tiles(hand, PlayerCount.THREE).overall
        >>> rn_3p
        3
        >>> # 1m1z
        >>> ut_3p == 0b0000001_000000000_000000000_000000001
        True
    """
