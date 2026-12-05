"""
Qt3DAnimation::QAbstractClipAnimatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractclipanimator_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAbstractClipAnimatorPrivate to be private: it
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
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractClipAnimatorPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAbstractClipAnimatorPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAbstractClipAnimatorPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DAnimation::QAbstractClipAnimatorPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAbstractClipAnimatorPrivate that has
  a ritual and that Python can call so far, 2 names in all: 'canPlay',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DAnimation::QAbstractClipAnimatorPrivate that Python can
  read are attributes, 5 in all: 'm_mapper', 'm_clock', 'm_running',
  'm_loops', 'm_normalizedTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractClipAnimator
    *Qt3DAnimation::QAbstractClipAnimatorPrivate::q_func() const': takes in
    Python what 'QAbstractClipAnimator
    *Qt3DAnimation::QAbstractClipAnimatorPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAbstractClipAnimatorPrivate is created at the
    first use, not by 'Qt3DAnimation::QAbstractClipAnimatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAbstractClipAnimatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAbstractClipAnimatorPrivate'

  #  A C++ Qt3DAnimation::QAbstractClipAnimatorPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAbstractClipAnimatorPrivate'

  #  The functions Qt calls itself that
  #  Qt3DAnimation::QAbstractClipAnimatorPrivate is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'canPlay': (
          ('_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAbstractClipAnimatorPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_mapper = Field()
  m_clock = Field()
  m_running = Field()
  m_loops = Field()
  m_normalizedTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mapper.GET
  def _getM_mapper(self) -> Optional[Qt3DAnimation.QChannelMapper]:
    """
    Reads Qt's data member 'Qt3DAnimation::QChannelMapper *
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_mapper'.
    """
    #  reads the data member Qt3DAnimation::QChannelMapper *
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_mapper
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate8m_mapper',
    )
    return Qt3DAnimation.QChannelMapper._cuteAt(address)

  @m_clock.GET
  def _getM_clock(self) -> Optional[Qt3DAnimation.QClock]:
    """
    Reads Qt's data member 'Qt3DAnimation::QClock *
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_clock'.
    """
    #  reads the data member Qt3DAnimation::QClock *
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_clock
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_clock',
    )
    return Qt3DAnimation.QClock._cuteAt(address)

  @m_running.GET
  def _getM_running(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_running'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_running
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate9m_running',
    )

  @m_loops.GET
  def _getM_loops(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_loops'.
    """
    #  reads the data member int
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_loops
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_loops',
    )

  @m_normalizedTime.GET
  def _getM_normalizedTime(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_normalizedTime'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_normalizedTime
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate16m_normal'
        'izedTime',
    )

  def canPlay(self) -> bool:
    """
    Calls Qt's 'bool Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipanimatorprivate.html
    """
    #  bool Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay() const
    ritual = (
        'ritual_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canP'
          'layEv')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mapper.SET
  def _setM_mapper(self, value: Qt3DAnimation.QChannelMapper) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QChannelMapper *
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_mapper'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QChannelMapper, NoneType)):
      raise TypeException(
          'm_mapper', value, Qt3DAnimation.QChannelMapper, NoneType)
    #  writes the data member Qt3DAnimation::QChannelMapper *
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_mapper
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate8m_mapper',
        self._addressOf(value),
    )

  @m_clock.SET
  def _setM_clock(self, value: Qt3DAnimation.QClock) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QClock *
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_clock'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.QClock, NoneType)):
      raise TypeException('m_clock', value, Qt3DAnimation.QClock, NoneType)
    #  writes the data member Qt3DAnimation::QClock *
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_clock
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_clock',
        self._addressOf(value),
    )

  @m_running.SET
  def _setM_running(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_running'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_running', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_running
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate9m_running',
        value,
    )

  @m_loops.SET
  def _setM_loops(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_loops'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loops', value, int)
    #  writes the data member int
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_loops
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_loops',
        value,
    )

  @m_normalizedTime.SET
  def _setM_normalizedTime(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAbstractClipAnimatorPrivate::m_normalizedTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_normalizedTime', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_normalizedTime
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate16m_normal'
        'izedTime',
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
    'Qt3DAnimation::QAbstractClipAnimatorPrivate::
    QAbstractClipAnimatorPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipanimatorprivate.html
    """
    #  Qt3DAnimation::QAbstractClipAnimatorPrivate::
    #      QAbstractClipAnimatorPrivate()
    self._noteCreation(
        QAbstractClipAnimatorPrivate, lambda: Rituals.callFrom(
            'Qt3DAnimation',
            'ritual_ZN13Qt3DAnimation28QAbstractClipAnimatorPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QAbstractClipAnimator]:
    """
    Calls Qt's 'QAbstractClipAnimator
    *Qt3DAnimation::QAbstractClipAnimatorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractclipanimatorprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QAbstractClipAnimator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractClipAnimator
    #      *Qt3DAnimation::QAbstractClipAnimatorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation28QAbstractClipAnimatorPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAbstractClipAnimator._cuteAt(address)
