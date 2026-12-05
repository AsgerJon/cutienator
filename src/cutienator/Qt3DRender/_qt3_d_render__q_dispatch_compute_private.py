"""
Qt3DRender::QDispatchComputePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qdispatchcompute_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QDispatchComputePrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import Qt3DRender


class QDispatchComputePrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QDispatchComputePrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QDispatchComputePrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QDispatchComputePrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DRender::QDispatchComputePrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QDispatchComputePrivate that Python can read are attributes, 3
  in all: 'm_workGroupX', 'm_workGroupY', 'm_workGroupZ'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QDispatchComputePrivate is created at the first use,
    not by 'Qt3DRender::QDispatchComputePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QDispatchComputePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QDispatchComputePrivate'

  #  A C++ Qt3DRender::QDispatchComputePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QDispatchComputePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QDispatchComputePrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_workGroupX = Field()
  m_workGroupY = Field()
  m_workGroupZ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_workGroupX.GET
  def _getM_workGroupX(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QDispatchComputePrivate::m_workGroupX'.
    """
    #  reads the data member int
    #      Qt3DRender::QDispatchComputePrivate::m_workGroupX
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QDispatchComputePrivate12m_workGroupX',
    )

  @m_workGroupY.GET
  def _getM_workGroupY(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QDispatchComputePrivate::m_workGroupY'.
    """
    #  reads the data member int
    #      Qt3DRender::QDispatchComputePrivate::m_workGroupY
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QDispatchComputePrivate12m_workGroupY',
    )

  @m_workGroupZ.GET
  def _getM_workGroupZ(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QDispatchComputePrivate::m_workGroupZ'.
    """
    #  reads the data member int
    #      Qt3DRender::QDispatchComputePrivate::m_workGroupZ
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QDispatchComputePrivate12m_workGroupZ',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_workGroupX.SET
  def _setM_workGroupX(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QDispatchComputePrivate::m_workGroupX'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_workGroupX', value, int)
    #  writes the data member int
    #      Qt3DRender::QDispatchComputePrivate::m_workGroupX
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QDispatchComputePrivate12m_workGroupX',
        value,
    )

  @m_workGroupY.SET
  def _setM_workGroupY(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QDispatchComputePrivate::m_workGroupY'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_workGroupY', value, int)
    #  writes the data member int
    #      Qt3DRender::QDispatchComputePrivate::m_workGroupY
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QDispatchComputePrivate12m_workGroupY',
        value,
    )

  @m_workGroupZ.SET
  def _setM_workGroupZ(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QDispatchComputePrivate::m_workGroupZ'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_workGroupZ', value, int)
    #  writes the data member int
    #      Qt3DRender::QDispatchComputePrivate::m_workGroupZ
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QDispatchComputePrivate12m_workGroupZ',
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
    'Qt3DRender::QDispatchComputePrivate::QDispatchComputePrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qdispatchcomputeprivate.html
    """
    #  Qt3DRender::QDispatchComputePrivate::QDispatchComputePrivate()
    self._noteCreation(QDispatchComputePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender23QDispatchComputePrivateC1Ev',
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
