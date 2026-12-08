"""
Qt3DAnimation::QAnimationClipPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationclip_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAnimationClipPrivate to be private: it declares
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


class QAnimationClipPrivate(Qt3DAnimation.QAbstractAnimationClipPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationClipPrivate: a plain Python
  object standing in front of one C++ Qt3DAnimation::QAnimationClipPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractAnimationClipPrivate', as
  Qt's Qt3DAnimation::QAnimationClipPrivate is built on Qt's
  Qt3DAnimation::QAbstractAnimationClipPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAnimationClipPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAnimationClipPrivate that Python can read are attributes, 1
  in all: 'm_clipData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAnimationClip
    *Qt3DAnimation::QAnimationClipPrivate::q_func() const': takes in Python
    what 'QAnimationClip *Qt3DAnimation::QAnimationClipPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationClipPrivate is created at the first use,
    not by 'Qt3DAnimation::QAnimationClipPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAnimationClipPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationClipPrivate'

  #  A C++ Qt3DAnimation::QAnimationClipPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAnimationClipPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAnimationClipPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_clipData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clipData.GET
  def _getM_clipData(self) -> Qt3DAnimation.QAnimationClipData:
    """
    Reads Qt's data member 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::QAnimationClipPrivate::m_clipData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QAnimationClipPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QAnimationClipData
    #      Qt3DAnimation::QAnimationClipPrivate::m_clipData
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation21QAnimationClipPrivate10m_clipData',
    )
    return Qt3DAnimation.QAnimationClipData._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clipData.SET
  def _setM_clipData(self, value: Qt3DAnimation.QAnimationClipData) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAnimationClipData
    Qt3DAnimation::QAnimationClipPrivate::m_clipData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAnimationClipData):
      raise TypeException(
          'm_clipData', value, Qt3DAnimation.QAnimationClipData)
    #  writes the data member QAnimationClipData
    #      Qt3DAnimation::QAnimationClipPrivate::m_clipData
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation21QAnimationClipPrivate10m_clipData',
        self._valueOf(value),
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
    'Qt3DAnimation::QAnimationClipPrivate::QAnimationClipPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipprivate.html
    """
    #  Qt3DAnimation::QAnimationClipPrivate::QAnimationClipPrivate()
    self._noteCreation(QAnimationClipPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation21QAnimationClipPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QAnimationClip]:
    """
    Calls Qt's 'QAnimationClip
    *Qt3DAnimation::QAnimationClipPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationclipprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationClip]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationClip *Qt3DAnimation::QAnimationClipPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation21QAnimationClipPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAnimationClip._cuteAt(address)
