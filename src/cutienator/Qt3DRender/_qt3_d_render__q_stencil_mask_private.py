"""
Qt3DRender::QStencilMaskPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstencilmask_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QStencilMaskPrivate to be private: it declares the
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


class QStencilMaskPrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QStencilMaskPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QStencilMaskPrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QStencilMaskPrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DRender::QStencilMaskPrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilMaskPrivate that Python can read are attributes, 2 in
  all: 'm_frontOutputMask', 'm_backOutputMask'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilMaskPrivate is created at the first use, not
    by 'Qt3DRender::QStencilMaskPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QStencilMaskPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilMaskPrivate'

  #  A C++ Qt3DRender::QStencilMaskPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QStencilMaskPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilMaskPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_frontOutputMask = Field()
  m_backOutputMask = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frontOutputMask.GET
  def _getM_frontOutputMask(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QStencilMaskPrivate::m_frontOutputMask'.
    """
    #  reads the data member uint
    #      Qt3DRender::QStencilMaskPrivate::m_frontOutputMask
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QStencilMaskPrivate17m_frontOutputMask',
    )

  @m_backOutputMask.GET
  def _getM_backOutputMask(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QStencilMaskPrivate::m_backOutputMask'.
    """
    #  reads the data member uint
    #      Qt3DRender::QStencilMaskPrivate::m_backOutputMask
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QStencilMaskPrivate16m_backOutputMask',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frontOutputMask.SET
  def _setM_frontOutputMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QStencilMaskPrivate::m_frontOutputMask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_frontOutputMask', value, int)
    #  writes the data member uint
    #      Qt3DRender::QStencilMaskPrivate::m_frontOutputMask
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QStencilMaskPrivate17m_frontOutputMask',
        value,
    )

  @m_backOutputMask.SET
  def _setM_backOutputMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QStencilMaskPrivate::m_backOutputMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_backOutputMask', value, int)
    #  writes the data member uint
    #      Qt3DRender::QStencilMaskPrivate::m_backOutputMask
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QStencilMaskPrivate16m_backOutputMask',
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
    'Qt3DRender::QStencilMaskPrivate::QStencilMaskPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstencilmaskprivate.html
    """
    #  Qt3DRender::QStencilMaskPrivate::QStencilMaskPrivate()
    self._noteCreation(QStencilMaskPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QStencilMaskPrivateC1Ev',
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
