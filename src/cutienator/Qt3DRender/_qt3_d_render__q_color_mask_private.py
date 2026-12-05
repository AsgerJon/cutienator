"""
Qt3DRender::QColorMaskPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcolormask_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QColorMaskPrivate to be private: it declares the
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


class QColorMaskPrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QColorMaskPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QColorMaskPrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QColorMaskPrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QColorMaskPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QColorMaskPrivate that Python can read are attributes, 4 in
  all: 'm_redMasked', 'm_greenMasked', 'm_blueMasked', 'm_alphaMasked'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QColorMask *Qt3DRender::QColorMaskPrivate::q_func() const':
    takes in Python what 'QColorMask
    *Qt3DRender::QColorMaskPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QColorMaskPrivate is created at the first use, not by
    'Qt3DRender::QColorMaskPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QColorMaskPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QColorMaskPrivate'

  #  A C++ Qt3DRender::QColorMaskPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QColorMaskPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QColorMaskPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_redMasked = Field()
  m_greenMasked = Field()
  m_blueMasked = Field()
  m_alphaMasked = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_redMasked.GET
  def _getM_redMasked(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::QColorMaskPrivate::m_redMasked'.
    """
    #  reads the data member bool Qt3DRender::QColorMaskPrivate::m_redMasked
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QColorMaskPrivate11m_redMasked',
    )

  @m_greenMasked.GET
  def _getM_greenMasked(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_greenMasked'.
    """
    #  reads the data member bool
    #      Qt3DRender::QColorMaskPrivate::m_greenMasked
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QColorMaskPrivate13m_greenMasked',
    )

  @m_blueMasked.GET
  def _getM_blueMasked(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_blueMasked'.
    """
    #  reads the data member bool Qt3DRender::QColorMaskPrivate::m_blueMasked
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QColorMaskPrivate12m_blueMasked',
    )

  @m_alphaMasked.GET
  def _getM_alphaMasked(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_alphaMasked'.
    """
    #  reads the data member bool
    #      Qt3DRender::QColorMaskPrivate::m_alphaMasked
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QColorMaskPrivate13m_alphaMasked',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_redMasked.SET
  def _setM_redMasked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_redMasked'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_redMasked', value, bool)
    #  writes the data member bool Qt3DRender::QColorMaskPrivate::m_redMasked
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QColorMaskPrivate11m_redMasked', value,
    )

  @m_greenMasked.SET
  def _setM_greenMasked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_greenMasked'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_greenMasked', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QColorMaskPrivate::m_greenMasked
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QColorMaskPrivate13m_greenMasked', value,
    )

  @m_blueMasked.SET
  def _setM_blueMasked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_blueMasked'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_blueMasked', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QColorMaskPrivate::m_blueMasked
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QColorMaskPrivate12m_blueMasked', value,
    )

  @m_alphaMasked.SET
  def _setM_alphaMasked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QColorMaskPrivate::m_alphaMasked'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_alphaMasked', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QColorMaskPrivate::m_alphaMasked
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QColorMaskPrivate13m_alphaMasked', value,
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
    'Qt3DRender::QColorMaskPrivate::QColorMaskPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcolormaskprivate.html
    """
    #  Qt3DRender::QColorMaskPrivate::QColorMaskPrivate()
    self._noteCreation(QColorMaskPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QColorMaskPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QColorMask]:
    """
    Calls Qt's 'QColorMask *Qt3DRender::QColorMaskPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qcolormaskprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QColorMask]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QColorMask *Qt3DRender::QColorMaskPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender17QColorMaskPrivate6q_funcEv',
    )
    return Qt3DRender.QColorMask._cuteAt(address)
