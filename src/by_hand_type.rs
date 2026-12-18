// SPDX-FileCopyrightText: 2026 Apricot S.
// SPDX-License-Identifier: MIT
// This file is part of https://github.com/Apricot-S/xiangting-py

use pyo3::prelude::*;

#[pyclass(module = "xiangting", generic, frozen, get_all)]
pub(crate) struct ByHandType {
    overall: Py<PyAny>,
    standard: Py<PyAny>,
    qiduizi: Option<Py<PyAny>>,
    shisanyao: Option<Py<PyAny>>,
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
