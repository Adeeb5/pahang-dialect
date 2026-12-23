"""Open, source-linked dataset and LLM export toolkit for Pahang Malay."""

__version__ = "0.1.0"

from .dataset import (
    DatasetError,
    ValidationReport,
    default_data_dir,
    load_entries,
    load_sources,
    validate,
)

__all__ = [
    "__version__",
    "DatasetError",
    "ValidationReport",
    "default_data_dir",
    "load_entries",
    "load_sources",
    "validate",
]
