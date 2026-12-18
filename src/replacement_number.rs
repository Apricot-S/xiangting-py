// SPDX-FileCopyrightText: 2025 Apricot S.
// SPDX-License-Identifier: MIT
// This file is part of https://github.com/Apricot-S/xiangting-py

use ::xiangting::TileCounts;
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;

use crate::by_hand_type::ByHandType;
use crate::config::PlayerCount;

/// Calculates the replacement number (= xiàngtīng number + 1) for a given hand.
///
/// Args:
///     bingpai (list[int]): 兵牌: A hand excluding melds
///         (a.k.a. pure hand, 純手牌).
///     player_count (PlayerCount): The number of players.
///
/// Returns:
///     ByHandType[int]: The overall replacement number and the
///     replacement number for each hand type.
///
/// Raises:
///     ValueError: If the hand is invalid.
///
/// Examples:
///     >>> # 123m456p789s11222z
///     >>> hand = [
///     ...     1, 1, 1, 0, 0, 0, 0, 0, 0, # m
///     ...     0, 0, 0, 1, 1, 1, 0, 0, 0, # p
///     ...     0, 0, 0, 0, 0, 0, 1, 1, 1, # s
///     ...     2, 3, 0, 0, 0, 0, 0, # z
///     ... ]
///     >>> calculate_replacement_number(hand, PlayerCount.FOUR).overall
///     0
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
///     >>> calculate_replacement_number(hand, PlayerCount.FOUR).overall
///     2
///     >>> calculate_replacement_number(hand, PlayerCount.THREE).overall
///     3
///
#[pyfunction]
#[pyo3(signature = (bingpai, player_count))]
pub(crate) fn calculate_replacement_number(
    py: Python<'_>,
    bingpai: TileCounts,
    player_count: PlayerCount,
) -> PyResult<ByHandType> {
    let result = ::xiangting::calculate_replacement_number(&bingpai, player_count.into())
        .map_err(|err| PyValueError::new_err(err.to_string()))?;
    ByHandType::from_rust(py, result)
}
