from __future__ import annotations

import importlib
from pathlib import Path

from airflow.dag_processing.bundles.base import BaseDagBundle


class PythonPackageDagBundle(BaseDagBundle):
    """
    Python package DAG bundle - exposes a directory within a Python package as a DAG bundle

    Uses the name attribute of bundle kwargs as the package name containing the dags.
    The package is required to define an attribute 'DAGS_DIR' that gives a relative path to the
    folder containing the dag scripts.
    """

    supports_versioning = False

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        mod = importlib.import_module(kwargs["name"])
        if mod.__file__ is not None:
            self._path = Path(mod.__file__).parent / getattr(mod, "DAGS_DIR")
        else:
            raise ValueError(
                f"Cannot determine module path {kwargs['name']}.__file__ is None."
            )

    def get_current_version(self) -> None:
        return None

    def refresh(self) -> None:
        """Nothing to refresh - it's just a local directory."""

    @property
    def path(self) -> Path:
        return self._path
