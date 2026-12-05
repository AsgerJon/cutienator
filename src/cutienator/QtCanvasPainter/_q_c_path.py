"""
QCPath binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCPath to be private: it declares the class in a header it calls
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
from . import QCanvasPainter


class QCPath(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCPath: a plain Python object standing in front of
  one C++ QCPath.

  C++ hands a QCPath around as a copy, so every C++ QCPath behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QCPath yet. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCPath that Python can read are
  attributes, 10 in all: 'fillOffset', 'fillCount', 'strokeOffset',
  'strokeCount', 'pointsOffset', 'pointsCount', 'bevelCount', 'winding',
  'isConvex', 'isClosed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCPath::~QCPath()': the destructor: Python removes its C++ QCPath
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCPath is created at the first use, not by 'QCPath(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCPath back gives a copy the ritual made for Python,
    in a new cute QCPath.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCPath'

  #  Qt's '~QCPath()'. Naming it makes this a value class: Python owns every
  #  C++ QCPath behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QCPathD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCPath, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  fillOffset = Field()
  fillCount = Field()
  strokeOffset = Field()
  strokeCount = Field()
  pointsOffset = Field()
  pointsCount = Field()
  bevelCount = Field()
  winding = Field()
  isConvex = Field()
  isClosed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fillOffset.GET
  def _getFillOffset(self) -> int:
    """
    Reads Qt's data member 'int QCPath::fillOffset'.
    """
    #  reads the data member int QCPath::fillOffset
    return self.uglySide.call('ritual_get_6QCPath10fillOffset')

  @fillCount.GET
  def _getFillCount(self) -> int:
    """
    Reads Qt's data member 'int QCPath::fillCount'.
    """
    #  reads the data member int QCPath::fillCount
    return self.uglySide.call('ritual_get_6QCPath9fillCount')

  @strokeOffset.GET
  def _getStrokeOffset(self) -> int:
    """
    Reads Qt's data member 'int QCPath::strokeOffset'.
    """
    #  reads the data member int QCPath::strokeOffset
    return self.uglySide.call('ritual_get_6QCPath12strokeOffset')

  @strokeCount.GET
  def _getStrokeCount(self) -> int:
    """
    Reads Qt's data member 'int QCPath::strokeCount'.
    """
    #  reads the data member int QCPath::strokeCount
    return self.uglySide.call('ritual_get_6QCPath11strokeCount')

  @pointsOffset.GET
  def _getPointsOffset(self) -> int:
    """
    Reads Qt's data member 'int QCPath::pointsOffset'.
    """
    #  reads the data member int QCPath::pointsOffset
    return self.uglySide.call('ritual_get_6QCPath12pointsOffset')

  @pointsCount.GET
  def _getPointsCount(self) -> int:
    """
    Reads Qt's data member 'int QCPath::pointsCount'.
    """
    #  reads the data member int QCPath::pointsCount
    return self.uglySide.call('ritual_get_6QCPath11pointsCount')

  @bevelCount.GET
  def _getBevelCount(self) -> int:
    """
    Reads Qt's data member 'int QCPath::bevelCount'.
    """
    #  reads the data member int QCPath::bevelCount
    return self.uglySide.call('ritual_get_6QCPath10bevelCount')

  @winding.GET
  def _getWinding(self) -> QCanvasPainter.PathWinding:
    """
    Reads Qt's data member 'QCanvasPainter::PathWinding QCPath::winding'.
    """
    #  reads the data member QCanvasPainter::PathWinding QCPath::winding
    return QCanvasPainter.PathWinding(self.uglySide.call(
        'ritual_get_6QCPath7winding',
    ))

  @isConvex.GET
  def _getIsConvex(self) -> bool:
    """
    Reads Qt's data member 'bool QCPath::isConvex'.
    """
    #  reads the data member bool QCPath::isConvex
    return self.uglySide.call('ritual_get_6QCPath8isConvex')

  @isClosed.GET
  def _getIsClosed(self) -> bool:
    """
    Reads Qt's data member 'bool QCPath::isClosed'.
    """
    #  reads the data member bool QCPath::isClosed
    return self.uglySide.call('ritual_get_6QCPath8isClosed')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fillOffset.SET
  def _setFillOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::fillOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fillOffset', value, int)
    #  writes the data member int QCPath::fillOffset
    self.uglySide.call('ritual_set_6QCPath10fillOffset', value)

  @fillCount.SET
  def _setFillCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::fillCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fillCount', value, int)
    #  writes the data member int QCPath::fillCount
    self.uglySide.call('ritual_set_6QCPath9fillCount', value)

  @strokeOffset.SET
  def _setStrokeOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::strokeOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strokeOffset', value, int)
    #  writes the data member int QCPath::strokeOffset
    self.uglySide.call('ritual_set_6QCPath12strokeOffset', value)

  @strokeCount.SET
  def _setStrokeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::strokeCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strokeCount', value, int)
    #  writes the data member int QCPath::strokeCount
    self.uglySide.call('ritual_set_6QCPath11strokeCount', value)

  @pointsOffset.SET
  def _setPointsOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::pointsOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointsOffset', value, int)
    #  writes the data member int QCPath::pointsOffset
    self.uglySide.call('ritual_set_6QCPath12pointsOffset', value)

  @pointsCount.SET
  def _setPointsCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::pointsCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointsCount', value, int)
    #  writes the data member int QCPath::pointsCount
    self.uglySide.call('ritual_set_6QCPath11pointsCount', value)

  @bevelCount.SET
  def _setBevelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCPath::bevelCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bevelCount', value, int)
    #  writes the data member int QCPath::bevelCount
    self.uglySide.call('ritual_set_6QCPath10bevelCount', value)

  @winding.SET
  def _setWinding(self, value: QCanvasPainter.PathWinding) -> None:
    """
    Writes Qt's data member 'QCanvasPainter::PathWinding QCPath::winding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCanvasPainter.PathWinding):
      raise TypeException('winding', value, QCanvasPainter.PathWinding)
    #  writes the data member QCanvasPainter::PathWinding QCPath::winding
    self.uglySide.call('ritual_set_6QCPath7winding', value.value)

  @isConvex.SET
  def _setIsConvex(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCPath::isConvex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isConvex', value, bool)
    #  writes the data member bool QCPath::isConvex
    self.uglySide.call('ritual_set_6QCPath8isConvex', value)

  @isClosed.SET
  def _setIsClosed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCPath::isClosed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isClosed', value, bool)
    #  writes the data member bool QCPath::isClosed
    self.uglySide.call('ritual_set_6QCPath8isClosed', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCPath:
    """
    Gives a new QCPath made by Qt's copy constructor: a C++ QCPath of its
    own, which Python owns, holding what this one holds.
    """
    return QCPath(self)

  def __deepcopy__(self, memo: dict) -> QCPath:
    """As '__copy__': C++ copies a QCPath whole."""
    return QCPath(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCPath::QCPath()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qcpath.html#QCPath
    """
    #  QCPath::QCPath()
    self._noteCreation(QCPath, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN6QCPathC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCPath) -> None:
    """
    Notes what was given, for Qt's 'QCPath::QCPath(const QCPath &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcpath.html#QCPath

    Parameters
    ----------

    other : QCPath
      Passed on as a value: Qt reads the C++ QCPath, which stays Python's
      own.
    """
    #  QCPath::QCPath(const QCPath &other)
    self._noteCreation(QCPath, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN6QCPathC1ERKS_', self._valueOf(other),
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
