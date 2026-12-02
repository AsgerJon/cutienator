"""
The 3 enums Qt writes at the top of QtQmlCompiler, inside no class and no
namespace, each a class here. Also the 2 names Qt has for the combinations of
a flags enum among them, each holding the class of that enum.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteNum


class QQmlJSImporterFlag(CuteFlags):
  """
  The flags enum 'QQmlJSImporterFlag' of Qt, with the 3 names Qt gives in it.
  Qt names the type of its combinations 'QQmlJSImporterFlags'.
  """

  UseOptionalImports = 0x1
  PreferQmlFilesFromSourceFolder = 0x2
  TolerateFileSelectors = 0x4

QQmlJSImporterFlags = QQmlJSImporterFlag


class QQmlJSScopesByIdOption(CuteFlags, number='unsigned char', scoped=True):
  """
  The flags enum 'QQmlJSScopesByIdOption' of Qt, with the 2 names Qt gives in
  it. Qt names the type of its combinations 'QQmlJSScopesByIdOptions'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Default = 0x0
  AssumeComponentsAreBound = 0x1

QQmlJSScopesByIdOptions = QQmlJSScopesByIdOption


class ScriptBindingValueType(CuteNum):
  """
  The enum 'ScriptBindingValueType' of Qt, with the 3 names Qt gives in it.
  """

  ScriptValue_Unknown = Kee[int](0)
  ScriptValue_Function = Kee[int](1)
  ScriptValue_Undefined = Kee[int](2)
