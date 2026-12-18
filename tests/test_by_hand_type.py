# SPDX-FileCopyrightText: 2026 Apricot S.
# SPDX-License-Identifier: MIT
# This file is part of https://github.com/Apricot-S/xiangting-py

from xiangting import ByHandType


def test_replacement_numbers() -> None:
    result = ByHandType[int](overall=1, standard=2, qiduizi=1, shisanyao=12)
    assert result.overall == 1
    assert result.standard == 2
    assert result.qiduizi == 1
    assert result.shisanyao == 12


def test_standard_only_tiles() -> None:
    result = ByHandType[tuple[int, int]]((1, 3), (1, 3), None, None)
    assert result.overall == (1, 3)
    assert result.standard == (1, 3)
    assert result.qiduizi is None
    assert result.shisanyao is None
