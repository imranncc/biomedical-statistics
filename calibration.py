"""Calibrate the measured signal against known standards."""
from dataclasses import dataclass

import numpy as np


@dataclass
class Model:
    center: np.ndarray
    coefficients: np.ndarray
    residuals: np.ndarray
    leverage: np.ndarray
    residual_scale: float

    def predict(self, row):
        features = (row.signal, row.temp_c)[:len(self.center)]
        return float(self.coefficients[0] +
                     (features - self.center) @ self.coefficients[1:])


def fit(rows, thermal=True):
    width = 2 if thermal else 1
    if len(rows) <= width + 1:
        raise ValueError("need residual degrees of freedom")
    features = np.array([(r.signal, r.temp_c) for r in rows])[:, :width]
    target = np.array([r.reference for r in rows])
    center = features.mean(axis=0)
    design = np.column_stack((np.ones(len(rows)), features - center))
    u, singular, vt = np.linalg.svd(design, full_matrices=False)
    if singular[-1] <= singular[0] * 1e-10:
        raise ValueError("insufficient independent variation")
    beta = vt.T @ ((u.T @ target) / singular)
    errors = target - design @ beta
    scale = np.linalg.norm(errors) / np.sqrt(len(rows) - len(beta))
    return Model(center, beta, errors, (u**2).sum(axis=1), float(scale))
