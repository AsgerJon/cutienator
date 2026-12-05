"""
QGridLayoutRowData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGridLayoutRowData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  from . import QGridLayoutBox, QGridLayoutRowInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGridLayoutBox = WAIT['QGridLayoutBox']
  QGridLayoutRowInfo = WAIT['QGridLayoutRowInfo']


class QGridLayoutRowData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGridLayoutRowData: a plain Python object standing in
  front of one C++ QGridLayoutRowData.

  C++ hands a QGridLayoutRowData around as a copy, so every C++
  QGridLayoutRowData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGridLayoutRowData that has a ritual and that Python
  can call so far, 5 names in all: 'reset', 'distributeMultiCells',
  'calculateGeometries', 'totalBox', 'stealBox'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QGridLayoutRowData that
  Python can read are attributes, 5 in all: 'ignore', 'boxes', 'stretches',
  'spacings', 'hasIgnoreFlag'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGridLayoutRowData::~QGridLayoutRowData()': the destructor: Python
    removes its C++ QGridLayoutRowData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGridLayoutRowData is created at the first use, not by
    'QGridLayoutRowData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGridLayoutRowData back gives a copy the ritual made
    for Python, in a new cute QGridLayoutRowData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGridLayoutRowData'

  #  Qt's '~QGridLayoutRowData()'. Naming it makes this a value class: Python
  #  owns every C++ QGridLayoutRowData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGridLayoutRowDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGridLayoutRowData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ignore = Field()
  boxes = Field()
  stretches = Field()
  spacings = Field()
  hasIgnoreFlag = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ignore.GET
  def _getIgnore(self) -> QBitArray:
    """
    Reads Qt's data member 'QBitArray QGridLayoutRowData::ignore' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGridLayoutRowData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBitArray QGridLayoutRowData::ignore
    address = self.uglySide.call('ritual_get_18QGridLayoutRowData6ignore')
    from ..QtCore import QBitArray
    return QBitArray._cuteInside(address, self)

  @boxes.GET
  def _getBoxes(self) -> QList[QGridLayoutBox]:
    """
    Reads Qt's data member 'QList<QGridLayoutBox> QGridLayoutRowData::boxes'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutRowData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QGridLayoutBox> QGridLayoutRowData::boxes
    address = self.uglySide.call('ritual_get_18QGridLayoutRowData5boxes')
    from . import QGridLayoutBox
    return QList[QGridLayoutBox]._cuteInside(address, self)

  @stretches.GET
  def _getStretches(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QGridLayoutRowData::stretches' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutRowData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QGridLayoutRowData::stretches
    address = self.uglySide.call('ritual_get_18QGridLayoutRowData9stretches')
    return QList[int]._cuteInside(address, self)

  @spacings.GET
  def _getSpacings(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QGridLayoutRowData::spacings' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGridLayoutRowData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<qreal> QGridLayoutRowData::spacings
    address = self.uglySide.call('ritual_get_18QGridLayoutRowData8spacings')
    return QList[float]._cuteInside(address, self)

  @hasIgnoreFlag.GET
  def _getHasIgnoreFlag(self) -> bool:
    """
    Reads Qt's data member 'bool QGridLayoutRowData::hasIgnoreFlag'.
    """
    #  reads the data member bool QGridLayoutRowData::hasIgnoreFlag
    return self.uglySide.call(
        'ritual_get_18QGridLayoutRowData13hasIgnoreFlag',
    )

  @overload(int, int)
  def totalBox(self, start: int, end: int) -> QGridLayoutBox:
    """
    Calls Qt's 'QGridLayoutBox QGridLayoutRowData::totalBox(int start, int
    end) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutrowdata.html#totalBox

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    Returns
    -------

    QGridLayoutBox
      A new cute QGridLayoutBox around the copy Qt gave back. Python owns it.
    """
    #  QGridLayoutBox QGridLayoutRowData::totalBox(int start, int end) const
    address = self.uglySide.call(
        'ritual_ZNK18QGridLayoutRowData8totalBoxEii', start, end,
    )
    from . import QGridLayoutBox
    return QGridLayoutBox._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ignore.SET
  def _setIgnore(self, value: QBitArray) -> None:
    """
    Writes Qt's data member 'QBitArray QGridLayoutRowData::ignore'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QBitArray
    if not isinstance(value, QBitArray):
      raise TypeException('ignore', value, QBitArray)
    #  writes the data member QBitArray QGridLayoutRowData::ignore
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowData6ignore', self._valueOf(value),
    )

  @boxes.SET
  def _setBoxes(self, value: QList[QGridLayoutBox]) -> None:
    """
    Writes Qt's data member 'QList<QGridLayoutBox>
    QGridLayoutRowData::boxes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QGridLayoutBox
    if isinstance(value, (list, tuple)):
      value = QList[QGridLayoutBox](value)
    if not isinstance(value, QList[QGridLayoutBox]):
      raise TypeException('boxes', value, QList[QGridLayoutBox])
    #  writes the data member QList<QGridLayoutBox> QGridLayoutRowData::boxes
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowData5boxes', self._valueOf(value),
    )

  @stretches.SET
  def _setStretches(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QGridLayoutRowData::stretches'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('stretches', value, QList[int])
    #  writes the data member QList<int> QGridLayoutRowData::stretches
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowData9stretches', self._valueOf(value),
    )

  @spacings.SET
  def _setSpacings(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal> QGridLayoutRowData::spacings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('spacings', value, QList[float])
    #  writes the data member QList<qreal> QGridLayoutRowData::spacings
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowData8spacings', self._valueOf(value),
    )

  @hasIgnoreFlag.SET
  def _setHasIgnoreFlag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGridLayoutRowData::hasIgnoreFlag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasIgnoreFlag', value, bool)
    #  writes the data member bool QGridLayoutRowData::hasIgnoreFlag
    self.uglySide.call(
        'ritual_set_18QGridLayoutRowData13hasIgnoreFlag', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGridLayoutRowData:
    """
    Gives a new QGridLayoutRowData made by Qt's copy constructor: a C++
    QGridLayoutRowData of its own, which Python owns, holding what this one
    holds.
    """
    return QGridLayoutRowData(self)

  def __deepcopy__(self, memo: dict) -> QGridLayoutRowData:
    """As '__copy__': C++ copies a QGridLayoutRowData whole."""
    return QGridLayoutRowData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutRowData::QGridLayoutRowData()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutrowdata.html#QGridLayoutRowData
    """
    #  QGridLayoutRowData::QGridLayoutRowData()
    self._noteCreation(QGridLayoutRowData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QGridLayoutRowDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGridLayoutRowData) -> None:
    """
    Notes what was given, for Qt's
    'QGridLayoutRowData::QGridLayoutRowData(const QGridLayoutRowData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutrowdata.html#QGridLayoutRowData

    Parameters
    ----------

    other : QGridLayoutRowData
      Passed on as a value: Qt reads the C++ QGridLayoutRowData, which stays
      Python's own.
    """
    #  QGridLayoutRowData::QGridLayoutRowData(const QGridLayoutRowData
    #      &other)
    self._noteCreation(QGridLayoutRowData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QGridLayoutRowDataC1ERKS_',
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

  @overload(int)
  def reset(self, count: int) -> None:
    """
    Calls Qt's 'void QGridLayoutRowData::reset(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutrowdata.html#reset

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QGridLayoutRowData::reset(int count)
    self.uglySide.call('ritual_ZN18QGridLayoutRowData5resetEi', count)

  @overload(QGridLayoutRowInfo, bool)
  def distributeMultiCells(
      self,
      rowInfo: QGridLayoutRowInfo,
      snapToPixelGrid: bool,
  ) -> None:
    """
    Calls Qt's 'void QGridLayoutRowData::distributeMultiCells(const
    QGridLayoutRowInfo &rowInfo, bool snapToPixelGrid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutrowdata.html#distributeMultiCells

    Parameters
    ----------

    rowInfo : QGridLayoutRowInfo
      Passed on as a value: Qt reads the C++ QGridLayoutRowInfo, which stays
      Python's own.

    snapToPixelGrid : bool
      Passed on as it is.
    """
    #  void QGridLayoutRowData::distributeMultiCells(const QGridLayoutRowInfo
    #      &rowInfo, bool snapToPixelGrid)
    self.uglySide.call(
        'ritual_ZN18QGridLayoutRowData20distributeMultiCellsERK18QGridLayou'
        'tRowInfob',
        self._valueOf(rowInfo), snapToPixelGrid,
    )

  @overload(int, int, float, QGridLayoutBox, QGridLayoutRowInfo, bool)
  def calculateGeometries(
      self,
      start: int,
      end: int,
      targetSize: float,
      totalBox: QGridLayoutBox,
      rowInfo: QGridLayoutRowInfo,
      snapToPixelGrid: bool,
  ) -> Tuple[float, float, float]:
    """
    Calls Qt's 'void QGridLayoutRowData::calculateGeometries(int start, int
    end, qreal targetSize, qreal *positions, qreal *sizes, qreal *descents,
    const QGridLayoutBox &totalBox, const QGridLayoutRowInfo &rowInfo, bool
    snapToPixelGrid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgridlayoutrowdata.html#calculateGeometries

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    targetSize : float
      Passed on as it is.

    totalBox : QGridLayoutBox
      Passed on as a value: Qt reads the C++ QGridLayoutBox, which stays
      Python's own.

    rowInfo : QGridLayoutRowInfo
      Passed on as a value: Qt reads the C++ QGridLayoutRowInfo, which stays
      Python's own.

    snapToPixelGrid : bool
      Passed on as it is.

    Returns
    -------

    Tuple[float, float, float]
      What Qt left in 'positions', 'sizes' and 'descents', in that order.
    """
    #  void QGridLayoutRowData::calculateGeometries(int start, int end, qreal
    #      targetSize, qreal *positions, qreal *sizes, qreal *descents, const
    #      QGridLayoutBox &totalBox, const QGridLayoutRowInfo &rowInfo, bool
    #      snapToPixelGrid)
    positions = ctypes.c_double()
    sizes = ctypes.c_double()
    descents = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN18QGridLayoutRowData19calculateGeometriesEiidPdS0_S0_RK14'
        'QGridLayoutBoxRK18QGridLayoutRowInfob',
        start, end, targetSize, ctypes.addressof(positions),
        ctypes.addressof(sizes), ctypes.addressof(descents),
        self._valueOf(totalBox), self._valueOf(rowInfo), snapToPixelGrid,
    )
    return positions.value, sizes.value, descents.value

  @overload(int, int, int)
  def stealBox(
      self,
      start: int,
      end: int,
      which: int,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void QGridLayoutRowData::stealBox(int start, int end, int
    which, qreal *positions, qreal *sizes)'.

    Qt's own words: https://doc.qt.io/qt-6/qgridlayoutrowdata.html#stealBox

    Parameters
    ----------

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.

    which : int
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'positions' and 'sizes', in that order.
    """
    #  void QGridLayoutRowData::stealBox(int start, int end, int which, qreal
    #      *positions, qreal *sizes)
    positions = ctypes.c_double()
    sizes = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZN18QGridLayoutRowData8stealBoxEiiiPdS0_',
        start, end, which, ctypes.addressof(positions),
        ctypes.addressof(sizes),
    )
    return positions.value, sizes.value
