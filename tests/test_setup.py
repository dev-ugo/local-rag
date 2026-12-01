"""Smoke tests to verify the project setup and environment."""

import numpy as np

import src


def test_src_package_is_importable() -> None:
    """Verify that the src package can be imported."""
    assert src is not None


def test_numpy_is_available() -> None:
    """Verify that numpy is installed and functional."""
    vector = np.array([1.0, 2.0, 3.0])
    assert vector.shape == (3,)
