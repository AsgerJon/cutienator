"""
Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor
#  to be private: it declares the class in a header it calls private.
#  cutienator does not care. Qt hands objects of the class out all the same,
#  and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DRender


class EntityCollisionGathererFunctor(Qt3DRender.Render.PickingUtils.AbstractCollisionGathererFunctor):
  """
  The cute side of Qt's
  Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor.

  It is built on the cute
  'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor', as
  Qt's Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor is
  built on Qt's
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor, and has
  everything that class has.

  C++ hands a
  Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor around as
  a copy, so every C++
  Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's
  Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor yet. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor::
    computeHits(const std::vector<Entity *> &entities,
    Qt3DRender::QPickingSettings::PickResultMode mode)': names
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor::pick(
    const Entity *entity) const': gives a type Python has no way to take yet.
  - Qt's 'Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor::
    ~EntityCollisionGathererFunctor()': the destructor: Python removes its
    C++ Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor
    is created at the first use, not by
    'Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor back
    gives a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor'

  #  Qt's
  #  '~Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor()'.
  #  Naming it makes this a value class: Python owns every C++
  #  Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor behind
  #  a cute one, and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render12PickingUtils30EntityCollisionGathererFunctorD1Ev')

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

  def __copy__(self) -> EntityCollisionGathererFunctor:
    """
    Gives a new
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor made by
    Qt's copy constructor: a C++
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor of its
    own, which Python owns, holding what this one holds.
    """
    return EntityCollisionGathererFunctor(self)

  def __deepcopy__(self, memo: dict) -> EntityCollisionGathererFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor whole."""
    return EntityCollisionGathererFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor::
    EntityCollisionGathererFunctor()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-entitycollisiongathererfunctor.html
    """
    #  Qt3DRender::Render::PickingUtils::
    #      EntityCollisionGathererFunctor::EntityCollisionGathererFunctor()
    self._noteCreation(
        EntityCollisionGathererFunctor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render12PickingUtils30EntityCollisionGat'
            'hererFunctorC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: EntityCollisionGathererFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor::
    EntityCollisionGathererFunctor(const
    Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-entitycollisiongathererfunctor.html

    Parameters
    ----------

    other : EntityCollisionGathererFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor, which
      stays Python's own.
    """
    #  Qt3DRender::Render::PickingUtils::
    #      EntityCollisionGathererFunctor::EntityCollisionGathererFunctor(
    #      const
    #      Qt3DRender::Render::PickingUtils::EntityCollisionGathererFunctor
    #      &other)
    self._noteCreation(
        EntityCollisionGathererFunctor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render12PickingUtils30EntityCollisionGat'
            'hererFunctorC1ERKS2_',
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
