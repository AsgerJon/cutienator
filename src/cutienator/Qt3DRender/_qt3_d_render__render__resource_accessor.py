"""
Qt3DRender::Render::ResourceAccessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/resourceaccessor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::ResourceAccessor to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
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


class ResourceAccessor(Qt3DRender.Render.RenderBackendResourceAccessor):
  """
  The cute side of Qt's Qt3DRender::Render::ResourceAccessor: a plain Python
  object standing in front of one C++ Qt3DRender::Render::ResourceAccessor.

  It is built on the cute
  'Qt3DRender::Render::RenderBackendResourceAccessor', as Qt's
  Qt3DRender::Render::ResourceAccessor is built on Qt's
  Qt3DRender::Render::RenderBackendResourceAccessor, and has everything that
  class has.

  C++ hands a Qt3DRender::Render::ResourceAccessor around as a copy, so every
  C++ Qt3DRender::Render::ResourceAccessor behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::ResourceAccessor that has a
  ritual and that Python can call so far, 1 name in all: 'accessResource'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DRender::Render::ResourceAccessor that Python can read are
  attributes, 4 in all: 'm_renderer', 'm_textureManager',
  'm_attachmentManager', 'm_entityManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::ResourceAccessor::~ResourceAccessor()': the
    destructor: Python removes its C++ Qt3DRender::Render::ResourceAccessor
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::ResourceAccessor is created at the first use,
    not by 'Qt3DRender::Render::ResourceAccessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::ResourceAccessor back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::ResourceAccessor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::ResourceAccessor'

  #  Qt's '~Qt3DRender::Render::ResourceAccessor()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::Render::ResourceAccessor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render16ResourceAccessorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::ResourceAccessor, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_textureManager = Field()
  m_attachmentManager = Field()
  m_entityManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Qt3DRender.Render.AbstractRenderer]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AbstractRenderer *
    Qt3DRender::Render::ResourceAccessor::m_renderer'.
    """
    #  reads the data member AbstractRenderer *
    #      Qt3DRender::Render::ResourceAccessor::m_renderer
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16ResourceAccessor10m_renderer',
    )
    return Qt3DRender.Render.AbstractRenderer._cuteAt(address)

  @m_textureManager.GET
  def _getM_textureManager(
      self,
  ) -> Optional[Qt3DRender.Render.TextureManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::TextureManager *
    Qt3DRender::Render::ResourceAccessor::m_textureManager'.
    """
    #  reads the data member TextureManager *
    #      Qt3DRender::Render::ResourceAccessor::m_textureManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16ResourceAccessor16m_textureManager',
    )
    return Qt3DRender.Render.TextureManager._cuteAt(address)

  @m_attachmentManager.GET
  def _getM_attachmentManager(
      self,
  ) -> Optional[Qt3DRender.Render.AttachmentManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::AttachmentManager *
    Qt3DRender::Render::ResourceAccessor::m_attachmentManager'.
    """
    #  reads the data member AttachmentManager *
    #      Qt3DRender::Render::ResourceAccessor::m_attachmentManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16ResourceAccessor19m_attachmentMana'
        'ger',
    )
    return Qt3DRender.Render.AttachmentManager._cuteAt(address)

  @m_entityManager.GET
  def _getM_entityManager(self) -> Optional[Qt3DRender.Render.EntityManager]:
    """
    Reads Qt's data member 'Qt3DRender::Render::EntityManager *
    Qt3DRender::Render::ResourceAccessor::m_entityManager'.
    """
    #  reads the data member EntityManager *
    #      Qt3DRender::Render::ResourceAccessor::m_entityManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16ResourceAccessor15m_entityManager',
    )
    return Qt3DRender.Render.EntityManager._cuteAt(address)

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
    Qt3DRender::Render::ResourceAccessor::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AbstractRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, Qt3DRender.Render.AbstractRenderer, NoneType)
    #  writes the data member AbstractRenderer *
    #      Qt3DRender::Render::ResourceAccessor::m_renderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16ResourceAccessor10m_renderer',
        self._addressOf(value),
    )

  @m_textureManager.SET
  def _setM_textureManager(
      self,
      value: Qt3DRender.Render.TextureManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::TextureManager *
    Qt3DRender::Render::ResourceAccessor::m_textureManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.TextureManager, NoneType)):
      raise TypeException(
          'm_textureManager', value, Qt3DRender.Render.TextureManager, NoneType)
    #  writes the data member TextureManager *
    #      Qt3DRender::Render::ResourceAccessor::m_textureManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16ResourceAccessor16m_textureManager',
        self._addressOf(value),
    )

  @m_attachmentManager.SET
  def _setM_attachmentManager(
      self,
      value: Qt3DRender.Render.AttachmentManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::AttachmentManager *
    Qt3DRender::Render::ResourceAccessor::m_attachmentManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.AttachmentManager, NoneType)):
      raise TypeException(
          'm_attachmentManager', value, Qt3DRender.Render.AttachmentManager, NoneType)
    #  writes the data member AttachmentManager *
    #      Qt3DRender::Render::ResourceAccessor::m_attachmentManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16ResourceAccessor19m_attachmentMana'
        'ger',
        self._addressOf(value),
    )

  @m_entityManager.SET
  def _setM_entityManager(
      self,
      value: Qt3DRender.Render.EntityManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::EntityManager *
    Qt3DRender::Render::ResourceAccessor::m_entityManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.EntityManager, NoneType)):
      raise TypeException(
          'm_entityManager', value, Qt3DRender.Render.EntityManager, NoneType)
    #  writes the data member EntityManager *
    #      Qt3DRender::Render::ResourceAccessor::m_entityManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16ResourceAccessor15m_entityManager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ResourceAccessor:
    """
    Gives a new Qt3DRender::Render::ResourceAccessor made by Qt's copy
    constructor: a C++ Qt3DRender::Render::ResourceAccessor of its own, which
    Python owns, holding what this one holds.
    """
    return ResourceAccessor(self)

  def __deepcopy__(self, memo: dict) -> ResourceAccessor:
    """As '__copy__': C++ copies a Qt3DRender::Render::ResourceAccessor whole."""
    return ResourceAccessor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.AbstractRenderer'],
      WAIT['Qt3DRender.Render.NodeManagers'],
  )
  @overload(WAIT['Qt3DRender.Render.AbstractRenderer'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      renderer: Optional[Qt3DRender.Render.AbstractRenderer],
      mgr: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ResourceAccessor::ResourceAccessor(AbstractRenderer
    *renderer, NodeManagers *mgr)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-resourceaccessor.html

    Parameters
    ----------

    renderer : Optional[Qt3DRender.Render.AbstractRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mgr : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::ResourceAccessor::ResourceAccessor(
    #      AbstractRenderer *renderer, NodeManagers *mgr)
    self._noteCreation(ResourceAccessor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render16ResourceAccessorC1EPNS0_16AbstractRe'
        'ndererEPNS0_12NodeManagersE',
        self._addressOf(renderer), self._addressOf(mgr),
    ))

  @overload(THIS)
  def __init__(self, other: ResourceAccessor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::ResourceAccessor::ResourceAccessor(const
    Qt3DRender::Render::ResourceAccessor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-resourceaccessor.html

    Parameters
    ----------

    other : ResourceAccessor
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::ResourceAccessor, which stays Python's own.
    """
    #  Qt3DRender::Render::ResourceAccessor::ResourceAccessor(const
    #      Qt3DRender::Render::ResourceAccessor &other)
    self._noteCreation(ResourceAccessor, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render16ResourceAccessorC1ERKS1_',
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

  @overload(
      Qt3DRender.Render.RenderBackendResourceAccessor.ResourceType,
      WAIT['Qt3DCore.QNodeId'], object, object,
  )
  def accessResource(
      self,
      type: Qt3DRender.Render.RenderBackendResourceAccessor.ResourceType,
      nodeId: Qt3DCore.QNodeId,
      handle: object,
      lock: object,
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::ResourceAccessor::accessResource(ResourceType type,
    Qt3DCore::QNodeId nodeId, void **handle, QMutex **lock)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-resourceaccessor.html

    Parameters
    ----------

    type : Qt3DRender.Render.RenderBackendResourceAccessor.ResourceType
      Passed on as its number.

    nodeId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    handle : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    lock : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool Qt3DRender::Render::ResourceAccessor::accessResource(ResourceType
    #      type, Qt3DCore::QNodeId nodeId, void **handle, QMutex **lock)
    handle = self._memoryOf(handle, ctypes.c_void_p, True)
    lock = self._memoryOf(lock, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16ResourceAccessor14accessResourceENS0'
        '_29RenderBackendResourceAccessor12ResourceTypeEN8Qt3DCore7QNodeIdE'
        'PPvPP6QMutex',
        type.value, self._valueOf(nodeId), handle[0], lock[0],
    )
