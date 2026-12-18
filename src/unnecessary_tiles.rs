// SPDX-FileCopyrightText: 2025 Apricot S.
// SPDX-License-Identifier: MIT
// This file is part of https://github.com/Apricot-S/xiangting-py

use ::xiangting::TileCounts;
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;

use crate::by_hand_type::ByHandType;
use crate::config::PlayerCount;

/// Calculates the replacement number (= xiàngtīng number + 1) and unnecessary tiles for a given hand.
///
/// Args:
///     bingpai (list[int]): 兵牌: A hand excluding melds
///         (a.k.a. pure hand, 純手牌).
///     player_count (PlayerCount): The number of players.
///
/// Returns:
///     ByHandType[tuple[int, int]]: The overall value and the value
///     for each hand type. Each value is a pair of the replacement
///     number and a bit flag set representing unnecessary tiles.
///
/// Raises:
///     ValueError: If the hand is invalid.
///
/// Examples:
///     >>> # 199m146779p12s246z
///     >>> hand = [
///     ...     1, 0, 0, 0, 0, 0, 0, 0, 2, # m
///     ...     1, 0, 0, 1, 0, 1, 2, 0, 1, # p
///     ...     1, 1, 0, 0, 0, 0, 0, 0, 0, # s
///     ...     0, 1, 0, 1, 0, 1, 0, # z
///     ... ]
///     >>> rn, ut = calculate_unnecessary_tiles(hand, PlayerCount.FOUR).overall
///     >>> rn
///     5
///     >>> # 1m14679p12s246z
///     >>> ut == 0b0101010_000000011_101101001_000000001
///     True
///
///     In three-player mahjong, the tiles from 2m (二萬) to 8m (八萬) are not used.
///
///     >>> # 1111m111122233z
///     >>> hand = [
///     ...     4, 0, 0, 0, 0, 0, 0, 0, 0, # m
///     ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # p
///     ...     0, 0, 0, 0, 0, 0, 0, 0, 0, # s
///     ...     4, 3, 2, 0, 0, 0, 0, # z
///     ... ]
///     >>> rn_4p, ut_4p = calculate_unnecessary_tiles(hand, PlayerCount.FOUR).overall
///     >>> rn_4p
///     2
///     >>> # 1z
///     >>> ut_4p == 0b0000001_000000000_000000000_000000000
///     True
///     >>> rn_3p, ut_3p = calculate_unnecessary_tiles(hand, PlayerCount.THREE).overall
///     >>> rn_3p
///     3
///     >>> # 1m1z
///     >>> ut_3p == 0b0000001_000000000_000000000_000000001
///     True
///
#[pyfunction]
#[pyo3(signature = (bingpai, player_count))]
pub(crate) fn calculate_unnecessary_tiles(
    py: Python<'_>,
    bingpai: TileCounts,
    player_count: PlayerCount,
) -> PyResult<ByHandType> {
    let result = ::xiangting::calculate_unnecessary_tiles(&bingpai, player_count.into())
        .map_err(|err| PyValueError::new_err(err.to_string()))?;
    ByHandType::from_rust(py, result)
}
