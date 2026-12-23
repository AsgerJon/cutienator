"""
QContiguousCacheData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcontiguouscache.h, Qt 6.12.0. Changes made here are lost, save
#  'allocateData', 'freeData', written by hand on 2026-12-23, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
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


class QContiguousCacheData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QContiguousCacheData: a plain Python object standing
  in front of one C++ QContiguousCacheData.

  What exists
  -----------

  Every function of Qt's QContiguousCacheData that has a ritual and that
  Python can call so far, 2 names in all: 'allocateData', 'freeData'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QContiguousCacheData that Python can read are attributes, 4 in all:
  'alloc', 'count', 'start', 'offset'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QContiguousCacheData is created at the first use, not by
    'QContiguousCacheData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QContiguousCacheData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int)
  def allocateData(
      size: int,
      alignment: int,
  ) -> Optional[QContiguousCacheData]:
    """
    Calls Qt's 'QContiguousCacheData
    *QContiguousCacheData::allocateData(qsizetype size, qsizetype
    alignment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontiguouscachedata.html#allocateData

    Parameters
    ----------

    size : int
      Passed on as it is.

    alignment : int
      Passed on as it is.

    Returns
    -------

    Optional[QContiguousCacheData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QContiguousCacheData *QContiguousCacheData::allocateData(qsizetype
    #      size, qsizetype alignment)
    #  Qt writes a QContiguousCacheData there: five numbers.
    least = 5 * ctypes.sizeof(ctypes.c_ssize_t)
    if size < least or alignment < 1 or alignment & (alignment - 1):
      infoSpec = """%d bytes at multiples of %d: a QContiguousCacheData is at
        least %d, and an alignment is 1, 2, 4, 8 or a higher power of 2"""
      info = infoSpec % (size, alignment, least)
      raise ValueError(' '.join(info.split()))
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN20QContiguousCacheData12allocateDataExx',
        size, alignment,
    )
    cuteSide = QContiguousCacheData._cuteAt(address)
    cuteSide.__is_allocated__ = True
    return cuteSide

  @staticmethod
  @overload(THIS)
  @overload(NoneType)
  def freeData(data: Optional[QContiguousCacheData]) -> None:
    """
    Calls Qt's 'void QContiguousCacheData::freeData(QContiguousCacheData
    *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qcontiguouscachedata.html#freeData

    Parameters
    ----------

    data : Optional[QContiguousCacheData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QContiguousCacheData::freeData(QContiguousCacheData *data)
    if data is None:
      return
    if not data.__is_allocated__:
      info = """This QContiguousCacheData was not given by
        'allocateData': Qt frees here what 'allocateData' gave"""
      raise ValueError(' '.join(info.split()))
    Rituals.callFrom(
        'QtCore', 'ritual_ZN20QContiguousCacheData8freeDataEPS_',
        CuteMixin._addressOf(data),
    )
    data.uglySide.setEmptied("'freeData' freed it")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QContiguousCacheData'

  #  Fallback Variables

  #  Whether 'allocateData' gave it, so that 'freeData' can free it.
  __is_allocated__ = False

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QContiguousCacheData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  alloc = Field()
  count = Field()
  start = Field()
  offset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alloc.GET
  def _getAlloc(self) -> int:
    """
    Reads Qt's data member 'qsizetype QContiguousCacheData::alloc'.
    """
    #  reads the data member qsizetype QContiguousCacheData::alloc
    return self.uglySide.call('ritual_get_20QContiguousCacheData5alloc')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QContiguousCacheData::count'.
    """
    #  reads the data member qsizetype QContiguousCacheData::count
    return self.uglySide.call('ritual_get_20QContiguousCacheData5count')

  @start.GET
  def _getStart(self) -> int:
    """
    Reads Qt's data member 'qsizetype QContiguousCacheData::start'.
    """
    #  reads the data member qsizetype QContiguousCacheData::start
    return self.uglySide.call('ritual_get_20QContiguousCacheData5start')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QContiguousCacheData::offset'.
    """
    #  reads the data member qsizetype QContiguousCacheData::offset
    return self.uglySide.call('ritual_get_20QContiguousCacheData6offset')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alloc.SET
  def _setAlloc(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QContiguousCacheData::alloc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alloc', value, int)
    #  writes the data member qsizetype QContiguousCacheData::alloc
    self.uglySide.call('ritual_set_20QContiguousCacheData5alloc', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QContiguousCacheData::count'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member qsizetype QContiguousCacheData::count
    self.uglySide.call('ritual_set_20QContiguousCacheData5count', value)

  @start.SET
  def _setStart(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QContiguousCacheData::start'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('start', value, int)
    #  writes the data member qsizetype QContiguousCacheData::start
    self.uglySide.call('ritual_set_20QContiguousCacheData5start', value)

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QContiguousCacheData::offset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member qsizetype QContiguousCacheData::offset
    self.uglySide.call('ritual_set_20QContiguousCacheData6offset', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QContiguousCacheData::QContiguousCacheData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontiguouscachedata.html#QContiguousCacheData
    """
    #  QContiguousCacheData::QContiguousCacheData()
    self._noteCreation(QContiguousCacheData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN20QContiguousCacheDataC1Ev',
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
