"""
QQuickCachedBezier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickCachedBezier to be private: it declares the class in a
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


class QQuickCachedBezier(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickCachedBezier: a plain Python object standing in
  front of one C++ QQuickCachedBezier.

  C++ hands a QQuickCachedBezier around as a copy, so every C++
  QQuickCachedBezier behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickCachedBezier yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QQuickCachedBezier that
  Python can read are attributes, 6 in all: 'bezier', 'element', 'bezLength',
  'currLength', 'p', 'isValid'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickCachedBezier::~QQuickCachedBezier()': the destructor: Python
    removes its C++ QQuickCachedBezier by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickCachedBezier is created at the first use, not by
    'QQuickCachedBezier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickCachedBezier back gives a copy the ritual made
    for Python, in a new cute QQuickCachedBezier.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickCachedBezier'

  #  Qt's '~QQuickCachedBezier()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickCachedBezier behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickCachedBezierD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickCachedBezier, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  bezier = Field()
  element = Field()
  bezLength = Field()
  currLength = Field()
  p = Field()
  isValid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bezier.GET
  def _getBezier(self) -> QBezier:
    """
    Reads Qt's data member 'QBezier QQuickCachedBezier::bezier' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickCachedBezier. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBezier QQuickCachedBezier::bezier
    address = self.uglySide.call('ritual_get_18QQuickCachedBezier6bezier')
    from ..QtGui import QBezier
    return QBezier._cuteInside(address, self)

  @element.GET
  def _getElement(self) -> int:
    """
    Reads Qt's data member 'int QQuickCachedBezier::element'.
    """
    #  reads the data member int QQuickCachedBezier::element
    return self.uglySide.call('ritual_get_18QQuickCachedBezier7element')

  @bezLength.GET
  def _getBezLength(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickCachedBezier::bezLength'.
    """
    #  reads the data member qreal QQuickCachedBezier::bezLength
    return self.uglySide.call('ritual_get_18QQuickCachedBezier9bezLength')

  @currLength.GET
  def _getCurrLength(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickCachedBezier::currLength'.
    """
    #  reads the data member qreal QQuickCachedBezier::currLength
    return self.uglySide.call('ritual_get_18QQuickCachedBezier10currLength')

  @p.GET
  def _getP(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickCachedBezier::p'.
    """
    #  reads the data member qreal QQuickCachedBezier::p
    return self.uglySide.call('ritual_get_18QQuickCachedBezier1p')

  @isValid.GET
  def _getIsValid(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickCachedBezier::isValid'.
    """
    #  reads the data member bool QQuickCachedBezier::isValid
    return self.uglySide.call('ritual_get_18QQuickCachedBezier7isValid')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bezier.SET
  def _setBezier(self, value: QBezier) -> None:
    """
    Writes Qt's data member 'QBezier QQuickCachedBezier::bezier'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QBezier
    if not isinstance(value, QBezier):
      raise TypeException('bezier', value, QBezier)
    #  writes the data member QBezier QQuickCachedBezier::bezier
    self.uglySide.call(
        'ritual_set_18QQuickCachedBezier6bezier', self._valueOf(value),
    )

  @element.SET
  def _setElement(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickCachedBezier::element'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('element', value, int)
    #  writes the data member int QQuickCachedBezier::element
    self.uglySide.call('ritual_set_18QQuickCachedBezier7element', value)

  @bezLength.SET
  def _setBezLength(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickCachedBezier::bezLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bezLength', value, int, float)
    #  writes the data member qreal QQuickCachedBezier::bezLength
    self.uglySide.call('ritual_set_18QQuickCachedBezier9bezLength', value)

  @currLength.SET
  def _setCurrLength(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickCachedBezier::currLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('currLength', value, int, float)
    #  writes the data member qreal QQuickCachedBezier::currLength
    self.uglySide.call('ritual_set_18QQuickCachedBezier10currLength', value)

  @p.SET
  def _setP(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickCachedBezier::p'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('p', value, int, float)
    #  writes the data member qreal QQuickCachedBezier::p
    self.uglySide.call('ritual_set_18QQuickCachedBezier1p', value)

  @isValid.SET
  def _setIsValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickCachedBezier::isValid'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isValid', value, bool)
    #  writes the data member bool QQuickCachedBezier::isValid
    self.uglySide.call('ritual_set_18QQuickCachedBezier7isValid', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickCachedBezier:
    """
    Gives a new QQuickCachedBezier made by Qt's copy constructor: a C++
    QQuickCachedBezier of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickCachedBezier(self)

  def __deepcopy__(self, memo: dict) -> QQuickCachedBezier:
    """As '__copy__': C++ copies a QQuickCachedBezier whole."""
    return QQuickCachedBezier(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickCachedBezier::QQuickCachedBezier()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcachedbezier.html#QQuickCachedBezier
    """
    #  QQuickCachedBezier::QQuickCachedBezier()
    self._noteCreation(QQuickCachedBezier, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickCachedBezierC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickCachedBezier) -> None:
    """
    Notes what was given, for Qt's
    'QQuickCachedBezier::QQuickCachedBezier(const QQuickCachedBezier
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcachedbezier.html#QQuickCachedBezier

    Parameters
    ----------

    other : QQuickCachedBezier
      Passed on as a value: Qt reads the C++ QQuickCachedBezier, which stays
      Python's own.
    """
    #  QQuickCachedBezier::QQuickCachedBezier(const QQuickCachedBezier
    #      &other)
    self._noteCreation(QQuickCachedBezier, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN18QQuickCachedBezierC1ERKS_',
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
