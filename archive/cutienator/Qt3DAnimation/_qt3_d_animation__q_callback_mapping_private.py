"""
Qt3DAnimation::QCallbackMappingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qcallbackmapping_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QCallbackMappingPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCallbackMappingPrivate(Qt3DAnimation.QAbstractChannelMappingPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QCallbackMappingPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QCallbackMappingPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractChannelMappingPrivate', as
  Qt's Qt3DAnimation::QCallbackMappingPrivate is built on Qt's
  Qt3DAnimation::QAbstractChannelMappingPrivate, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QCallbackMappingPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QCallbackMappingPrivate that Python can read are attributes,
  4 in all: 'm_channelName', 'm_type', 'm_callback', 'm_callbackFlags'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCallbackMapping
    *Qt3DAnimation::QCallbackMappingPrivate::q_func() const': takes in Python
    what 'QCallbackMapping *Qt3DAnimation::QCallbackMappingPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QCallbackMappingPrivate is created at the first
    use, not by 'Qt3DAnimation::QCallbackMappingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QCallbackMappingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QCallbackMappingPrivate'

  #  A C++ Qt3DAnimation::QCallbackMappingPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QCallbackMappingPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QCallbackMappingPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_channelName = Field()
  m_type = Field()
  m_callback = Field()
  m_callbackFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_channelName.GET
  def _getM_channelName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QCallbackMappingPrivate::m_channelName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QCallbackMappingPrivate::m_channelName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation23QCallbackMappingPrivate13m_channelName',
    )

  @m_type.GET
  def _getM_type(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::QCallbackMappingPrivate::m_type'.
    """
    #  reads the data member int
    #      Qt3DAnimation::QCallbackMappingPrivate::m_type
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation23QCallbackMappingPrivate6m_type',
    )

  @m_callback.GET
  def _getM_callback(self) -> Optional[Qt3DAnimation.QAnimationCallback]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::QCallbackMappingPrivate::m_callback'.
    """
    #  reads the data member QAnimationCallback *
    #      Qt3DAnimation::QCallbackMappingPrivate::m_callback
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation23QCallbackMappingPrivate10m_callback',
    )
    return Qt3DAnimation.QAnimationCallback._cuteAt(address)

  @m_callbackFlags.GET
  def _getM_callbackFlags(self) -> Qt3DAnimation.QAnimationCallback.Flags:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::QCallbackMappingPrivate::m_callbackFlags'.
    """
    #  reads the data member QAnimationCallback::Flags
    #      Qt3DAnimation::QCallbackMappingPrivate::m_callbackFlags
    return Qt3DAnimation.QAnimationCallback.Flags(self.uglySide.call(
        'ritual_get_13Qt3DAnimation23QCallbackMappingPrivate15m_callbackFla'
        'gs',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_channelName.SET
  def _setM_channelName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QCallbackMappingPrivate::m_channelName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_channelName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QCallbackMappingPrivate::m_channelName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation23QCallbackMappingPrivate13m_channelName',
        value,
    )

  @m_type.SET
  def _setM_type(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::QCallbackMappingPrivate::m_type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_type', value, int)
    #  writes the data member int
    #      Qt3DAnimation::QCallbackMappingPrivate::m_type
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation23QCallbackMappingPrivate6m_type', value,
    )

  @m_callback.SET
  def _setM_callback(self, value: Qt3DAnimation.QAnimationCallback) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback *
    Qt3DAnimation::QCallbackMappingPrivate::m_callback'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAnimationCallback, NoneType)):
      raise TypeException(
          'm_callback', value, Qt3DAnimation.QAnimationCallback, NoneType)
    #  writes the data member QAnimationCallback *
    #      Qt3DAnimation::QCallbackMappingPrivate::m_callback
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation23QCallbackMappingPrivate10m_callback',
        self._addressOf(value),
    )

  @m_callbackFlags.SET
  def _setM_callbackFlags(
      self,
      value: Qt3DAnimation.QAnimationCallback.Flags,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationCallback::Flags
    Qt3DAnimation::QCallbackMappingPrivate::m_callbackFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationCallback.Flags):
      raise TypeException(
          'm_callbackFlags', value, Qt3DAnimation.QAnimationCallback.Flags)
    #  writes the data member QAnimationCallback::Flags
    #      Qt3DAnimation::QCallbackMappingPrivate::m_callbackFlags
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation23QCallbackMappingPrivate15m_callbackFla'
        'gs',
        value.value,
    )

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
    'Qt3DAnimation::QCallbackMappingPrivate::QCallbackMappingPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmappingprivate.html
    """
    #  Qt3DAnimation::QCallbackMappingPrivate::QCallbackMappingPrivate()
    self._noteCreation(QCallbackMappingPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation23QCallbackMappingPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QCallbackMapping]:
    """
    Calls Qt's 'QCallbackMapping
    *Qt3DAnimation::QCallbackMappingPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qcallbackmappingprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QCallbackMapping]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCallbackMapping *Qt3DAnimation::QCallbackMappingPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation23QCallbackMappingPrivate6q_funcEv',
    )
    return Qt3DAnimation.QCallbackMapping._cuteAt(address)
