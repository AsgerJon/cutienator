"""
QCCachedPathStrokeProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCCachedPathStrokeProperties to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QCanvasPainter


class QCCachedPathStrokeProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCCachedPathStrokeProperties: a plain Python object
  standing in front of one C++ QCCachedPathStrokeProperties.

  C++ hands a QCCachedPathStrokeProperties around as a copy, so every C++
  QCCachedPathStrokeProperties behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QCCachedPathStrokeProperties yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCCachedPathStrokeProperties that Python can read are attributes, 5 in all:
  'antialias', 'strokeWidth', 'lineCap', 'lineJoin', 'renderHints'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCCachedPathStrokeProperties::~QCCachedPathStrokeProperties()': the
    destructor: Python removes its C++ QCCachedPathStrokeProperties by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QCCachedPathStrokeProperties is created at the first use, not by
    'QCCachedPathStrokeProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCCachedPathStrokeProperties back gives a copy the
    ritual made for Python, in a new cute QCCachedPathStrokeProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCCachedPathStrokeProperties'

  #  Qt's '~QCCachedPathStrokeProperties()'. Naming it makes this a value
  #  class: Python owns every C++ QCCachedPathStrokeProperties behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QCCachedPathStrokePropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCCachedPathStrokeProperties, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  antialias = Field()
  strokeWidth = Field()
  lineCap = Field()
  lineJoin = Field()
  renderHints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @antialias.GET
  def _getAntialias(self) -> float:
    """
    Reads Qt's data member 'float QCCachedPathStrokeProperties::antialias'.
    """
    #  reads the data member float QCCachedPathStrokeProperties::antialias
    return self.uglySide.call(
        'ritual_get_28QCCachedPathStrokeProperties9antialias',
    )

  @strokeWidth.GET
  def _getStrokeWidth(self) -> float:
    """
    Reads Qt's data member 'float QCCachedPathStrokeProperties::strokeWidth'.
    """
    #  reads the data member float QCCachedPathStrokeProperties::strokeWidth
    return self.uglySide.call(
        'ritual_get_28QCCachedPathStrokeProperties11strokeWidth',
    )

  @lineCap.GET
  def _getLineCap(self) -> QCanvasPainter.LineCap:
    """
    Reads Qt's data member 'QCanvasPainter::LineCap
    QCCachedPathStrokeProperties::lineCap'.
    """
    #  reads the data member QCanvasPainter::LineCap
    #      QCCachedPathStrokeProperties::lineCap
    return QCanvasPainter.LineCap(self.uglySide.call(
        'ritual_get_28QCCachedPathStrokeProperties7lineCap',
    ))

  @lineJoin.GET
  def _getLineJoin(self) -> QCanvasPainter.LineJoin:
    """
    Reads Qt's data member 'QCanvasPainter::LineJoin
    QCCachedPathStrokeProperties::lineJoin'.
    """
    #  reads the data member QCanvasPainter::LineJoin
    #      QCCachedPathStrokeProperties::lineJoin
    return QCanvasPainter.LineJoin(self.uglySide.call(
        'ritual_get_28QCCachedPathStrokeProperties8lineJoin',
    ))

  @renderHints.GET
  def _getRenderHints(self) -> int:
    """
    Reads Qt's data member 'int QCCachedPathStrokeProperties::renderHints'.
    """
    #  reads the data member int QCCachedPathStrokeProperties::renderHints
    return self.uglySide.call(
        'ritual_get_28QCCachedPathStrokeProperties11renderHints',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @antialias.SET
  def _setAntialias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCCachedPathStrokeProperties::antialias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('antialias', value, int, float)
    #  writes the data member float QCCachedPathStrokeProperties::antialias
    self.uglySide.call(
        'ritual_set_28QCCachedPathStrokeProperties9antialias', value,
    )

  @strokeWidth.SET
  def _setStrokeWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QCCachedPathStrokeProperties::strokeWidth'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('strokeWidth', value, int, float)
    #  writes the data member float QCCachedPathStrokeProperties::strokeWidth
    self.uglySide.call(
        'ritual_set_28QCCachedPathStrokeProperties11strokeWidth', value,
    )

  @lineCap.SET
  def _setLineCap(self, value: QCanvasPainter.LineCap) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::LineCap
    QCCachedPathStrokeProperties::lineCap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.LineCap):
      raise TypeException('lineCap', value, QCanvasPainter.LineCap)
    #  writes the data member QCanvasPainter::LineCap
    #      QCCachedPathStrokeProperties::lineCap
    self.uglySide.call(
        'ritual_set_28QCCachedPathStrokeProperties7lineCap', value.value,
    )

  @lineJoin.SET
  def _setLineJoin(self, value: QCanvasPainter.LineJoin) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::LineJoin
    QCCachedPathStrokeProperties::lineJoin'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.LineJoin):
      raise TypeException('lineJoin', value, QCanvasPainter.LineJoin)
    #  writes the data member QCanvasPainter::LineJoin
    #      QCCachedPathStrokeProperties::lineJoin
    self.uglySide.call(
        'ritual_set_28QCCachedPathStrokeProperties8lineJoin', value.value,
    )

  @renderHints.SET
  def _setRenderHints(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCCachedPathStrokeProperties::renderHints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderHints', value, int)
    #  writes the data member int QCCachedPathStrokeProperties::renderHints
    self.uglySide.call(
        'ritual_set_28QCCachedPathStrokeProperties11renderHints', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCCachedPathStrokeProperties:
    """
    Gives a new QCCachedPathStrokeProperties made by Qt's copy constructor: a
    C++ QCCachedPathStrokeProperties of its own, which Python owns, holding
    what this one holds.
    """
    return QCCachedPathStrokeProperties(self)

  def __deepcopy__(self, memo: dict) -> QCCachedPathStrokeProperties:
    """As '__copy__': C++ copies a QCCachedPathStrokeProperties whole."""
    return QCCachedPathStrokeProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCCachedPathStrokeProperties::QCCachedPathStrokeProperties()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qccachedpathstrokeproperties.html
    """
    #  QCCachedPathStrokeProperties::QCCachedPathStrokeProperties()
    self._noteCreation(
        QCCachedPathStrokeProperties, lambda: Rituals.callFrom(
            'QtCanvasPainter', 'ritual_ZN28QCCachedPathStrokePropertiesC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QCCachedPathStrokeProperties) -> None:
    """
    Notes what was given, for Qt's
    'QCCachedPathStrokeProperties::QCCachedPathStrokeProperties(const
    QCCachedPathStrokeProperties &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qccachedpathstrokeproperties.html

    Parameters
    ----------

    other : QCCachedPathStrokeProperties
      Passed on as a value: Qt reads the C++ QCCachedPathStrokeProperties,
      which stays Python's own.
    """
    #  QCCachedPathStrokeProperties::QCCachedPathStrokeProperties(const
    #      QCCachedPathStrokeProperties &other)
    self._noteCreation(
        QCCachedPathStrokeProperties, lambda: Rituals.callFrom(
            'QtCanvasPainter',
            'ritual_ZN28QCCachedPathStrokePropertiesC1ERKS_',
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
