"""
Qt's function 'qmlRegisterSingletonType', which belongs to no class.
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
from ..QtCore import QUrl


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QUrl, str, int, int, str)
  def qmlRegisterSingletonType(
      url: QUrl,
      uri: str,
      versionMajor: int,
      versionMinor: int,
      qmlName: str,
  ) -> int:
    """
    Calls Qt's 'int qmlRegisterSingletonType(const QUrl &url, const char
    *uri, int versionMajor, int versionMinor, const char *qmlName)': has a
    file of QML be a type of a module that has one object, made as it is
    first asked for.

    The module is there for every engine from then on: 'import Own.Things
    1.0' in QML.

    A class of Python is not taken yet: what C++ takes there is a template,
    for a class of C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qqml-h.html#qmlRegisterSingletonType

    Parameters
    ----------

    url : QUrl
      Where the file is, whole: 'QUrl.fromLocalFile(path)'. Passed on as a
      value: Qt reads the C++ QUrl, which stays Python's own.

    uri : str
      The name of the module, as 'Own.Things'. Passed on as the bytes of the
      text.

    versionMajor : int
      The first number of its version. Passed on as it is.

    versionMinor : int
      The second number of its version. Passed on as it is.

    qmlName : str
      The name in QML, with a capital letter first. Passed on as the bytes of
      the text.

    Returns
    -------

    int
      The number of the type.

    Raises
    ------

    ValueError
      The address of the file is not whole, the name begins with no capital
      letter, so that no QML text could use it, or Qt refuses the two.
    """
    #  int qmlRegisterSingletonType(const QUrl &url, const char *uri, int
    #      versionMajor, int versionMinor, const char *qmlName)
    if url.isRelative():
      raise ValueError(
          "'qmlRegisterSingletonType' takes a whole address, as "
          "'QUrl.fromLocalFile(path)' gives it.")
    if not qmlName[:1].isupper():
      raise ValueError('A type of QML begins with a capital letter, not '
                       'as %r.' % qmlName)
    number = Rituals.callFrom(
        'QtQml', 'ritual_cute_qml_register_singleton_type',
        CuteMixin._valueOf(url), CuteMixin._bytesOf(uri), versionMajor,
        versionMinor, CuteMixin._bytesOf(qmlName))
    if number < 0:
      raise ValueError('Qt takes no type %r of %r.' % (qmlName, uri))
    return number


qmlRegisterSingletonType = _Function.qmlRegisterSingletonType
