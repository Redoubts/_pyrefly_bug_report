from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from new_module import *
    from new_module import full
else:
    import importlib

    ...
