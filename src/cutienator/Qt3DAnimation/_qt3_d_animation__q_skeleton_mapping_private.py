"""
Qt3DAnimation::QSkeletonMappingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qskeletonmapping_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QSkeletonMappingPrivate to be private: it declares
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


class QSkeletonMappingPrivate(Qt3DAnimation.QAbstractChannelMappingPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QSkeletonMappingPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QSkeletonMappingPrivate.

  It is built on the cute 'Qt3DAnimation::QAbstractChannelMappingPrivate', as
  Qt's Qt3DAnimation::QSkeletonMappingPrivate is built on Qt's
  Qt3DAnimation::QAbstractChannelMappingPrivate, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QSkeletonMappingPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QSkeletonMappingPrivate that Python can read are attributes,
  1 in all: 'm_skeleton'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSkeletonMapping
    *Qt3DAnimation::QSkeletonMappingPrivate::q_func() const': takes in Python
    what 'QSkeletonMapping *Qt3DAnimation::QSkeletonMappingPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QSkeletonMappingPrivate is created at the first
    use, not by 'Qt3DAnimation::QSkeletonMappingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QSkeletonMappingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QSkeletonMappingPrivate'

  #  A C++ Qt3DAnimation::QSkeletonMappingPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QSkeletonMappingPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QSkeletonMappingPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_skeleton = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skeleton.GET
  def _getM_skeleton(self) -> Optional[Qt3DCore.QAbstractSkeleton]:
    """
    Reads Qt's data member 'Qt3DCore::QAbstractSkeleton *
    Qt3DAnimation::QSkeletonMappingPrivate::m_skeleton'.
    """
    #  reads the data member Qt3DCore::QAbstractSkeleton *
    #      Qt3DAnimation::QSkeletonMappingPrivate::m_skeleton
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation23QSkeletonMappingPrivate10m_skeleton',
    )
    return Qt3DCore.QAbstractSkeleton._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skeleton.SET
  def _setM_skeleton(self, value: Qt3DCore.QAbstractSkeleton) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAbstractSkeleton *
    Qt3DAnimation::QSkeletonMappingPrivate::m_skeleton'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAbstractSkeleton, NoneType)):
      raise TypeException(
          'm_skeleton', value, Qt3DCore.QAbstractSkeleton, NoneType)
    #  writes the data member Qt3DCore::QAbstractSkeleton *
    #      Qt3DAnimation::QSkeletonMappingPrivate::m_skeleton
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation23QSkeletonMappingPrivate10m_skeleton',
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
    'Qt3DAnimation::QSkeletonMappingPrivate::QSkeletonMappingPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qskeletonmappingprivate.html
    """
    #  Qt3DAnimation::QSkeletonMappingPrivate::QSkeletonMappingPrivate()
    self._noteCreation(QSkeletonMappingPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation23QSkeletonMappingPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QSkeletonMapping]:
    """
    Calls Qt's 'QSkeletonMapping
    *Qt3DAnimation::QSkeletonMappingPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qskeletonmappingprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QSkeletonMapping]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSkeletonMapping *Qt3DAnimation::QSkeletonMappingPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation23QSkeletonMappingPrivate6q_funcEv',
    )
    return Qt3DAnimation.QSkeletonMapping._cuteAt(address)
