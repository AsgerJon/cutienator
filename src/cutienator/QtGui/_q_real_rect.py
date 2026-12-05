"""
QRealRect binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qvectorpath_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QRealRect to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRealRect(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRealRect: a plain Python object standing in front of
  one C++ QRealRect.

  C++ hands a QRealRect around as a copy, so every C++ QRealRect behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRealRect yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QRealRect that Python can read are
  attributes, 4 in all: 'x1', 'y1', 'x2', 'y2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRealRect::~QRealRect()': the destructor: Python removes its C++
    QRealRect by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRealRect is created at the first use, not by 'QRealRect(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRealRect back gives a copy the ritual made for
    Python, in a new cute QRealRect.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRealRect'

  #  Qt's '~QRealRect()'. Naming it makes this a value class: Python owns
  #  every C++ QRealRect behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QRealRectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRealRect, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x1 = Field()
  y1 = Field()
  x2 = Field()
  y2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x1.GET
  def _getX1(self) -> float:
    """
    Reads Qt's data member 'qreal QRealRect::x1'.
    """
    #  reads the data member qreal QRealRect::x1
    return self.uglySide.call('ritual_get_9QRealRect2x1')

  @y1.GET
  def _getY1(self) -> float:
    """
    Reads Qt's data member 'qreal QRealRect::y1'.
    """
    #  reads the data member qreal QRealRect::y1
    return self.uglySide.call('ritual_get_9QRealRect2y1')

  @x2.GET
  def _getX2(self) -> float:
    """
    Reads Qt's data member 'qreal QRealRect::x2'.
    """
    #  reads the data member qreal QRealRect::x2
    return self.uglySide.call('ritual_get_9QRealRect2x2')

  @y2.GET
  def _getY2(self) -> float:
    """
    Reads Qt's data member 'qreal QRealRect::y2'.
    """
    #  reads the data member qreal QRealRect::y2
    return self.uglySide.call('ritual_get_9QRealRect2y2')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x1.SET
  def _setX1(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRealRect::x1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x1', value, int, float)
    #  writes the data member qreal QRealRect::x1
    self.uglySide.call('ritual_set_9QRealRect2x1', value)

  @y1.SET
  def _setY1(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRealRect::y1'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y1', value, int, float)
    #  writes the data member qreal QRealRect::y1
    self.uglySide.call('ritual_set_9QRealRect2y1', value)

  @x2.SET
  def _setX2(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRealRect::x2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x2', value, int, float)
    #  writes the data member qreal QRealRect::x2
    self.uglySide.call('ritual_set_9QRealRect2x2', value)

  @y2.SET
  def _setY2(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QRealRect::y2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y2', value, int, float)
    #  writes the data member qreal QRealRect::y2
    self.uglySide.call('ritual_set_9QRealRect2y2', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRealRect:
    """
    Gives a new QRealRect made by Qt's copy constructor: a C++ QRealRect of
    its own, which Python owns, holding what this one holds.
    """
    return QRealRect(self)

  def __deepcopy__(self, memo: dict) -> QRealRect:
    """As '__copy__': C++ copies a QRealRect whole."""
    return QRealRect(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRealRect::QRealRect()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrealrect.html#QRealRect
    """
    #  QRealRect::QRealRect()
    self._noteCreation(QRealRect, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QRealRectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRealRect) -> None:
    """
    Notes what was given, for Qt's 'QRealRect::QRealRect(const QRealRect
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrealrect.html#QRealRect

    Parameters
    ----------

    other : QRealRect
      Passed on as a value: Qt reads the C++ QRealRect, which stays Python's
      own.
    """
    #  QRealRect::QRealRect(const QRealRect &other)
    self._noteCreation(QRealRect, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QRealRectC1ERKS_', self._valueOf(other),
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
