from importlib.abc import Traversable
from enum import StrEnum
from abc import ABC, abstractmethod

from overhead_core.abc import StrEnumABC


class ResourceEnumABC(StrEnum, ABC, metaclass=StrEnumABC):
    @property
    @abstractmethod
    def _root(cls) -> Traversable:
        ...

    @property
    def traversable(self) -> Traversable:
        return self._root / self

    def read_text(self) -> str:
        return self.traversable.read_text()

    def read_bytes(self) -> bytes:
        return self.traversable.read_bytes()
