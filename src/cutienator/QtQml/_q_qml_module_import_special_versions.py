"""
QQmlModuleImportSpecialVersions is the enumerating class of
'QQmlModuleImportSpecialVersions' of Qt, which Qt writes at the top of QtQml,
in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QQmlModuleImportSpecialVersions(CuteNum):
  """
  The enum 'QQmlModuleImportSpecialVersions' of Qt, with the 3 names Qt gives
  in it.
  """

  QQmlModuleImportModuleAny = Kee[int](-1)
  QQmlModuleImportLatest = Kee[int](-1)
  QQmlModuleImportAuto = Kee[int](-2)
