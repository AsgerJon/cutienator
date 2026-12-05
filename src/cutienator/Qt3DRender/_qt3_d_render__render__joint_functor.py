"""
Qt3DRender::Render::JointFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/joint_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::JointFunctor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class JointFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DRender::Render::JointFunctor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::JointFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DRender::Render::JointFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DRender::Render::JointFunctor around as a copy, so every C++
  Qt3DRender::Render::JointFunctor behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::JointFunctor that has a ritual
  and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DRender::Render::JointFunctor that Python can read are
  attributes, 3 in all: 'm_renderer', 'm_jointManager', 'm_skeletonManager';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::JointFunctor::~JointFunctor()': the destructor:
    Python removes its C++ Qt3DRender::Render::JointFunctor by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::JointFunctor is created at the first use, not
    by 'Qt3DRender::Render::JointFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::JointFunctor back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::JointFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::JointFunctor'

  #  Qt's '~Qt3DRender::Render::JointFunctor()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::JointFunctor behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render12JointFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::JointFunctor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_jointManager = Field()
  m_skeletonManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::JointFunctor::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::JointFunctor::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12JointFunctor10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_jointManager.GET
  def _getM_jointManager(self) -> Optional[Qt3DRender.Render.JointManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::JointFunctor::m_jointManager'.
    """
    #  reads the data member JointManager *
    #      Qt3DRender::Render::JointFunctor::m_jointManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12JointFunctor14m_jointManager',
    )
    return Qt3DRender.Render.JointManager._cuteAt(address)

  @m_skeletonManager.GET
  def _getM_skeletonManager(
      self,
  ) -> Optional[Qt3DRender.Render.SkeletonManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::JointFunctor::m_skeletonManager'.
    """
    #  reads the data member SkeletonManager *
    #      Qt3DRender::Render::JointFunctor::m_skeletonManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12JointFunctor17m_skeletonManager',
    )
    return Qt3DRender.Render.SkeletonManager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::JointFunctor::create(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointfunctor.html#create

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
    #      *Qt3DRender::Render::JointFunctor::create(Qt3DCore::QNodeId id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12JointFunctor6createEN8Qt3DCore7QNod'
        'eIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::JointFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointfunctor.html#get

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
    #      *Qt3DRender::Render::JointFunctor::get(Qt3DCore::QNodeId id) const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12JointFunctor3getEN8Qt3DCore7QNodeId'
        'E',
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
    Qt3DRender::Render::JointFunctor::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::JointFunctor::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12JointFunctor10m_renderer',
        self._addressOf(value),
    )

  @m_jointManager.SET
  def _setM_jointManager(
      self,
      value: Qt3DRender.Render.JointManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::JointManager *
    Qt3DRender::Render::JointFunctor::m_jointManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.JointManager, NoneType)):
      raise TypeException(
          'm_jointManager', value, Qt3DRender.Render.JointManager, NoneType)
    #  writes the data member JointManager *
    #      Qt3DRender::Render::JointFunctor::m_jointManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12JointFunctor14m_jointManager',
        self._addressOf(value),
    )

  @m_skeletonManager.SET
  def _setM_skeletonManager(
      self,
      value: Qt3DRender.Render.SkeletonManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::SkeletonManager *
    Qt3DRender::Render::JointFunctor::m_skeletonManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.SkeletonManager, NoneType)):
      raise TypeException(
          'm_skeletonManager', value, Qt3DRender.Render.SkeletonManager, NoneType)
    #  writes the data member SkeletonManager *
    #      Qt3DRender::Render::JointFunctor::m_skeletonManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12JointFunctor17m_skeletonManager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JointFunctor:
    """
    Gives a new Qt3DRender::Render::JointFunctor made by Qt's copy
    constructor: a C++ Qt3DRender::Render::JointFunctor of its own, which
    Python owns, holding what this one holds.
    """
    return JointFunctor(self)

  def __deepcopy__(self, memo: dict) -> JointFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::JointFunctor whole."""
    return JointFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.JointManager'],
      WAIT['Qt3DRender.Render.SkeletonManager'],
  )
  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.JointManager'], NoneType,
  )
  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType,
      WAIT['Qt3DRender.Render.SkeletonManager'],
  )
  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['Qt3DRender.Render.JointManager'],
      WAIT['Qt3DRender.Render.SkeletonManager'],
  )
  @overload(NoneType, WAIT['Qt3DRender.Render.JointManager'], NoneType)
  @overload(NoneType, NoneType, WAIT['Qt3DRender.Render.SkeletonManager'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
      jointManager: Optional[Qt3DRender.Render.JointManager],
      skeletonManager: Optional[Qt3DRender.Render.SkeletonManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::JointFunctor::JointFunctor(AbstractRenderer
    *renderer, JointManager *jointManager, SkeletonManager
    *skeletonManager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointfunctor.html#JointFunctor

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    jointManager : Optional[Qt3DRender.Render.JointManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    skeletonManager : Optional[Qt3DRender.Render.SkeletonManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::JointFunctor::JointFunctor(AbstractRenderer
    #      *renderer, JointManager *jointManager, SkeletonManager
    #      *skeletonManager)
    self._noteCreation(JointFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12JointFunctorC1EPNS0_16AbstractRender'
        'erEPNS0_12JointManagerEPNS0_15SkeletonManagerE',
        self._addressOf(renderer), self._addressOf(jointManager),
        self._addressOf(skeletonManager),
    ))

  @overload(THIS)
  def __init__(self, other: JointFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::JointFunctor::JointFunctor(const
    Qt3DRender::Render::JointFunctor &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointfunctor.html#JointFunctor

    Parameters
    ----------

    other : JointFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::JointFunctor, which stays Python's own.
    """
    #  Qt3DRender::Render::JointFunctor::JointFunctor(const
    #      Qt3DRender::Render::JointFunctor &other)
    self._noteCreation(JointFunctor, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render12JointFunctorC1ERKS1_',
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
    Qt3DRender::Render::JointFunctor::destroy(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-jointfunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::JointFunctor::destroy(Qt3DCore::QNodeId id)
    #      const
    self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render12JointFunctor7destroyEN8Qt3DCore7QNo'
        'deIdE',
        self._valueOf(id),
    )
