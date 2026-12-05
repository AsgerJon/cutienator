"""
Qt3DAnimation::QClipBlendValuePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qclipblendvalue_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QClipBlendValuePrivate to be private: it declares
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


class QClipBlendValuePrivate(Qt3DAnimation.QAbstractClipBlendNodePrivate):
  """
  The cute side of Qt's Qt3DAnimation::QClipBlendValuePrivate: a plain Python
  object standing in front of one C++ Qt3DAnimation::QClipBlendValuePrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractClipBlendNodePrivate', as
  Qt's Qt3DAnimation::QClipBlendValuePrivate is built on Qt's
  Qt3DAnimation::QAbstractClipBlendNodePrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QClipBlendValuePrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QClipBlendValuePrivate that Python can read are attributes,
  1 in all: 'm_clip'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QClipBlendValue
    *Qt3DAnimation::QClipBlendValuePrivate::q_func() const': takes in Python
    what 'QClipBlendValue *Qt3DAnimation::QClipBlendValuePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QClipBlendValuePrivate is created at the first
    use, not by 'Qt3DAnimation::QClipBlendValuePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QClipBlendValuePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QClipBlendValuePrivate'

  #  A C++ Qt3DAnimation::QClipBlendValuePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QClipBlendValuePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QClipBlendValuePrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_clip = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clip.GET
  def _getM_clip(self) -> Optional[Qt3DAnimation.QAbstractAnimationClip]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractAnimationClip *
    Qt3DAnimation::QClipBlendValuePrivate::m_clip'.
    """
    #  reads the data member Qt3DAnimation::QAbstractAnimationClip *
    #      Qt3DAnimation::QClipBlendValuePrivate::m_clip
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QClipBlendValuePrivate6m_clip',
    )
    return Qt3DAnimation.QAbstractAnimationClip._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clip.SET
  def _setM_clip(self, value: Qt3DAnimation.QAbstractAnimationClip) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractAnimationClip *
    Qt3DAnimation::QClipBlendValuePrivate::m_clip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAbstractAnimationClip, NoneType)):
      raise TypeException(
          'm_clip', value, Qt3DAnimation.QAbstractAnimationClip, NoneType)
    #  writes the data member Qt3DAnimation::QAbstractAnimationClip *
    #      Qt3DAnimation::QClipBlendValuePrivate::m_clip
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QClipBlendValuePrivate6m_clip',
        self._addressOf(value),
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
    'Qt3DAnimation::QClipBlendValuePrivate::QClipBlendValuePrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qclipblendvalueprivate.html
    """
    #  Qt3DAnimation::QClipBlendValuePrivate::QClipBlendValuePrivate()
    self._noteCreation(QClipBlendValuePrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation22QClipBlendValuePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QClipBlendValue]:
    """
    Calls Qt's 'QClipBlendValue
    *Qt3DAnimation::QClipBlendValuePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qclipblendvalueprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QClipBlendValue]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QClipBlendValue *Qt3DAnimation::QClipBlendValuePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation22QClipBlendValuePrivate6q_funcEv',
    )
    return Qt3DAnimation.QClipBlendValue._cuteAt(address)
