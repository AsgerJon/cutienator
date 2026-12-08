"""
QTransformImageVertex binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qblendfunctions_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTransformImageVertex to be private: it declares the class in a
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


class QTransformImageVertex(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTransformImageVertex: a plain Python object standing
  in front of one C++ QTransformImageVertex.

  C++ hands a QTransformImageVertex around as a copy, so every C++
  QTransformImageVertex behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTransformImageVertex yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QTransformImageVertex
  that Python can read are attributes, 4 in all: 'x', 'y', 'u', 'v'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTransformImageVertex::~QTransformImageVertex()': the destructor:
    Python removes its C++ QTransformImageVertex by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QTransformImageVertex is created at the first use, not by
    'QTransformImageVertex(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTransformImageVertex back gives a copy the ritual
    made for Python, in a new cute QTransformImageVertex.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTransformImageVertex'

  #  Qt's '~QTransformImageVertex()'. Naming it makes this a value class:
  #  Python owns every C++ QTransformImageVertex behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QTransformImageVertexD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTransformImageVertex, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  x = Field()
  y = Field()
  u = Field()
  v = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QTransformImageVertex::x'.
    """
    #  reads the data member qreal QTransformImageVertex::x
    return self.uglySide.call('ritual_get_21QTransformImageVertex1x')

  @y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QTransformImageVertex::y'.
    """
    #  reads the data member qreal QTransformImageVertex::y
    return self.uglySide.call('ritual_get_21QTransformImageVertex1y')

  @u.GET
  def _getU(self) -> float:
    """
    Reads Qt's data member 'qreal QTransformImageVertex::u'.
    """
    #  reads the data member qreal QTransformImageVertex::u
    return self.uglySide.call('ritual_get_21QTransformImageVertex1u')

  @v.GET
  def _getV(self) -> float:
    """
    Reads Qt's data member 'qreal QTransformImageVertex::v'.
    """
    #  reads the data member qreal QTransformImageVertex::v
    return self.uglySide.call('ritual_get_21QTransformImageVertex1v')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTransformImageVertex::x'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QTransformImageVertex::x
    self.uglySide.call('ritual_set_21QTransformImageVertex1x', value)

  @y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTransformImageVertex::y'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('y', value, int, float)
    #  writes the data member qreal QTransformImageVertex::y
    self.uglySide.call('ritual_set_21QTransformImageVertex1y', value)

  @u.SET
  def _setU(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTransformImageVertex::u'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('u', value, int, float)
    #  writes the data member qreal QTransformImageVertex::u
    self.uglySide.call('ritual_set_21QTransformImageVertex1u', value)

  @v.SET
  def _setV(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTransformImageVertex::v'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('v', value, int, float)
    #  writes the data member qreal QTransformImageVertex::v
    self.uglySide.call('ritual_set_21QTransformImageVertex1v', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTransformImageVertex:
    """
    Gives a new QTransformImageVertex made by Qt's copy constructor: a C++
    QTransformImageVertex of its own, which Python owns, holding what this
    one holds.
    """
    return QTransformImageVertex(self)

  def __deepcopy__(self, memo: dict) -> QTransformImageVertex:
    """As '__copy__': C++ copies a QTransformImageVertex whole."""
    return QTransformImageVertex(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTransformImageVertex::QTransformImageVertex()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtransformimagevertex.html#QTransformImageVertex
    """
    #  QTransformImageVertex::QTransformImageVertex()
    self._noteCreation(QTransformImageVertex, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QTransformImageVertexC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTransformImageVertex) -> None:
    """
    Notes what was given, for Qt's
    'QTransformImageVertex::QTransformImageVertex(const QTransformImageVertex
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtransformimagevertex.html#QTransformImageVertex

    Parameters
    ----------

    other : QTransformImageVertex
      Passed on as a value: Qt reads the C++ QTransformImageVertex, which
      stays Python's own.
    """
    #  QTransformImageVertex::QTransformImageVertex(const
    #      QTransformImageVertex &other)
    self._noteCreation(QTransformImageVertex, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QTransformImageVertexC1ERKS_',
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
