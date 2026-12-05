"""
Qt3DAnimation::QBlendedClipAnimatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qblendedclipanimator_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QBlendedClipAnimatorPrivate to be private: it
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


class QBlendedClipAnimatorPrivate(Qt3DAnimation.QAbstractClipAnimatorPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QBlendedClipAnimatorPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QBlendedClipAnimatorPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractClipAnimatorPrivate', as
  Qt's Qt3DAnimation::QBlendedClipAnimatorPrivate is built on Qt's
  Qt3DAnimation::QAbstractClipAnimatorPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QBlendedClipAnimatorPrivate that has
  a ritual and that Python can call so far, 1 name in all: 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QBlendedClipAnimatorPrivate that Python can read are
  attributes, 1 in all: 'm_blendTreeRoot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBlendedClipAnimator
    *Qt3DAnimation::QBlendedClipAnimatorPrivate::q_func() const': takes in
    Python what 'QBlendedClipAnimator
    *Qt3DAnimation::QBlendedClipAnimatorPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QBlendedClipAnimatorPrivate is created at the
    first use, not by 'Qt3DAnimation::QBlendedClipAnimatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QBlendedClipAnimatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QBlendedClipAnimatorPrivate'

  #  A C++ Qt3DAnimation::QBlendedClipAnimatorPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QBlendedClipAnimatorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QBlendedClipAnimatorPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_blendTreeRoot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_blendTreeRoot.GET
  def _getM_blendTreeRoot(
      self,
  ) -> Optional[Qt3DAnimation.QAbstractClipBlendNode]:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QBlendedClipAnimatorPrivate::m_blendTreeRoot'.
    """
    #  reads the data member QAbstractClipBlendNode *
    #      Qt3DAnimation::QBlendedClipAnimatorPrivate::m_blendTreeRoot
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QBlendedClipAnimatorPrivate15m_blendTr'
        'eeRoot',
    )
    return Qt3DAnimation.QAbstractClipBlendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_blendTreeRoot.SET
  def _setM_blendTreeRoot(
      self,
      value: Qt3DAnimation.QAbstractClipBlendNode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractClipBlendNode *
    Qt3DAnimation::QBlendedClipAnimatorPrivate::m_blendTreeRoot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QAbstractClipBlendNode, NoneType)):
      raise TypeException(
          'm_blendTreeRoot', value, Qt3DAnimation.QAbstractClipBlendNode, NoneType)
    #  writes the data member QAbstractClipBlendNode *
    #      Qt3DAnimation::QBlendedClipAnimatorPrivate::m_blendTreeRoot
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QBlendedClipAnimatorPrivate15m_blendTr'
        'eeRoot',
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
    'Qt3DAnimation::QBlendedClipAnimatorPrivate::QBlendedClipAnimatorPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qblendedclipanimatorprivate.html
    """
    #  Qt3DAnimation::QBlendedClipAnimatorPrivate::
    #      QBlendedClipAnimatorPrivate()
    self._noteCreation(QBlendedClipAnimatorPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation27QBlendedClipAnimatorPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QBlendedClipAnimator]:
    """
    Calls Qt's 'QBlendedClipAnimator
    *Qt3DAnimation::QBlendedClipAnimatorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qblendedclipanimatorprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QBlendedClipAnimator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBlendedClipAnimator
    #      *Qt3DAnimation::QBlendedClipAnimatorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QBlendedClipAnimatorPrivate6q_funcEv',
    )
    return Qt3DAnimation.QBlendedClipAnimator._cuteAt(address)
