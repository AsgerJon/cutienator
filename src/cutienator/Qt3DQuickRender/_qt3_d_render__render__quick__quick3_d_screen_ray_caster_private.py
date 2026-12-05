"""
Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/quick3dscreenraycaster_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DRender import Qt3DRender
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Quick3DScreenRayCasterPrivate(Qt3DRender.QAbstractRayCasterPrivate):
  """
  The cute side of Qt's
  Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate: a plain Python
  object standing in front of one C++
  Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate.

  It is built on the cute 'Qt3DRender::QAbstractRayCasterPrivate', as Qt's
  Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate is built on Qt's
  Qt3DRender::QAbstractRayCasterPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's
  Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Quick3DScreenRayCaster
    *Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::q_func()
    const': takes in Python what 'Quick3DScreenRayCaster
    *Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate is
    created at the first use, not by
    'Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate'

  #  A C++ Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate Python
  #  makes is of a Cute++ class, in which Python can take functions over.
  #  This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_Quick_Quick3DScreenRayCasterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::
    Quick3DScreenRayCasterPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-quick3dscreenraycasterprivate.html
    """
    #  Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::
    #      Quick3DScreenRayCasterPrivate()
    self._noteCreation(
        Quick3DScreenRayCasterPrivate, lambda: Rituals.callFrom(
            'Qt3DQuickRender',
            'ritual_ZN10Qt3DRender6Render5Quick29Quick3DScreenRayCasterPriv'
            'ateC1Ev',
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

  def q_func(
      self,
  ) -> Optional[Qt3DRender.Render.Quick.Quick3DScreenRayCaster]:
    """
    Calls Qt's 'Quick3DScreenRayCaster
    *Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-quick3dscreenraycasterprivate.html

    Returns
    -------

    Optional[Qt3DRender.Render.Quick.Quick3DScreenRayCaster]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Quick3DScreenRayCaster
    #      *Qt3DRender::Render::Quick::Quick3DScreenRayCasterPrivate::q_func(
    #      )
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick29Quick3DScreenRayCasterPrivate6'
        'q_funcEv',
    )
    return Qt3DRender.Render.Quick.Quick3DScreenRayCaster._cuteAt(address)
