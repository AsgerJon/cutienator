"""
Qt3DAnimation::QAdditiveClipBlendPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qadditiveclipblend_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAdditiveClipBlendPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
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


class QAdditiveClipBlendPrivate(Qt3DAnimation.QAbstractClipBlendNodePrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAdditiveClipBlendPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAdditiveClipBlendPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractClipBlendNodePrivate', as
  Qt's Qt3DAnimation::QAdditiveClipBlendPrivate is built on Qt's
  Qt3DAnimation::QAbstractClipBlendNodePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAdditiveClipBlendPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAdditiveClipBlendPrivate that Python can read are
  attributes, 3 in all: 'm_baseClip', 'm_additiveClip', 'm_additiveFactor';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAdditiveClipBlend
    *Qt3DAnimation::QAdditiveClipBlendPrivate::q_func() const': takes in
    Python what 'QAdditiveClipBlend
    *Qt3DAnimation::QAdditiveClipBlendPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAdditiveClipBlendPrivate is created at the first
    use, not by 'Qt3DAnimation::QAdditiveClipBlendPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAdditiveClipBlendPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAdditiveClipBlendPrivate'

  #  A C++ Qt3DAnimation::QAdditiveClipBlendPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAdditiveClipBlendPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAdditiveClipBlendPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_baseClip = Field()
  m_additiveClip = Field()
  m_additiveFactor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseClip.GET
  def _getM_baseClip(self) -> Optional[Qt3DAnimation.QAbstractClipBlendNode]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QAdditiveClipBlendPrivate::m_baseClip'.
    """
    #  reads the data member Qt3DAnimation::QAbstractClipBlendNode *
    #      Qt3DAnimation::QAdditiveClipBlendPrivate::m_baseClip
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAdditiveClipBlendPrivate10m_baseClip',
    )
    return Qt3DAnimation.QAbstractClipBlendNode._cuteAt(address)

  @m_additiveClip.GET
  def _getM_additiveClip(
      self,
  ) -> Optional[Qt3DAnimation.QAbstractClipBlendNode]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveClip'.
    """
    #  reads the data member Qt3DAnimation::QAbstractClipBlendNode *
    #      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveClip
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAdditiveClipBlendPrivate14m_additiveC'
        'lip',
    )
    return Qt3DAnimation.QAbstractClipBlendNode._cuteAt(address)

  @m_additiveFactor.GET
  def _getM_additiveFactor(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveFactor'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveFactor
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAdditiveClipBlendPrivate16m_additiveF'
        'actor',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseClip.SET
  def _setM_baseClip(
      self,
      value: Qt3DAnimation.QAbstractClipBlendNode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QAdditiveClipBlendPrivate::m_baseClip'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAbstractClipBlendNode, NoneType)):
      raise TypeException(
          'm_baseClip', value, Qt3DAnimation.QAbstractClipBlendNode, NoneType)
    #  writes the data member Qt3DAnimation::QAbstractClipBlendNode *
    #      Qt3DAnimation::QAdditiveClipBlendPrivate::m_baseClip
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAdditiveClipBlendPrivate10m_baseClip',
        self._addressOf(value),
    )

  @m_additiveClip.SET
  def _setM_additiveClip(
      self,
      value: Qt3DAnimation.QAbstractClipBlendNode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveClip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAbstractClipBlendNode, NoneType)):
      raise TypeException(
          'm_additiveClip', value, Qt3DAnimation.QAbstractClipBlendNode, NoneType)
    #  writes the data member Qt3DAnimation::QAbstractClipBlendNode *
    #      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveClip
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAdditiveClipBlendPrivate14m_additiveC'
        'lip',
        self._addressOf(value),
    )

  @m_additiveFactor.SET
  def _setM_additiveFactor(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveFactor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_additiveFactor', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveFactor
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAdditiveClipBlendPrivate16m_additiveF'
        'actor',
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
    'Qt3DAnimation::QAdditiveClipBlendPrivate::QAdditiveClipBlendPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qadditiveclipblendprivate.html
    """
    #  Qt3DAnimation::QAdditiveClipBlendPrivate::QAdditiveClipBlendPrivate()
    self._noteCreation(QAdditiveClipBlendPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation25QAdditiveClipBlendPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QAdditiveClipBlend]:
    """
    Calls Qt's 'QAdditiveClipBlend
    *Qt3DAnimation::QAdditiveClipBlendPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qadditiveclipblendprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QAdditiveClipBlend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAdditiveClipBlend *Qt3DAnimation::QAdditiveClipBlendPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QAdditiveClipBlendPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAdditiveClipBlend._cuteAt(address)
