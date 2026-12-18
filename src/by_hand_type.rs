// SPDX-FileCopyrightText: 2026 Apricot S.
// SPDX-License-Identifier: MIT
// This file is part of https://github.com/Apricot-S/xiangting-py

use pyo3::IntoPyObjectExt;
use pyo3::prelude::*;

/// Overall and per-hand-type values for a single hand.
///
/// Each value is a replacement number or a pair of a replacement number
/// and tile flags.
///
/// Attributes:
///     overall (T): Minimum replacement number and, when present, the
///         union of tile flags for all hand types that attain that minimum.
///     standard (T): Value for a standard hand.
///     qiduizi (T | None): 七対子: Value for seven pairs, or ``None`` for
///         fewer than 13 concealed tiles.
///     shisanyao (T | None): 十三幺 (国士無双): Value for thirteen orphans,
///         or ``None`` for fewer than 13 concealed tiles.
///
#[pyclass(module = "xiangting", generic, frozen, get_all)]
pub(crate) struct ByHandType {
    overall: Py<PyAny>,
    standard: Py<PyAny>,
    qiduizi: Option<Py<PyAny>>,
    shisanyao: Option<Py<PyAny>>,
}

impl ByHandType {
    pub(crate) fn from_rust<'py, T: IntoPyObject<'py>>(
        py: Python<'py>,
        result: ::xiangting::ByHandType<T>,
    ) -> PyResult<Self> {
        let convert = |value: T| value.into_py_any(py);
        Ok(Self {
            overall: convert(result.overall)?,
            standard: convert(result.standard)?,
            qiduizi: result.qiduizi.map(convert).transpose()?,
            shisanyao: result.shisanyao.map(convert).transpose()?,
        })
    }
}

#[pymethods]
impl ByHandType {
    #[new]
    fn new(
        overall: Py<PyAny>,
        standard: Py<PyAny>,
        qiduizi: Option<Py<PyAny>>,
        shisanyao: Option<Py<PyAny>>,
    ) -> Self {
        Self {
            overall,
            standard,
            qiduizi,
            shisanyao,
        }
    }
}
