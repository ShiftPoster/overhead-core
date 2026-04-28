from abc import ABCMeta
from enum import EnumMeta


class StrEnumABC(ABCMeta, EnumMeta):
    ...
