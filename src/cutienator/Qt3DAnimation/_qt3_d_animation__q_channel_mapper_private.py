"""
Qt3DAnimation::QChannelMapperPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qchannelmapper_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QChannelMapperPrivate to be private: it declares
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
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QChannelMapperPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DAnimation::QChannelMapperPrivate: a plain Python
  object standing in front of one C++ Qt3DAnimation::QChannelMapperPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DAnimation::QChannelMapperPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QChannelMapperPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QChannelMapperPrivate that Python can read are attributes, 1
  in all: 'm_mappings'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QChannelMapper
    *Qt3DAnimation::QChannelMapperPrivate::q_func() const': takes in Python
    what 'QChannelMapper *Qt3DAnimation::QChannelMapperPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QChannelMapperPrivate is created at the first use,
    not by 'Qt3DAnimation::QChannelMapperPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QChannelMapperPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QChannelMapperPrivate'

  #  A C++ Qt3DAnimation::QChannelMapperPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QChannelMapperPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QChannelMapperPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_mappings = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mappings.GET
  def _getM_mappings(self) -> QList[Qt3DAnimation.QAbstractChannelMapping]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::QAbstractChannelMapping *>
    Qt3DAnimation::QChannelMapperPrivate::m_mappings' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DAnimation::QChannelMapperPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QAbstractChannelMapping *>
    #      Qt3DAnimation::QChannelMapperPrivate::m_mappings
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation21QChannelMapperPrivate10m_mappings',
    )
    return QList[Qt3DAnimation.QAbstractChannelMapping]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mappings.SET
  def _setM_mappings(
      self,
      value: QList[Qt3DAnimation.QAbstractChannelMapping],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::QAbstractChannelMapping *>
    Qt3DAnimation::QChannelMapperPrivate::m_mappings'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.QAbstractChannelMapping](value)
    if not isinstance(value, QList[Qt3DAnimation.QAbstractChannelMapping]):
      raise TypeException(
          'm_mappings', value, QList[Qt3DAnimation.QAbstractChannelMapping])
    #  writes the data member QList<QAbstractChannelMapping *>
    #      Qt3DAnimation::QChannelMapperPrivate::m_mappings
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation21QChannelMapperPrivate10m_mappings',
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
    'Qt3DAnimation::QChannelMapperPrivate::QChannelMapperPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelmapperprivate.html
    """
    #  Qt3DAnimation::QChannelMapperPrivate::QChannelMapperPrivate()
    self._noteCreation(QChannelMapperPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation21QChannelMapperPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DAnimation.QChannelMapper]:
    """
    Calls Qt's 'QChannelMapper
    *Qt3DAnimation::QChannelMapperPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qchannelmapperprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QChannelMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QChannelMapper *Qt3DAnimation::QChannelMapperPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation21QChannelMapperPrivate6q_funcEv',
    )
    return Qt3DAnimation.QChannelMapper._cuteAt(address)
