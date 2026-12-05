"""
Qt3DRender::Render::ShaderFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/shader_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::Render::ShaderFunctor to be private: it declares the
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


class ShaderFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DRender::Render::ShaderFunctor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::ShaderFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DRender::Render::ShaderFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DRender::Render::ShaderFunctor around as a copy, so every
  C++ Qt3DRender::Render::ShaderFunctor behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ShaderFunctor that has a ritual
  and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DRender::Render::ShaderFunctor that Python can read are
  attributes, 2 in all: 'm_renderer', 'm_shaderManager'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::ShaderFunctor::~ShaderFunctor()': the
    destructor: Python removes its C++ Qt3DRender::Render::ShaderFunctor by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ShaderFunctor is created at the first use,
    not by 'Qt3DRender::Render::ShaderFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::ShaderFunctor back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::Render::ShaderFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ShaderFunctor'

  #  Qt's '~Qt3DRender::Render::ShaderFunctor()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::ShaderFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render13ShaderFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ShaderFunctor, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_shaderManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::ShaderFunctor::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::ShaderFunctor::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13ShaderFunctor10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_shaderManager.GET
  def _getM_shaderManager(self) -> Optional[Qt3DRender.Render.ShaderManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::ShaderManager *
    Qt3DRender::Render::ShaderFunctor::m_shaderManager'.
    """
    #  reads the data member ShaderManager *
    #      Qt3DRender::Render::ShaderFunctor::m_shaderManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render13ShaderFunctor15m_shaderManager',
    )
    return Qt3DRender.Render.ShaderManager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::ShaderFunctor::create(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderfunctor.html#create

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
    #      *Qt3DRender::Render::ShaderFunctor::create(Qt3DCore::QNodeId id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13ShaderFunctor6createEN8Qt3DCore7QNo'
        'deIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DRender::Render::ShaderFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderfunctor.html#get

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
    #      *Qt3DRender::Render::ShaderFunctor::get(Qt3DCore::QNodeId id)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13ShaderFunctor3getEN8Qt3DCore7QNodeI'
        'dE',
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
    Qt3DRender::Render::ShaderFunctor::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::ShaderFunctor::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13ShaderFunctor10m_renderer',
        self._addressOf(value),
    )

  @m_shaderManager.SET
  def _setM_shaderManager(
      self,
      value: Qt3DRender.Render.ShaderManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ShaderManager *
    Qt3DRender::Render::ShaderFunctor::m_shaderManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.ShaderManager, NoneType)):
      raise TypeException(
          'm_shaderManager', value, Qt3DRender.Render.ShaderManager, NoneType)
    #  writes the data member ShaderManager *
    #      Qt3DRender::Render::ShaderFunctor::m_shaderManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render13ShaderFunctor15m_shaderManager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ShaderFunctor:
    """
    Gives a new Qt3DRender::Render::ShaderFunctor made by Qt's copy
    constructor: a C++ Qt3DRender::Render::ShaderFunctor of its own, which
    Python owns, holding what this one holds.
    """
    return ShaderFunctor(self)

  def __deepcopy__(self, memo: dict) -> ShaderFunctor:
    """As '__copy__': C++ copies a Qt3DRender::Render::ShaderFunctor whole."""
    return ShaderFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.ShaderManager'],
  )
  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.Render.ShaderManager'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
      manager: Optional[Qt3DRender.Render.ShaderManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ShaderFunctor::ShaderFunctor(AbstractRenderer
    *renderer, ShaderManager *manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderfunctor.html#ShaderFunctor

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    manager : Optional[Qt3DRender.Render.ShaderManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::ShaderFunctor::ShaderFunctor(AbstractRenderer
    #      *renderer, ShaderManager *manager)
    self._noteCreation(ShaderFunctor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render13ShaderFunctorC1EPNS0_16AbstractRende'
        'rerEPNS0_13ShaderManagerE',
        self._addressOf(renderer), self._addressOf(manager),
    ))

  @overload(THIS)
  def __init__(self, other: ShaderFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ShaderFunctor::ShaderFunctor(const
    Qt3DRender::Render::ShaderFunctor &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderfunctor.html#ShaderFunctor

    Parameters
    ----------

    other : ShaderFunctor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::ShaderFunctor, which stays Python's own.
    """
    #  Qt3DRender::Render::ShaderFunctor::ShaderFunctor(const
    #      Qt3DRender::Render::ShaderFunctor &other)
    self._noteCreation(ShaderFunctor, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render13ShaderFunctorC1ERKS1_',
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
    Qt3DRender::Render::ShaderFunctor::destroy(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-shaderfunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::ShaderFunctor::destroy(Qt3DCore::QNodeId id)
    #      const
    self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render13ShaderFunctor7destroyEN8Qt3DCore7QN'
        'odeIdE',
        self._valueOf(id),
    )
