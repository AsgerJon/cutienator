"""
QSGDefaultPainterNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgdefaultpainternode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGDefaultPainterNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQuickPaintedItem, QSGPainterNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QSize
  from ..QtGui import QColor, QImage
  from . import QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGDefaultPainterNode(QSGPainterNode):
  """
  The cute side of Qt's QSGDefaultPainterNode: a plain Python object standing
  in front of one C++ QSGDefaultPainterNode.

  It is built on the cute 'QSGPainterNode', as Qt's QSGDefaultPainterNode is
  built on Qt's QSGPainterNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGDefaultPainterNode that has a ritual and that
  Python can call so far, 28 names in all: 'setPreferredRenderTarget',
  'setSize', 'size', 'setDirty', 'setOpaquePainting', 'opaquePainting',
  'setLinearFiltering', 'linearFiltering', 'setMipmapping', 'mipmapping',
  'setSmoothPainting', 'smoothPainting', 'setFillColor', 'fillColor',
  'setContentsScale', 'contentsScale', 'setFastFBOResizing',
  'fastFBOResizing', 'setTextureSize', 'textureSize', 'toImage', 'update',
  'paint', 'texture', 'updateTexture', 'updateGeometry',
  'updateRenderTarget', 'updateFBOSize'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSGDefaultPainterNode that
  Python can read are attributes, 27 in all: 'm_context',
  'm_preferredRenderTarget', 'm_actualRenderTarget', 'm_item', 'm_image',
  'm_texture', 'm_fbo', 'm_multisampledFbo', 'm_gl_device',
  'm_wrapperTexture', 'm_fboSize', 'm_size', 'm_textureSize', 'm_dirtyRect',
  'm_fillColor', 'm_contentsScale', 'm_dirtyContents', 'm_opaquePainting',
  'm_linear_filtering', 'm_mipmapping', 'm_smoothPainting',
  'm_extensionsChecked', 'm_multisamplingSupported', 'm_fastFBOResizing',
  'm_dirtyGeometry', 'm_dirtyRenderTarget', 'm_dirtyTexture'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGDefaultPainterNode::~QSGDefaultPainterNode()': the destructor:
    Python never removes a C++ QSGDefaultPainterNode.

  What to expect
  --------------

  - The C++ QSGDefaultPainterNode is created at the first use, not by
    'QSGDefaultPainterNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGDefaultPainterNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGDefaultPainterNode'

  #  What C++ makes a QSGDefaultPainterNode of, unasked, where a
  #  QSGDefaultPainterNode is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSGDefaultPainterNode is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickPaintedItem',)

  #  A C++ QSGDefaultPainterNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGDefaultPainterNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGDefaultPainterNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_preferredRenderTarget = Field()
  m_actualRenderTarget = Field()
  m_item = Field()
  m_image = Field()
  m_texture = Field()
  m_fbo = Field()
  m_multisampledFbo = Field()
  m_gl_device = Field()
  m_wrapperTexture = Field()
  m_fboSize = Field()
  m_size = Field()
  m_textureSize = Field()
  m_dirtyRect = Field()
  m_fillColor = Field()
  m_contentsScale = Field()
  m_dirtyContents = Field()
  m_opaquePainting = Field()
  m_linear_filtering = Field()
  m_mipmapping = Field()
  m_smoothPainting = Field()
  m_extensionsChecked = Field()
  m_multisamplingSupported = Field()
  m_fastFBOResizing = Field()
  m_dirtyGeometry = Field()
  m_dirtyRenderTarget = Field()
  m_dirtyTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGDefaultPainterNode::m_context'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGDefaultPainterNode::m_context
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode9m_context',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_preferredRenderTarget.GET
  def _getM_preferredRenderTarget(self) -> QQuickPaintedItem.RenderTarget:
    """
    Reads Qt's data member 'QQuickPaintedItem::RenderTarget
    QSGDefaultPainterNode::m_preferredRenderTarget'.
    """
    #  reads the data member QQuickPaintedItem::RenderTarget
    #      QSGDefaultPainterNode::m_preferredRenderTarget
    return QQuickPaintedItem.RenderTarget(self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode23m_preferredRenderTarget',
    ))

  @m_actualRenderTarget.GET
  def _getM_actualRenderTarget(self) -> QQuickPaintedItem.RenderTarget:
    """
    Reads Qt's data member 'QQuickPaintedItem::RenderTarget
    QSGDefaultPainterNode::m_actualRenderTarget'.
    """
    #  reads the data member QQuickPaintedItem::RenderTarget
    #      QSGDefaultPainterNode::m_actualRenderTarget
    return QQuickPaintedItem.RenderTarget(self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode20m_actualRenderTarget',
    ))

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickPaintedItem]:
    """
    Reads Qt's data member 'QQuickPaintedItem *
    QSGDefaultPainterNode::m_item'.
    """
    #  reads the data member QQuickPaintedItem *
    #      QSGDefaultPainterNode::m_item
    address = self.uglySide.call('ritual_get_21QSGDefaultPainterNode6m_item')
    return QQuickPaintedItem._cuteAt(address)

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage QSGDefaultPainterNode::m_image' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultPainterNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member QImage QSGDefaultPainterNode::m_image
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode7m_image',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGPainterTexture]:
    """
    Reads Qt's data member 'QSGPainterTexture *
    QSGDefaultPainterNode::m_texture'.
    """
    #  reads the data member QSGPainterTexture *
    #      QSGDefaultPainterNode::m_texture
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode9m_texture',
    )
    from . import QSGPainterTexture
    return QSGPainterTexture._cuteAt(address)

  @m_fbo.GET
  def _getM_fbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    QSGDefaultPainterNode::m_fbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      QSGDefaultPainterNode::m_fbo
    address = self.uglySide.call('ritual_get_21QSGDefaultPainterNode5m_fbo')
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @m_multisampledFbo.GET
  def _getM_multisampledFbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    QSGDefaultPainterNode::m_multisampledFbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      QSGDefaultPainterNode::m_multisampledFbo
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode17m_multisampledFbo',
    )
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @m_gl_device.GET
  def _getM_gl_device(self) -> Optional[QOpenGLPaintDevice]:
    """
    Reads Qt's data member 'QOpenGLPaintDevice *
    QSGDefaultPainterNode::m_gl_device'.
    """
    #  reads the data member QOpenGLPaintDevice *
    #      QSGDefaultPainterNode::m_gl_device
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode11m_gl_device',
    )
    from ..QtOpenGL import QOpenGLPaintDevice
    return QOpenGLPaintDevice._cuteAt(address)

  @m_wrapperTexture.GET
  def _getM_wrapperTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSGDefaultPainterNode::m_wrapperTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QSGDefaultPainterNode::m_wrapperTexture
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode16m_wrapperTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_fboSize.GET
  def _getM_fboSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGDefaultPainterNode::m_fboSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultPainterNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QSGDefaultPainterNode::m_fboSize
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode9m_fboSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGDefaultPainterNode::m_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGDefaultPainterNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QSGDefaultPainterNode::m_size
    address = self.uglySide.call('ritual_get_21QSGDefaultPainterNode6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_textureSize.GET
  def _getM_textureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGDefaultPainterNode::m_textureSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultPainterNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QSGDefaultPainterNode::m_textureSize
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode13m_textureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_dirtyRect.GET
  def _getM_dirtyRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSGDefaultPainterNode::m_dirtyRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultPainterNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QSGDefaultPainterNode::m_dirtyRect
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode11m_dirtyRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_fillColor.GET
  def _getM_fillColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGDefaultPainterNode::m_fillColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGDefaultPainterNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QSGDefaultPainterNode::m_fillColor
    address = self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode11m_fillColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_contentsScale.GET
  def _getM_contentsScale(self) -> float:
    """
    Reads Qt's data member 'qreal QSGDefaultPainterNode::m_contentsScale'.
    """
    #  reads the data member qreal QSGDefaultPainterNode::m_contentsScale
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode15m_contentsScale',
    )

  @m_dirtyContents.GET
  def _getM_dirtyContents(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_dirtyContents'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_dirtyContents
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode15m_dirtyContents',
    )

  @m_opaquePainting.GET
  def _getM_opaquePainting(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_opaquePainting'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_opaquePainting
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode16m_opaquePainting',
    )

  @m_linear_filtering.GET
  def _getM_linear_filtering(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_linear_filtering'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_linear_filtering
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode18m_linear_filtering',
    )

  @m_mipmapping.GET
  def _getM_mipmapping(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_mipmapping'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_mipmapping
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode12m_mipmapping',
    )

  @m_smoothPainting.GET
  def _getM_smoothPainting(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_smoothPainting'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_smoothPainting
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode16m_smoothPainting',
    )

  @m_extensionsChecked.GET
  def _getM_extensionsChecked(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_extensionsChecked'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_extensionsChecked
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode19m_extensionsChecked',
    )

  @m_multisamplingSupported.GET
  def _getM_multisamplingSupported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGDefaultPainterNode::m_multisamplingSupported'.
    """
    #  reads the data member bool
    #      QSGDefaultPainterNode::m_multisamplingSupported
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode24m_multisamplingSupported',
    )

  @m_fastFBOResizing.GET
  def _getM_fastFBOResizing(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_fastFBOResizing'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_fastFBOResizing
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode17m_fastFBOResizing',
    )

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_dirtyGeometry'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode15m_dirtyGeometry',
    )

  @m_dirtyRenderTarget.GET
  def _getM_dirtyRenderTarget(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_dirtyRenderTarget'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_dirtyRenderTarget
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode19m_dirtyRenderTarget',
    )

  @m_dirtyTexture.GET
  def _getM_dirtyTexture(self) -> bool:
    """
    Reads Qt's data member 'bool QSGDefaultPainterNode::m_dirtyTexture'.
    """
    #  reads the data member bool QSGDefaultPainterNode::m_dirtyTexture
    return self.uglySide.call(
        'ritual_get_21QSGDefaultPainterNode14m_dirtyTexture',
    )

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QSGDefaultPainterNode::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultpainternode.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGDefaultPainterNode::size() const
    address = self.uglySide.call('ritual_ZNK21QSGDefaultPainterNode4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def opaquePainting(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultPainterNode::opaquePainting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#opaquePainting
    """
    #  bool QSGDefaultPainterNode::opaquePainting() const
    return self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode14opaquePaintingEv',
    )

  def linearFiltering(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultPainterNode::linearFiltering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#linearFiltering
    """
    #  bool QSGDefaultPainterNode::linearFiltering() const
    return self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode15linearFilteringEv',
    )

  def mipmapping(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultPainterNode::mipmapping() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#mipmapping
    """
    #  bool QSGDefaultPainterNode::mipmapping() const
    return self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode10mipmappingEv',
    )

  def smoothPainting(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultPainterNode::smoothPainting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#smoothPainting
    """
    #  bool QSGDefaultPainterNode::smoothPainting() const
    return self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode14smoothPaintingEv',
    )

  def fillColor(self) -> QColor:
    """
    Calls Qt's 'QColor QSGDefaultPainterNode::fillColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#fillColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QSGDefaultPainterNode::fillColor() const
    address = self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode9fillColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def contentsScale(self) -> float:
    """
    Calls Qt's 'qreal QSGDefaultPainterNode::contentsScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#contentsScale
    """
    #  qreal QSGDefaultPainterNode::contentsScale() const
    return self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode13contentsScaleEv',
    )

  def fastFBOResizing(self) -> bool:
    """
    Calls Qt's 'bool QSGDefaultPainterNode::fastFBOResizing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#fastFBOResizing
    """
    #  bool QSGDefaultPainterNode::fastFBOResizing() const
    return self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode15fastFBOResizingEv',
    )

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSGDefaultPainterNode::textureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGDefaultPainterNode::textureSize() const
    address = self.uglySide.call(
        'ritual_ZNK21QSGDefaultPainterNode11textureSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QSGDefaultPainterNode::toImage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultpainternode.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSGDefaultPainterNode::toImage() const
    ritual = 'ritual_ZNK21QSGDefaultPainterNode7toImageEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGDefaultPainterNode7toImageEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGDefaultPainterNode::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultpainternode.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGDefaultPainterNode::texture() const
    ritual = 'ritual_ZNK21QSGDefaultPainterNode7textureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QSGDefaultPainterNode7textureEv'
    address = self.uglySide.call(ritual)
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.SET
  def _setM_context(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGDefaultPainterNode::m_context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException(
          'm_context', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGDefaultPainterNode::m_context
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode9m_context',
        self._addressOf(value),
    )

  @m_preferredRenderTarget.SET
  def _setM_preferredRenderTarget(
      self,
      value: QQuickPaintedItem.RenderTarget,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem::RenderTarget
    QSGDefaultPainterNode::m_preferredRenderTarget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPaintedItem.RenderTarget):
      raise TypeException(
          'm_preferredRenderTarget', value, QQuickPaintedItem.RenderTarget)
    #  writes the data member QQuickPaintedItem::RenderTarget
    #      QSGDefaultPainterNode::m_preferredRenderTarget
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode23m_preferredRenderTarget',
        value.value,
    )

  @m_actualRenderTarget.SET
  def _setM_actualRenderTarget(
      self,
      value: QQuickPaintedItem.RenderTarget,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem::RenderTarget
    QSGDefaultPainterNode::m_actualRenderTarget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPaintedItem.RenderTarget):
      raise TypeException(
          'm_actualRenderTarget', value, QQuickPaintedItem.RenderTarget)
    #  writes the data member QQuickPaintedItem::RenderTarget
    #      QSGDefaultPainterNode::m_actualRenderTarget
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode20m_actualRenderTarget',
        value.value,
    )

  @m_item.SET
  def _setM_item(self, value: QQuickPaintedItem) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem *
    QSGDefaultPainterNode::m_item'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickPaintedItem, NoneType)):
      raise TypeException('m_item', value, QQuickPaintedItem, NoneType)
    #  writes the data member QQuickPaintedItem *
    #      QSGDefaultPainterNode::m_item
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode6m_item', self._addressOf(value),
    )

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QSGDefaultPainterNode::m_image'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage QSGDefaultPainterNode::m_image
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode7m_image', self._valueOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QSGPainterTexture) -> None:
    """
    Writes Qt's data member 'QSGPainterTexture *
    QSGDefaultPainterNode::m_texture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGPainterTexture
    if not isinstance(value, (QSGPainterTexture, NoneType)):
      raise TypeException('m_texture', value, QSGPainterTexture, NoneType)
    #  writes the data member QSGPainterTexture *
    #      QSGDefaultPainterNode::m_texture
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode9m_texture',
        self._addressOf(value),
    )

  @m_fbo.SET
  def _setM_fbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    QSGDefaultPainterNode::m_fbo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException('m_fbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      QSGDefaultPainterNode::m_fbo
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode5m_fbo', self._addressOf(value),
    )

  @m_multisampledFbo.SET
  def _setM_multisampledFbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    QSGDefaultPainterNode::m_multisampledFbo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException(
          'm_multisampledFbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      QSGDefaultPainterNode::m_multisampledFbo
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode17m_multisampledFbo',
        self._addressOf(value),
    )

  @m_gl_device.SET
  def _setM_gl_device(self, value: QOpenGLPaintDevice) -> None:
    """
    Writes Qt's data member 'QOpenGLPaintDevice *
    QSGDefaultPainterNode::m_gl_device'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLPaintDevice
    if not isinstance(value, (QOpenGLPaintDevice, NoneType)):
      raise TypeException('m_gl_device', value, QOpenGLPaintDevice, NoneType)
    #  writes the data member QOpenGLPaintDevice *
    #      QSGDefaultPainterNode::m_gl_device
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode11m_gl_device',
        self._addressOf(value),
    )

  @m_wrapperTexture.SET
  def _setM_wrapperTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSGDefaultPainterNode::m_wrapperTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_wrapperTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSGDefaultPainterNode::m_wrapperTexture
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode16m_wrapperTexture',
        self._addressOf(value),
    )

  @m_fboSize.SET
  def _setM_fboSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGDefaultPainterNode::m_fboSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_fboSize', value, QSize)
    #  writes the data member QSize QSGDefaultPainterNode::m_fboSize
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode9m_fboSize', self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGDefaultPainterNode::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGDefaultPainterNode::m_size
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode6m_size', self._valueOf(value),
    )

  @m_textureSize.SET
  def _setM_textureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGDefaultPainterNode::m_textureSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_textureSize', value, QSize)
    #  writes the data member QSize QSGDefaultPainterNode::m_textureSize
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode13m_textureSize',
        self._valueOf(value),
    )

  @m_dirtyRect.SET
  def _setM_dirtyRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSGDefaultPainterNode::m_dirtyRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_dirtyRect', value, QRect)
    #  writes the data member QRect QSGDefaultPainterNode::m_dirtyRect
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode11m_dirtyRect',
        self._valueOf(value),
    )

  @m_fillColor.SET
  def _setM_fillColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGDefaultPainterNode::m_fillColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_fillColor', value, QColor)
    #  writes the data member QColor QSGDefaultPainterNode::m_fillColor
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode11m_fillColor',
        self._valueOf(value),
    )

  @m_contentsScale.SET
  def _setM_contentsScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGDefaultPainterNode::m_contentsScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_contentsScale', value, int, float)
    #  writes the data member qreal QSGDefaultPainterNode::m_contentsScale
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode15m_contentsScale', value,
    )

  @m_dirtyContents.SET
  def _setM_dirtyContents(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_dirtyContents'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyContents', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_dirtyContents
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode15m_dirtyContents', value,
    )

  @m_opaquePainting.SET
  def _setM_opaquePainting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_opaquePainting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_opaquePainting', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_opaquePainting
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode16m_opaquePainting', value,
    )

  @m_linear_filtering.SET
  def _setM_linear_filtering(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_linear_filtering'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_linear_filtering', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_linear_filtering
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode18m_linear_filtering', value,
    )

  @m_mipmapping.SET
  def _setM_mipmapping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_mipmapping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mipmapping', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_mipmapping
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode12m_mipmapping', value,
    )

  @m_smoothPainting.SET
  def _setM_smoothPainting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_smoothPainting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_smoothPainting', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_smoothPainting
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode16m_smoothPainting', value,
    )

  @m_extensionsChecked.SET
  def _setM_extensionsChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGDefaultPainterNode::m_extensionsChecked'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_extensionsChecked', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_extensionsChecked
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode19m_extensionsChecked', value,
    )

  @m_multisamplingSupported.SET
  def _setM_multisamplingSupported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGDefaultPainterNode::m_multisamplingSupported'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_multisamplingSupported', value, bool)
    #  writes the data member bool
    #      QSGDefaultPainterNode::m_multisamplingSupported
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode24m_multisamplingSupported',
        value,
    )

  @m_fastFBOResizing.SET
  def _setM_fastFBOResizing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_fastFBOResizing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fastFBOResizing', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_fastFBOResizing
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode17m_fastFBOResizing', value,
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_dirtyGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyGeometry', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode15m_dirtyGeometry', value,
    )

  @m_dirtyRenderTarget.SET
  def _setM_dirtyRenderTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGDefaultPainterNode::m_dirtyRenderTarget'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyRenderTarget', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_dirtyRenderTarget
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode19m_dirtyRenderTarget', value,
    )

  @m_dirtyTexture.SET
  def _setM_dirtyTexture(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGDefaultPainterNode::m_dirtyTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyTexture', value, bool)
    #  writes the data member bool QSGDefaultPainterNode::m_dirtyTexture
    self.uglySide.call(
        'ritual_set_21QSGDefaultPainterNode14m_dirtyTexture', value,
    )

  @overload(QQuickPaintedItem.RenderTarget)
  def setPreferredRenderTarget(
      self,
      target: QQuickPaintedItem.RenderTarget,
  ) -> None:
    """
    Calls Qt's 'void
    QSGDefaultPainterNode::setPreferredRenderTarget(QQuickPaintedItem::
    RenderTarget target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html

    Parameters
    ----------

    target : QQuickPaintedItem.RenderTarget
      Passed on as its number.
    """
    #  void QSGDefaultPainterNode::setPreferredRenderTarget(
    #      QQuickPaintedItem::RenderTarget target)
    ritual = (
        'ritual_ZN21QSGDefaultPainterNode24setPreferredRenderTargetEN17QQui'
        'ckPaintedItem12RenderTargetE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGDefaultPainterNode24setPreferredRenderTargetEN'
          '17QQuickPaintedItem12RenderTargetE')
    self.uglySide.call(ritual, target.value)

  @overload(QSize)
  def setSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setSize(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGDefaultPainterNode::setSize(const QSize &size)
    ritual = 'ritual_ZN21QSGDefaultPainterNode7setSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode7setSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload()
  @overload(QRect)
  def setDirty(self, dirtyRect: Optional[QRect] = None) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setDirty(const QRect
    &dirtyRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setDirty

    Parameters
    ----------

    dirtyRect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.
    """
    #  void QSGDefaultPainterNode::setDirty(const QRect &dirtyRect)
    if dirtyRect is None:
      from ..QtCore import QRect
      dirtyRect = QRect()
    ritual = 'ritual_ZN21QSGDefaultPainterNode8setDirtyERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode8setDirtyERK5QRect'
    self.uglySide.call(ritual, self._valueOf(dirtyRect))

  @overload(bool)
  def setOpaquePainting(self, opaque: bool) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setOpaquePainting(bool opaque)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setOpaquePainting

    Parameters
    ----------

    opaque : bool
      Passed on as it is.
    """
    #  void QSGDefaultPainterNode::setOpaquePainting(bool opaque)
    ritual = 'ritual_ZN21QSGDefaultPainterNode17setOpaquePaintingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode17setOpaquePaintingEb'
    self.uglySide.call(ritual, opaque)

  @overload(bool)
  def setLinearFiltering(self, linearFiltering: bool) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setLinearFiltering(bool
    linearFiltering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setLinearFiltering

    Parameters
    ----------

    linearFiltering : bool
      Passed on as it is.
    """
    #  void QSGDefaultPainterNode::setLinearFiltering(bool linearFiltering)
    ritual = 'ritual_ZN21QSGDefaultPainterNode18setLinearFilteringEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode18setLinearFilteringEb'
    self.uglySide.call(ritual, linearFiltering)

  @overload(bool)
  def setMipmapping(self, mipmapping: bool) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setMipmapping(bool mipmapping)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setMipmapping

    Parameters
    ----------

    mipmapping : bool
      Passed on as it is.
    """
    #  void QSGDefaultPainterNode::setMipmapping(bool mipmapping)
    ritual = 'ritual_ZN21QSGDefaultPainterNode13setMipmappingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode13setMipmappingEb'
    self.uglySide.call(ritual, mipmapping)

  @overload(bool)
  def setSmoothPainting(self, s: bool) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setSmoothPainting(bool s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setSmoothPainting

    Parameters
    ----------

    s : bool
      Passed on as it is.
    """
    #  void QSGDefaultPainterNode::setSmoothPainting(bool s)
    ritual = 'ritual_ZN21QSGDefaultPainterNode17setSmoothPaintingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode17setSmoothPaintingEb'
    self.uglySide.call(ritual, s)

  @overload(QColor)
  def setFillColor(self, c: QColor) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setFillColor(const QColor &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setFillColor

    Parameters
    ----------

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGDefaultPainterNode::setFillColor(const QColor &c)
    ritual = 'ritual_ZN21QSGDefaultPainterNode12setFillColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode12setFillColorERK6QColor'
    self.uglySide.call(ritual, self._valueOf(c))

  @overload(float)
  def setContentsScale(self, s: float) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setContentsScale(qreal s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setContentsScale

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QSGDefaultPainterNode::setContentsScale(qreal s)
    ritual = 'ritual_ZN21QSGDefaultPainterNode16setContentsScaleEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode16setContentsScaleEd'
    self.uglySide.call(ritual, s)

  @overload(bool)
  def setFastFBOResizing(self, fastResizing: bool) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setFastFBOResizing(bool
    fastResizing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setFastFBOResizing

    Parameters
    ----------

    fastResizing : bool
      Passed on as it is.
    """
    #  void QSGDefaultPainterNode::setFastFBOResizing(bool fastResizing)
    ritual = 'ritual_ZN21QSGDefaultPainterNode18setFastFBOResizingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode18setFastFBOResizingEb'
    self.uglySide.call(ritual, fastResizing)

  @overload(QSize)
  def setTextureSize(self, textureSize: QSize) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::setTextureSize(const QSize
    &textureSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#setTextureSize

    Parameters
    ----------

    textureSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGDefaultPainterNode::setTextureSize(const QSize &textureSize)
    ritual = 'ritual_ZN21QSGDefaultPainterNode14setTextureSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QSGDefaultPainterNode14setTextureSizeERK5QSize')
    self.uglySide.call(ritual, self._valueOf(textureSize))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickPaintedItem)
  @overload(NoneType)
  def __init__(self, item: Optional[QQuickPaintedItem]) -> None:
    """
    Notes what was given, for Qt's
    'QSGDefaultPainterNode::QSGDefaultPainterNode(QQuickPaintedItem *item)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#QSGDefaultPainterNode

    Parameters
    ----------

    item : Optional[QQuickPaintedItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGDefaultPainterNode::QSGDefaultPainterNode(QQuickPaintedItem *item)
    self._noteCreation(QSGDefaultPainterNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QSGDefaultPainterNodeC1EP17QQuickPaintedItem',
        self._addressOf(item),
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

  def update(self) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultpainternode.html#update
    """
    #  void QSGDefaultPainterNode::update()
    ritual = 'ritual_ZN21QSGDefaultPainterNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QSGDefaultPainterNode6updateEv'
    self.uglySide.call(ritual)

  def paint(self) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::paint()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgdefaultpainternode.html#paint
    """
    #  void QSGDefaultPainterNode::paint()
    self.uglySide.call('ritual_ZN21QSGDefaultPainterNode5paintEv')

  def updateTexture(self) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::updateTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#updateTexture
    """
    #  void QSGDefaultPainterNode::updateTexture()
    self.uglySide.call('ritual_ZN21QSGDefaultPainterNode13updateTextureEv')

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#updateGeometry
    """
    #  void QSGDefaultPainterNode::updateGeometry()
    self.uglySide.call('ritual_ZN21QSGDefaultPainterNode14updateGeometryEv')

  def updateRenderTarget(self) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::updateRenderTarget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#updateRenderTarget
    """
    #  void QSGDefaultPainterNode::updateRenderTarget()
    self.uglySide.call(
        'ritual_ZN21QSGDefaultPainterNode18updateRenderTargetEv',
    )

  def updateFBOSize(self) -> None:
    """
    Calls Qt's 'void QSGDefaultPainterNode::updateFBOSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgdefaultpainternode.html#updateFBOSize
    """
    #  void QSGDefaultPainterNode::updateFBOSize()
    self.uglySide.call('ritual_ZN21QSGDefaultPainterNode13updateFBOSizeEv')
