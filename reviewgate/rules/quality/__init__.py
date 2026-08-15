# -*- coding: utf-8 -*-
"""Quality static rules."""
from .complexity import COMPLEXITY
from .duplication import DUPLICATION
from .error_handling import ERROR_HANDLING
from .magic_number import MAGIC_NUMBER
from .todo import TODO

__all__ = ["COMPLEXITY", "DUPLICATION", "ERROR_HANDLING", "MAGIC_NUMBER", "TODO"]
