"""
QRhiStats binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiStats in 'rhi/qrhi.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiStats(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiStats: how long a QRhi took to make its
  pipelines, and how much memory its buffers and textures take.
  'QRhi.statistics()' gives one, as of that moment:

    stats = rhi.statistics()
    print(stats.usedBytes, 'bytes in', stats.allocCount, 'pieces')

  A struct of C++ with data members alone, which a program can make as
  well. C++ hands one around as a copy, so every C++ object behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 6 in all, each a number
  that is 0 in one just made: 'totalPipelineCreationTime', 'blockCount',
  'allocCount', 'usedBytes', 'unusedBytes' and 'totalUsageBytes'; see the
  section 'NAMESPACE'. It can be made from Python, in 2 ways; see
  '__init__'.

  What to expect
  --------------

  - The four numbers of the memory, 'blockCount' to 'unusedBytes', are told
    with Vulkan and Direct 3D 12, and 'totalUsageBytes' with Direct 3D 12
    alone. With every other graphics API they are 0, which says that Qt
    does not know, and not that nothing is in use.
  - The memory is that of the graphics card and that of the computer in
    one.
  - With the Null backend all six are 0.
  - Each attribute is read and written in the C++ object at once. Anything
    but a whole number is refused with 'TypeException', and never reaches
    C++.
  - Qt writes no '==' for the struct: two cute objects are equal where they
    are one object, as Python has it.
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

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_stats_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, each read and written where the C++
  #  object is.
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
    Reads Qt's data member 'qint64 QRhiStats::totalPipelineCreationTime': how
    many milliseconds Qt spent making pipelines so far, those that draw and
    those that calculate; with one graphics API it says nothing about
    another.
    """
    #  reads the data member qint64 QRhiStats::totalPipelineCreationTime
    return self.uglySide.call(
        'ritual_cute_rhi_stats_total_pipeline_creation_time')

  @blockCount.GET
  def _getBlockCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiStats::blockCount': how many blocks
    of memory Qt took from the graphics API.
    """
    #  reads the data member quint32 QRhiStats::blockCount
    return self.uglySide.call('ritual_cute_rhi_stats_block_count')

  @allocCount.GET
  def _getAllocCount(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiStats::allocCount': how many pieces
    of those blocks are handed out, to buffers and textures.
    """
    #  reads the data member quint32 QRhiStats::allocCount
    return self.uglySide.call('ritual_cute_rhi_stats_alloc_count')

  @usedBytes.GET
  def _getUsedBytes(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiStats::usedBytes': how many bytes of
    the blocks are handed out.
    """
    #  reads the data member quint64 QRhiStats::usedBytes
    return self.uglySide.call('ritual_cute_rhi_stats_used_bytes')

  @unusedBytes.GET
  def _getUnusedBytes(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiStats::unusedBytes': how many bytes
    of the blocks are free.
    """
    #  reads the data member quint64 QRhiStats::unusedBytes
    return self.uglySide.call('ritual_cute_rhi_stats_unused_bytes')

  @totalUsageBytes.GET
  def _getTotalUsageBytes(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiStats::totalUsageBytes': how many
    bytes are in use in all, with what lies outside the blocks, as the
    pictures of a window.
    """
    #  reads the data member quint64 QRhiStats::totalUsageBytes
    return self.uglySide.call('ritual_cute_rhi_stats_total_usage_bytes')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @totalPipelineCreationTime.SET
  def _setTotalPipelineCreationTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QRhiStats::totalPipelineCreationTime'.
    Anything but a whole number is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalPipelineCreationTime', value, int)
    #  writes the data member qint64 QRhiStats::totalPipelineCreationTime
    self.uglySide.call(
        'ritual_cute_rhi_stats_set_total_pipeline_creation_time', value)

  @blockCount.SET
  def _setBlockCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiStats::blockCount'. Anything but a
    whole number is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockCount', value, int)
    #  writes the data member quint32 QRhiStats::blockCount
    self.uglySide.call('ritual_cute_rhi_stats_set_block_count', value)

  @allocCount.SET
  def _setAllocCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiStats::allocCount'. Anything but a
    whole number is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allocCount', value, int)
    #  writes the data member quint32 QRhiStats::allocCount
    self.uglySide.call('ritual_cute_rhi_stats_set_alloc_count', value)

  @usedBytes.SET
  def _setUsedBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiStats::usedBytes'. Anything but a
    whole number is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('usedBytes', value, int)
    #  writes the data member quint64 QRhiStats::usedBytes
    self.uglySide.call('ritual_cute_rhi_stats_set_used_bytes', value)

  @unusedBytes.SET
  def _setUnusedBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiStats::unusedBytes'. Anything but a
    whole number is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unusedBytes', value, int)
    #  writes the data member quint64 QRhiStats::unusedBytes
    self.uglySide.call('ritual_cute_rhi_stats_set_unused_bytes', value)

  @totalUsageBytes.SET
  def _setTotalUsageBytes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiStats::totalUsageBytes'. Anything
    but a whole number is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalUsageBytes', value, int)
    #  writes the data member quint64 QRhiStats::totalUsageBytes
    self.uglySide.call('ritual_cute_rhi_stats_set_total_usage_bytes', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiStats:
    """
    Gives a new QRhiStats made by C++'s copy constructor: a C++ object of its
    own, which Python owns, holding what this one holds.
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
    at the first use: every number is 0.
    """
    #  QRhiStats::QRhiStats()
    self._noteCreation(
        QRhiStats, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_stats_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiStats) -> None:
    """
    Calls C++'s copy constructor of QRhiStats at once, as C++ does: it reads
    what it is handed as it is now.

    Parameters
    ----------

    other : QRhiStats
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiStats::QRhiStats(const QRhiStats &other)
    self._noteCreation(
        QRhiStats, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_stats_copy', self._valueOf(other),
        ))
    self._getUglySide()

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
