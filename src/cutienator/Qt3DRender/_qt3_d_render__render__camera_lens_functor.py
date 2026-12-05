"""
Qt3DRender::Render::CameraLensFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/cameralens_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::CameraLensFunctor to be private: it declares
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


class CameraLensFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DRender::Render::CameraLensFunctor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::CameraLensFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DRender::Render::CameraLensFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DRender::Render::CameraLensFunctor around as a copy, so
  every C++ Qt3DRender::Render::CameraLensFunctor behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::CameraLensFunctor that has a
  ritual and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DRender::Render::CameraLensFunctor that Python can read
  are attributes, 3 in all: 'm_manager', 'm_renderer', 'm_renderAspect'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::CameraLensFunctor::~CameraLensFunctor()': the
    destructor: Python removes its C++ Qt3DRender::Render::CameraLensFunctor
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::CameraLensFunctor is created at the first
    use, not by 'Qt3DRender::Render::CameraLensFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::CameraLensFunctor back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::CameraLensFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::CameraLensFunctor'

  #  Qt's '~Qt3DRender::Render::CameraLensFunctor()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::CameraLensFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render17CameraLensFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::CameraLensFunctor, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()
  m_renderer = Field()
  m_renderAspect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.CameraManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::CameraManager *
    Qt3DRender::Render::CameraLensFunctor::m_manager'.
    """
    #  reads the data member CameraManager *
    #      Qt3DRender::Render::CameraLensFunctor::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17CameraLensFunctor9m_manager',
    )
    return Qt3DRender.Render.CameraManager._cuteAt(address)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::CameraLensFunctor::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::CameraLensFunctor::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17CameraLensFunctor10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_renderAspect.GET
  def _getM_renderAspect(self) -> Optional[Qt3DRender.QRenderAspect]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DRender::Render::CameraLensFunctor::m_renderAspect'.
    """
    #  reads the data member QRenderAspect *
    #      Qt3DRender::Render::CameraLensFunctor::m_renderAspect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17CameraLensFunctor14m_renderAspect',
    )
    return Qt3DRender.QRenderAspect._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::CameraLensFunctor::create(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-cameralensfunctor.html#create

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
    #      *Qt3DRender::Render::CameraLensFunctor::create(Qt3DCore::QNodeId
    #      id) const
    ritual = (
        'ritual_ZNK10Qt3DRender6Render17CameraLensFunctor6createEN8Qt3DCore'
        '7QNodeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10Qt3DRender6Render17CameraLensFunctor6createEN8Qt'
          '3DCore7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::CameraLensFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-cameralensfunctor.html#get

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
    #      *Qt3DRender::Render::CameraLensFunctor::get(Qt3DCore::QNodeId id)
    #      const
    ritual = (
        'ritual_ZNK10Qt3DRender6Render17CameraLensFunctor3getEN8Qt3DCore7QN'
        'odeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10Qt3DRender6Render17CameraLensFunctor3getEN8Qt3DC'
          'ore7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.CameraManager) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::CameraManager *
    Qt3DRender::Render::CameraLensFunctor::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.CameraManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.CameraManager, NoneType)
    #  writes the data member CameraManager *
    #      Qt3DRender::Render::CameraLensFunctor::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17CameraLensFunctor9m_manager',
        self._addressOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(
      self,
      value: Qt3DRender.Render.AbstractRenderer,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::CameraLensFunctor::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::CameraLensFunctor::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17CameraLensFunctor10m_renderer',
        self._addressOf(value),
    )

  @m_renderAspect.SET
  def _setM_renderAspect(self, value: Qt3DRender.QRenderAspect) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderAspect *
    Qt3DRender::Render::CameraLensFunctor::m_renderAspect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderAspect, NoneType)):
      raise TypeException(
          'm_renderAspect', value, Qt3DRender.QRenderAspect, NoneType)
    #  writes the data member QRenderAspect *
    #      Qt3DRender::Render::CameraLensFunctor::m_renderAspect
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17CameraLensFunctor14m_renderAspect',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CameraLensFunctor:
    """
    Gives a new Qt3DRender::Render::CameraLensFunctor made by Qt's copy
    constructor: a C++ Qt3DRender::Render::CameraLensFunctor of its own,
    which Python owns, holding what this one holds.
    """
    return CameraLensFunctor(self)

  def __deepcopy__(self, memo: dict) -> CameraLensFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::CameraLensFunctor whole."""
    return CameraLensFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.QRenderAspect'],
  )
  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.QRenderAspect'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
      renderAspect: Optional[Qt3DRender.QRenderAspect],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::CameraLensFunctor::CameraLensFunctor(
    AbstractRenderer *renderer, QRenderAspect *renderAspect)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-cameralensfunctor.html

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderAspect : Optional[Qt3DRender.QRenderAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::CameraLensFunctor::CameraLensFunctor(
    #      AbstractRenderer *renderer, QRenderAspect *renderAspect)
    self._noteCreation(CameraLensFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render17CameraLensFunctorC1EPNS0_16AbstractR'
        'endererEPNS_13QRenderAspectE',
        self._addressOf(renderer), self._addressOf(renderAspect),
    ))

  @overload(THIS)
  def __init__(self, other: CameraLensFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::CameraLensFunctor::CameraLensFunctor(const
    Qt3DRender::Render::CameraLensFunctor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-cameralensfunctor.html

    Parameters
    ----------

    other : CameraLensFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::CameraLensFunctor, which stays Python's own.
    """
    #  Qt3DRender::Render::CameraLensFunctor::CameraLensFunctor(const
    #      Qt3DRender::Render::CameraLensFunctor &other)
    self._noteCreation(CameraLensFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render17CameraLensFunctorC1ERKS1_',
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
    Qt3DRender::Render::CameraLensFunctor::destroy(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-cameralensfunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::CameraLensFunctor::destroy(Qt3DCore::QNodeId
    #      id) const
    ritual = (
        'ritual_ZNK10Qt3DRender6Render17CameraLensFunctor7destroyEN8Qt3DCor'
        'e7QNodeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10Qt3DRender6Render17CameraLensFunctor7destroyEN8Q'
          't3DCore7QNodeIdE')
    self.uglySide.call(ritual, self._valueOf(id))
