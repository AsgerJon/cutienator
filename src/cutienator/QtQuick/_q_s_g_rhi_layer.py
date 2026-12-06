"""
QSGRhiLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhilayer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGRhiLayer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtGui import QRhiTexture
from . import QSGLayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRectF, QSize
  from ..QtGui import QImage, QRhi, QRhiResourceUpdateBatch
  from . import QSGNode, QSGRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QRhi = WAIT['QRhi']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QSGNode = WAIT['QSGNode']
  QSGRenderContext = WAIT['QSGRenderContext']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRhiLayer(QSGLayer):
  """
  The cute side of Qt's QSGRhiLayer: a plain Python object standing in front
  of one C++ QSGRhiLayer.

  It is built on the cute 'QSGLayer', as Qt's QSGRhiLayer is built on Qt's
  QSGLayer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRhiLayer that has a ritual and that Python can
  call so far, 28 names in all: 'metaObject', 'tr', 'updateTexture',
  'hasAlphaChannel', 'hasMipmaps', 'textureSize', 'comparisonKey',
  'rhiTexture', 'commitTextureOperations', 'setItem', 'setRect', 'setSize',
  'setHasMipmaps', 'setFormat', 'setLive', 'setRecursive',
  'setDevicePixelRatio', 'setMirrorHorizontal', 'setMirrorVertical',
  'normalizedTextureSubRect', 'setSamples', 'scheduleUpdate', 'toImage',
  'markDirtyTexture', 'invalidated', 'grab', 'releaseResources',
  'clearMainTexture'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QSGRhiLayer that Python can read are attributes,
  24 in all: 'm_item', 'm_logicalRect', 'm_pixelSize', 'm_dpr', 'm_format',
  'm_renderer', 'm_texture', 'm_prevTexture', 'm_ds', 'm_msaaColorBuffer',
  'm_secondaryTexture', 'm_rt', 'm_rtRp', 'm_context', 'm_rhi', 'm_samples',
  'm_mipmap', 'm_live', 'm_recursive', 'm_dirtyTexture', 'm_multisampling',
  'm_grab', 'm_mirrorHorizontal', 'm_mirrorVertical'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGRhiLayer::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QSGRhiLayer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QSGRhiLayer::~QSGRhiLayer()': the destructor: Python never removes
    a C++ QSGRhiLayer.
  - Qt's 'writes the data member QSharedPointer<QSGDepthStencilBuffer>
    QSGRhiLayer::m_ds': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  2 of the 34 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGRhiLayer is created at the first use, not by
    'QSGRhiLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRhiLayer.
  - Qt tells when it has removed the C++ QSGRhiLayer. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QSGRhiLayer::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSGRhiLayer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGRhiLayer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiLayer'

  #  What C++ makes a QSGRhiLayer of, unasked, where a QSGRhiLayer is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QSGRhiLayer is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QSGRenderContext',)

  #  A C++ QSGRhiLayer Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiLayer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiLayer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_item = Field()
  m_logicalRect = Field()
  m_pixelSize = Field()
  m_dpr = Field()
  m_format = Field()
  m_renderer = Field()
  m_texture = Field()
  m_prevTexture = Field()
  m_ds = Field()
  m_msaaColorBuffer = Field()
  m_secondaryTexture = Field()
  m_rt = Field()
  m_rtRp = Field()
  m_context = Field()
  m_rhi = Field()
  m_samples = Field()
  m_mipmap = Field()
  m_live = Field()
  m_recursive = Field()
  m_dirtyTexture = Field()
  m_multisampling = Field()
  m_grab = Field()
  m_mirrorHorizontal = Field()
  m_mirrorVertical = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode * QSGRhiLayer::m_item'.
    """
    #  reads the data member QSGNode * QSGRhiLayer::m_item
    address = self.uglySide.call('ritual_get_11QSGRhiLayer6m_item')
    from . import QSGNode
    return QSGNode._cuteAt(address)

  @m_logicalRect.GET
  def _getM_logicalRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGRhiLayer::m_logicalRect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGRhiLayer. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSGRhiLayer::m_logicalRect
    address = self.uglySide.call('ritual_get_11QSGRhiLayer13m_logicalRect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_pixelSize.GET
  def _getM_pixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGRhiLayer::m_pixelSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGRhiLayer. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QSGRhiLayer::m_pixelSize
    address = self.uglySide.call('ritual_get_11QSGRhiLayer11m_pixelSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_dpr.GET
  def _getM_dpr(self) -> float:
    """
    Reads Qt's data member 'qreal QSGRhiLayer::m_dpr'.
    """
    #  reads the data member qreal QSGRhiLayer::m_dpr
    return self.uglySide.call('ritual_get_11QSGRhiLayer5m_dpr')

  @m_format.GET
  def _getM_format(self) -> QRhiTexture.Format:
    """
    Reads Qt's data member 'QRhiTexture::Format QSGRhiLayer::m_format'.
    """
    #  reads the data member QRhiTexture::Format QSGRhiLayer::m_format
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_get_11QSGRhiLayer8m_format',
    ))

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[QSGRenderer]:
    """
    Reads Qt's data member 'QSGRenderer * QSGRhiLayer::m_renderer'.
    """
    #  reads the data member QSGRenderer * QSGRhiLayer::m_renderer
    address = self.uglySide.call('ritual_get_11QSGRhiLayer10m_renderer')
    from . import QSGRenderer
    return QSGRenderer._cuteAt(address)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSGRhiLayer::m_texture'.
    """
    #  reads the data member QRhiTexture * QSGRhiLayer::m_texture
    address = self.uglySide.call('ritual_get_11QSGRhiLayer9m_texture')
    return QRhiTexture._cuteAt(address)

  @m_prevTexture.GET
  def _getM_prevTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSGRhiLayer::m_prevTexture'.
    """
    #  reads the data member QRhiTexture * QSGRhiLayer::m_prevTexture
    address = self.uglySide.call('ritual_get_11QSGRhiLayer13m_prevTexture')
    return QRhiTexture._cuteAt(address)

  @m_ds.GET
  def _getM_ds(self) -> Optional[QSGDepthStencilBuffer]:
    """
    Reads Qt's data member 'QSharedPointer<QSGDepthStencilBuffer>
    QSGRhiLayer::m_ds'.
    """
    #  reads the data member QSharedPointer<QSGDepthStencilBuffer>
    #      QSGRhiLayer::m_ds
    address = self.uglySide.call('ritual_get_11QSGRhiLayer4m_ds')
    from . import QSGDepthStencilBuffer
    return QSGDepthStencilBuffer._cuteShared(
        address,
        'QtQuick',
        'QSGRhiLayer__qsp_QSGDepthStencilBuffer')

  @m_msaaColorBuffer.GET
  def _getM_msaaColorBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QSGRhiLayer::m_msaaColorBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QSGRhiLayer::m_msaaColorBuffer
    address = self.uglySide.call(
        'ritual_get_11QSGRhiLayer17m_msaaColorBuffer',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_secondaryTexture.GET
  def _getM_secondaryTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSGRhiLayer::m_secondaryTexture'.
    """
    #  reads the data member QRhiTexture * QSGRhiLayer::m_secondaryTexture
    address = self.uglySide.call(
        'ritual_get_11QSGRhiLayer18m_secondaryTexture',
    )
    return QRhiTexture._cuteAt(address)

  @m_rt.GET
  def _getM_rt(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget * QSGRhiLayer::m_rt'.
    """
    #  reads the data member QRhiTextureRenderTarget * QSGRhiLayer::m_rt
    address = self.uglySide.call('ritual_get_11QSGRhiLayer4m_rt')
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @m_rtRp.GET
  def _getM_rtRp(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor * QSGRhiLayer::m_rtRp'.
    """
    #  reads the data member QRhiRenderPassDescriptor * QSGRhiLayer::m_rtRp
    address = self.uglySide.call('ritual_get_11QSGRhiLayer6m_rtRp')
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_context.GET
  def _getM_context(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGRhiLayer::m_context'.
    """
    #  reads the data member QSGDefaultRenderContext * QSGRhiLayer::m_context
    address = self.uglySide.call('ritual_get_11QSGRhiLayer9m_context')
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRhiLayer::m_rhi'.
    """
    #  reads the data member QRhi * QSGRhiLayer::m_rhi
    address = self.uglySide.call('ritual_get_11QSGRhiLayer5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_samples.GET
  def _getM_samples(self) -> int:
    """
    Reads Qt's data member 'int QSGRhiLayer::m_samples'.
    """
    #  reads the data member int QSGRhiLayer::m_samples
    return self.uglySide.call('ritual_get_11QSGRhiLayer9m_samples')

  @m_mipmap.GET
  def _getM_mipmap(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_mipmap'.
    """
    #  reads the data member uint QSGRhiLayer::m_mipmap
    return self.uglySide.call('ritual_get_11QSGRhiLayer8m_mipmap')

  @m_live.GET
  def _getM_live(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_live'.
    """
    #  reads the data member uint QSGRhiLayer::m_live
    return self.uglySide.call('ritual_get_11QSGRhiLayer6m_live')

  @m_recursive.GET
  def _getM_recursive(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_recursive'.
    """
    #  reads the data member uint QSGRhiLayer::m_recursive
    return self.uglySide.call('ritual_get_11QSGRhiLayer11m_recursive')

  @m_dirtyTexture.GET
  def _getM_dirtyTexture(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_dirtyTexture'.
    """
    #  reads the data member uint QSGRhiLayer::m_dirtyTexture
    return self.uglySide.call('ritual_get_11QSGRhiLayer14m_dirtyTexture')

  @m_multisampling.GET
  def _getM_multisampling(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_multisampling'.
    """
    #  reads the data member uint QSGRhiLayer::m_multisampling
    return self.uglySide.call('ritual_get_11QSGRhiLayer15m_multisampling')

  @m_grab.GET
  def _getM_grab(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_grab'.
    """
    #  reads the data member uint QSGRhiLayer::m_grab
    return self.uglySide.call('ritual_get_11QSGRhiLayer6m_grab')

  @m_mirrorHorizontal.GET
  def _getM_mirrorHorizontal(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_mirrorHorizontal'.
    """
    #  reads the data member uint QSGRhiLayer::m_mirrorHorizontal
    return self.uglySide.call('ritual_get_11QSGRhiLayer18m_mirrorHorizontal')

  @m_mirrorVertical.GET
  def _getM_mirrorVertical(self) -> int:
    """
    Reads Qt's data member 'uint QSGRhiLayer::m_mirrorVertical'.
    """
    #  reads the data member uint QSGRhiLayer::m_mirrorVertical
    return self.uglySide.call('ritual_get_11QSGRhiLayer16m_mirrorVertical')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGRhiLayer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGRhiLayer::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QSGRhiLayer10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def hasAlphaChannel(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiLayer::hasAlphaChannel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#hasAlphaChannel
    """
    #  bool QSGRhiLayer::hasAlphaChannel() const
    ritual = 'ritual_ZNK11QSGRhiLayer15hasAlphaChannelEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer15hasAlphaChannelEv'
    return self.uglySide.call(ritual)

  def hasMipmaps(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiLayer::hasMipmaps() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#hasMipmaps
    """
    #  bool QSGRhiLayer::hasMipmaps() const
    ritual = 'ritual_ZNK11QSGRhiLayer10hasMipmapsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer10hasMipmapsEv'
    return self.uglySide.call(ritual)

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSGRhiLayer::textureSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGRhiLayer::textureSize() const
    ritual = 'ritual_ZNK11QSGRhiLayer11textureSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer11textureSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def comparisonKey(self) -> int:
    """
    Calls Qt's 'qint64 QSGRhiLayer::comparisonKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#comparisonKey
    """
    #  qint64 QSGRhiLayer::comparisonKey() const
    ritual = 'ritual_ZNK11QSGRhiLayer13comparisonKeyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer13comparisonKeyEv'
    return self.uglySide.call(ritual)

  def rhiTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSGRhiLayer::rhiTexture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#rhiTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSGRhiLayer::rhiTexture() const
    ritual = 'ritual_ZNK11QSGRhiLayer10rhiTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer10rhiTextureEv'
    address = self.uglySide.call(ritual)
    return QRhiTexture._cuteAt(address)

  def normalizedTextureSubRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSGRhiLayer::normalizedTextureSubRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhilayer.html#normalizedTextureSubRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSGRhiLayer::normalizedTextureSubRect() const
    ritual = 'ritual_ZNK11QSGRhiLayer24normalizedTextureSubRectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer24normalizedTextureSubRectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QSGRhiLayer::toImage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSGRhiLayer::toImage() const
    ritual = 'ritual_ZNK11QSGRhiLayer7toImageEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QSGRhiLayer7toImageEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode * QSGRhiLayer::m_item'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QSGNode
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('m_item', value, QSGNode, NoneType)
    #  writes the data member QSGNode * QSGRhiLayer::m_item
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer6m_item', self._addressOf(value, 'QSGNode'),
    )

  @m_logicalRect.SET
  def _setM_logicalRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGRhiLayer::m_logicalRect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_logicalRect', value, QRectF)
    #  writes the data member QRectF QSGRhiLayer::m_logicalRect
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer13m_logicalRect', self._valueOf(value),
    )

  @m_pixelSize.SET
  def _setM_pixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGRhiLayer::m_pixelSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_pixelSize', value, QSize)
    #  writes the data member QSize QSGRhiLayer::m_pixelSize
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer11m_pixelSize', self._valueOf(value),
    )

  @m_dpr.SET
  def _setM_dpr(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGRhiLayer::m_dpr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dpr', value, int, float)
    #  writes the data member qreal QSGRhiLayer::m_dpr
    self.uglySide.call('ritual_set_11QSGRhiLayer5m_dpr', value)

  @m_format.SET
  def _setM_format(self, value: QRhiTexture.Format) -> None:
    """
    Writes Qt's data member 'QRhiTexture::Format QSGRhiLayer::m_format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiTexture.Format):
      raise TypeException('m_format', value, QRhiTexture.Format)
    #  writes the data member QRhiTexture::Format QSGRhiLayer::m_format
    self.uglySide.call('ritual_set_11QSGRhiLayer8m_format', value.value)

  @m_renderer.SET
  def _setM_renderer(self, value: QSGRenderer) -> None:
    """
    Writes Qt's data member 'QSGRenderer * QSGRhiLayer::m_renderer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderer
    if not isinstance(value, (QSGRenderer, NoneType)):
      raise TypeException('m_renderer', value, QSGRenderer, NoneType)
    #  writes the data member QSGRenderer * QSGRhiLayer::m_renderer
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer10m_renderer', self._addressOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QSGRhiLayer::m_texture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSGRhiLayer::m_texture
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer9m_texture', self._addressOf(value),
    )

  @m_prevTexture.SET
  def _setM_prevTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QSGRhiLayer::m_prevTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_prevTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSGRhiLayer::m_prevTexture
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer13m_prevTexture', self._addressOf(value),
    )

  @m_msaaColorBuffer.SET
  def _setM_msaaColorBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QSGRhiLayer::m_msaaColorBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_msaaColorBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QSGRhiLayer::m_msaaColorBuffer
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer17m_msaaColorBuffer',
        self._addressOf(value),
    )

  @m_secondaryTexture.SET
  def _setM_secondaryTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QSGRhiLayer::m_secondaryTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_secondaryTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSGRhiLayer::m_secondaryTexture
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer18m_secondaryTexture',
        self._addressOf(value),
    )

  @m_rt.SET
  def _setM_rt(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget * QSGRhiLayer::m_rt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException('m_rt', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget * QSGRhiLayer::m_rt
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer4m_rt', self._addressOf(value),
    )

  @m_rtRp.SET
  def _setM_rtRp(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor * QSGRhiLayer::m_rtRp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_rtRp', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor * QSGRhiLayer::m_rtRp
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer6m_rtRp', self._addressOf(value),
    )

  @m_context.SET
  def _setM_context(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGRhiLayer::m_context'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException(
          'm_context', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGRhiLayer::m_context
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer9m_context', self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRhiLayer::m_rhi'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRhiLayer::m_rhi
    self.uglySide.call(
        'ritual_set_11QSGRhiLayer5m_rhi', self._addressOf(value),
    )

  @m_samples.SET
  def _setM_samples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGRhiLayer::m_samples'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_samples', value, int)
    #  writes the data member int QSGRhiLayer::m_samples
    self.uglySide.call('ritual_set_11QSGRhiLayer9m_samples', value)

  @m_mipmap.SET
  def _setM_mipmap(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_mipmap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipmap', value, int)
    #  writes the data member uint QSGRhiLayer::m_mipmap
    self.uglySide.call('ritual_set_11QSGRhiLayer8m_mipmap', value)

  @m_live.SET
  def _setM_live(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_live'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_live', value, int)
    #  writes the data member uint QSGRhiLayer::m_live
    self.uglySide.call('ritual_set_11QSGRhiLayer6m_live', value)

  @m_recursive.SET
  def _setM_recursive(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_recursive'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_recursive', value, int)
    #  writes the data member uint QSGRhiLayer::m_recursive
    self.uglySide.call('ritual_set_11QSGRhiLayer11m_recursive', value)

  @m_dirtyTexture.SET
  def _setM_dirtyTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_dirtyTexture'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirtyTexture', value, int)
    #  writes the data member uint QSGRhiLayer::m_dirtyTexture
    self.uglySide.call('ritual_set_11QSGRhiLayer14m_dirtyTexture', value)

  @m_multisampling.SET
  def _setM_multisampling(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_multisampling'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_multisampling', value, int)
    #  writes the data member uint QSGRhiLayer::m_multisampling
    self.uglySide.call('ritual_set_11QSGRhiLayer15m_multisampling', value)

  @m_grab.SET
  def _setM_grab(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_grab'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_grab', value, int)
    #  writes the data member uint QSGRhiLayer::m_grab
    self.uglySide.call('ritual_set_11QSGRhiLayer6m_grab', value)

  @m_mirrorHorizontal.SET
  def _setM_mirrorHorizontal(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_mirrorHorizontal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mirrorHorizontal', value, int)
    #  writes the data member uint QSGRhiLayer::m_mirrorHorizontal
    self.uglySide.call('ritual_set_11QSGRhiLayer18m_mirrorHorizontal', value)

  @m_mirrorVertical.SET
  def _setM_mirrorVertical(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGRhiLayer::m_mirrorVertical'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mirrorVertical', value, int)
    #  writes the data member uint QSGRhiLayer::m_mirrorVertical
    self.uglySide.call('ritual_set_11QSGRhiLayer16m_mirrorVertical', value)

  @overload(QSGNode)
  @overload(NoneType)
  def setItem(self, item: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setItem(QSGNode *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setItem

    Parameters
    ----------

    item : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiLayer::setItem(QSGNode *item)
    ritual = 'ritual_ZN11QSGRhiLayer7setItemEP7QSGNode'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer7setItemEP7QSGNode'
    self.uglySide.call(ritual, self._addressOf(item, 'QSGNode'))

  @overload(QRectF)
  def setRect(self, logicalRect: QRectF) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setRect(const QRectF &logicalRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setRect

    Parameters
    ----------

    logicalRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGRhiLayer::setRect(const QRectF &logicalRect)
    ritual = 'ritual_ZN11QSGRhiLayer7setRectERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer7setRectERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(logicalRect))

  @overload(QSize)
  def setSize(self, pixelSize: QSize) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setSize(const QSize &pixelSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setSize

    Parameters
    ----------

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGRhiLayer::setSize(const QSize &pixelSize)
    ritual = 'ritual_ZN11QSGRhiLayer7setSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer7setSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(pixelSize))

  @overload(bool)
  def setHasMipmaps(self, mipmap: bool) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setHasMipmaps(bool mipmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setHasMipmaps

    Parameters
    ----------

    mipmap : bool
      Passed on as it is.
    """
    #  void QSGRhiLayer::setHasMipmaps(bool mipmap)
    ritual = 'ritual_ZN11QSGRhiLayer13setHasMipmapsEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer13setHasMipmapsEb'
    self.uglySide.call(ritual, mipmap)

  @overload(QSGLayer.Format)
  def setFormat(self, format: QSGLayer.Format) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setFormat(Format format)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setFormat

    Parameters
    ----------

    format : QSGLayer.Format
      Passed on as its number.
    """
    #  void QSGRhiLayer::setFormat(Format format)
    ritual = 'ritual_ZN11QSGRhiLayer9setFormatEN8QSGLayer6FormatE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer9setFormatEN8QSGLayer6FormatE'
    self.uglySide.call(ritual, format.value)

  @overload(bool)
  def setLive(self, live: bool) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setLive(bool live)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setLive

    Parameters
    ----------

    live : bool
      Passed on as it is.
    """
    #  void QSGRhiLayer::setLive(bool live)
    ritual = 'ritual_ZN11QSGRhiLayer7setLiveEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer7setLiveEb'
    self.uglySide.call(ritual, live)

  @overload(bool)
  def setRecursive(self, recursive: bool) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setRecursive(bool recursive)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setRecursive

    Parameters
    ----------

    recursive : bool
      Passed on as it is.
    """
    #  void QSGRhiLayer::setRecursive(bool recursive)
    ritual = 'ritual_ZN11QSGRhiLayer12setRecursiveEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer12setRecursiveEb'
    self.uglySide.call(ritual, recursive)

  @overload(float)
  def setDevicePixelRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setDevicePixelRatio(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhilayer.html#setDevicePixelRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QSGRhiLayer::setDevicePixelRatio(qreal ratio)
    ritual = 'ritual_ZN11QSGRhiLayer19setDevicePixelRatioEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer19setDevicePixelRatioEd'
    self.uglySide.call(ritual, ratio)

  @overload(bool)
  def setMirrorHorizontal(self, mirror: bool) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setMirrorHorizontal(bool mirror)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhilayer.html#setMirrorHorizontal

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """
    #  void QSGRhiLayer::setMirrorHorizontal(bool mirror)
    ritual = 'ritual_ZN11QSGRhiLayer19setMirrorHorizontalEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer19setMirrorHorizontalEb'
    self.uglySide.call(ritual, mirror)

  @overload(bool)
  def setMirrorVertical(self, mirror: bool) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setMirrorVertical(bool mirror)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setMirrorVertical

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """
    #  void QSGRhiLayer::setMirrorVertical(bool mirror)
    ritual = 'ritual_ZN11QSGRhiLayer17setMirrorVerticalEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer17setMirrorVerticalEb'
    self.uglySide.call(ritual, mirror)

  @overload(int)
  def setSamples(self, samples: int) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::setSamples(int samples)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#setSamples

    Parameters
    ----------

    samples : int
      Passed on as it is.
    """
    #  void QSGRhiLayer::setSamples(int samples)
    ritual = 'ritual_ZN11QSGRhiLayer10setSamplesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer10setSamplesEi'
    self.uglySide.call(ritual, samples)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGRenderContext)
  @overload(NoneType)
  def __init__(self, context: Optional[QSGRenderContext]) -> None:
    """
    Notes what was given, for Qt's 'QSGRhiLayer::QSGRhiLayer(QSGRenderContext
    *context)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#QSGRhiLayer

    Parameters
    ----------

    context : Optional[QSGRenderContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGRhiLayer::QSGRhiLayer(QSGRenderContext *context)
    self._noteCreation(QSGRhiLayer, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN11QSGRhiLayerC1EP16QSGRenderContext',
        self._addressOf(context),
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

  def updateTexture(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiLayer::updateTexture()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#updateTexture
    """
    #  bool QSGRhiLayer::updateTexture()
    ritual = 'ritual_ZN11QSGRhiLayer13updateTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer13updateTextureEv'
    return self.uglySide.call(ritual)

  @overload(QRhi, QRhiResourceUpdateBatch)
  @overload(QRhi, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def commitTextureOperations(
      self,
      rhi: Optional[QRhi],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::commitTextureOperations(QRhi *rhi,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhilayer.html#commitTextureOperations

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiLayer::commitTextureOperations(QRhi *rhi,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    ritual = (
        'ritual_ZN11QSGRhiLayer23commitTextureOperationsEP4QRhiP23QRhiResou'
        'rceUpdateBatch')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN11QSGRhiLayer23commitTextureOperationsEP4QRhiP23QRh'
          'iResourceUpdateBatch')
    self.uglySide.call(
        ritual, self._addressOf(rhi), self._addressOf(resourceUpdates),
    )

  def scheduleUpdate(self) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::scheduleUpdate()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#scheduleUpdate
    """
    #  void QSGRhiLayer::scheduleUpdate()
    ritual = 'ritual_ZN11QSGRhiLayer14scheduleUpdateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer14scheduleUpdateEv'
    self.uglySide.call(ritual)

  def markDirtyTexture(self) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::markDirtyTexture()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#markDirtyTexture
    """
    #  void QSGRhiLayer::markDirtyTexture()
    ritual = 'ritual_ZN11QSGRhiLayer16markDirtyTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer16markDirtyTextureEv'
    self.uglySide.call(ritual)

  def invalidated(self) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::invalidated()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#invalidated
    """
    #  void QSGRhiLayer::invalidated()
    ritual = 'ritual_ZN11QSGRhiLayer11invalidatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QSGRhiLayer11invalidatedEv'
    self.uglySide.call(ritual)

  def grab(self) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::grab()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#grab
    """
    #  void QSGRhiLayer::grab()
    self.uglySide.call('ritual_ZN11QSGRhiLayer4grabEv')

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::releaseResources()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#releaseResources
    """
    #  void QSGRhiLayer::releaseResources()
    self.uglySide.call('ritual_ZN11QSGRhiLayer16releaseResourcesEv')

  def clearMainTexture(self) -> None:
    """
    Calls Qt's 'void QSGRhiLayer::clearMainTexture()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrhilayer.html#clearMainTexture
    """
    #  void QSGRhiLayer::clearMainTexture()
    self.uglySide.call('ritual_ZN11QSGRhiLayer16clearMainTextureEv')
