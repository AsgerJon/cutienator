"""
Qt3DAnimation::QChannelMappingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qchannelmapping_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QChannelMappingData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QChannelMappingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QChannelMappingData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QChannelMappingData.

  C++ hands a Qt3DAnimation::QChannelMappingData around as a copy, so every
  C++ Qt3DAnimation::QChannelMappingData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QChannelMappingData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QChannelMappingData that Python can read are attributes, 5
  in all: 'channelName', 'targetId', 'type', 'componentCount',
  'propertyName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QChannelMappingData::~QChannelMappingData()': the
    destructor: Python removes its C++ Qt3DAnimation::QChannelMappingData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QChannelMappingData is created at the first use,
    not by 'Qt3DAnimation::QChannelMappingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QChannelMappingData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QChannelMappingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QChannelMappingData'

  #  Qt's '~Qt3DAnimation::QChannelMappingData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QChannelMappingData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation19QChannelMappingDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QChannelMappingData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  channelName = Field()
  targetId = Field()
  type = Field()
  componentCount = Field()
  propertyName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @channelName.GET
  def _getChannelName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QChannelMappingData::channelName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QChannelMappingData::channelName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation19QChannelMappingData11channelName',
    )

  @targetId.GET
  def _getTargetId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QChannelMappingData::targetId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QChannelMappingData. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QChannelMappingData::targetId
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation19QChannelMappingData8targetId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int Qt3DAnimation::QChannelMappingData::type'.
    """
    #  reads the data member int Qt3DAnimation::QChannelMappingData::type
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation19QChannelMappingData4type',
    )

  @componentCount.GET
  def _getComponentCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::QChannelMappingData::componentCount'.
    """
    #  reads the data member int
    #      Qt3DAnimation::QChannelMappingData::componentCount
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation19QChannelMappingData14componentCount',
    )

  @propertyName.GET
  def _getPropertyName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    Qt3DAnimation::QChannelMappingData::propertyName'.
    """
    #  reads the data member const char *
    #      Qt3DAnimation::QChannelMappingData::propertyName
    chars = self.uglySide.call(
        'ritual_get_13Qt3DAnimation19QChannelMappingData12propertyName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @channelName.SET
  def _setChannelName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QChannelMappingData::channelName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('channelName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QChannelMappingData::channelName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation19QChannelMappingData11channelName',
        value,
    )

  @targetId.SET
  def _setTargetId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DAnimation::QChannelMappingData::targetId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('targetId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DAnimation::QChannelMappingData::targetId
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation19QChannelMappingData8targetId',
        self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DAnimation::QChannelMappingData::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int Qt3DAnimation::QChannelMappingData::type
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation19QChannelMappingData4type', value,
    )

  @componentCount.SET
  def _setComponentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::QChannelMappingData::componentCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentCount', value, int)
    #  writes the data member int
    #      Qt3DAnimation::QChannelMappingData::componentCount
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation19QChannelMappingData14componentCount',
        value,
    )

  @propertyName.SET
  def _setPropertyName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    Qt3DAnimation::QChannelMappingData::propertyName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('propertyName', value, str)
    #  writes the data member const char *
    #      Qt3DAnimation::QChannelMappingData::propertyName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation19QChannelMappingData12propertyName',
        self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QChannelMappingData:
    """
    Gives a new Qt3DAnimation::QChannelMappingData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QChannelMappingData of its own, which
    Python owns, holding what this one holds.
    """
    return QChannelMappingData(self)

  def __deepcopy__(self, memo: dict) -> QChannelMappingData:
    """As '__copy__': C++ copies a Qt3DAnimation::QChannelMappingData whole."""
    return QChannelMappingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QChannelMappingData::QChannelMappingData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelmappingdata.html
    """
    #  Qt3DAnimation::QChannelMappingData::QChannelMappingData()
    self._noteCreation(QChannelMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation', 'ritual_ZN13Qt3DAnimation19QChannelMappingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QChannelMappingData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QChannelMappingData::QChannelMappingData(const
    Qt3DAnimation::QChannelMappingData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelmappingdata.html

    Parameters
    ----------

    other : QChannelMappingData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QChannelMappingData, which stays Python's own.
    """
    #  Qt3DAnimation::QChannelMappingData::QChannelMappingData(const
    #      Qt3DAnimation::QChannelMappingData &other)
    self._noteCreation(QChannelMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation19QChannelMappingDataC1ERKS0_',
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
