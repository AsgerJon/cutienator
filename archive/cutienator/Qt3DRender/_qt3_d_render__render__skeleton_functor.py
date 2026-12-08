"""
Qt3DRender::Render::SkeletonFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/skeleton_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::SkeletonFunctor to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SkeletonFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DRender::Render::SkeletonFunctor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::SkeletonFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DRender::Render::SkeletonFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DRender::Render::SkeletonFunctor around as a copy, so every
  C++ Qt3DRender::Render::SkeletonFunctor behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::SkeletonFunctor that has a
  ritual and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DRender::Render::SkeletonFunctor that Python can read
  are attributes, 3 in all: 'm_renderer', 'm_skeletonManager',
  'm_jointManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::SkeletonFunctor::~SkeletonFunctor()': the
    destructor: Python removes its C++ Qt3DRender::Render::SkeletonFunctor by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::SkeletonFunctor is created at the first use,
    not by 'Qt3DRender::Render::SkeletonFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::SkeletonFunctor back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::SkeletonFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::SkeletonFunctor'

  #  Qt's '~Qt3DRender::Render::SkeletonFunctor()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::SkeletonFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render15SkeletonFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::SkeletonFunctor, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_skeletonManager = Field()
  m_jointManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::SkeletonFunctor::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::SkeletonFunctor::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15SkeletonFunctor10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_skeletonManager.GET
  def _getM_skeletonManager(
      self,
  ) -> Optional[Qt3DRender.Render.SkeletonManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::SkeletonFunctor::m_skeletonManager'.
    """
    #  reads the data member SkeletonManager *
    #      Qt3DRender::Render::SkeletonFunctor::m_skeletonManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15SkeletonFunctor17m_skeletonManager',
    )
    return Qt3DRender.Render.SkeletonManager._cuteAt(address)

  @m_jointManager.GET
  def _getM_jointManager(self) -> Optional[Qt3DRender.Render.JointManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::SkeletonFunctor::m_jointManager'.
    """
    #  reads the data member JointManager *
    #      Qt3DRender::Render::SkeletonFunctor::m_jointManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15SkeletonFunctor14m_jointManager',
    )
    return Qt3DRender.Render.JointManager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::SkeletonFunctor::create(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletonfunctor.html#create

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DRender::Render::SkeletonFunctor::create(Qt3DCore::QNodeId id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15SkeletonFunctor6createEN8Qt3DCore7Q'
        'NodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::SkeletonFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletonfunctor.html#get

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DRender::Render::SkeletonFunctor::get(Qt3DCore::QNodeId id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15SkeletonFunctor3getEN8Qt3DCore7QNod'
        'eIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.SET
  def _setM_renderer(
      self,
      value: Qt3DRender.Render.AbstractRenderer,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::SkeletonFunctor::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::SkeletonFunctor::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15SkeletonFunctor10m_renderer',
        self._addressOf(value),
    )

  @m_skeletonManager.SET
  def _setM_skeletonManager(
      self,
      value: Qt3DRender.Render.SkeletonManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::SkeletonFunctor::m_skeletonManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.SkeletonManager, NoneType)):
      raise TypeException(
          'm_skeletonManager', value, Qt3DRender.Render.SkeletonManager, NoneType)
    #  writes the data member SkeletonManager *
    #      Qt3DRender::Render::SkeletonFunctor::m_skeletonManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15SkeletonFunctor17m_skeletonManager',
        self._addressOf(value),
    )

  @m_jointManager.SET
  def _setM_jointManager(
      self,
      value: Qt3DRender.Render.JointManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::SkeletonFunctor::m_jointManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.JointManager, NoneType)):
      raise TypeException(
          'm_jointManager', value, Qt3DRender.Render.JointManager, NoneType)
    #  writes the data member JointManager *
    #      Qt3DRender::Render::SkeletonFunctor::m_jointManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15SkeletonFunctor14m_jointManager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SkeletonFunctor:
    """
    Gives a new Qt3DRender::Render::SkeletonFunctor made by Qt's copy
    constructor: a C++ Qt3DRender::Render::SkeletonFunctor of its own, which
    Python owns, holding what this one holds.
    """
    return SkeletonFunctor(self)

  def __deepcopy__(self, memo: dict) -> SkeletonFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::SkeletonFunctor whole."""
    return SkeletonFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.SkeletonManager'],
      WAIT['Qt3DRender.Render.JointManager'],
  )
  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.SkeletonManager'], NoneType,
  )
  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType,
      WAIT['Qt3DRender.Render.JointManager'],
  )
  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['Qt3DRender.Render.SkeletonManager'],
      WAIT['Qt3DRender.Render.JointManager'],
  )
  @overload(NoneType, WAIT['Qt3DRender.Render.SkeletonManager'], NoneType)
  @overload(NoneType, NoneType, WAIT['Qt3DRender.Render.JointManager'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
      skeletonManager: Optional[Qt3DRender.Render.SkeletonManager],
      jointManager: Optional[Qt3DRender.Render.JointManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SkeletonFunctor::SkeletonFunctor(AbstractRenderer
    *renderer, SkeletonManager *skeletonManager, JointManager
    *jointManager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletonfunctor.html

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    skeletonManager : Optional[Qt3DRender.Render.SkeletonManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    jointManager : Optional[Qt3DRender.Render.JointManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::SkeletonFunctor::SkeletonFunctor(AbstractRenderer
    #      *renderer, SkeletonManager *skeletonManager, JointManager
    #      *jointManager)
    self._noteCreation(SkeletonFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render15SkeletonFunctorC1EPNS0_16AbstractRen'
        'dererEPNS0_15SkeletonManagerEPNS0_12JointManagerE',
        self._addressOf(renderer), self._addressOf(skeletonManager),
        self._addressOf(jointManager),
    ))

  @overload(THIS)
  def __init__(self, other: SkeletonFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::SkeletonFunctor::SkeletonFunctor(const
    Qt3DRender::Render::SkeletonFunctor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletonfunctor.html

    Parameters
    ----------

    other : SkeletonFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::SkeletonFunctor, which stays Python's own.
    """
    #  Qt3DRender::Render::SkeletonFunctor::SkeletonFunctor(const
    #      Qt3DRender::Render::SkeletonFunctor &other)
    self._noteCreation(SkeletonFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render15SkeletonFunctorC1ERKS1_',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def destroy(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::SkeletonFunctor::destroy(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-skeletonfunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::SkeletonFunctor::destroy(Qt3DCore::QNodeId
    #      id) const
    self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15SkeletonFunctor7destroyEN8Qt3DCore7'
        'QNodeIdE',
        self._valueOf(id),
    )
