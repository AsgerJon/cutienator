"""
Qt's function 'qmlWarning', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQmlError, QQmlInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Union

#  The class of None, for an object that is none.
NoneType = type(None)


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, QQmlError)
  @overload(NoneType, QQmlError)
  @overload(QObject, QList[QQmlError])
  @overload(NoneType, QList[QQmlError])
  def qmlWarning(
      me: Optional[QObject],
      errors: Union[None, QQmlError, QList[QQmlError]] = None,
  ) -> QQmlInfo:
    """
    Calls Qt's 'QQmlInfo qmlWarning(const QObject *me)': a warning about an
    object of QML, with the file and line it stands at, written as a program
    writes into a QDebug: 'qmlWarning(self) << 'the width is' << 5'. It goes
    out when the QQmlInfo goes, at the end of that line; one kept in a name
    waits for 'del'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinfo.html#qmlWarning

    Parameters
    ----------

    me : Optional[QObject]
      What it is about, None for nothing. The QQmlInfo holds it until the
      message is out. Qt reads it then: one removed before, as by
      'deleteLater', ends the program, as in C++.

    errors : Union[None, QQmlError, QList[QQmlError]]
      What QML said itself, written after the message, as
      'component.errors()'. May be left out.

    Returns
    -------

    QQmlInfo
      What the message is put into, which Python owns.
    """
    address = None if me is None else CuteMixin._lentAddressOf(me)
    if errors is None:
      #  QQmlInfo qmlWarning(const QObject *me)
      made = Rituals.callFrom(
          'QtQml', 'ritual_cute_qml_warning_1', address,
      )
    elif isinstance(errors, QQmlError):
      #  QQmlInfo qmlWarning(const QObject *me, const QQmlError &error)
      made = Rituals.callFrom(
          'QtQml', 'ritual_cute_qml_warning_2',
          address, CuteMixin._valueOf(errors),
      )
    else:
      #  QQmlInfo qmlWarning(const QObject *me, const QList<QQmlError>
      #      &errors)
      made = Rituals.callFrom(
          'QtQml', 'ritual_cute_qml_warning_3',
          address, CuteMixin._valueOf(errors),
      )
    info = QQmlInfo._cuteOwning(made)
    #  Qt reads the object as the message goes out, when the QQmlInfo goes.
    info.__about_object__ = me
    return info


qmlWarning = _Function.qmlWarning
