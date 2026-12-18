# SPDX-FileCopyrightText: 2024 Apricot S.
# SPDX-License-Identifier: MIT
# This file is part of https://github.com/Apricot-S/xiangting-py

from mahjong.tile import TilesConverter

from xiangting import (
    ByHandType,
    PlayerCount,
    calculate_necessary_tiles,
    calculate_replacement_number,
    calculate_unnecessary_tiles,
)


def test_replacement_numbers_by_hand_type() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("1122334455667p")
    result = calculate_replacement_number(bingpai, PlayerCount.FOUR)
    assert isinstance(result, ByHandType)
    assert result.overall == 1
    assert result.standard == 1
    assert result.qiduizi == 1
    assert result.shisanyao == 12


def test_necessary_tiles_by_hand_type() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("1122334455667p")
    result = calculate_necessary_tiles(bingpai, PlayerCount.FOUR)
    assert isinstance(result, ByHandType)
    assert result.overall == result.standard
    assert result.standard == (1, 0b001001001 << 9)  # 147p
    assert result.qiduizi == (1, 1 << 15)  # 7p
    assert result.shisanyao == (12, 0b1111111_100000001_100000000_100000001)


def test_unnecessary_tiles_by_hand_type() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("11223344556678p")
    result = calculate_unnecessary_tiles(bingpai, PlayerCount.THREE)
    assert isinstance(result, ByHandType)
    assert result.standard[0] == 1
    assert result.qiduizi == (1, 0b011000000 << 9)  # 78p
    assert result.shisanyao == (12, 0b011111110 << 9)  # 2345678p
    assert result.overall == (1, result.standard[1] | result.qiduizi[1])


def test_short_hand_only_has_standard_values() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("123p456s1122z")
    for result in (
        calculate_replacement_number(bingpai, PlayerCount.FOUR),
        calculate_necessary_tiles(bingpai, PlayerCount.FOUR),
        calculate_unnecessary_tiles(bingpai, PlayerCount.FOUR),
    ):
        assert result.overall == result.standard
        assert result.qiduizi is None
        assert result.shisanyao is None


def test_calculate_replacement_number_standard_tenpai() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("123m456p789s1122z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 1


def test_calculate_replacement_number_qiduizi_tenpai() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("1188m288p55s1177z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 1


def test_calculate_replacement_number_shisanyao_tenpai() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("19m19p19s1234567z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 1


# Source: https://zenn.dev/tomohxx/articles/aecace4e3a3bc1


def test_calculate_replacement_number_lack_isolated_tile_13_4333() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("1111222333444z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 2


def test_calculate_replacement_number_lack_isolated_tile_13_4432i() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("11m11112222333z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 3


def test_calculate_replacement_number_lack_isolated_tile_13_4432ii() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("23m11112222333z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 3


def test_calculate_replacement_number_lack_isolated_tile_13_4441() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("1111222233334z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 4


def test_calculate_replacement_number_lack_isolated_tile_14_4433() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("11112222333444z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 2


def test_calculate_replacement_number_lack_isolated_tile_14_4442i() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("11m111122223333z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 3


def test_calculate_replacement_number_lack_isolated_tile_14_4442ii() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("23m111122223333z")
    assert calculate_replacement_number(bingpai, PlayerCount.FOUR).overall == 3


def test_calculate_replacement_number_3_player_standard_tenpai() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("111m456p789s1122z")
    assert (
        calculate_replacement_number(bingpai, PlayerCount.THREE).overall == 1
    )


def test_calculate_replacement_number_3_player_qiduizi_tenpai() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("1199m288p55s1177z")
    assert (
        calculate_replacement_number(bingpai, PlayerCount.THREE).overall == 1
    )


def test_calculate_replacement_number_3_player_shisanyao_tenpai() -> None:
    bingpai = TilesConverter.one_line_string_to_34_array("19m19p19s1234567z")
    assert (
        calculate_replacement_number(bingpai, PlayerCount.THREE).overall == 1
    )
