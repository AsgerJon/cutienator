"""
Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor to
#  be private: it declares the class in a header it calls private. cutienator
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


class LineCollisionGathererFunctor(Qt3DRender.Render.PickingUtils.AbstractCollisionGathererFunctor):
  """
  The cute side of Qt's
  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor: a plain
  Python object standing in front of one C++
  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor.

  It is built on the cute
  'Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor', as
  Qt's Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor is
  built on Qt's
  Qt3DRender::Render::PickingUtils::AbstractCollisionGathererFunctor, and has
  everything that class has.

  C++ hands a Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor
  around as a copy, so every C++
  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's
  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor that Python
  can read are attributes, 1 in all: 'm_pickWorldSpaceTolerance'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    computeHits(const std::vector<Entity *> &entities,
    Qt3DRender::QPickingSettings::PickResultMode mode)': names
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
  - Qt's 'HitList
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::pick(
    const Entity *entity) const': gives a type Python has no way to take yet.
  - Qt's 'Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    ~LineCollisionGathererFunctor()': the destructor: Python removes its C++
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor is
    created at the first use, not by
    'Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor back gives
    a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor'

  #  Qt's
  #  '~Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor()'.
  #  Naming it makes this a value class: Python owns every C++
  #  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render12PickingUtils28LineCollisionGathererFunctorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_pickWorldSpaceTolerance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pickWorldSpaceTolerance.GET
  def _getM_pickWorldSpaceTolerance(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::m_pickWorldSpaceTolerance'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    #      m_pickWorldSpaceTolerance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils28LineCollisionGathere'
        'rFunctor25m_pickWorldSpaceTolerance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pickWorldSpaceTolerance.SET
  def _setM_pickWorldSpaceTolerance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::m_pickWorldSpaceTolerance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pickWorldSpaceTolerance', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    #      m_pickWorldSpaceTolerance
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils28LineCollisionGathere'
        'rFunctor25m_pickWorldSpaceTolerance',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LineCollisionGathererFunctor:
    """
    Gives a new
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor made by
    Qt's copy constructor: a C++
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor of its
    own, which Python owns, holding what this one holds.
    """
    return LineCollisionGathererFunctor(self)

  def __deepcopy__(self, memo: dict) -> LineCollisionGathererFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor whole."""
    return LineCollisionGathererFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    LineCollisionGathererFunctor()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-linecollisiongathererfunctor.html
    """
    #  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    #      LineCollisionGathererFunctor()
    self._noteCreation(
        LineCollisionGathererFunctor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render12PickingUtils28LineCollisionGathe'
            'rerFunctorC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: LineCollisionGathererFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    LineCollisionGathererFunctor(const
    Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-linecollisiongathererfunctor.html

    Parameters
    ----------

    other : LineCollisionGathererFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor, which
      stays Python's own.
    """
    #  Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor::
    #      LineCollisionGathererFunctor(const
    #      Qt3DRender::Render::PickingUtils::LineCollisionGathererFunctor
    #      &other)
    self._noteCreation(
        LineCollisionGathererFunctor, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender6Render12PickingUtils28LineCollisionGathe'
            'rerFunctorC1ERKS2_',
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
