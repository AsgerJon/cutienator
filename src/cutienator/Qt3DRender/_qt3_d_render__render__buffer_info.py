"""
Qt3DRender::Render::BufferInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/bufferutils_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::BufferInfo to be private: it declares the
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
from ..Qt3DCore import Qt3DCore


class BufferInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::BufferInfo: a plain Python object
  standing in front of one C++ Qt3DRender::Render::BufferInfo.

  C++ hands a Qt3DRender::Render::BufferInfo around as a copy, so every C++
  Qt3DRender::Render::BufferInfo behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::BufferInfo yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::BufferInfo that Python can read are attributes, 8 in
  all: 'data', 'type', 'dataSize', 'count', 'byteStride', 'byteOffset',
  'restartEnabled', 'restartIndexValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::BufferInfo::~BufferInfo()': the destructor:
    Python removes its C++ Qt3DRender::Render::BufferInfo by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::BufferInfo is created at the first use, not
    by 'Qt3DRender::Render::BufferInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::BufferInfo back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Render::BufferInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::BufferInfo'

  #  Qt's '~Qt3DRender::Render::BufferInfo()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::BufferInfo behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render10BufferInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::BufferInfo, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  data = Field()
  type = Field()
  dataSize = Field()
  count = Field()
  byteStride = Field()
  byteOffset = Field()
  restartEnabled = Field()
  restartIndexValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray Qt3DRender::Render::BufferInfo::data'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::BufferInfo. It keeps this
    object alive while it is held.
    """
    #  reads the data member QByteArray Qt3DRender::Render::BufferInfo::data
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo4data',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Qt3DCore.QAttribute.VertexBaseType:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DRender::Render::BufferInfo::type'.
    """
    #  reads the data member Qt3DCore::QAttribute::VertexBaseType
    #      Qt3DRender::Render::BufferInfo::type
    return Qt3DCore.QAttribute.VertexBaseType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo4type',
    ))

  @dataSize.GET
  def _getDataSize(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DRender::Render::BufferInfo::dataSize'.
    """
    #  reads the data member uint Qt3DRender::Render::BufferInfo::dataSize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo8dataSize',
    )

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DRender::Render::BufferInfo::count'.
    """
    #  reads the data member uint Qt3DRender::Render::BufferInfo::count
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo5count',
    )

  @byteStride.GET
  def _getByteStride(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DRender::Render::BufferInfo::byteStride'.
    """
    #  reads the data member uint Qt3DRender::Render::BufferInfo::byteStride
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo10byteStride',
    )

  @byteOffset.GET
  def _getByteOffset(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DRender::Render::BufferInfo::byteOffset'.
    """
    #  reads the data member uint Qt3DRender::Render::BufferInfo::byteOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo10byteOffset',
    )

  @restartEnabled.GET
  def _getRestartEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::BufferInfo::restartEnabled'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::BufferInfo::restartEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo14restartEnabled',
    )

  @restartIndexValue.GET
  def _getRestartIndexValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::Render::BufferInfo::restartIndexValue'.
    """
    #  reads the data member int
    #      Qt3DRender::Render::BufferInfo::restartIndexValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10BufferInfo17restartIndexValue',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    Qt3DRender::Render::BufferInfo::data'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray Qt3DRender::Render::BufferInfo::data
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo4data',
        self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: Qt3DCore.QAttribute.VertexBaseType) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DRender::Render::BufferInfo::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAttribute.VertexBaseType):
      raise TypeException('type', value, Qt3DCore.QAttribute.VertexBaseType)
    #  writes the data member Qt3DCore::QAttribute::VertexBaseType
    #      Qt3DRender::Render::BufferInfo::type
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo4type', value.value,
    )

  @dataSize.SET
  def _setDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DRender::Render::BufferInfo::dataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataSize', value, int)
    #  writes the data member uint Qt3DRender::Render::BufferInfo::dataSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo8dataSize', value,
    )

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DRender::Render::BufferInfo::count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member uint Qt3DRender::Render::BufferInfo::count
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo5count', value,
    )

  @byteStride.SET
  def _setByteStride(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::Render::BufferInfo::byteStride'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteStride', value, int)
    #  writes the data member uint Qt3DRender::Render::BufferInfo::byteStride
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo10byteStride', value,
    )

  @byteOffset.SET
  def _setByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::Render::BufferInfo::byteOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('byteOffset', value, int)
    #  writes the data member uint Qt3DRender::Render::BufferInfo::byteOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo10byteOffset', value,
    )

  @restartEnabled.SET
  def _setRestartEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::BufferInfo::restartEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('restartEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::BufferInfo::restartEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo14restartEnabled', value,
    )

  @restartIndexValue.SET
  def _setRestartIndexValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::Render::BufferInfo::restartIndexValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('restartIndexValue', value, int)
    #  writes the data member int
    #      Qt3DRender::Render::BufferInfo::restartIndexValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10BufferInfo17restartIndexValue',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BufferInfo:
    """
    Gives a new Qt3DRender::Render::BufferInfo made by Qt's copy constructor:
    a C++ Qt3DRender::Render::BufferInfo of its own, which Python owns,
    holding what this one holds.
    """
    return BufferInfo(self)

  def __deepcopy__(self, memo: dict) -> BufferInfo:
    """As '__copy__': C++ copies a Qt3DRender::Render::BufferInfo whole."""
    return BufferInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::BufferInfo::BufferInfo()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-bufferinfo.html#BufferInfo
    """
    #  Qt3DRender::Render::BufferInfo::BufferInfo()
    self._noteCreation(BufferInfo, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10BufferInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BufferInfo) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::BufferInfo::BufferInfo(const
    Qt3DRender::Render::BufferInfo &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-bufferinfo.html#BufferInfo

    Parameters
    ----------

    other : BufferInfo
      Passed on as a value: Qt reads the C++ Qt3DRender::Render::BufferInfo,
      which stays Python's own.
    """
    #  Qt3DRender::Render::BufferInfo::BufferInfo(const
    #      Qt3DRender::Render::BufferInfo &other)
    self._noteCreation(BufferInfo, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10BufferInfoC1ERKS1_',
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
