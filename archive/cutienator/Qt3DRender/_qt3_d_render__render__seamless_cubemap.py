"""
Qt3DRender::Render::SeamlessCubemap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::SeamlessCubemap to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class SeamlessCubemap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::SeamlessCubemap: a plain Python
  object standing in front of one C++ Qt3DRender::Render::SeamlessCubemap.

  C++ hands a Qt3DRender::Render::SeamlessCubemap around as a copy, so every
  C++ Qt3DRender::Render::SeamlessCubemap behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::SeamlessCubemap yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::SeamlessCubemap::~SeamlessCubemap()': the
    destructor: Python removes its C++ Qt3DRender::Render::SeamlessCubemap by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::SeamlessCubemap is created at the first use,
    not by 'Qt3DRender::Render::SeamlessCubemap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::SeamlessCubemap back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::SeamlessCubemap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::SeamlessCubemap'

  #  Qt's '~Qt3DRender::Render::SeamlessCubemap()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::SeamlessCubemap
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render15SeamlessCubemapD1Ev'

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

  def __copy__(self) -> SeamlessCubemap:
    """
    Gives a new Qt3DRender::Render::SeamlessCubemap made by Qt's copy
    constructor: a C++ Qt3DRender::Render::SeamlessCubemap of its own, which
    Python owns, holding what this one holds.
    """
    return SeamlessCubemap(self)

  def __deepcopy__(self, memo: dict) -> SeamlessCubemap:
    """As '__copy__': C++ copies a Qt3DRender::Render::SeamlessCubemap whole."""
    return SeamlessCubemap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SeamlessCubemap::SeamlessCubemap()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-seamlesscubemap.html
    """
    #  Qt3DRender::Render::SeamlessCubemap::SeamlessCubemap()
    self._noteCreation(SeamlessCubemap, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render15SeamlessCubemapC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SeamlessCubemap) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SeamlessCubemap::SeamlessCubemap(const
    Qt3DRender::Render::SeamlessCubemap &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-seamlesscubemap.html

    Parameters
    ----------

    other : SeamlessCubemap
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::SeamlessCubemap, which stays Python's own.
    """
    #  Qt3DRender::Render::SeamlessCubemap::SeamlessCubemap(const
    #      Qt3DRender::Render::SeamlessCubemap &other)
    self._noteCreation(SeamlessCubemap, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render15SeamlessCubemapC1ERKS1_',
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
