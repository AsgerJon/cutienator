"""
QQuickTimeLineObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktimeline_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTimeLineObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTimeLineObject(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickTimeLineObject: a plain Python object standing
  in front of one C++ QQuickTimeLineObject.

  C++ hands a QQuickTimeLineObject around as a copy, so every C++
  QQuickTimeLineObject behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickTimeLineObject yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQuickTimeLineObject
  that Python can read are attributes, 1 in all: '_t'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickTimeLineObject::~QQuickTimeLineObject()': the destructor:
    Python removes its C++ QQuickTimeLineObject by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickTimeLineObject is created at the first use, not by
    'QQuickTimeLineObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickTimeLineObject back gives a copy the ritual
    made for Python, in a new cute QQuickTimeLineObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTimeLineObject'

  #  Qt's '~QQuickTimeLineObject()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickTimeLineObject behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQuickTimeLineObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTimeLineObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _t = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_t.GET
  def _getT(self) -> Optional[QQuickTimeLine]:
    """
    Reads Qt's data member 'QQuickTimeLine * QQuickTimeLineObject::_t'.
    """
    #  reads the data member QQuickTimeLine * QQuickTimeLineObject::_t
    address = self.uglySide.call('ritual_get_20QQuickTimeLineObject2_t')
    from . import QQuickTimeLine
    return QQuickTimeLine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_t.SET
  def _setT(self, value: QQuickTimeLine) -> None:
    """
    Writes Qt's data member 'QQuickTimeLine * QQuickTimeLineObject::_t'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickTimeLine
    if not isinstance(value, (QQuickTimeLine, NoneType)):
      raise TypeException('_t', value, QQuickTimeLine, NoneType)
    #  writes the data member QQuickTimeLine * QQuickTimeLineObject::_t
    self.uglySide.call(
        'ritual_set_20QQuickTimeLineObject2_t', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickTimeLineObject:
    """
    Gives a new QQuickTimeLineObject made by Qt's copy constructor: a C++
    QQuickTimeLineObject of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickTimeLineObject(self)

  def __deepcopy__(self, memo: dict) -> QQuickTimeLineObject:
    """As '__copy__': C++ copies a QQuickTimeLineObject whole."""
    return QQuickTimeLineObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineObject::QQuickTimeLineObject()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelineobject.html#QQuickTimeLineObject
    """
    #  QQuickTimeLineObject::QQuickTimeLineObject()
    self._noteCreation(QQuickTimeLineObject, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickTimeLineObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickTimeLineObject) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineObject::QQuickTimeLineObject(const QQuickTimeLineObject
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelineobject.html#QQuickTimeLineObject

    Parameters
    ----------

    other : QQuickTimeLineObject
      Passed on as a value: Qt reads the C++ QQuickTimeLineObject, which
      stays Python's own.
    """
    #  QQuickTimeLineObject::QQuickTimeLineObject(const QQuickTimeLineObject
    #      &other)
    self._noteCreation(QQuickTimeLineObject, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QQuickTimeLineObjectC1ERKS_',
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
