"""
Qt3DRender::Render::Dithering binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::Dithering to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Dithering(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::Dithering: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Dithering.

  C++ hands a Qt3DRender::Render::Dithering around as a copy, so every C++
  Qt3DRender::Render::Dithering behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::Dithering yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::Dithering::~Dithering()': the destructor:
    Python removes its C++ Qt3DRender::Render::Dithering by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Dithering is created at the first use, not by
    'Qt3DRender::Render::Dithering(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::Dithering back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Render::Dithering.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Dithering'

  #  Qt's '~Qt3DRender::Render::Dithering()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::Dithering behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render9DitheringD1Ev'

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

  def __copy__(self) -> Dithering:
    """
    Gives a new Qt3DRender::Render::Dithering made by Qt's copy constructor:
    a C++ Qt3DRender::Render::Dithering of its own, which Python owns,
    holding what this one holds.
    """
    return Dithering(self)

  def __deepcopy__(self, memo: dict) -> Dithering:
    """As '__copy__': C++ copies a Qt3DRender::Render::Dithering whole."""
    return Dithering(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::Dithering::Dithering()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-dithering.html#Dithering
    """
    #  Qt3DRender::Render::Dithering::Dithering()
    self._noteCreation(Dithering, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9DitheringC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Dithering) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::Dithering::Dithering(const
    Qt3DRender::Render::Dithering &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-dithering.html#Dithering

    Parameters
    ----------

    other : Dithering
      Passed on as a value: Qt reads the C++ Qt3DRender::Render::Dithering,
      which stays Python's own.
    """
    #  Qt3DRender::Render::Dithering::Dithering(const
    #      Qt3DRender::Render::Dithering &other)
    self._noteCreation(Dithering, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9DitheringC1ERKS1_',
        self._valueOf(other),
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
