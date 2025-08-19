from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from legacy_module import *
else:
    import importlib

    ...
