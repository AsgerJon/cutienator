"""
QCDebugCounters binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCDebugCounters to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCDebugCounters(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCDebugCounters: a plain Python object standing in
  front of one C++ QCDebugCounters.

  C++ hands a QCDebugCounters around as a copy, so every C++ QCDebugCounters
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCDebugCounters yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QCDebugCounters that Python
  can read are attributes, 13 in all: 'fillDrawCallCount',
  'strokeDrawCallCount', 'textDrawCallCount', 'fillTriangleCount',
  'strokeTriangleCount', 'textTriangleCount', 'drawCallCount',
  'triangleCount', 'imageMemoryUsage', 'imageCount', 'pathGroupCount',
  'cachedSubpathCount', 'cachedPathVertexDataSize'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCDebugCounters::~QCDebugCounters()': the destructor: Python
    removes its C++ QCDebugCounters by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCDebugCounters is created at the first use, not by
    'QCDebugCounters(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCDebugCounters back gives a copy the ritual made for
    Python, in a new cute QCDebugCounters.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCDebugCounters'

  #  Qt's '~QCDebugCounters()'. Naming it makes this a value class: Python
  #  owns every C++ QCDebugCounters behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QCDebugCountersD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCDebugCounters, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  fillDrawCallCount = Field()
  strokeDrawCallCount = Field()
  textDrawCallCount = Field()
  fillTriangleCount = Field()
  strokeTriangleCount = Field()
  textTriangleCount = Field()
  drawCallCount = Field()
  triangleCount = Field()
  imageMemoryUsage = Field()
  imageCount = Field()
  pathGroupCount = Field()
  cachedSubpathCount = Field()
  cachedPathVertexDataSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fillDrawCallCount.GET
  def _getFillDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::fillDrawCallCount'.
    """
    #  reads the data member int QCDebugCounters::fillDrawCallCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters17fillDrawCallCount',
    )

  @strokeDrawCallCount.GET
  def _getStrokeDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::strokeDrawCallCount'.
    """
    #  reads the data member int QCDebugCounters::strokeDrawCallCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters19strokeDrawCallCount',
    )

  @textDrawCallCount.GET
  def _getTextDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::textDrawCallCount'.
    """
    #  reads the data member int QCDebugCounters::textDrawCallCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters17textDrawCallCount',
    )

  @fillTriangleCount.GET
  def _getFillTriangleCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::fillTriangleCount'.
    """
    #  reads the data member int QCDebugCounters::fillTriangleCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters17fillTriangleCount',
    )

  @strokeTriangleCount.GET
  def _getStrokeTriangleCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::strokeTriangleCount'.
    """
    #  reads the data member int QCDebugCounters::strokeTriangleCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters19strokeTriangleCount',
    )

  @textTriangleCount.GET
  def _getTextTriangleCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::textTriangleCount'.
    """
    #  reads the data member int QCDebugCounters::textTriangleCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters17textTriangleCount',
    )

  @drawCallCount.GET
  def _getDrawCallCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::drawCallCount'.
    """
    #  reads the data member int QCDebugCounters::drawCallCount
    return self.uglySide.call('ritual_get_15QCDebugCounters13drawCallCount')

  @triangleCount.GET
  def _getTriangleCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::triangleCount'.
    """
    #  reads the data member int QCDebugCounters::triangleCount
    return self.uglySide.call('ritual_get_15QCDebugCounters13triangleCount')

  @imageMemoryUsage.GET
  def _getImageMemoryUsage(self) -> int:
    """
    Reads Qt's data member 'qsizetype QCDebugCounters::imageMemoryUsage'.
    """
    #  reads the data member qsizetype QCDebugCounters::imageMemoryUsage
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters16imageMemoryUsage',
    )

  @imageCount.GET
  def _getImageCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::imageCount'.
    """
    #  reads the data member int QCDebugCounters::imageCount
    return self.uglySide.call('ritual_get_15QCDebugCounters10imageCount')

  @pathGroupCount.GET
  def _getPathGroupCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::pathGroupCount'.
    """
    #  reads the data member int QCDebugCounters::pathGroupCount
    return self.uglySide.call('ritual_get_15QCDebugCounters14pathGroupCount')

  @cachedSubpathCount.GET
  def _getCachedSubpathCount(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::cachedSubpathCount'.
    """
    #  reads the data member int QCDebugCounters::cachedSubpathCount
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters18cachedSubpathCount',
    )

  @cachedPathVertexDataSize.GET
  def _getCachedPathVertexDataSize(self) -> int:
    """
    Reads Qt's data member 'int QCDebugCounters::cachedPathVertexDataSize'.
    """
    #  reads the data member int QCDebugCounters::cachedPathVertexDataSize
    return self.uglySide.call(
        'ritual_get_15QCDebugCounters24cachedPathVertexDataSize',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fillDrawCallCount.SET
  def _setFillDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::fillDrawCallCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fillDrawCallCount', value, int)
    #  writes the data member int QCDebugCounters::fillDrawCallCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters17fillDrawCallCount', value,
    )

  @strokeDrawCallCount.SET
  def _setStrokeDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::strokeDrawCallCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strokeDrawCallCount', value, int)
    #  writes the data member int QCDebugCounters::strokeDrawCallCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters19strokeDrawCallCount', value,
    )

  @textDrawCallCount.SET
  def _setTextDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::textDrawCallCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textDrawCallCount', value, int)
    #  writes the data member int QCDebugCounters::textDrawCallCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters17textDrawCallCount', value,
    )

  @fillTriangleCount.SET
  def _setFillTriangleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::fillTriangleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fillTriangleCount', value, int)
    #  writes the data member int QCDebugCounters::fillTriangleCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters17fillTriangleCount', value,
    )

  @strokeTriangleCount.SET
  def _setStrokeTriangleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::strokeTriangleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('strokeTriangleCount', value, int)
    #  writes the data member int QCDebugCounters::strokeTriangleCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters19strokeTriangleCount', value,
    )

  @textTriangleCount.SET
  def _setTextTriangleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::textTriangleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('textTriangleCount', value, int)
    #  writes the data member int QCDebugCounters::textTriangleCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters17textTriangleCount', value,
    )

  @drawCallCount.SET
  def _setDrawCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::drawCallCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('drawCallCount', value, int)
    #  writes the data member int QCDebugCounters::drawCallCount
    self.uglySide.call('ritual_set_15QCDebugCounters13drawCallCount', value)

  @triangleCount.SET
  def _setTriangleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::triangleCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('triangleCount', value, int)
    #  writes the data member int QCDebugCounters::triangleCount
    self.uglySide.call('ritual_set_15QCDebugCounters13triangleCount', value)

  @imageMemoryUsage.SET
  def _setImageMemoryUsage(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QCDebugCounters::imageMemoryUsage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('imageMemoryUsage', value, int)
    #  writes the data member qsizetype QCDebugCounters::imageMemoryUsage
    self.uglySide.call(
        'ritual_set_15QCDebugCounters16imageMemoryUsage', value,
    )

  @imageCount.SET
  def _setImageCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::imageCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('imageCount', value, int)
    #  writes the data member int QCDebugCounters::imageCount
    self.uglySide.call('ritual_set_15QCDebugCounters10imageCount', value)

  @pathGroupCount.SET
  def _setPathGroupCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::pathGroupCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathGroupCount', value, int)
    #  writes the data member int QCDebugCounters::pathGroupCount
    self.uglySide.call('ritual_set_15QCDebugCounters14pathGroupCount', value)

  @cachedSubpathCount.SET
  def _setCachedSubpathCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::cachedSubpathCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cachedSubpathCount', value, int)
    #  writes the data member int QCDebugCounters::cachedSubpathCount
    self.uglySide.call(
        'ritual_set_15QCDebugCounters18cachedSubpathCount', value,
    )

  @cachedPathVertexDataSize.SET
  def _setCachedPathVertexDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCDebugCounters::cachedPathVertexDataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cachedPathVertexDataSize', value, int)
    #  writes the data member int QCDebugCounters::cachedPathVertexDataSize
    self.uglySide.call(
        'ritual_set_15QCDebugCounters24cachedPathVertexDataSize', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCDebugCounters:
    """
    Gives a new QCDebugCounters made by Qt's copy constructor: a C++
    QCDebugCounters of its own, which Python owns, holding what this one
    holds.
    """
    return QCDebugCounters(self)

  def __deepcopy__(self, memo: dict) -> QCDebugCounters:
    """As '__copy__': C++ copies a QCDebugCounters whole."""
    return QCDebugCounters(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCDebugCounters::QCDebugCounters()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdebugcounters.html#QCDebugCounters
    """
    #  QCDebugCounters::QCDebugCounters()
    self._noteCreation(QCDebugCounters, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN15QCDebugCountersC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCDebugCounters) -> None:
    """
    Notes what was given, for Qt's 'QCDebugCounters::QCDebugCounters(const
    QCDebugCounters &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcdebugcounters.html#QCDebugCounters

    Parameters
    ----------

    other : QCDebugCounters
      Passed on as a value: Qt reads the C++ QCDebugCounters, which stays
      Python's own.
    """
    #  QCDebugCounters::QCDebugCounters(const QCDebugCounters &other)
    self._noteCreation(QCDebugCounters, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN15QCDebugCountersC1ERKS_',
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
