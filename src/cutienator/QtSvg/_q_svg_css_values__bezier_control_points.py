"""
QSvgCssValues::BezierControlPoints binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcssvalues_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgCssValues::BezierControlPoints to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class BezierControlPoints(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgCssValues::BezierControlPoints: a plain Python
  object standing in front of one C++ QSvgCssValues::BezierControlPoints.

  C++ hands a QSvgCssValues::BezierControlPoints around as a copy, so every
  C++ QSvgCssValues::BezierControlPoints behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QSvgCssValues::BezierControlPoints yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSvgCssValues::BezierControlPoints that Python can read are attributes, 2
  in all: 'c1', 'c2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgCssValues::BezierControlPoints::~BezierControlPoints()': the
    destructor: Python removes its C++ QSvgCssValues::BezierControlPoints by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSvgCssValues::BezierControlPoints is created at the first use,
    not by 'QSvgCssValues::BezierControlPoints(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgCssValues::BezierControlPoints back gives a copy
    the ritual made for Python, in a new cute
    QSvgCssValues::BezierControlPoints.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgCssValues::BezierControlPoints'

  #  Qt's '~QSvgCssValues::BezierControlPoints()'. Naming it makes this a
  #  value class: Python owns every C++ QSvgCssValues::BezierControlPoints
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSvgCssValues19BezierControlPointsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgCssValues::BezierControlPoints, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  c1 = Field()
  c2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @c1.GET
  def _getC1(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSvgCssValues::BezierControlPoints::c1'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSvgCssValues::BezierControlPoints. It keeps this
    object alive while it is held.
    """
    #  reads the data member QPointF QSvgCssValues::BezierControlPoints::c1
    address = self.uglySide.call(
        'ritual_get_13QSvgCssValues19BezierControlPoints2c1',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @c2.GET
  def _getC2(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSvgCssValues::BezierControlPoints::c2'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSvgCssValues::BezierControlPoints. It keeps this
    object alive while it is held.
    """
    #  reads the data member QPointF QSvgCssValues::BezierControlPoints::c2
    address = self.uglySide.call(
        'ritual_get_13QSvgCssValues19BezierControlPoints2c2',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @c1.SET
  def _setC1(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSvgCssValues::BezierControlPoints::c1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('c1', value, QPointF)
    #  writes the data member QPointF QSvgCssValues::BezierControlPoints::c1
    self.uglySide.call(
        'ritual_set_13QSvgCssValues19BezierControlPoints2c1',
        self._valueOf(value, 'QPointF'),
    )

  @c2.SET
  def _setC2(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSvgCssValues::BezierControlPoints::c2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('c2', value, QPointF)
    #  writes the data member QPointF QSvgCssValues::BezierControlPoints::c2
    self.uglySide.call(
        'ritual_set_13QSvgCssValues19BezierControlPoints2c2',
        self._valueOf(value, 'QPointF'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BezierControlPoints:
    """
    Gives a new QSvgCssValues::BezierControlPoints made by Qt's copy
    constructor: a C++ QSvgCssValues::BezierControlPoints of its own, which
    Python owns, holding what this one holds.
    """
    return BezierControlPoints(self)

  def __deepcopy__(self, memo: dict) -> BezierControlPoints:
    """As '__copy__': C++ copies a QSvgCssValues::BezierControlPoints whole."""
    return BezierControlPoints(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCssValues::BezierControlPoints::BezierControlPoints()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssvalues-beziercontrolpoints.html
    """
    #  QSvgCssValues::BezierControlPoints::BezierControlPoints()
    self._noteCreation(BezierControlPoints, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgCssValues19BezierControlPointsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BezierControlPoints) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCssValues::BezierControlPoints::BezierControlPoints(const
    QSvgCssValues::BezierControlPoints &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssvalues-beziercontrolpoints.html

    Parameters
    ----------

    other : BezierControlPoints
      Passed on as a value: Qt reads the C++
      QSvgCssValues::BezierControlPoints, which stays Python's own.
    """
    #  QSvgCssValues::BezierControlPoints::BezierControlPoints(const
    #      QSvgCssValues::BezierControlPoints &other)
    self._noteCreation(BezierControlPoints, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN13QSvgCssValues19BezierControlPointsC1ERKS0_',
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
