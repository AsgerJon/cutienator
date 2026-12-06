"""
Qt3DRender::Render::Quick::Scene2D binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/scene2d_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::Quick::Scene2D to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QMetaObject
from ..Qt3DCore import Qt3DCore
from ..Qt3DRender import Qt3DRender
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene2D(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Quick::Scene2D: a plain Python
  object standing in front of one C++ Qt3DRender::Render::Quick::Scene2D.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Quick::Scene2D is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Quick::Scene2D that has a ritual
  and that Python can call so far, 12 names in all: 'render',
  'initializeRender', 'setSharedObject', 'invalidate', 'cleanup',
  'setOutput', 'initializeSharedObject', 'syncFromFrontEnd',
  'syncRenderControl', 'registerObjectPickerEvents',
  'unregisterObjectPickerEvents', 'handlePickEvent'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::Quick::Scene2D that Python can read are attributes, 17
  in all: 'm_surface', 'm_context', 'm_shareContext', 'm_rhi',
  'm_renderThread', 'm_outputId', 'm_sharedObject', 'm_peerId',
  'm_attachmentData', 'm_textureSize', 'm_initialized',
  'm_renderInitialized', 'm_mouseEnabled', 'm_renderPolicy', 'm_entities',
  'm_cachedPickEvent', 'm_connections'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::Quick::Scene2D::~Scene2D()': the destructor:
    Python never removes a C++ Qt3DRender::Render::Quick::Scene2D.
  - Qt's 'writes the data member
    QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
    Qt3DRender::Render::Quick::Scene2D::m_sharedObject': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member Qt3DRender::QPickEventPtr
    Qt3DRender::Render::Quick::Scene2D::m_cachedPickEvent': a data member of
    a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Quick::Scene2D is created at the first use,
    not by 'Qt3DRender::Render::Quick::Scene2D(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Quick::Scene2D.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Quick::Scene2D'

  #  A C++ Qt3DRender::Render::Quick::Scene2D Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_Quick_Scene2D'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Quick::Scene2D, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_surface = Field()
  m_context = Field()
  m_shareContext = Field()
  m_rhi = Field()
  m_renderThread = Field()
  m_outputId = Field()
  m_sharedObject = Field()
  m_peerId = Field()
  m_attachmentData = Field()
  m_textureSize = Field()
  m_initialized = Field()
  m_renderInitialized = Field()
  m_mouseEnabled = Field()
  m_renderPolicy = Field()
  m_entities = Field()
  m_cachedPickEvent = Field()
  m_connections = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surface.GET
  def _getM_surface(self) -> Optional[QOffscreenSurface]:
    """
    Reads Qt's data member 'QOffscreenSurface *
    Qt3DRender::Render::Quick::Scene2D::m_surface'.
    """
    #  reads the data member QOffscreenSurface *
    #      Qt3DRender::Render::Quick::Scene2D::m_surface
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D9m_surface',
    )
    from ..QtGui import QOffscreenSurface
    return QOffscreenSurface._cuteAt(address)

  @m_context.GET
  def _getM_context(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    Qt3DRender::Render::Quick::Scene2D::m_context'.
    """
    #  reads the data member QOpenGLContext *
    #      Qt3DRender::Render::Quick::Scene2D::m_context
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D9m_context',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_shareContext.GET
  def _getM_shareContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    Qt3DRender::Render::Quick::Scene2D::m_shareContext'.
    """
    #  reads the data member QOpenGLContext *
    #      Qt3DRender::Render::Quick::Scene2D::m_shareContext
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_shareContext',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi *
    Qt3DRender::Render::Quick::Scene2D::m_rhi'.
    """
    #  reads the data member QRhi * Qt3DRender::Render::Quick::Scene2D::m_rhi
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_renderThread.GET
  def _getM_renderThread(self) -> Optional[QThread]:
    """
    Reads Qt's data member 'QThread *
    Qt3DRender::Render::Quick::Scene2D::m_renderThread'.
    """
    #  reads the data member QThread *
    #      Qt3DRender::Render::Quick::Scene2D::m_renderThread
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_renderThread',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  @m_outputId.GET
  def _getM_outputId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Quick::Scene2D::m_outputId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Quick::Scene2D. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Quick::Scene2D::m_outputId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D10m_outputId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_sharedObject.GET
  def _getM_sharedObject(
      self,
  ) -> Optional[Qt3DRender.Quick.Scene2DSharedObject]:
    """
    Reads Qt's data member
    'QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
    Qt3DRender::Render::Quick::Scene2D::m_sharedObject'.
    """
    #  reads the data member
    #      QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
    #      Qt3DRender::Render::Quick::Scene2D::m_sharedObject
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_sharedObject',
    )
    return Qt3DRender.Quick.Scene2DSharedObject._cuteShared(
        address,
        'Qt3DQuickScene2D',
        (
            'Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_Quick_Scene2D'
            'SharedObject'))

  @m_peerId.GET
  def _getM_peerId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Quick::Scene2D::m_peerId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Quick::Scene2D. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Quick::Scene2D::m_peerId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D8m_peerId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_attachmentData.GET
  def _getM_attachmentData(self) -> Qt3DRender.Render.Attachment:
    """
    Reads Qt's data member 'Qt3DRender::Render::Attachment
    Qt3DRender::Render::Quick::Scene2D::m_attachmentData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Quick::Scene2D. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DRender::Render::Attachment
    #      Qt3DRender::Render::Quick::Scene2D::m_attachmentData
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D16m_attachmentData',
    )
    return Qt3DRender.Render.Attachment._cuteInside(address, self)

  @m_textureSize.GET
  def _getM_textureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DRender::Render::Quick::Scene2D::m_textureSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Quick::Scene2D. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize
    #      Qt3DRender::Render::Quick::Scene2D::m_textureSize
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D13m_textureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Quick::Scene2D::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Quick::Scene2D::m_initialized
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D13m_initialized',
    )

  @m_renderInitialized.GET
  def _getM_renderInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Quick::Scene2D::m_renderInitialized'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Quick::Scene2D::m_renderInitialized
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D19m_renderInitialized',
    )

  @m_mouseEnabled.GET
  def _getM_mouseEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Quick::Scene2D::m_mouseEnabled'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Quick::Scene2D::m_mouseEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_mouseEnabled',
    )

  @m_renderPolicy.GET
  def _getM_renderPolicy(self) -> Qt3DRender.Quick.QScene2D.RenderPolicy:
    """
    Reads Qt's data member 'Qt3DRender::Quick::QScene2D::RenderPolicy
    Qt3DRender::Render::Quick::Scene2D::m_renderPolicy'.
    """
    #  reads the data member Qt3DRender::Quick::QScene2D::RenderPolicy
    #      Qt3DRender::Render::Quick::Scene2D::m_renderPolicy
    return Qt3DRender.Quick.QScene2D.RenderPolicy(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D14m_renderPolicy',
    ))

  @m_entities.GET
  def _getM_entities(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Quick::Scene2D::m_entities' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Quick::Scene2D. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Quick::Scene2D::m_entities
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D10m_entities',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_cachedPickEvent.GET
  def _getM_cachedPickEvent(self) -> Optional[Qt3DRender.QPickEvent]:
    """
    Reads Qt's data member 'Qt3DRender::QPickEventPtr
    Qt3DRender::Render::Quick::Scene2D::m_cachedPickEvent'.
    """
    #  reads the data member Qt3DRender::QPickEventPtr
    #      Qt3DRender::Render::Quick::Scene2D::m_cachedPickEvent
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D17m_cachedPickEvent',
    )
    return Qt3DRender.QPickEvent._cuteShared(
        address,
        'Qt3DQuickScene2D',
        'Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_QPickEvent')

  @m_connections.GET
  def _getM_connections(self) -> QList[QMetaObject.Connection]:
    """
    Reads Qt's data member 'QList<QMetaObject::Connection>
    Qt3DRender::Render::Quick::Scene2D::m_connections' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Quick::Scene2D. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QMetaObject::Connection>
    #      Qt3DRender::Render::Quick::Scene2D::m_connections
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render5Quick7Scene2D13m_connections',
    )
    return QList[QMetaObject.Connection]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surface.SET
  def _setM_surface(self, value: QOffscreenSurface) -> None:
    """
    Writes Qt's data member 'QOffscreenSurface *
    Qt3DRender::Render::Quick::Scene2D::m_surface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOffscreenSurface
    if not isinstance(value, (QOffscreenSurface, NoneType)):
      raise TypeException('m_surface', value, QOffscreenSurface, NoneType)
    #  writes the data member QOffscreenSurface *
    #      Qt3DRender::Render::Quick::Scene2D::m_surface
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D9m_surface',
        self._addressOf(value),
    )

  @m_context.SET
  def _setM_context(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    Qt3DRender::Render::Quick::Scene2D::m_context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('m_context', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      Qt3DRender::Render::Quick::Scene2D::m_context
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D9m_context',
        self._addressOf(value),
    )

  @m_shareContext.SET
  def _setM_shareContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    Qt3DRender::Render::Quick::Scene2D::m_shareContext'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('m_shareContext', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      Qt3DRender::Render::Quick::Scene2D::m_shareContext
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_shareContext',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi *
    Qt3DRender::Render::Quick::Scene2D::m_rhi'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi *
    #      Qt3DRender::Render::Quick::Scene2D::m_rhi
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D5m_rhi',
        self._addressOf(value),
    )

  @m_renderThread.SET
  def _setM_renderThread(self, value: QThread) -> None:
    """
    Writes Qt's data member 'QThread *
    Qt3DRender::Render::Quick::Scene2D::m_renderThread'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QThread
    if not isinstance(value, (QThread, NoneType)):
      raise TypeException('m_renderThread', value, QThread, NoneType)
    #  writes the data member QThread *
    #      Qt3DRender::Render::Quick::Scene2D::m_renderThread
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_renderThread',
        self._addressOf(value),
    )

  @m_outputId.SET
  def _setM_outputId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Quick::Scene2D::m_outputId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_outputId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Quick::Scene2D::m_outputId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D10m_outputId',
        self._valueOf(value),
    )

  @m_peerId.SET
  def _setM_peerId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Quick::Scene2D::m_peerId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_peerId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Quick::Scene2D::m_peerId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D8m_peerId',
        self._valueOf(value),
    )

  @m_attachmentData.SET
  def _setM_attachmentData(
      self,
      value: Qt3DRender.Render.Attachment,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::Attachment
    Qt3DRender::Render::Quick::Scene2D::m_attachmentData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.Attachment):
      raise TypeException(
          'm_attachmentData', value, Qt3DRender.Render.Attachment)
    #  writes the data member Qt3DRender::Render::Attachment
    #      Qt3DRender::Render::Quick::Scene2D::m_attachmentData
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D16m_attachmentData',
        self._valueOf(value),
    )

  @m_textureSize.SET
  def _setM_textureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DRender::Render::Quick::Scene2D::m_textureSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_textureSize', value, QSize)
    #  writes the data member QSize
    #      Qt3DRender::Render::Quick::Scene2D::m_textureSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D13m_textureSize',
        self._valueOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Quick::Scene2D::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Quick::Scene2D::m_initialized
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D13m_initialized', value,
    )

  @m_renderInitialized.SET
  def _setM_renderInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Quick::Scene2D::m_renderInitialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderInitialized', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Quick::Scene2D::m_renderInitialized
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D19m_renderInitialized',
        value,
    )

  @m_mouseEnabled.SET
  def _setM_mouseEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Quick::Scene2D::m_mouseEnabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mouseEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Quick::Scene2D::m_mouseEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_mouseEnabled',
        value,
    )

  @m_renderPolicy.SET
  def _setM_renderPolicy(
      self,
      value: Qt3DRender.Quick.QScene2D.RenderPolicy,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Quick::QScene2D::RenderPolicy
    Qt3DRender::Render::Quick::Scene2D::m_renderPolicy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Quick.QScene2D.RenderPolicy):
      raise TypeException(
          'm_renderPolicy', value, Qt3DRender.Quick.QScene2D.RenderPolicy)
    #  writes the data member Qt3DRender::Quick::QScene2D::RenderPolicy
    #      Qt3DRender::Render::Quick::Scene2D::m_renderPolicy
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D14m_renderPolicy',
        value.value,
    )

  @m_entities.SET
  def _setM_entities(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Quick::Scene2D::m_entities'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_entities', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Quick::Scene2D::m_entities
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D10m_entities',
        self._valueOf(value),
    )

  @m_connections.SET
  def _setM_connections(self, value: QList[QMetaObject.Connection]) -> None:
    """
    Writes Qt's data member 'QList<QMetaObject::Connection>
    Qt3DRender::Render::Quick::Scene2D::m_connections'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QMetaObject.Connection](value)
    if not isinstance(value, QList[QMetaObject.Connection]):
      raise TypeException(
          'm_connections', value, QList[QMetaObject.Connection])
    #  writes the data member QList<QMetaObject::Connection>
    #      Qt3DRender::Render::Quick::Scene2D::m_connections
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render5Quick7Scene2D13m_connections',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DRender.Quick.Scene2DSharedObject'])
  @overload(NoneType)
  def setSharedObject(
      self,
      sharedObject: Optional[Qt3DRender.Quick.Scene2DSharedObject],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Quick::Scene2D::setSharedObject(Qt3DRender::Quick::
    Scene2DSharedObjectPtr sharedObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html

    Parameters
    ----------

    sharedObject : Optional[Qt3DRender.Quick.Scene2DSharedObject]
      Passed on as a QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
      Qt shares the object by: the one the object holds, or, for an object
      Python owned alone, a first one, which takes the object over. None is
      passed on as no object.
    """
    #  void Qt3DRender::Render::Quick::Scene2D::setSharedObject(Qt3DRender::
    #      Quick::Scene2DSharedObjectPtr sharedObject)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D15setSharedObjectE14QSha'
        'redPointerINS_5Quick19Scene2DSharedObjectEE',
        self._sharedOf(sharedObject, 'Qt3DQuickScene2D',
        'Qt3DRender_Render_Quick_Scene2D__qsp_Qt3DRender_Quick_Scene2DSharedObject'),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setOutput(self, outputId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Quick::Scene2D::setOutput(Qt3DCore::QNodeId
    outputId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html#setOutput

    Parameters
    ----------

    outputId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Quick::Scene2D::setOutput(Qt3DCore::QNodeId
    #      outputId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D9setOutputEN8Qt3DCore7QN'
        'odeIdE',
        self._valueOf(outputId),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::Quick::Scene2D::Scene2D()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html#Scene2D
    """
    #  Qt3DRender::Render::Quick::Scene2D::Scene2D()
    self._noteCreation(Scene2D, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D', 'ritual_ZN10Qt3DRender6Render5Quick7Scene2DC1Ev',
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

  def render(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Quick::Scene2D::render()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html#render
    """
    #  void Qt3DRender::Render::Quick::Scene2D::render()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render5Quick7Scene2D6renderEv')

  def initializeRender(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Quick::Scene2D::initializeRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html
    """
    #  void Qt3DRender::Render::Quick::Scene2D::initializeRender()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D16initializeRenderEv',
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Quick::Scene2D::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html#invalidate
    """
    #  void Qt3DRender::Render::Quick::Scene2D::invalidate()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D10invalidateEv',
    )

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Quick::Scene2D::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html#cleanup
    """
    #  void Qt3DRender::Render::Quick::Scene2D::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D7cleanupEv',
    )

  def initializeSharedObject(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Quick::Scene2D::initializeSharedObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html
    """
    #  void Qt3DRender::Render::Quick::Scene2D::initializeSharedObject()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D22initializeSharedObject'
        'Ev',
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Quick::Scene2D::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D16syncFromFrontEndEPKN8Q'
        't3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render5Quick7Scene2D16syncFromFrontEnd'
          'EPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def syncRenderControl(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Quick::Scene2D::syncRenderControl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html
    """
    #  void Qt3DRender::Render::Quick::Scene2D::syncRenderControl()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D17syncRenderControlEv',
    )

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def registerObjectPickerEvents(
      self,
      qentity: Optional[Qt3DCore.QEntity],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::Quick::Scene2D::registerObjectPickerEvents(
    Qt3DCore::QEntity *qentity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html

    Parameters
    ----------

    qentity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::Render::Quick::Scene2D::registerObjectPickerEvents(
    #      Qt3DCore::QEntity *qentity)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D26registerObjectPickerEv'
        'entsEPN8Qt3DCore7QEntityE',
        self._addressOf(qentity),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def unregisterObjectPickerEvents(self, entityId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Quick::Scene2D::unregisterObjectPickerEvents(
    Qt3DCore::QNodeId entityId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html

    Parameters
    ----------

    entityId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Quick::Scene2D::unregisterObjectPickerEvents(
    #      Qt3DCore::QNodeId entityId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D28unregisterObjectPicker'
        'EventsEN8Qt3DCore7QNodeIdE',
        self._valueOf(entityId),
    )

  @overload(int, WAIT['Qt3DRender.QPickEvent'])
  @overload(int, NoneType)
  def handlePickEvent(
      self,
      type: int,
      ev: Optional[Qt3DRender.QPickEvent],
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Quick::Scene2D::handlePickEvent(int
    type, const QPickEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-quick-scene2d.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    ev : Optional[Qt3DRender.QPickEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::Quick::Scene2D::handlePickEvent(int type,
    #      const QPickEvent *ev)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render5Quick7Scene2D15handlePickEventEiPKNS_'
        '10QPickEventE',
        type, self._addressOf(ev),
    )
