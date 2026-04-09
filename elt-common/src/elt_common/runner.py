import dataclasses as dc
import importlib.util
from pathlib import Path
from typing import Any

EXTRACT_CLS_NAME = "Extract"


@dc.dataclass
class JobManifest:
    name: str
    job_dir: Path


def get_extract_cls(job: JobManifest) -> Any:
    """Get the class that will handle the extraction."""
    custom_extract_script = job.job_dir / f"{job.name}.py"
    if custom_extract_script.exists():
        return get_extract_cls_from_module_path(job.name, custom_extract_script)
    else:
        raise RuntimeError(
            f"No extraction class definition file found at '{custom_extract_script}'"
        )


def get_extract_cls_from_module_path(module_name: str, file_path: Path) -> Any:
    """Get the class attribute that will handle extraction

    :raises: AttributeError if the attribute doesn't exist
    """
    module = import_module_from_path(module_name, file_path)
    return getattr(module, EXTRACT_CLS_NAME)


def import_module_from_path(module_name: str, file_path: Path):
    """Import a module given its name and file location"""
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None:
        raise ImportError(
            f"Unable to find module spec for '{module_name}' at '{file_path}'"
        )
    module = importlib.util.module_from_spec(spec)
    if spec.loader is not None:
        spec.loader.exec_module(module)
    else:
        raise ImportError(
            f"Module spec for {module_name} @ '{file_path}' has no loader attribute"
        )

    return module


def run_elt_job(job_dir: Path, step: str):
    print(f"===== run_elt_job ({job_dir}) =====")
    manifest = JobManifest("job_name", job_dir)
    print(f"# {step.upper()}")
    print("=======================")
