"""
QQuickWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickWidgets/6.12.0/QtQuickWidgets/private/qquickwidget_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickWidgetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMap
from ..QtGui import QPlatformTextureList
from ..QtWidgets import QWidgetPrivate
from . import QQuickWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QRectF, QSize
  from ..QtGui import QImage, QPlatformBackingStoreRhiConfig, QSurfaceFormat
  from ..QtQuick import QQuickGeometryChange, QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItem = WAIT['QQuickItem']
  QRectF = WAIT['QRectF']
  QSurfaceFormat = WAIT['QSurfaceFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWidgetPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QQuickWidgetPrivate: a plain Python object standing
  in front of one C++ QQuickWidgetPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QQuickWidgetPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has. Qt's
  QQuickWidgetPrivate is built on Qt's
  QSafeQuickItemChangeListener<QQuickWidgetPrivate> as well, which is not
  reflected.

  What exists
  -----------

  Every function of Qt's QQuickWidgetPrivate that has a ritual and that
  Python can call so far, 19 names in all: 'q_func', 'get', 'executeHelper',
  'destroy', 'execute', 'itemGeometryChanged', 'initResize', 'updateSize',
  'updatePosition', 'setRootObject', 'handleContextCreationFailure',
  'rhiConfig', 'texture', 'textureListFlags', 'grabFramebuffer',
  'ensureEngine', 'handleWindowAboutToChange', 'invalidateRenderControl',
  'rootObjectSize'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QQuickWidgetPrivate that Python can read are attributes, 26 in all: 'root',
  'source', 'engine', 'component', 'offscreenWindow', 'renderControl', 'rhi',
  'outputTexture', 'depthStencil', 'msaaBuffer', 'rt', 'rtRp', 'resizeMode',
  'initialSize', 'frameTimer', 'eventPending', 'updatePending', 'fakeHidden',
  'requestedSamples', 'useSoftwareRenderer', 'softwareImage', 'updateRegion',
  'forceFullUpdate', 'deviceLost', 'offscreenRenderer', 'initialProperties';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickWidget *QQuickWidgetPrivate::q_func() const': takes in
    Python what 'QQuickWidget *QQuickWidgetPrivate::q_func()' takes.
  - Qt's 'const QQuickWidgetPrivate *QQuickWidgetPrivate::get(const
    QQuickWidget *view)': takes in Python what 'QQuickWidgetPrivate
    *QQuickWidgetPrivate::get(QQuickWidget *view)' takes.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickWidgetPrivate::root': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QQmlEngine>
    QQuickWidgetPrivate::engine': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  9 of the 31 functions Qt declares: 8 leans on 'QQuickWidgetRenderControl; 1
  cannot be called and cannot be called through the meta-object and cannot be
  copied.

  What to expect
  --------------

  - The C++ QQuickWidgetPrivate is created at the first use, not by
    'QQuickWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWidgetPrivate.
  - Each name of Qt's QQuickWidgetPrivate that has no cute function yet,
    '__init__', 'ensureBackingScene', 'handleWindowChange',
    'initOffscreenWindow', 'initializeWithRhi', 'renderSceneGraph',
    'updateFrambufferObjectSize', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickWidget)
  @overload(NoneType)
  def get(view: Optional[QQuickWidget]) -> Optional[QQuickWidgetPrivate]:
    """
    Calls Qt's 'QQuickWidgetPrivate *QQuickWidgetPrivate::get(QQuickWidget
    *view)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#get

    Parameters
    ----------

    view : Optional[QQuickWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickWidgetPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWidgetPrivate *QQuickWidgetPrivate::get(QQuickWidget *view)
    address = Rituals.callFrom(
        'QtQuickWidgets',
        'ritual_ZN19QQuickWidgetPrivate3getEP12QQuickWidget',
        CuteMixin._addressOf(view),
    )
    return QQuickWidgetPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWidgetPrivate'

  #  A C++ QQuickWidgetPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickWidgetPrivate'

  #  The functions Qt calls itself that QQuickWidgetPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'itemGeometryChanged': (
          ('_ZN19QQuickWidgetPrivate19itemGeometryChangedEP10QQuickItem20QQ'
           'uickGeometryChangeRK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('address', 'value', 'QtQuick:QQuickGeometryChange'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWidgetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  root = Field()
  source = Field()
  engine = Field()
  component = Field()
  offscreenWindow = Field()
  renderControl = Field()
  rhi = Field()
  outputTexture = Field()
  depthStencil = Field()
  msaaBuffer = Field()
  rt = Field()
  rtRp = Field()
  resizeMode = Field()
  initialSize = Field()
  frameTimer = Field()
  eventPending = Field()
  updatePending = Field()
  fakeHidden = Field()
  requestedSamples = Field()
  useSoftwareRenderer = Field()
  softwareImage = Field()
  updateRegion = Field()
  forceFullUpdate = Field()
  deviceLost = Field()
  offscreenRenderer = Field()
  initialProperties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @root.GET
  def _getRoot(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem> QQuickWidgetPrivate::root'.
    """
    #  reads the data member QPointer<QQuickItem> QQuickWidgetPrivate::root
    address = self.uglySide.call('ritual_get_19QQuickWidgetPrivate4root')
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @source.GET
  def _getSource(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQuickWidgetPrivate::source' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQuickWidgetPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl QQuickWidgetPrivate::source
    address = self.uglySide.call('ritual_get_19QQuickWidgetPrivate6source')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @engine.GET
  def _getEngine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QPointer<QQmlEngine>
    QQuickWidgetPrivate::engine'.
    """
    #  reads the data member QPointer<QQmlEngine> QQuickWidgetPrivate::engine
    address = self.uglySide.call('ritual_get_19QQuickWidgetPrivate6engine')
    from ..QtQml import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @component.GET
  def _getComponent(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * QQuickWidgetPrivate::component'.
    """
    #  reads the data member QQmlComponent * QQuickWidgetPrivate::component
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate9component',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @offscreenWindow.GET
  def _getOffscreenWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    QQuickWidgetPrivate::offscreenWindow'.
    """
    #  reads the data member QQuickWindow *
    #      QQuickWidgetPrivate::offscreenWindow
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate15offscreenWindow',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @renderControl.GET
  def _getRenderControl(self) -> Optional[QQuickRenderControl]:
    """
    Reads Qt's data member 'QQuickRenderControl *
    QQuickWidgetPrivate::renderControl'.
    """
    #  reads the data member QQuickRenderControl *
    #      QQuickWidgetPrivate::renderControl
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate13renderControl',
    )
    from ..QtQuick import QQuickRenderControl
    return QQuickRenderControl._cuteAt(address)

  @rhi.GET
  def _getRhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QQuickWidgetPrivate::rhi'.
    """
    #  reads the data member QRhi * QQuickWidgetPrivate::rhi
    address = self.uglySide.call('ritual_get_19QQuickWidgetPrivate3rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @outputTexture.GET
  def _getOutputTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuickWidgetPrivate::outputTexture'.
    """
    #  reads the data member QRhiTexture * QQuickWidgetPrivate::outputTexture
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate13outputTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @depthStencil.GET
  def _getDepthStencil(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QQuickWidgetPrivate::depthStencil'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QQuickWidgetPrivate::depthStencil
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate12depthStencil',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @msaaBuffer.GET
  def _getMsaaBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QQuickWidgetPrivate::msaaBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QQuickWidgetPrivate::msaaBuffer
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate10msaaBuffer',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @rt.GET
  def _getRt(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QQuickWidgetPrivate::rt'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QQuickWidgetPrivate::rt
    address = self.uglySide.call('ritual_get_19QQuickWidgetPrivate2rt')
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @rtRp.GET
  def _getRtRp(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QQuickWidgetPrivate::rtRp'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QQuickWidgetPrivate::rtRp
    address = self.uglySide.call('ritual_get_19QQuickWidgetPrivate4rtRp')
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @resizeMode.GET
  def _getResizeMode(self) -> QQuickWidget.ResizeMode:
    """
    Reads Qt's data member 'QQuickWidget::ResizeMode
    QQuickWidgetPrivate::resizeMode'.
    """
    #  reads the data member QQuickWidget::ResizeMode
    #      QQuickWidgetPrivate::resizeMode
    return QQuickWidget.ResizeMode(self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate10resizeMode',
    ))

  @initialSize.GET
  def _getInitialSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickWidgetPrivate::initialSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickWidgetPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QQuickWidgetPrivate::initialSize
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate11initialSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @frameTimer.GET
  def _getFrameTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QQuickWidgetPrivate::frameTimer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickWidgetPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QQuickWidgetPrivate::frameTimer
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate10frameTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @eventPending.GET
  def _getEventPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWidgetPrivate::eventPending'.
    """
    #  reads the data member bool QQuickWidgetPrivate::eventPending
    return self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate12eventPending',
    )

  @updatePending.GET
  def _getUpdatePending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWidgetPrivate::updatePending'.
    """
    #  reads the data member bool QQuickWidgetPrivate::updatePending
    return self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate13updatePending',
    )

  @fakeHidden.GET
  def _getFakeHidden(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWidgetPrivate::fakeHidden'.
    """
    #  reads the data member bool QQuickWidgetPrivate::fakeHidden
    return self.uglySide.call('ritual_get_19QQuickWidgetPrivate10fakeHidden')

  @requestedSamples.GET
  def _getRequestedSamples(self) -> int:
    """
    Reads Qt's data member 'int QQuickWidgetPrivate::requestedSamples'.
    """
    #  reads the data member int QQuickWidgetPrivate::requestedSamples
    return self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate16requestedSamples',
    )

  @useSoftwareRenderer.GET
  def _getUseSoftwareRenderer(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWidgetPrivate::useSoftwareRenderer'.
    """
    #  reads the data member bool QQuickWidgetPrivate::useSoftwareRenderer
    return self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate19useSoftwareRenderer',
    )

  @softwareImage.GET
  def _getSoftwareImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QQuickWidgetPrivate::softwareImage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickWidgetPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QImage QQuickWidgetPrivate::softwareImage
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate13softwareImage',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @updateRegion.GET
  def _getUpdateRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QQuickWidgetPrivate::updateRegion' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickWidgetPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QQuickWidgetPrivate::updateRegion
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate12updateRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @forceFullUpdate.GET
  def _getForceFullUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWidgetPrivate::forceFullUpdate'.
    """
    #  reads the data member bool QQuickWidgetPrivate::forceFullUpdate
    return self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate15forceFullUpdate',
    )

  @deviceLost.GET
  def _getDeviceLost(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWidgetPrivate::deviceLost'.
    """
    #  reads the data member bool QQuickWidgetPrivate::deviceLost
    return self.uglySide.call('ritual_get_19QQuickWidgetPrivate10deviceLost')

  @offscreenRenderer.GET
  def _getOffscreenRenderer(self) -> QBackingStoreRhiSupport:
    """
    Reads Qt's data member 'QBackingStoreRhiSupport
    QQuickWidgetPrivate::offscreenRenderer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWidgetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBackingStoreRhiSupport
    #      QQuickWidgetPrivate::offscreenRenderer
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate17offscreenRenderer',
    )
    from ..QtGui import QBackingStoreRhiSupport
    return QBackingStoreRhiSupport._cuteInside(address, self)

  @initialProperties.GET
  def _getInitialProperties(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QQuickWidgetPrivate::initialProperties' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickWidgetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QQuickWidgetPrivate::initialProperties
    address = self.uglySide.call(
        'ritual_get_19QQuickWidgetPrivate17initialProperties',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  def rhiConfig(self) -> QPlatformBackingStoreRhiConfig:
    """
    Calls Qt's 'QPlatformBackingStoreRhiConfig
    QQuickWidgetPrivate::rhiConfig() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#rhiConfig

    Returns
    -------

    QPlatformBackingStoreRhiConfig
      A new cute QPlatformBackingStoreRhiConfig around the copy Qt gave back.
      Python owns it.
    """
    #  QPlatformBackingStoreRhiConfig QQuickWidgetPrivate::rhiConfig() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickWidgetPrivate9rhiConfigEv',
    )
    from ..QtGui import QPlatformBackingStoreRhiConfig
    return QPlatformBackingStoreRhiConfig._cuteOwning(address)

  def texture(self) -> QWidgetPrivate.TextureData:
    """
    Calls Qt's 'TextureData QQuickWidgetPrivate::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#texture

    Returns
    -------

    QWidgetPrivate.TextureData
      A new cute QWidgetPrivate::TextureData around the copy Qt gave back.
      Python owns it.
    """
    #  TextureData QQuickWidgetPrivate::texture() const
    ritual = 'ritual_ZNK19QQuickWidgetPrivate7textureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QQuickWidgetPrivate7textureEv'
    address = self.uglySide.call(ritual)
    return QWidgetPrivate.TextureData._cuteOwning(address)

  def rootObjectSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuickWidgetPrivate::rootObjectSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#rootObjectSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuickWidgetPrivate::rootObjectSize() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickWidgetPrivate14rootObjectSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQuickWidgetPrivate::source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('source', value, QUrl)
    #  writes the data member QUrl QQuickWidgetPrivate::source
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate6source', self._valueOf(value),
    )

  @component.SET
  def _setComponent(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * QQuickWidgetPrivate::component'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('component', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * QQuickWidgetPrivate::component
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate9component', self._addressOf(value),
    )

  @offscreenWindow.SET
  def _setOffscreenWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    QQuickWidgetPrivate::offscreenWindow'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('offscreenWindow', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      QQuickWidgetPrivate::offscreenWindow
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate15offscreenWindow',
        self._addressOf(value),
    )

  @renderControl.SET
  def _setRenderControl(self, value: QQuickRenderControl) -> None:
    """
    Writes Qt's data member 'QQuickRenderControl *
    QQuickWidgetPrivate::renderControl'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickRenderControl
    if not isinstance(value, (QQuickRenderControl, NoneType)):
      raise TypeException(
          'renderControl', value, QQuickRenderControl, NoneType)
    #  writes the data member QQuickRenderControl *
    #      QQuickWidgetPrivate::renderControl
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate13renderControl',
        self._addressOf(value),
    )

  @rhi.SET
  def _setRhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QQuickWidgetPrivate::rhi'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QQuickWidgetPrivate::rhi
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate3rhi', self._addressOf(value),
    )

  @outputTexture.SET
  def _setOutputTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuickWidgetPrivate::outputTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('outputTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuickWidgetPrivate::outputTexture
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate13outputTexture',
        self._addressOf(value),
    )

  @depthStencil.SET
  def _setDepthStencil(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QQuickWidgetPrivate::depthStencil'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException('depthStencil', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QQuickWidgetPrivate::depthStencil
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate12depthStencil',
        self._addressOf(value),
    )

  @msaaBuffer.SET
  def _setMsaaBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QQuickWidgetPrivate::msaaBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException('msaaBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QQuickWidgetPrivate::msaaBuffer
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate10msaaBuffer',
        self._addressOf(value),
    )

  @rt.SET
  def _setRt(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QQuickWidgetPrivate::rt'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException('rt', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QQuickWidgetPrivate::rt
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate2rt', self._addressOf(value),
    )

  @rtRp.SET
  def _setRtRp(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QQuickWidgetPrivate::rtRp'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException('rtRp', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QQuickWidgetPrivate::rtRp
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate4rtRp', self._addressOf(value),
    )

  @resizeMode.SET
  def _setResizeMode(self, value: QQuickWidget.ResizeMode) -> None:
    """
    Writes Qt's data member 'QQuickWidget::ResizeMode
    QQuickWidgetPrivate::resizeMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickWidget.ResizeMode):
      raise TypeException('resizeMode', value, QQuickWidget.ResizeMode)
    #  writes the data member QQuickWidget::ResizeMode
    #      QQuickWidgetPrivate::resizeMode
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate10resizeMode', value.value,
    )

  @initialSize.SET
  def _setInitialSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickWidgetPrivate::initialSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('initialSize', value, QSize)
    #  writes the data member QSize QQuickWidgetPrivate::initialSize
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate11initialSize',
        self._valueOf(value),
    )

  @frameTimer.SET
  def _setFrameTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QQuickWidgetPrivate::frameTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('frameTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QQuickWidgetPrivate::frameTimer
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate10frameTimer', self._valueOf(value),
    )

  @eventPending.SET
  def _setEventPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWidgetPrivate::eventPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('eventPending', value, bool)
    #  writes the data member bool QQuickWidgetPrivate::eventPending
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate12eventPending', value,
    )

  @updatePending.SET
  def _setUpdatePending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWidgetPrivate::updatePending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatePending', value, bool)
    #  writes the data member bool QQuickWidgetPrivate::updatePending
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate13updatePending', value,
    )

  @fakeHidden.SET
  def _setFakeHidden(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWidgetPrivate::fakeHidden'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fakeHidden', value, bool)
    #  writes the data member bool QQuickWidgetPrivate::fakeHidden
    self.uglySide.call('ritual_set_19QQuickWidgetPrivate10fakeHidden', value)

  @requestedSamples.SET
  def _setRequestedSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickWidgetPrivate::requestedSamples'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedSamples', value, int)
    #  writes the data member int QQuickWidgetPrivate::requestedSamples
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate16requestedSamples', value,
    )

  @useSoftwareRenderer.SET
  def _setUseSoftwareRenderer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWidgetPrivate::useSoftwareRenderer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useSoftwareRenderer', value, bool)
    #  writes the data member bool QQuickWidgetPrivate::useSoftwareRenderer
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate19useSoftwareRenderer', value,
    )

  @softwareImage.SET
  def _setSoftwareImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QQuickWidgetPrivate::softwareImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('softwareImage', value, QImage)
    #  writes the data member QImage QQuickWidgetPrivate::softwareImage
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate13softwareImage',
        self._valueOf(value),
    )

  @updateRegion.SET
  def _setUpdateRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QQuickWidgetPrivate::updateRegion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('updateRegion', value, QRegion)
    #  writes the data member QRegion QQuickWidgetPrivate::updateRegion
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate12updateRegion',
        self._valueOf(value),
    )

  @forceFullUpdate.SET
  def _setForceFullUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWidgetPrivate::forceFullUpdate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceFullUpdate', value, bool)
    #  writes the data member bool QQuickWidgetPrivate::forceFullUpdate
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate15forceFullUpdate', value,
    )

  @deviceLost.SET
  def _setDeviceLost(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWidgetPrivate::deviceLost'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('deviceLost', value, bool)
    #  writes the data member bool QQuickWidgetPrivate::deviceLost
    self.uglySide.call('ritual_set_19QQuickWidgetPrivate10deviceLost', value)

  @offscreenRenderer.SET
  def _setOffscreenRenderer(self, value: QBackingStoreRhiSupport) -> None:
    """
    Writes Qt's data member 'QBackingStoreRhiSupport
    QQuickWidgetPrivate::offscreenRenderer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QBackingStoreRhiSupport
    if not isinstance(value, QBackingStoreRhiSupport):
      raise TypeException(
          'offscreenRenderer', value, QBackingStoreRhiSupport)
    #  writes the data member QBackingStoreRhiSupport
    #      QQuickWidgetPrivate::offscreenRenderer
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate17offscreenRenderer',
        self._valueOf(value),
    )

  @initialProperties.SET
  def _setInitialProperties(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QQuickWidgetPrivate::initialProperties'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('initialProperties', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QQuickWidgetPrivate::initialProperties
    self.uglySide.call(
        'ritual_set_19QQuickWidgetPrivate17initialProperties',
        self._valueOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  def setRootObject(self, obj: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QQuickWidgetPrivate::setRootObject(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#setRootObject

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickWidgetPrivate::setRootObject(QObject *a0)
    return self.uglySide.call(
        'ritual_ZN19QQuickWidgetPrivate13setRootObjectEP7QObject',
        self._addressOf(obj, 'QObject'),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickWidgetPrivate::QQuickWidgetPrivate()': leans on
    'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.__init__' has no cute function yet. Qt's "
        "'QQuickWidgetPrivate::QQuickWidgetPrivate()': leans on "
        "'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*"
        ")', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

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

  def q_func(self) -> Optional[QQuickWidget]:
    """
    Calls Qt's 'QQuickWidget *QQuickWidgetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#q_func

    Returns
    -------

    Optional[QQuickWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWidget *QQuickWidgetPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QQuickWidgetPrivate6q_funcEv')
    return QQuickWidget._cuteAt(address)

  def executeHelper(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::executeHelper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#executeHelper
    """
    #  void QQuickWidgetPrivate::executeHelper()
    self.uglySide.call('ritual_ZN19QQuickWidgetPrivate13executeHelperEv')

  def destroy(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#destroy
    """
    #  void QQuickWidgetPrivate::destroy()
    self.uglySide.call('ritual_ZN19QQuickWidgetPrivate7destroyEv')

  @overload()
  def execute(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::execute()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#execute
    """
    #  void QQuickWidgetPrivate::execute()
    self.uglySide.call('ritual_ZN19QQuickWidgetPrivate7executeEv')

  @overload(str, str)
  def execute(self, uri: str, typeName: str) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::execute(QAnyStringView uri,
    QAnyStringView typeName)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwidgetprivate.html#execute

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    typeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickWidgetPrivate::execute(QAnyStringView uri, QAnyStringView
    #      typeName)
    self.uglySide.call(
        'ritual_ZN19QQuickWidgetPrivate7executeE14QAnyStringViewS0_',
        uri, typeName,
    )

  @overload(QQuickItem, QQuickGeometryChange, QRectF)
  @overload(NoneType, QQuickGeometryChange, QRectF)
  def itemGeometryChanged(
      self,
      item: Optional[QQuickItem],
      change: QQuickGeometryChange,
      oldGeometry: QRectF,
  ) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::itemGeometryChanged(QQuickItem
    *item, QQuickGeometryChange change, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#itemGeometryChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    change : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickWidgetPrivate::itemGeometryChanged(QQuickItem *item,
    #      QQuickGeometryChange change, const QRectF &oldGeometry)
    ritual = (
        'ritual_ZN19QQuickWidgetPrivate19itemGeometryChangedEP10QQuickItem2'
        '0QQuickGeometryChangeRK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQuickWidgetPrivate19itemGeometryChangedEP10QQuic'
          'kItem20QQuickGeometryChangeRK6QRectF')
    self.uglySide.call(
        ritual,
        self._addressOf(item), self._valueOf(change),
        self._valueOf(oldGeometry),
    )

  def initResize(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::initResize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#initResize
    """
    #  void QQuickWidgetPrivate::initResize()
    self.uglySide.call('ritual_ZN19QQuickWidgetPrivate10initResizeEv')

  def updateSize(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::updateSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#updateSize
    """
    #  void QQuickWidgetPrivate::updateSize()
    self.uglySide.call('ritual_ZN19QQuickWidgetPrivate10updateSizeEv')

  def updatePosition(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::updatePosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#updatePosition
    """
    #  void QQuickWidgetPrivate::updatePosition()
    self.uglySide.call('ritual_ZN19QQuickWidgetPrivate14updatePositionEv')

  @overload(QSurfaceFormat)
  def handleContextCreationFailure(self, format: QSurfaceFormat) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::handleContextCreationFailure(const
    QSurfaceFormat &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html

    Parameters
    ----------

    format : QSurfaceFormat
      Passed on as a value: Qt reads the C++ QSurfaceFormat, which stays
      Python's own.
    """
    #  void QQuickWidgetPrivate::handleContextCreationFailure(const
    #      QSurfaceFormat &format)
    self.uglySide.call(
        'ritual_ZN19QQuickWidgetPrivate28handleContextCreationFailureERK14Q'
        'SurfaceFormat',
        self._valueOf(format),
    )

  def textureListFlags(self) -> QPlatformTextureList.Flags:
    """
    Calls Qt's 'QPlatformTextureList::Flags
    QQuickWidgetPrivate::textureListFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#textureListFlags

    Returns
    -------

    QPlatformTextureList.Flags
      The value standing for the combination Qt gave back.
    """
    #  QPlatformTextureList::Flags QQuickWidgetPrivate::textureListFlags()
    ritual = 'ritual_ZN19QQuickWidgetPrivate16textureListFlagsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickWidgetPrivate16textureListFlagsEv'
    return QPlatformTextureList.Flags(self.uglySide.call(ritual))

  def grabFramebuffer(self) -> QImage:
    """
    Calls Qt's 'QImage QQuickWidgetPrivate::grabFramebuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#grabFramebuffer

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QQuickWidgetPrivate::grabFramebuffer()
    address = self.uglySide.call(
        'ritual_ZN19QQuickWidgetPrivate15grabFramebufferEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def ensureEngine(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::ensureEngine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#ensureEngine
    """
    #  void QQuickWidgetPrivate::ensureEngine() const
    self.uglySide.call('ritual_ZNK19QQuickWidgetPrivate12ensureEngineEv')

  def handleWindowAboutToChange(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::handleWindowAboutToChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#handleWindowAboutToChange
    """
    #  void QQuickWidgetPrivate::handleWindowAboutToChange()
    self.uglySide.call(
        'ritual_ZN19QQuickWidgetPrivate25handleWindowAboutToChangeEv',
    )

  def invalidateRenderControl(self) -> None:
    """
    Calls Qt's 'void QQuickWidgetPrivate::invalidateRenderControl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwidgetprivate.html#invalidateRenderControl
    """
    #  void QQuickWidgetPrivate::invalidateRenderControl()
    self.uglySide.call(
        'ritual_ZN19QQuickWidgetPrivate23invalidateRenderControlEv',
    )

  @staticmethod
  def ensureBackingScene(*__, **_) -> Never:
    """
    Qt's 'void QQuickWidgetPrivate::ensureBackingScene()': leans on
    'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.ensureBackingScene' has no cute function yet. "
        "Qt's 'void QQuickWidgetPrivate::ensureBackingScene()': leans on "
        "'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*"
        ")', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

  @staticmethod
  def handleWindowChange(*__, **_) -> Never:
    """
    Qt's 'void QQuickWidgetPrivate::handleWindowChange()': leans on
    'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.handleWindowChange' has no cute function yet. "
        "Qt's 'void QQuickWidgetPrivate::handleWindowChange()': leans on "
        "'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*"
        ")', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

  @staticmethod
  def initOffscreenWindow(*__, **_) -> Never:
    """
    Qt's 'void QQuickWidgetPrivate::initOffscreenWindow()': leans on
    'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.initOffscreenWindow' has no cute function "
        "yet. Qt's 'void QQuickWidgetPrivate::initOffscreenWindow()': leans "
        "on "
        "'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*"
        ")', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

  @staticmethod
  def initializeWithRhi(*__, **_) -> Never:
    """
    Qt's 'void QQuickWidgetPrivate::initializeWithRhi()': leans on
    'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.initializeWithRhi' has no cute function yet. "
        "Qt's 'void QQuickWidgetPrivate::initializeWithRhi()': leans on "
        "'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*"
        ")', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

  @staticmethod
  def renderSceneGraph(*__, **_) -> Never:
    """
    Qt's 'void QQuickWidgetPrivate::renderSceneGraph()': leans on
    'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.renderSceneGraph' has no cute function yet. "
        "Qt's 'void QQuickWidgetPrivate::renderSceneGraph()': leans on "
        "'QQuickWidgetRenderControl::QQuickWidgetRenderControl(QQuickWidget*"
        ")', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

  @staticmethod
  def updateFrambufferObjectSize(*__, **_) -> Never:
    """
    Qt's 'void QQuickWidgetPrivate::updateFrambufferObjectSize()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QQuickWidgetPrivate.updateFrambufferObjectSize' has no cute "
        "function yet. Qt's 'void "
        "QQuickWidgetPrivate::updateFrambufferObjectSize()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")
