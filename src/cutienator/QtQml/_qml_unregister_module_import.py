"""
Qt's function 'qmlUnregisterModuleImport', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(str, int, str)
  @overload(str, int, str, int)
  @overload(str, int, str, int, int)
  def qmlUnregisterModuleImport(
      uri: str,
      moduleMajor: int,
      import_: str,
      importMajor: int = -1,
      importMinor: int = -1,
  ) -> None:
    """
    Calls Qt's 'void qmlUnregisterModuleImport(const char *uri, int
    moduleMajor, const char *import, int importMajor, int importMinor)':
    undoes a 'qmlRegisterModuleImport'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlUnregisterModuleImport

    Parameters
    ----------

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    moduleMajor : int
      The first number of its version, or -1 ('QQmlModuleImportModuleAny')
      for every version. Passed on as it is.

    import_ : str
      The name of the other module. Passed on as the bytes of the text.

    importMajor : int
      The version brought in; -1 for the latest, -2 ('QQmlModuleImportAuto')
      for the one of the module itself. Passed on as it is. May be left out,
      as in Qt: it is then -1.

    importMinor : int
      The second number of that. Passed on as it is. May be left out, as in
      Qt: it is then -1.
    """
    #  void qmlUnregisterModuleImport(const char *uri, int moduleMajor, const
    #      char *import, int importMajor, int importMinor)
    Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_unregister_module_import',
        CuteMixin._bytesOf(uri), moduleMajor, CuteMixin._bytesOf(import_),
        importMajor, importMinor,
    )


qmlUnregisterModuleImport = _Function.qmlUnregisterModuleImport
