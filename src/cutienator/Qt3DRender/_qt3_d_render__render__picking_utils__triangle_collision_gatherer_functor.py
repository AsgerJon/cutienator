"""
Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means
#  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DRender


class TriangleCollisionGathererFunctor(Qt3DRender.Render.PickingUtils.AbstractCollisionGathererFunctor):
  """
  The cute side of Qt's
  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor.

  It is built on the cute
  'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor', as
  Qt's Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor is
  built on Qt's
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor, and has
  everything that class has.

  C++ hands a
  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor around
  as a copy, so every C++
  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's
  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor
  that Python can read are attributes, 2 in all: 'm_frontFaceRequested',
  'm_backFaceRequested'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::
    computeHits(const std::vector<Entity *> &entities,
    Qt3DRender::QPickingSettings::PickResultMode mode)': names
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::pick(
    const Entity *entity) const': gives a type Python has no way to take yet.
  - Qt's
    'Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::
    ~TriangleCollisionGathererFunctor()': the destructor: Python removes its
    C++ Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor is
    created at the first use, not by
    'Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor(
    ...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor back
    gives a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor'

  #  Qt's
  #  '~Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor()'.
  #  Naming it makes this a value class: Python owns every C++
  #  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionGathererFunctorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_frontFaceRequested = Field()
  m_backFaceRequested = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frontFaceRequested.GET
  def _getM_frontFaceRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::m_frontFaceRequested'.
    """
    #  reads the data member bool Qt3DRender::Render::PickingUtils::
    #      TriangleCollisionGathererFunctor::m_frontFaceRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils32TriangleCollisionGat'
        'hererFunctor20m_frontFaceRequested',
    )

  @m_backFaceRequested.GET
  def _getM_backFaceRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::m_backFaceRequested'.
    """
    #  reads the data member bool Qt3DRender::Render::PickingUtils::
    #      TriangleCollisionGathererFunctor::m_backFaceRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils32TriangleCollisionGat'
        'hererFunctor19m_backFaceRequested',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_frontFaceRequested.SET
  def _setM_frontFaceRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::m_frontFaceRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_frontFaceRequested', value, bool)
    #  writes the data member bool Qt3DRender::Render::PickingUtils::
    #      TriangleCollisionGathererFunctor::m_frontFaceRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils32TriangleCollisionGat'
        'hererFunctor20m_frontFaceRequested',
        value,
    )

  @m_backFaceRequested.SET
  def _setM_backFaceRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::m_backFaceRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_backFaceRequested', value, bool)
    #  writes the data member bool Qt3DRender::Render::PickingUtils::
    #      TriangleCollisionGathererFunctor::m_backFaceRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils32TriangleCollisionGat'
        'hererFunctor19m_backFaceRequested',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TriangleCollisionGathererFunctor:
    """
    Gives a new
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor made
    by Qt's copy constructor: a C++
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor of its
    own, which Python owns, holding what this one holds.
    """
    return TriangleCollisionGathererFunctor(self)

  def __deepcopy__(self, memo: dict) -> TriangleCollisionGathererFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor whole."""
    return TriangleCollisionGathererFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::
    TriangleCollisionGathererFunctor()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-trianglecollisiongathererfunctor.html
    """
    #  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::
    #      TriangleCollisionGathererFunctor()
    self._noteCreation(
        TriangleCollisionGathererFunctor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionG'
            'athererFunctorC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: TriangleCollisionGathererFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::
    TriangleCollisionGathererFunctor(const
    Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-trianglecollisiongathererfunctor.html

    Parameters
    ----------

    other : TriangleCollisionGathererFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor,
      which stays Python's own.
    """
    #  Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor::
    #      TriangleCollisionGathererFunctor(const
    #      Qt3DRender::Render::PickingUtils::TriangleCollisionGathererFunctor
    #      &other)
    self._noteCreation(
        TriangleCollisionGathererFunctor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render12PickingUtils32TriangleCollisionG'
            'athererFunctorC1ERKS2_',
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
