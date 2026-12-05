"""
QRhiStats binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiStats(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiStats: a plain Python object standing in front of
  one C++ QRhiStats.

  C++ hands a QRhiStats around as a copy, so every C++ QRhiStats behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiStats yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QRhiStats that Python can read are
  attributes, 6 in all: 'totalPipelineCreationTime', 'blockCount',
  'allocCount', 'usedBytes', 'unusedBytes', 'totalUsageBytes'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiStats::~QRhiStats()': the destructor: Python removes its C++
    QRhiStats by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRhiStats is created at the first use, not by 'QRhiStats(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiStats back gives a copy the ritual made for
    Python, in a new cute QRhiStats.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiStats'

  #  Qt's '~QRhiStats()'. Naming it makes this a value class: Python owns
  #  every C++ QRhiStats behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QRhiStatsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiStats, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  totalPipelineCreationTime = Field()
  blockCount = Field()
  allocCount = Field()
  usedBytes = Field()
  unusedBytes = Field()
  totalUsageBytes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalPipelineCreationTime.GET
  def _getTotalPipelineCreationTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QRhiStats::totalPipelineCreationTime'.
    """
    #  reads the data member qint64 QRhiStats::totalPipelineCreationTime
    return self.uglySide.call(
        'ritual_get_9QRhiStats25totalPipelineCreationTime',
    )

  @blockCount.GET
  def _getBlockCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiStats::blockCount'.
    """
    #  reads the data member quint32 QRhiStats::blockCount
    return self.uglySide.call('ritual_get_9QRhiStats10blockCount')

  @allocCount.GET
  def _getAllocCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiStats::allocCount'.
    """
    #  reads the data member quint32 QRhiStats::allocCount
    return self.uglySide.call('ritual_get_9QRhiStats10allocCount')

  @usedBytes.GET
  def _getUsedBytes(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiStats::usedBytes'.
    """
    #  reads the data member quint64 QRhiStats::usedBytes
    return self.uglySide.call('ritual_get_9QRhiStats9usedBytes')

  @unusedBytes.GET
  def _getUnusedBytes(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiStats::unusedBytes'.
    """
    #  reads the data member quint64 QRhiStats::unusedBytes
    return self.uglySide.call('ritual_get_9QRhiStats11unusedBytes')

  @totalUsageBytes.GET
  def _getTotalUsageBytes(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiStats::totalUsageBytes'.
    """
    #  reads the data member quint64 QRhiStats::totalUsageBytes
    return self.uglySide.call('ritual_get_9QRhiStats15totalUsageBytes')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalPipelineCreationTime.SET
  def _setTotalPipelineCreationTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QRhiStats::totalPipelineCreationTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalPipelineCreationTime', value, int)
    #  writes the data member qint64 QRhiStats::totalPipelineCreationTime
    self.uglySide.call(
        'ritual_set_9QRhiStats25totalPipelineCreationTime', value,
    )

  @blockCount.SET
  def _setBlockCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiStats::blockCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockCount', value, int)
    #  writes the data member quint32 QRhiStats::blockCount
    self.uglySide.call('ritual_set_9QRhiStats10blockCount', value)

  @allocCount.SET
  def _setAllocCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiStats::allocCount'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allocCount', value, int)
    #  writes the data member quint32 QRhiStats::allocCount
    self.uglySide.call('ritual_set_9QRhiStats10allocCount', value)

  @usedBytes.SET
  def _setUsedBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiStats::usedBytes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('usedBytes', value, int)
    #  writes the data member quint64 QRhiStats::usedBytes
    self.uglySide.call('ritual_set_9QRhiStats9usedBytes', value)

  @unusedBytes.SET
  def _setUnusedBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiStats::unusedBytes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unusedBytes', value, int)
    #  writes the data member quint64 QRhiStats::unusedBytes
    self.uglySide.call('ritual_set_9QRhiStats11unusedBytes', value)

  @totalUsageBytes.SET
  def _setTotalUsageBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiStats::totalUsageBytes'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalUsageBytes', value, int)
    #  writes the data member quint64 QRhiStats::totalUsageBytes
    self.uglySide.call('ritual_set_9QRhiStats15totalUsageBytes', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiStats:
    """
    Gives a new QRhiStats made by Qt's copy constructor: a C++ QRhiStats of
    its own, which Python owns, holding what this one holds.
    """
    return QRhiStats(self)

  def __deepcopy__(self, memo: dict) -> QRhiStats:
    """As '__copy__': C++ copies a QRhiStats whole."""
    return QRhiStats(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiStats::QRhiStats()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrhistats.html#QRhiStats
    """
    #  QRhiStats::QRhiStats()
    self._noteCreation(QRhiStats, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QRhiStatsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiStats) -> None:
    """
    Notes what was given, for Qt's 'QRhiStats::QRhiStats(const QRhiStats
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrhistats.html#QRhiStats

    Parameters
    ----------

    other : QRhiStats
      Passed on as a value: Qt reads the C++ QRhiStats, which stays Python's
      own.
    """
    #  QRhiStats::QRhiStats(const QRhiStats &other)
    self._noteCreation(QRhiStats, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QRhiStatsC1ERKS_', self._valueOf(other),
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
