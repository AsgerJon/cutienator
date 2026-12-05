"""
QRhiWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qrhiwidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QRhiWidgetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QPlatformTextureList, QRhiTexture
from . import QRhiWidget, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QImage, QPlatformBackingStoreRhiConfig
  from ..QtGui import QRhiCommandBuffer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiWidgetPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QRhiWidgetPrivate: a plain Python object standing in
  front of one C++ QRhiWidgetPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QRhiWidgetPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiWidgetPrivate that has a ritual and that Python
  can call so far, 13 names in all: 'q_func', 'texture', 'textureListFlags',
  'rhiConfig', 'endCompose', 'grabFramebuffer', 'init', 'ensureRhi',
  'ensureTexture', 'invokeInitialize', 'resetColorBufferObjects',
  'resetRenderTargetObjects', 'releaseResources'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QRhiWidgetPrivate that
  Python can read are attributes, 18 in all: 'rhi', 'noSize', 'config',
  'widgetTextureFormat', 'rhiTextureFormat', 'samples', 'fixedSize',
  'autoRenderTarget', 'mirrorVertically', 'offscreenRenderer',
  'textureInvalid', 'colorTexture', 'msaaColorBuffer', 'resolveTexture',
  'depthStencilBuffer', 'renderTarget', 'renderPassDescriptor',
  'pendingDeletes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRhiWidget *QRhiWidgetPrivate::q_func() const': takes in
    Python what 'QRhiWidget *QRhiWidgetPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QRhiWidgetPrivate is created at the first use, not by
    'QRhiWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiWidgetPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiWidgetPrivate'

  #  A C++ QRhiWidgetPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiWidgetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiWidgetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rhi = Field()
  noSize = Field()
  config = Field()
  widgetTextureFormat = Field()
  rhiTextureFormat = Field()
  samples = Field()
  fixedSize = Field()
  autoRenderTarget = Field()
  mirrorVertically = Field()
  offscreenRenderer = Field()
  textureInvalid = Field()
  colorTexture = Field()
  msaaColorBuffer = Field()
  resolveTexture = Field()
  depthStencilBuffer = Field()
  renderTarget = Field()
  renderPassDescriptor = Field()
  pendingDeletes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhi.GET
  def _getRhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QRhiWidgetPrivate::rhi'.
    """
    #  reads the data member QRhi * QRhiWidgetPrivate::rhi
    address = self.uglySide.call('ritual_get_17QRhiWidgetPrivate3rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @noSize.GET
  def _getNoSize(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiWidgetPrivate::noSize'.
    """
    #  reads the data member bool QRhiWidgetPrivate::noSize
    return self.uglySide.call('ritual_get_17QRhiWidgetPrivate6noSize')

  @config.GET
  def _getConfig(self) -> QPlatformBackingStoreRhiConfig:
    """
    Reads Qt's data member 'QPlatformBackingStoreRhiConfig
    QRhiWidgetPrivate::config' in place: what it gives stands for the member
    itself, and a change made through it changes this QRhiWidgetPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QPlatformBackingStoreRhiConfig
    #      QRhiWidgetPrivate::config
    address = self.uglySide.call('ritual_get_17QRhiWidgetPrivate6config')
    from ..QtGui import QPlatformBackingStoreRhiConfig
    return QPlatformBackingStoreRhiConfig._cuteInside(address, self)

  @widgetTextureFormat.GET
  def _getWidgetTextureFormat(self) -> QRhiWidget.TextureFormat:
    """
    Reads Qt's data member 'QRhiWidget::TextureFormat
    QRhiWidgetPrivate::widgetTextureFormat'.
    """
    #  reads the data member QRhiWidget::TextureFormat
    #      QRhiWidgetPrivate::widgetTextureFormat
    return QRhiWidget.TextureFormat(self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate19widgetTextureFormat',
    ))

  @rhiTextureFormat.GET
  def _getRhiTextureFormat(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format
    QRhiWidgetPrivate::rhiTextureFormat'.
    """
    #  reads the data member QRhiTexture::Format
    #      QRhiWidgetPrivate::rhiTextureFormat
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate16rhiTextureFormat',
    ))

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QRhiWidgetPrivate::samples'.
    """
    #  reads the data member int QRhiWidgetPrivate::samples
    return self.uglySide.call('ritual_get_17QRhiWidgetPrivate7samples')

  @fixedSize.GET
  def _getFixedSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QRhiWidgetPrivate::fixedSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiWidgetPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QRhiWidgetPrivate::fixedSize
    address = self.uglySide.call('ritual_get_17QRhiWidgetPrivate9fixedSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @autoRenderTarget.GET
  def _getAutoRenderTarget(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiWidgetPrivate::autoRenderTarget'.
    """
    #  reads the data member bool QRhiWidgetPrivate::autoRenderTarget
    return self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate16autoRenderTarget',
    )

  @mirrorVertically.GET
  def _getMirrorVertically(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiWidgetPrivate::mirrorVertically'.
    """
    #  reads the data member bool QRhiWidgetPrivate::mirrorVertically
    return self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate16mirrorVertically',
    )

  @offscreenRenderer.GET
  def _getOffscreenRenderer(self) -> QBackingStoreRhiSupport:
    """
    Reads Qt's data member 'QBackingStoreRhiSupport
    QRhiWidgetPrivate::offscreenRenderer' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QRhiWidgetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBackingStoreRhiSupport
    #      QRhiWidgetPrivate::offscreenRenderer
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate17offscreenRenderer',
    )
    from ..QtGui import QBackingStoreRhiSupport
    return QBackingStoreRhiSupport._cuteInside(address, self)

  @textureInvalid.GET
  def _getTextureInvalid(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiWidgetPrivate::textureInvalid'.
    """
    #  reads the data member bool QRhiWidgetPrivate::textureInvalid
    return self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate14textureInvalid',
    )

  @colorTexture.GET
  def _getColorTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QRhiWidgetPrivate::colorTexture'.
    """
    #  reads the data member QRhiTexture * QRhiWidgetPrivate::colorTexture
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate12colorTexture',
    )
    return QRhiTexture._cuteAt(address)

  @msaaColorBuffer.GET
  def _getMsaaColorBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QRhiWidgetPrivate::msaaColorBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QRhiWidgetPrivate::msaaColorBuffer
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate15msaaColorBuffer',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @resolveTexture.GET
  def _getResolveTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QRhiWidgetPrivate::resolveTexture'.
    """
    #  reads the data member QRhiTexture * QRhiWidgetPrivate::resolveTexture
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate14resolveTexture',
    )
    return QRhiTexture._cuteAt(address)

  @depthStencilBuffer.GET
  def _getDepthStencilBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QRhiWidgetPrivate::depthStencilBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QRhiWidgetPrivate::depthStencilBuffer
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate18depthStencilBuffer',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @renderTarget.GET
  def _getRenderTarget(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QRhiWidgetPrivate::renderTarget'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QRhiWidgetPrivate::renderTarget
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate12renderTarget',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @renderPassDescriptor.GET
  def _getRenderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QRhiWidgetPrivate::renderPassDescriptor'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QRhiWidgetPrivate::renderPassDescriptor
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate20renderPassDescriptor',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @pendingDeletes.GET
  def _getPendingDeletes(self) -> QList[QRhiResource]:
    """
    Reads Qt's data member 'QVector<QRhiResource *>
    QRhiWidgetPrivate::pendingDeletes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QRhiWidgetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QRhiResource *>
    #      QRhiWidgetPrivate::pendingDeletes
    address = self.uglySide.call(
        'ritual_get_17QRhiWidgetPrivate14pendingDeletes',
    )
    from ..QtGui import QRhiResource
    return QList[QRhiResource]._cuteInside(address, self)

  def texture(self) -> QWidgetPrivate.TextureData:
    """
    Calls Qt's 'TextureData QRhiWidgetPrivate::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiwidgetprivate.html#texture

    Returns
    -------

    QWidgetPrivate.TextureData
      A new cute QWidgetPrivate::TextureData around the copy Qt gave back.
      Python owns it.
    """
    #  TextureData QRhiWidgetPrivate::texture() const
    ritual = 'ritual_ZNK17QRhiWidgetPrivate7textureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QRhiWidgetPrivate7textureEv'
    address = self.uglySide.call(ritual)
    return QWidgetPrivate.TextureData._cuteOwning(address)

  def rhiConfig(self) -> QPlatformBackingStoreRhiConfig:
    """
    Calls Qt's 'QPlatformBackingStoreRhiConfig QRhiWidgetPrivate::rhiConfig()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiwidgetprivate.html#rhiConfig

    Returns
    -------

    QPlatformBackingStoreRhiConfig
      A new cute QPlatformBackingStoreRhiConfig around the copy Qt gave back.
      Python owns it.
    """
    #  QPlatformBackingStoreRhiConfig QRhiWidgetPrivate::rhiConfig() const
    ritual = 'ritual_ZNK17QRhiWidgetPrivate9rhiConfigEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QRhiWidgetPrivate9rhiConfigEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPlatformBackingStoreRhiConfig
    return QPlatformBackingStoreRhiConfig._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhi.SET
  def _setRhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QRhiWidgetPrivate::rhi'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QRhiWidgetPrivate::rhi
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate3rhi', self._addressOf(value),
    )

  @noSize.SET
  def _setNoSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiWidgetPrivate::noSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('noSize', value, bool)
    #  writes the data member bool QRhiWidgetPrivate::noSize
    self.uglySide.call('ritual_set_17QRhiWidgetPrivate6noSize', value)

  @config.SET
  def _setConfig(self, value: QPlatformBackingStoreRhiConfig) -> None:
    """
    Writes Qt's data member 'QPlatformBackingStoreRhiConfig
    QRhiWidgetPrivate::config'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QPlatformBackingStoreRhiConfig
    if not isinstance(value, QPlatformBackingStoreRhiConfig):
      raise TypeException('config', value, QPlatformBackingStoreRhiConfig)
    #  writes the data member QPlatformBackingStoreRhiConfig
    #      QRhiWidgetPrivate::config
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate6config', self._valueOf(value),
    )

  @widgetTextureFormat.SET
  def _setWidgetTextureFormat(self, value: QRhiWidget.TextureFormat) -> None:
    """
    Writes Qt's data member 'QRhiWidget::TextureFormat
    QRhiWidgetPrivate::widgetTextureFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiWidget.TextureFormat):
      raise TypeException(
          'widgetTextureFormat', value, QRhiWidget.TextureFormat)
    #  writes the data member QRhiWidget::TextureFormat
    #      QRhiWidgetPrivate::widgetTextureFormat
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate19widgetTextureFormat', value.value,
    )

  @rhiTextureFormat.SET
  def _setRhiTextureFormat(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format
    QRhiWidgetPrivate::rhiTextureFormat'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('rhiTextureFormat', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format
    #      QRhiWidgetPrivate::rhiTextureFormat
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate16rhiTextureFormat', value.value,
    )

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiWidgetPrivate::samples'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int QRhiWidgetPrivate::samples
    self.uglySide.call('ritual_set_17QRhiWidgetPrivate7samples', value)

  @fixedSize.SET
  def _setFixedSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QRhiWidgetPrivate::fixedSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('fixedSize', value, QSize)
    #  writes the data member QSize QRhiWidgetPrivate::fixedSize
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate9fixedSize', self._valueOf(value),
    )

  @autoRenderTarget.SET
  def _setAutoRenderTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiWidgetPrivate::autoRenderTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoRenderTarget', value, bool)
    #  writes the data member bool QRhiWidgetPrivate::autoRenderTarget
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate16autoRenderTarget', value,
    )

  @mirrorVertically.SET
  def _setMirrorVertically(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiWidgetPrivate::mirrorVertically'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirrorVertically', value, bool)
    #  writes the data member bool QRhiWidgetPrivate::mirrorVertically
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate16mirrorVertically', value,
    )

  @offscreenRenderer.SET
  def _setOffscreenRenderer(self, value: QBackingStoreRhiSupport) -> None:
    """
    Writes Qt's data member 'QBackingStoreRhiSupport
    QRhiWidgetPrivate::offscreenRenderer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QBackingStoreRhiSupport
    if not isinstance(value, QBackingStoreRhiSupport):
      raise TypeException(
          'offscreenRenderer', value, QBackingStoreRhiSupport)
    #  writes the data member QBackingStoreRhiSupport
    #      QRhiWidgetPrivate::offscreenRenderer
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate17offscreenRenderer',
        self._valueOf(value),
    )

  @textureInvalid.SET
  def _setTextureInvalid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiWidgetPrivate::textureInvalid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureInvalid', value, bool)
    #  writes the data member bool QRhiWidgetPrivate::textureInvalid
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate14textureInvalid', value,
    )

  @colorTexture.SET
  def _setColorTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QRhiWidgetPrivate::colorTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('colorTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QRhiWidgetPrivate::colorTexture
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate12colorTexture',
        self._addressOf(value),
    )

  @msaaColorBuffer.SET
  def _setMsaaColorBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QRhiWidgetPrivate::msaaColorBuffer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'msaaColorBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QRhiWidgetPrivate::msaaColorBuffer
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate15msaaColorBuffer',
        self._addressOf(value),
    )

  @resolveTexture.SET
  def _setResolveTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QRhiWidgetPrivate::resolveTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('resolveTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QRhiWidgetPrivate::resolveTexture
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate14resolveTexture',
        self._addressOf(value),
    )

  @depthStencilBuffer.SET
  def _setDepthStencilBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QRhiWidgetPrivate::depthStencilBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'depthStencilBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QRhiWidgetPrivate::depthStencilBuffer
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate18depthStencilBuffer',
        self._addressOf(value),
    )

  @renderTarget.SET
  def _setRenderTarget(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QRhiWidgetPrivate::renderTarget'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException(
          'renderTarget', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QRhiWidgetPrivate::renderTarget
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate12renderTarget',
        self._addressOf(value),
    )

  @renderPassDescriptor.SET
  def _setRenderPassDescriptor(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QRhiWidgetPrivate::renderPassDescriptor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'renderPassDescriptor', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QRhiWidgetPrivate::renderPassDescriptor
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate20renderPassDescriptor',
        self._addressOf(value),
    )

  @pendingDeletes.SET
  def _setPendingDeletes(self, value: QList[QRhiResource]) -> None:
    """
    Writes Qt's data member 'QVector<QRhiResource *>
    QRhiWidgetPrivate::pendingDeletes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiResource
    if isinstance(value, (list, tuple)):
      value = QList[QRhiResource](value)
    if not isinstance(value, QList[QRhiResource]):
      raise TypeException('pendingDeletes', value, QList[QRhiResource])
    #  writes the data member QVector<QRhiResource *>
    #      QRhiWidgetPrivate::pendingDeletes
    self.uglySide.call(
        'ritual_set_17QRhiWidgetPrivate14pendingDeletes',
        self._valueOf(value),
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
    Notes what was given, for Qt's 'QRhiWidgetPrivate::QRhiWidgetPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#QRhiWidgetPrivate
    """
    #  QRhiWidgetPrivate::QRhiWidgetPrivate()
    self._noteCreation(QRhiWidgetPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QRhiWidgetPrivateC1Ev',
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

  def q_func(self) -> Optional[QRhiWidget]:
    """
    Calls Qt's 'QRhiWidget *QRhiWidgetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiwidgetprivate.html#q_func

    Returns
    -------

    Optional[QRhiWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiWidget *QRhiWidgetPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QRhiWidgetPrivate6q_funcEv')
    return QRhiWidget._cuteAt(address)

  def textureListFlags(self) -> QPlatformTextureList.Flags:
    """
    Calls Qt's 'QPlatformTextureList::Flags
    QRhiWidgetPrivate::textureListFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#textureListFlags

    Returns
    -------

    QPlatformTextureList.Flags
      The value standing for the combination Qt gave back.
    """
    #  QPlatformTextureList::Flags QRhiWidgetPrivate::textureListFlags()
    ritual = 'ritual_ZN17QRhiWidgetPrivate16textureListFlagsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QRhiWidgetPrivate16textureListFlagsEv'
    return QPlatformTextureList.Flags(self.uglySide.call(ritual))

  def endCompose(self) -> None:
    """
    Calls Qt's 'void QRhiWidgetPrivate::endCompose()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiwidgetprivate.html#endCompose
    """
    #  void QRhiWidgetPrivate::endCompose()
    ritual = 'ritual_ZN17QRhiWidgetPrivate10endComposeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QRhiWidgetPrivate10endComposeEv'
    self.uglySide.call(ritual)

  def grabFramebuffer(self) -> QImage:
    """
    Calls Qt's 'QImage QRhiWidgetPrivate::grabFramebuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#grabFramebuffer

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QRhiWidgetPrivate::grabFramebuffer()
    ritual = 'ritual_ZN17QRhiWidgetPrivate15grabFramebufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QRhiWidgetPrivate15grabFramebufferEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QRhiWidgetPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiwidgetprivate.html#init
    """
    #  void QRhiWidgetPrivate::init()
    self.uglySide.call('ritual_ZN17QRhiWidgetPrivate4initEv')

  def ensureRhi(self) -> None:
    """
    Calls Qt's 'void QRhiWidgetPrivate::ensureRhi()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhiwidgetprivate.html#ensureRhi
    """
    #  void QRhiWidgetPrivate::ensureRhi()
    self.uglySide.call('ritual_ZN17QRhiWidgetPrivate9ensureRhiEv')

  def ensureTexture(self) -> bool:
    """
    Calls Qt's 'void QRhiWidgetPrivate::ensureTexture(bool *changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#ensureTexture

    Returns
    -------

    bool
      What Qt left in 'changed', in that order.
    """
    #  void QRhiWidgetPrivate::ensureTexture(bool *changed)
    changed = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN17QRhiWidgetPrivate13ensureTextureEPb',
        ctypes.addressof(changed),
    )
    return changed.value

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def invokeInitialize(self, cb: Optional[QRhiCommandBuffer]) -> bool:
    """
    Calls Qt's 'bool QRhiWidgetPrivate::invokeInitialize(QRhiCommandBuffer
    *cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#invokeInitialize

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRhiWidgetPrivate::invokeInitialize(QRhiCommandBuffer *cb)
    return self.uglySide.call(
        'ritual_ZN17QRhiWidgetPrivate16invokeInitializeEP17QRhiCommandBuffe'
        'r',
        self._addressOf(cb),
    )

  def resetColorBufferObjects(self) -> None:
    """
    Calls Qt's 'void QRhiWidgetPrivate::resetColorBufferObjects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#resetColorBufferObjects
    """
    #  void QRhiWidgetPrivate::resetColorBufferObjects()
    self.uglySide.call(
        'ritual_ZN17QRhiWidgetPrivate23resetColorBufferObjectsEv',
    )

  def resetRenderTargetObjects(self) -> None:
    """
    Calls Qt's 'void QRhiWidgetPrivate::resetRenderTargetObjects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#resetRenderTargetObjects
    """
    #  void QRhiWidgetPrivate::resetRenderTargetObjects()
    self.uglySide.call(
        'ritual_ZN17QRhiWidgetPrivate24resetRenderTargetObjectsEv',
    )

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QRhiWidgetPrivate::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiwidgetprivate.html#releaseResources
    """
    #  void QRhiWidgetPrivate::releaseResources()
    self.uglySide.call('ritual_ZN17QRhiWidgetPrivate16releaseResourcesEv')
