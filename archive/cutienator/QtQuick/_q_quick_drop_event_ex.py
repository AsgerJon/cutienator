"""
QQuickDropEventEx binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdrag_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickDropEventEx to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import Qt
from ..QtGui import QDropEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDropEventEx(QDropEvent):
  """
  The cute side of Qt's QQuickDropEventEx: a plain Python object standing in
  front of one C++ QQuickDropEventEx.

  It is built on the cute 'QDropEvent', as Qt's QQuickDropEventEx is built on
  Qt's QDropEvent, and has everything that class has.

  C++ hands a QQuickDropEventEx around as a copy, so every C++
  QQuickDropEventEx behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickDropEventEx that has a ritual and that Python
  can call so far, 2 names in all: 'setProposedAction', 'copyActions'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickDropEventEx::~QQuickDropEventEx()': the destructor: Python
    removes its C++ QQuickDropEventEx by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QQuickDropEventEx is created at the first use, not by
    'QQuickDropEventEx(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickDropEventEx back gives a copy the ritual made
    for Python, in a new cute QQuickDropEventEx.
  - Qt's QQuickDropEventEx has static functions beside functions of the
    object at 'setProposedAction', 'copyActions'. Through an object, as in
    C++, a call only a static function takes is handed to it, through the
    class.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDropEventEx'

  #  A C++ QQuickDropEventEx Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickDropEventEx'

  #  Qt's '~QQuickDropEventEx()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickDropEventEx behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQuickDropEventExD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.DropAction)
  def setProposedAction(self, action: Qt.DropAction) -> None:
    """
    Calls Qt's 'void QQuickDropEventEx::setProposedAction(Qt::DropAction
    action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdropeventex.html#setProposedAction

    Parameters
    ----------

    action : Qt.DropAction
      Passed on as its number.
    """
    #  void QQuickDropEventEx::setProposedAction(Qt::DropAction action)
    self.uglySide.call(
        'ritual_ZN17QQuickDropEventEx17setProposedActionEN2Qt10DropActionE',
        action.value,
    )

  @staticmethod
  @overload(QDropEvent, Qt.DropAction)
  @overload(NoneType, Qt.DropAction)
  def setProposedAction(
      event: Optional[QDropEvent],
      action: Qt.DropAction,
  ) -> None:
    """
    Calls Qt's 'void QQuickDropEventEx::setProposedAction(QDropEvent *event,
    Qt::DropAction action)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdropeventex.html#setProposedAction

    Parameters
    ----------

    event : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action : Qt.DropAction
      Passed on as its number.
    """
    #  void QQuickDropEventEx::setProposedAction(QDropEvent *event,
    #      Qt::DropAction action)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickDropEventEx17setProposedActionEP10QDropEventN2Qt1'
        '0DropActionE',
        CuteMixin._addressOf(event), action.value,
    )

  @overload(QDropEvent, Qt.DropAction)
  @overload(NoneType, Qt.DropAction)
  def setProposedAction(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QQuickDropEventEx.setProposedAction(...)', which calls Qt's 'static void
    QQuickDropEventEx::setProposedAction(QDropEvent *event, Qt::DropAction
    action)'.
    """
    return QQuickDropEventEx.setProposedAction(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickDropEventEx:
    """
    Gives a new QQuickDropEventEx made by Qt's copy constructor: a C++
    QQuickDropEventEx of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickDropEventEx(self)

  def __deepcopy__(self, memo: dict) -> QQuickDropEventEx:
    """As '__copy__': C++ copies a QQuickDropEventEx whole."""
    return QQuickDropEventEx(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQuickDropEventEx) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDropEventEx::QQuickDropEventEx(const QQuickDropEventEx &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdropeventex.html#QQuickDropEventEx

    Parameters
    ----------

    other : QQuickDropEventEx
      Passed on as a value: Qt reads the C++ QQuickDropEventEx, which stays
      Python's own.
    """
    #  QQuickDropEventEx::QQuickDropEventEx(const QQuickDropEventEx &other)
    self._noteCreation(QQuickDropEventEx, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickDropEventExC1ERKS_',
        self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDropEvent)
  def copyActions(self, from_: QDropEvent) -> None:
    """
    Calls Qt's 'void QQuickDropEventEx::copyActions(const QDropEvent &from)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdropeventex.html#copyActions

    Parameters
    ----------

    from_ : QDropEvent
      Passed on as a value: Qt reads the C++ QDropEvent, which stays Python's
      own.
    """
    #  void QQuickDropEventEx::copyActions(const QDropEvent &from)
    self.uglySide.call(
        'ritual_ZN17QQuickDropEventEx11copyActionsERK10QDropEvent',
        self._valueOf(from_),
    )

  @staticmethod
  @overload(QDropEvent, QDropEvent)
  @overload(NoneType, QDropEvent)
  def copyActions(to: Optional[QDropEvent], from_: QDropEvent) -> None:
    """
    Calls Qt's 'void QQuickDropEventEx::copyActions(QDropEvent *to, const
    QDropEvent &from)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickdropeventex.html#copyActions

    Parameters
    ----------

    to : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    from_ : QDropEvent
      Passed on as a value: Qt reads the C++ QDropEvent, which stays Python's
      own.
    """
    #  void QQuickDropEventEx::copyActions(QDropEvent *to, const QDropEvent
    #      &from)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickDropEventEx11copyActionsEP10QDropEventRKS0_',
        CuteMixin._addressOf(to), CuteMixin._valueOf(from_),
    )

  @overload(QDropEvent, QDropEvent)
  @overload(NoneType, QDropEvent)
  def copyActions(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QQuickDropEventEx.copyActions(...)',
    which calls Qt's 'static void QQuickDropEventEx::copyActions(QDropEvent
    *to, const QDropEvent &from)'.
    """
    return QQuickDropEventEx.copyActions(*args, **kwargs)
