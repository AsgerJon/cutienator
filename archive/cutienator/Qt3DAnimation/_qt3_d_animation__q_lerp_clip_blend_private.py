"""
Qt3DAnimation::QLerpClipBlendPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qlerpclipblend_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QLerpClipBlendPrivate to be private: it declares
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


class QLerpClipBlendPrivate(Qt3DAnimation.QAbstractClipBlendNodePrivate):
  """
  The cute side of Qt's Qt3DAnimation::QLerpClipBlendPrivate: a plain Python
  object standing in front of one C++ Qt3DAnimation::QLerpClipBlendPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractClipBlendNodePrivate', as
  Qt's Qt3DAnimation::QLerpClipBlendPrivate is built on Qt's
  Qt3DAnimation::QAbstractClipBlendNodePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QLerpClipBlendPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QLerpClipBlendPrivate that Python can read are attributes, 3
  in all: 'm_startClip', 'm_endClip', 'm_blendFactor'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QLerpClipBlend
    *Qt3DAnimation::QLerpClipBlendPrivate::q_func() const': takes in Python
    what 'QLerpClipBlend *Qt3DAnimation::QLerpClipBlendPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QLerpClipBlendPrivate is created at the first use,
    not by 'Qt3DAnimation::QLerpClipBlendPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QLerpClipBlendPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QLerpClipBlendPrivate'

  #  A C++ Qt3DAnimation::QLerpClipBlendPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QLerpClipBlendPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QLerpClipBlendPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_startClip = Field()
  m_endClip = Field()
  m_blendFactor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_startClip.GET
  def _getM_startClip(
      self,
  ) -> Optional[Qt3DAnimation.QAbstractClipBlendNode]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QLerpClipBlendPrivate::m_startClip'.
    """
    #  reads the data member QAbstractClipBlendNode *
    #      Qt3DAnimation::QLerpClipBlendPrivate::m_startClip
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation21QLerpClipBlendPrivate11m_startClip',
    )
    return Qt3DAnimation.QAbstractClipBlendNode._cuteAt(address)

  @m_endClip.GET
  def _getM_endClip(self) -> Optional[Qt3DAnimation.QAbstractClipBlendNode]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QLerpClipBlendPrivate::m_endClip'.
    """
    #  reads the data member QAbstractClipBlendNode *
    #      Qt3DAnimation::QLerpClipBlendPrivate::m_endClip
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation21QLerpClipBlendPrivate9m_endClip',
    )
    return Qt3DAnimation.QAbstractClipBlendNode._cuteAt(address)

  @m_blendFactor.GET
  def _getM_blendFactor(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QLerpClipBlendPrivate::m_blendFactor'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QLerpClipBlendPrivate::m_blendFactor
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation21QLerpClipBlendPrivate13m_blendFactor',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_startClip.SET
  def _setM_startClip(
      self,
      value: Qt3DAnimation.QAbstractClipBlendNode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QLerpClipBlendPrivate::m_startClip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAbstractClipBlendNode, NoneType)):
      raise TypeException(
          'm_startClip', value, Qt3DAnimation.QAbstractClipBlendNode, NoneType)
    #  writes the data member QAbstractClipBlendNode *
    #      Qt3DAnimation::QLerpClipBlendPrivate::m_startClip
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation21QLerpClipBlendPrivate11m_startClip',
        self._addressOf(value),
    )

  @m_endClip.SET
  def _setM_endClip(
      self,
      value: Qt3DAnimation.QAbstractClipBlendNode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QLerpClipBlendPrivate::m_endClip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAbstractClipBlendNode, NoneType)):
      raise TypeException(
          'm_endClip', value, Qt3DAnimation.QAbstractClipBlendNode, NoneType)
    #  writes the data member QAbstractClipBlendNode *
    #      Qt3DAnimation::QLerpClipBlendPrivate::m_endClip
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation21QLerpClipBlendPrivate9m_endClip',
        self._addressOf(value),
    )

  @m_blendFactor.SET
  def _setM_blendFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QLerpClipBlendPrivate::m_blendFactor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_blendFactor', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QLerpClipBlendPrivate::m_blendFactor
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation21QLerpClipBlendPrivate13m_blendFactor',
        value,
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
    'Qt3DAnimation::QLerpClipBlendPrivate::QLerpClipBlendPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qlerpclipblendprivate.html
    """
    #  Qt3DAnimation::QLerpClipBlendPrivate::QLerpClipBlendPrivate()
    self._noteCreation(QLerpClipBlendPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation21QLerpClipBlendPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QLerpClipBlend]:
    """
    Calls Qt's 'QLerpClipBlend
    *Qt3DAnimation::QLerpClipBlendPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qlerpclipblendprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QLerpClipBlend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLerpClipBlend *Qt3DAnimation::QLerpClipBlendPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation21QLerpClipBlendPrivate6q_funcEv',
    )
    return Qt3DAnimation.QLerpClipBlend._cuteAt(address)
