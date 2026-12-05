"""
Qt3DRender::QWaitFencePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qwaitfence_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QWaitFencePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import Qt3DRender


class QWaitFencePrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QWaitFencePrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QWaitFencePrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QWaitFencePrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DRender::QWaitFencePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QWaitFencePrivate that Python can read are attributes, 4 in
  all: 'm_handleType', 'm_handle', 'm_waitOnCPU', 'm_timeout'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QWaitFencePrivate is created at the first use, not by
    'Qt3DRender::QWaitFencePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QWaitFencePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QWaitFencePrivate'

  #  A C++ Qt3DRender::QWaitFencePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QWaitFencePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QWaitFencePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_handleType = Field()
  m_handle = Field()
  m_waitOnCPU = Field()
  m_timeout = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handleType.GET
  def _getM_handleType(self) -> Qt3DRender.QWaitFence.HandleType:
    """
    Reads Qt's data member 'Qt3DRender::QWaitFence::HandleType
    Qt3DRender::QWaitFencePrivate::m_handleType'.
    """
    #  reads the data member QWaitFence::HandleType
    #      Qt3DRender::QWaitFencePrivate::m_handleType
    return Qt3DRender.QWaitFence.HandleType(self.uglySide.call(
        'ritual_get_10Qt3DRender17QWaitFencePrivate12m_handleType',
    ))

  @m_handle.GET
  def _getM_handle(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant Qt3DRender::QWaitFencePrivate::m_handle'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QWaitFencePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant Qt3DRender::QWaitFencePrivate::m_handle
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QWaitFencePrivate8m_handle',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_waitOnCPU.GET
  def _getM_waitOnCPU(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::QWaitFencePrivate::m_waitOnCPU'.
    """
    #  reads the data member bool Qt3DRender::QWaitFencePrivate::m_waitOnCPU
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QWaitFencePrivate11m_waitOnCPU',
    )

  @m_timeout.GET
  def _getM_timeout(self) -> int:
    """
    Reads Qt's data member 'quint64
    Qt3DRender::QWaitFencePrivate::m_timeout'.
    """
    #  reads the data member quint64 Qt3DRender::QWaitFencePrivate::m_timeout
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QWaitFencePrivate9m_timeout',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handleType.SET
  def _setM_handleType(
      self,
      value: Qt3DRender.QWaitFence.HandleType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QWaitFence::HandleType
    Qt3DRender::QWaitFencePrivate::m_handleType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QWaitFence.HandleType):
      raise TypeException(
          'm_handleType', value, Qt3DRender.QWaitFence.HandleType)
    #  writes the data member QWaitFence::HandleType
    #      Qt3DRender::QWaitFencePrivate::m_handleType
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QWaitFencePrivate12m_handleType',
        value.value,
    )

  @m_handle.SET
  def _setM_handle(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DRender::QWaitFencePrivate::m_handle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_handle', value, QVariant)
    #  writes the data member QVariant
    #      Qt3DRender::QWaitFencePrivate::m_handle
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QWaitFencePrivate8m_handle',
        self._valueOf(value),
    )

  @m_waitOnCPU.SET
  def _setM_waitOnCPU(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QWaitFencePrivate::m_waitOnCPU'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_waitOnCPU', value, bool)
    #  writes the data member bool Qt3DRender::QWaitFencePrivate::m_waitOnCPU
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QWaitFencePrivate11m_waitOnCPU', value,
    )

  @m_timeout.SET
  def _setM_timeout(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    Qt3DRender::QWaitFencePrivate::m_timeout'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeout', value, int)
    #  writes the data member quint64
    #      Qt3DRender::QWaitFencePrivate::m_timeout
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QWaitFencePrivate9m_timeout', value,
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
    'Qt3DRender::QWaitFencePrivate::QWaitFencePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qwaitfenceprivate.html
    """
    #  Qt3DRender::QWaitFencePrivate::QWaitFencePrivate()
    self._noteCreation(QWaitFencePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QWaitFencePrivateC1Ev',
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
