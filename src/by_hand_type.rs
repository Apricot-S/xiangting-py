// SPDX-FileCopyrightText: 2026 Apricot S.
// SPDX-License-Identifier: MIT
// This file is part of https://github.com/Apricot-S/xiangting-py

use pyo3::IntoPyObjectExt;
use pyo3::prelude::*;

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
