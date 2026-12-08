"""
Qt3DAnimation::QCallbackMappingData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qcallbackmapping_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QCallbackMappingData to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCallbackMappingData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::QCallbackMappingData: a plain Python
  object standing in front of one C++ Qt3DAnimation::QCallbackMappingData.

  C++ hands a Qt3DAnimation::QCallbackMappingData around as a copy, so every
  C++ Qt3DAnimation::QCallbackMappingData behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::QCallbackMappingData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DAnimation::QCallbackMappingData that Python can read are attributes, 4
  in all: 'channelName', 'type', 'callback', 'callbackFlags'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DAnimation::QCallbackMappingData::~QCallbackMappingData()': the
    destructor: Python removes its C++ Qt3DAnimation::QCallbackMappingData by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QCallbackMappingData is created at the first use,
    not by 'Qt3DAnimation::QCallbackMappingData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::QCallbackMappingData back gives a copy
    the ritual made for Python, in a new cute
    Qt3DAnimation::QCallbackMappingData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QCallbackMappingData'

  #  Qt's '~Qt3DAnimation::QCallbackMappingData()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DAnimation::QCallbackMappingData
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13Qt3DAnimation20QCallbackMappingDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QCallbackMappingData, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  channelName = Field()
  type = Field()
  callback = Field()
  callbackFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @channelName.GET
  def _getChannelName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QCallbackMappingData::channelName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QCallbackMappingData::channelName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation20QCallbackMappingData11channelName',
    )

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'int Qt3DAnimation::QCallbackMappingData::type'.
    """
    #  reads the data member int Qt3DAnimation::QCallbackMappingData::type
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation20QCallbackMappingData4type',
    )

  @callback.GET
  def _getCallback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::QCallbackMappingData::callback'.
    """
    #  reads the data member QAnimationCallback *
    #      Qt3DAnimation::QCallbackMappingData::callback
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation20QCallbackMappingData8callback',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  @callbackFlags.GET
  def _getCallbackFlags(self) -> Qt3DAnimation.QAnimationCallback.Flags:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::QCallbackMappingData::callbackFlags'.
    """
    #  reads the data member QAnimationCallback::Flags
    #      Qt3DAnimation::QCallbackMappingData::callbackFlags
    return Qt3DAnimation.QAnimationCallback.Flags(self.uglySide.call(
        'ritual_get_13Qt3DAnimation20QCallbackMappingData13callbackFlags',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @channelName.SET
  def _setChannelName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QCallbackMappingData::channelName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('channelName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QCallbackMappingData::channelName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation20QCallbackMappingData11channelName',
        value,
    )

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DAnimation::QCallbackMappingData::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member int Qt3DAnimation::QCallbackMappingData::type
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation20QCallbackMappingData4type', value,
    )

  @callback.SET
  def _setCallback(self, value: Qt3DAnimation.QAnimationCallback) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::QCallbackMappingData::callback'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAnimationCallback, NoneType)):
      raise TypeException(
          'callback', value, Qt3DAnimation.QAnimationCallback, NoneType)
    #  writes the data member QAnimationCallback *
    #      Qt3DAnimation::QCallbackMappingData::callback
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation20QCallbackMappingData8callback',
        self._addressOf(value),
    )

  @callbackFlags.SET
  def _setCallbackFlags(
      self,
      value: Qt3DAnimation.QAnimationCallback.Flags,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::QCallbackMappingData::callbackFlags'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationCallback.Flags):
      raise TypeException(
          'callbackFlags', value, Qt3DAnimation.QAnimationCallback.Flags)
    #  writes the data member QAnimationCallback::Flags
    #      Qt3DAnimation::QCallbackMappingData::callbackFlags
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation20QCallbackMappingData13callbackFlags',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCallbackMappingData:
    """
    Gives a new Qt3DAnimation::QCallbackMappingData made by Qt's copy
    constructor: a C++ Qt3DAnimation::QCallbackMappingData of its own, which
    Python owns, holding what this one holds.
    """
    return QCallbackMappingData(self)

  def __deepcopy__(self, memo: dict) -> QCallbackMappingData:
    """As '__copy__': C++ copies a Qt3DAnimation::QCallbackMappingData whole."""
    return QCallbackMappingData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QCallbackMappingData::QCallbackMappingData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmappingdata.html
    """
    #  Qt3DAnimation::QCallbackMappingData::QCallbackMappingData()
    self._noteCreation(QCallbackMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation20QCallbackMappingDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCallbackMappingData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QCallbackMappingData::QCallbackMappingData(const
    Qt3DAnimation::QCallbackMappingData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmappingdata.html

    Parameters
    ----------

    other : QCallbackMappingData
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::QCallbackMappingData, which stays Python's own.
    """
    #  Qt3DAnimation::QCallbackMappingData::QCallbackMappingData(const
    #      Qt3DAnimation::QCallbackMappingData &other)
    self._noteCreation(QCallbackMappingData, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation20QCallbackMappingDataC1ERKS0_',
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
