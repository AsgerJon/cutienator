"""
Qt3DRender::QMemoryBarrierPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qmemorybarrier_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QMemoryBarrierPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QMemoryBarrierPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QMemoryBarrierPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QMemoryBarrierPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QMemoryBarrierPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QMemoryBarrierPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QMemoryBarrierPrivate that Python can read are attributes, 1 in
  all: 'm_waitOperations'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMemoryBarrier *Qt3DRender::QMemoryBarrierPrivate::q_func()
    const': takes in Python what 'QMemoryBarrier
    *Qt3DRender::QMemoryBarrierPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QMemoryBarrierPrivate is created at the first use,
    not by 'Qt3DRender::QMemoryBarrierPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QMemoryBarrierPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QMemoryBarrierPrivate'

  #  A C++ Qt3DRender::QMemoryBarrierPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QMemoryBarrierPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QMemoryBarrierPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_waitOperations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_waitOperations.GET
  def _getM_waitOperations(self) -> Qt3DRender.QMemoryBarrier.Operations:
    """
    Reads Qt's data member 'Qt3DRender::QMemoryBarrier::Operations
    Qt3DRender::QMemoryBarrierPrivate::m_waitOperations'.
    """
    #  reads the data member QMemoryBarrier::Operations
    #      Qt3DRender::QMemoryBarrierPrivate::m_waitOperations
    return Qt3DRender.QMemoryBarrier.Operations(self.uglySide.call(
        'ritual_get_10Qt3DRender21QMemoryBarrierPrivate16m_waitOperations',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_waitOperations.SET
  def _setM_waitOperations(
      self,
      value: Qt3DRender.QMemoryBarrier.Operations,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QMemoryBarrier::Operations
    Qt3DRender::QMemoryBarrierPrivate::m_waitOperations'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QMemoryBarrier.Operations):
      raise TypeException(
          'm_waitOperations', value, Qt3DRender.QMemoryBarrier.Operations)
    #  writes the data member QMemoryBarrier::Operations
    #      Qt3DRender::QMemoryBarrierPrivate::m_waitOperations
    self.uglySide.call(
        'ritual_set_10Qt3DRender21QMemoryBarrierPrivate16m_waitOperations',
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
    'Qt3DRender::QMemoryBarrierPrivate::QMemoryBarrierPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qmemorybarrierprivate.html
    """
    #  Qt3DRender::QMemoryBarrierPrivate::QMemoryBarrierPrivate()
    self._noteCreation(QMemoryBarrierPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender21QMemoryBarrierPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QMemoryBarrier]:
    """
    Calls Qt's 'QMemoryBarrier *Qt3DRender::QMemoryBarrierPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qmemorybarrierprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QMemoryBarrier]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMemoryBarrier *Qt3DRender::QMemoryBarrierPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender21QMemoryBarrierPrivate6q_funcEv',
    )
    return Qt3DRender.QMemoryBarrier._cuteAt(address)
