"""
Qt3DAnimation::QAbstractClipBlendNodePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractclipblendnode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAbstractClipBlendNodePrivate to be private: it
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
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAbstractClipBlendNodePrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAbstractClipBlendNodePrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAbstractClipBlendNodePrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DAnimation::QAbstractClipBlendNodePrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAbstractClipBlendNodePrivate that
  has a ritual and that Python can call so far, 1 name in all: 'q_func'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAbstractClipBlendNodePrivate that Python can read are
  attributes, 1 in all: 'm_clips'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractClipBlendNode
    *Qt3DAnimation::QAbstractClipBlendNodePrivate::q_func() const': takes in
    Python what 'QAbstractClipBlendNode
    *Qt3DAnimation::QAbstractClipBlendNodePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAbstractClipBlendNodePrivate is created at the
    first use, not by 'Qt3DAnimation::QAbstractClipBlendNodePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DAnimation::QAbstractClipBlendNodePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAbstractClipBlendNodePrivate'

  #  A C++ Qt3DAnimation::QAbstractClipBlendNodePrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAbstractClipBlendNodePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAbstractClipBlendNodePrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_clips = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clips.GET
  def _getM_clips(self) -> QList[Qt3DAnimation.QAbstractAnimationClip]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::QAbstractAnimationClip *>
    Qt3DAnimation::QAbstractClipBlendNodePrivate::m_clips' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAbstractClipBlendNodePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationClip *>
    #      Qt3DAnimation::QAbstractClipBlendNodePrivate::m_clips
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation29QAbstractClipBlendNodePrivate7m_clips',
    )
    return QList[Qt3DAnimation.QAbstractAnimationClip]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_clips.SET
  def _setM_clips(
      self,
      value: QList[Qt3DAnimation.QAbstractAnimationClip],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::QAbstractAnimationClip *>
    Qt3DAnimation::QAbstractClipBlendNodePrivate::m_clips'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.QAbstractAnimationClip](value)
    if not isinstance(value, QList[Qt3DAnimation.QAbstractAnimationClip]):
      raise TypeException(
          'm_clips', value, QList[Qt3DAnimation.QAbstractAnimationClip])
    #  writes the data member QList<QAbstractAnimationClip *>
    #      Qt3DAnimation::QAbstractClipBlendNodePrivate::m_clips
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation29QAbstractClipBlendNodePrivate7m_clips',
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
    'Qt3DAnimation::QAbstractClipBlendNodePrivate::
    QAbstractClipBlendNodePrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipblendnodeprivate.html
    """
    #  Qt3DAnimation::QAbstractClipBlendNodePrivate::
    #      QAbstractClipBlendNodePrivate()
    self._noteCreation(
        QAbstractClipBlendNodePrivate, lambda: Rituals.callFrom(
            'Qt3DAnimation',
            'ritual_ZN13Qt3DAnimation29QAbstractClipBlendNodePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QAbstractClipBlendNode]:
    """
    Calls Qt's 'QAbstractClipBlendNode
    *Qt3DAnimation::QAbstractClipBlendNodePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipblendnodeprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QAbstractClipBlendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractClipBlendNode
    #      *Qt3DAnimation::QAbstractClipBlendNodePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation29QAbstractClipBlendNodePrivate6q_funcEv',
    )
    return Qt3DAnimation.QAbstractClipBlendNode._cuteAt(address)
