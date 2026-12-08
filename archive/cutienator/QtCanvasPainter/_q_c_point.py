"""
QCPoint binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCPoint to be private: it declares the class in a header it calls
#  private. cutienator does not care. Qt hands objects of the class out all
#  the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCPoint(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCPoint: a plain Python object standing in front of
  one C++ QCPoint.

  C++ hands a QCPoint around as a copy, so every C++ QCPoint behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCPoint yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCPoint that Python can read are
  attributes, 8 in all: 'x', 'y', 'dx', 'dy', 'len', 'dmx', 'dmy', 'flags';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCPoint::~QCPoint()': the destructor: Python removes its C++
    QCPoint by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCPoint is created at the first use, not by 'QCPoint(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCPoint back gives a copy the ritual made for Python,
    in a new cute QCPoint.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCPoint'

  #  Qt's '~QCPoint()'. Naming it makes this a value class: Python owns every
  #  C++ QCPoint behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QCPointD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCPoint, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  x = Field()
  y = Field()
  dx = Field()
  dy = Field()
  len = Field()
  dmx = Field()
  dmy = Field()
  flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::x'.
    """
    #  reads the data member float QCPoint::x
    return self.uglySide.call('ritual_get_7QCPoint1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::y'.
    """
    #  reads the data member float QCPoint::y
    return self.uglySide.call('ritual_get_7QCPoint1y')

  @dx.GET
  def _getDx(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::dx'.
    """
    #  reads the data member float QCPoint::dx
    return self.uglySide.call('ritual_get_7QCPoint2dx')

  @dy.GET
  def _getDy(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::dy'.
    """
    #  reads the data member float QCPoint::dy
    return self.uglySide.call('ritual_get_7QCPoint2dy')

  @len.GET
  def _getLen(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::len'.
    """
    #  reads the data member float QCPoint::len
    return self.uglySide.call('ritual_get_7QCPoint3len')

  @dmx.GET
  def _getDmx(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::dmx'.
    """
    #  reads the data member float QCPoint::dmx
    return self.uglySide.call('ritual_get_7QCPoint3dmx')

  @dmy.GET
  def _getDmy(self) -> float:
    """
    Reads Qt's data member 'float QCPoint::dmy'.
    """
    #  reads the data member float QCPoint::dmy
    return self.uglySide.call('ritual_get_7QCPoint3dmy')

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'quint8 QCPoint::flags'.
    """
    #  reads the data member quint8 QCPoint::flags
    return self.uglySide.call('ritual_get_7QCPoint5flags')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::x'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member float QCPoint::x
    self.uglySide.call('ritual_set_7QCPoint1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::y'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member float QCPoint::y
    self.uglySide.call('ritual_set_7QCPoint1y', value)

  @dx.SET
  def _setDx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::dx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dx', value, int, float)
    #  writes the data member float QCPoint::dx
    self.uglySide.call('ritual_set_7QCPoint2dx', value)

  @dy.SET
  def _setDy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::dy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dy', value, int, float)
    #  writes the data member float QCPoint::dy
    self.uglySide.call('ritual_set_7QCPoint2dy', value)

  @len.SET
  def _setLen(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::len'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('len', value, int, float)
    #  writes the data member float QCPoint::len
    self.uglySide.call('ritual_set_7QCPoint3len', value)

  @dmx.SET
  def _setDmx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::dmx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dmx', value, int, float)
    #  writes the data member float QCPoint::dmx
    self.uglySide.call('ritual_set_7QCPoint3dmx', value)

  @dmy.SET
  def _setDmy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCPoint::dmy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dmy', value, int, float)
    #  writes the data member float QCPoint::dmy
    self.uglySide.call('ritual_set_7QCPoint3dmy', value)

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCPoint::flags'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member quint8 QCPoint::flags
    self.uglySide.call('ritual_set_7QCPoint5flags', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCPoint:
    """
    Gives a new QCPoint made by Qt's copy constructor: a C++ QCPoint of its
    own, which Python owns, holding what this one holds.
    """
    return QCPoint(self)

  def __deepcopy__(self, memo: dict) -> QCPoint:
    """As '__copy__': C++ copies a QCPoint whole."""
    return QCPoint(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCPoint::QCPoint()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcpoint.html#QCPoint
    """
    #  QCPoint::QCPoint()
    self._noteCreation(QCPoint, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCPointC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCPoint) -> None:
    """
    Notes what was given, for Qt's 'QCPoint::QCPoint(const QCPoint &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcpoint.html#QCPoint

    Parameters
    ----------

    other : QCPoint
      Passed on as a value: Qt reads the C++ QCPoint, which stays Python's
      own.
    """
    #  QCPoint::QCPoint(const QCPoint &other)
    self._noteCreation(QCPoint, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN7QCPointC1ERKS_', self._valueOf(other),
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
