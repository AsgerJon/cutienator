"""
QSGSoftwarePainterNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarepainternode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSGSoftwarePainterNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QQuickPaintedItem, QSGPainterNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect, QSize
  from ..QtGui import QColor, QImage, QPainter
  from . import QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwarePainterNode(QSGPainterNode):
  """
  The cute side of Qt's QSGSoftwarePainterNode: a plain Python object
  standing in front of one C++ QSGSoftwarePainterNode.

  It is built on the cute 'QSGPainterNode', as Qt's QSGSoftwarePainterNode is
  built on Qt's QSGPainterNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwarePainterNode that has a ritual and that
  Python can call so far, 24 names in all: 'setPreferredRenderTarget',
  'setSize', 'size', 'setDirty', 'setOpaquePainting', 'opaquePainting',
  'setLinearFiltering', 'linearFiltering', 'setMipmapping', 'mipmapping',
  'setSmoothPainting', 'smoothPainting', 'setFillColor', 'fillColor',
  'setContentsScale', 'contentsScale', 'setFastFBOResizing',
  'fastFBOResizing', 'toImage', 'update', 'texture', 'paint',
  'setTextureSize', 'textureSize'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QSGSoftwarePainterNode that Python can read are attributes, 16 in all:
  'm_preferredRenderTarget', 'm_item', 'm_pixmap', 'm_texture', 'm_size',
  'm_dirtyContents', 'm_dirtyRect', 'm_opaquePainting', 'm_linear_filtering',
  'm_mipmapping', 'm_smoothPainting', 'm_fastFBOResizing', 'm_fillColor',
  'm_contentsScale', 'm_textureSize', 'm_dirtyGeometry'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGSoftwarePainterNode::~QSGSoftwarePainterNode()': the destructor:
    Python never removes a C++ QSGSoftwarePainterNode.

  What has no ritual
  ------------------

  1 of the 27 functions Qt declares: 1 leans on 'vtable for
  QSGSoftwarePixmapTexture', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QSGSoftwarePainterNode is created at the first use, not by
    'QSGSoftwarePainterNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwarePainterNode.
  - Each name of Qt's QSGSoftwarePainterNode that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwarePainterNode'

  #  A C++ QSGSoftwarePainterNode Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGSoftwarePainterNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwarePainterNode, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_preferredRenderTarget = Field()
  m_item = Field()
  m_pixmap = Field()
  m_texture = Field()
  m_size = Field()
  m_dirtyContents = Field()
  m_dirtyRect = Field()
  m_opaquePainting = Field()
  m_linear_filtering = Field()
  m_mipmapping = Field()
  m_smoothPainting = Field()
  m_fastFBOResizing = Field()
  m_fillColor = Field()
  m_contentsScale = Field()
  m_textureSize = Field()
  m_dirtyGeometry = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_preferredRenderTarget.GET
  def _getM_preferredRenderTarget(self) -> QQuickPaintedItem.RenderTarget:
    """
    Reads Qt's data member 'QQuickPaintedItem::RenderTarget
    QSGSoftwarePainterNode::m_preferredRenderTarget'.
    """
    #  reads the data member QQuickPaintedItem::RenderTarget
    #      QSGSoftwarePainterNode::m_preferredRenderTarget
    return QQuickPaintedItem.RenderTarget(self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode23m_preferredRenderTarget',
    ))

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickPaintedItem]:
    """
    Reads Qt's data member 'QQuickPaintedItem *
    QSGSoftwarePainterNode::m_item'.
    """
    #  reads the data member QQuickPaintedItem *
    #      QSGSoftwarePainterNode::m_item
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode6m_item',
    )
    return QQuickPaintedItem._cuteAt(address)

  @m_pixmap.GET
  def _getM_pixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QSGSoftwarePainterNode::m_pixmap' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwarePainterNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPixmap QSGSoftwarePainterNode::m_pixmap
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode8m_pixmap',
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QSGTexture * QSGSoftwarePainterNode::m_texture'.
    """
    #  reads the data member QSGTexture * QSGSoftwarePainterNode::m_texture
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode9m_texture',
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGSoftwarePainterNode::m_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGSoftwarePainterNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QSGSoftwarePainterNode::m_size
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_dirtyContents.GET
  def _getM_dirtyContents(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_dirtyContents'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_dirtyContents
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode15m_dirtyContents',
    )

  @m_dirtyRect.GET
  def _getM_dirtyRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSGSoftwarePainterNode::m_dirtyRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwarePainterNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QSGSoftwarePainterNode::m_dirtyRect
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode11m_dirtyRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_opaquePainting.GET
  def _getM_opaquePainting(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_opaquePainting'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_opaquePainting
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode16m_opaquePainting',
    )

  @m_linear_filtering.GET
  def _getM_linear_filtering(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_linear_filtering'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_linear_filtering
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode18m_linear_filtering',
    )

  @m_mipmapping.GET
  def _getM_mipmapping(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_mipmapping'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_mipmapping
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode12m_mipmapping',
    )

  @m_smoothPainting.GET
  def _getM_smoothPainting(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_smoothPainting'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_smoothPainting
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode16m_smoothPainting',
    )

  @m_fastFBOResizing.GET
  def _getM_fastFBOResizing(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_fastFBOResizing'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_fastFBOResizing
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode17m_fastFBOResizing',
    )

  @m_fillColor.GET
  def _getM_fillColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGSoftwarePainterNode::m_fillColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwarePainterNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QSGSoftwarePainterNode::m_fillColor
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode11m_fillColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_contentsScale.GET
  def _getM_contentsScale(self) -> float:
    """
    Reads Qt's data member 'qreal QSGSoftwarePainterNode::m_contentsScale'.
    """
    #  reads the data member qreal QSGSoftwarePainterNode::m_contentsScale
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode15m_contentsScale',
    )

  @m_textureSize.GET
  def _getM_textureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGSoftwarePainterNode::m_textureSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwarePainterNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QSGSoftwarePainterNode::m_textureSize
    address = self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode13m_textureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwarePainterNode::m_dirtyGeometry'.
    """
    #  reads the data member bool QSGSoftwarePainterNode::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_22QSGSoftwarePainterNode15m_dirtyGeometry',
    )

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QSGSoftwarePainterNode::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGSoftwarePainterNode::size() const
    address = self.uglySide.call('ritual_ZNK22QSGSoftwarePainterNode4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def opaquePainting(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwarePainterNode::opaquePainting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#opaquePainting
    """
    #  bool QSGSoftwarePainterNode::opaquePainting() const
    return self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode14opaquePaintingEv',
    )

  def linearFiltering(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwarePainterNode::linearFiltering() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#linearFiltering
    """
    #  bool QSGSoftwarePainterNode::linearFiltering() const
    return self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode15linearFilteringEv',
    )

  def mipmapping(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwarePainterNode::mipmapping() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#mipmapping
    """
    #  bool QSGSoftwarePainterNode::mipmapping() const
    return self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode10mipmappingEv',
    )

  def smoothPainting(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwarePainterNode::smoothPainting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#smoothPainting
    """
    #  bool QSGSoftwarePainterNode::smoothPainting() const
    return self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode14smoothPaintingEv',
    )

  def fillColor(self) -> QColor:
    """
    Calls Qt's 'QColor QSGSoftwarePainterNode::fillColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#fillColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QSGSoftwarePainterNode::fillColor() const
    address = self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode9fillColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def contentsScale(self) -> float:
    """
    Calls Qt's 'qreal QSGSoftwarePainterNode::contentsScale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#contentsScale
    """
    #  qreal QSGSoftwarePainterNode::contentsScale() const
    return self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode13contentsScaleEv',
    )

  def fastFBOResizing(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwarePainterNode::fastFBOResizing() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#fastFBOResizing
    """
    #  bool QSGSoftwarePainterNode::fastFBOResizing() const
    return self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode15fastFBOResizingEv',
    )

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QSGSoftwarePainterNode::toImage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSGSoftwarePainterNode::toImage() const
    ritual = 'ritual_ZNK22QSGSoftwarePainterNode7toImageEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QSGSoftwarePainterNode7toImageEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGSoftwarePainterNode::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGSoftwarePainterNode::texture() const
    ritual = 'ritual_ZNK22QSGSoftwarePainterNode7textureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QSGSoftwarePainterNode7textureEv'
    address = self.uglySide.call(ritual)
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSGSoftwarePainterNode::textureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGSoftwarePainterNode::textureSize() const
    address = self.uglySide.call(
        'ritual_ZNK22QSGSoftwarePainterNode11textureSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_preferredRenderTarget.SET
  def _setM_preferredRenderTarget(
      self,
      value: QQuickPaintedItem.RenderTarget,
  ) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem::RenderTarget
    QSGSoftwarePainterNode::m_preferredRenderTarget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPaintedItem.RenderTarget):
      raise TypeException(
          'm_preferredRenderTarget', value, QQuickPaintedItem.RenderTarget)
    #  writes the data member QQuickPaintedItem::RenderTarget
    #      QSGSoftwarePainterNode::m_preferredRenderTarget
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode23m_preferredRenderTarget',
        value.value,
    )

  @m_item.SET
  def _setM_item(self, value: QQuickPaintedItem) -> None:
    """
    Writes Qt's data member 'QQuickPaintedItem *
    QSGSoftwarePainterNode::m_item'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickPaintedItem, NoneType)):
      raise TypeException('m_item', value, QQuickPaintedItem, NoneType)
    #  writes the data member QQuickPaintedItem *
    #      QSGSoftwarePainterNode::m_item
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode6m_item', self._addressOf(value),
    )

  @m_pixmap.SET
  def _setM_pixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QSGSoftwarePainterNode::m_pixmap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_pixmap', value, QPixmap)
    #  writes the data member QPixmap QSGSoftwarePainterNode::m_pixmap
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode8m_pixmap', self._valueOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QSGTexture) -> None:
    """
    Writes Qt's data member 'QSGTexture * QSGSoftwarePainterNode::m_texture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGTexture
    if not isinstance(value, (QSGTexture, NoneType)):
      raise TypeException('m_texture', value, QSGTexture, NoneType)
    #  writes the data member QSGTexture * QSGSoftwarePainterNode::m_texture
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode9m_texture',
        self._addressOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGSoftwarePainterNode::m_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGSoftwarePainterNode::m_size
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode6m_size', self._valueOf(value),
    )

  @m_dirtyContents.SET
  def _setM_dirtyContents(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwarePainterNode::m_dirtyContents'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyContents', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_dirtyContents
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode15m_dirtyContents', value,
    )

  @m_dirtyRect.SET
  def _setM_dirtyRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSGSoftwarePainterNode::m_dirtyRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_dirtyRect', value, QRect)
    #  writes the data member QRect QSGSoftwarePainterNode::m_dirtyRect
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode11m_dirtyRect',
        self._valueOf(value),
    )

  @m_opaquePainting.SET
  def _setM_opaquePainting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwarePainterNode::m_opaquePainting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_opaquePainting', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_opaquePainting
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode16m_opaquePainting', value,
    )

  @m_linear_filtering.SET
  def _setM_linear_filtering(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwarePainterNode::m_linear_filtering'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_linear_filtering', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_linear_filtering
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode18m_linear_filtering', value,
    )

  @m_mipmapping.SET
  def _setM_mipmapping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwarePainterNode::m_mipmapping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mipmapping', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_mipmapping
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode12m_mipmapping', value,
    )

  @m_smoothPainting.SET
  def _setM_smoothPainting(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwarePainterNode::m_smoothPainting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_smoothPainting', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_smoothPainting
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode16m_smoothPainting', value,
    )

  @m_fastFBOResizing.SET
  def _setM_fastFBOResizing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwarePainterNode::m_fastFBOResizing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_fastFBOResizing', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_fastFBOResizing
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode17m_fastFBOResizing', value,
    )

  @m_fillColor.SET
  def _setM_fillColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSGSoftwarePainterNode::m_fillColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_fillColor', value, QColor)
    #  writes the data member QColor QSGSoftwarePainterNode::m_fillColor
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode11m_fillColor',
        self._valueOf(value),
    )

  @m_contentsScale.SET
  def _setM_contentsScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGSoftwarePainterNode::m_contentsScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_contentsScale', value, int, float)
    #  writes the data member qreal QSGSoftwarePainterNode::m_contentsScale
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode15m_contentsScale', value,
    )

  @m_textureSize.SET
  def _setM_textureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGSoftwarePainterNode::m_textureSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_textureSize', value, QSize)
    #  writes the data member QSize QSGSoftwarePainterNode::m_textureSize
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode13m_textureSize',
        self._valueOf(value),
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwarePainterNode::m_dirtyGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyGeometry', value, bool)
    #  writes the data member bool QSGSoftwarePainterNode::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_22QSGSoftwarePainterNode15m_dirtyGeometry', value,
    )

  @overload(QQuickPaintedItem.RenderTarget)
  def setPreferredRenderTarget(
      self,
      target: QQuickPaintedItem.RenderTarget,
  ) -> None:
    """
    Calls Qt's 'void
    QSGSoftwarePainterNode::setPreferredRenderTarget(QQuickPaintedItem::
    RenderTarget target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html

    Parameters
    ----------

    target : QQuickPaintedItem.RenderTarget
      Passed on as its number.
    """
    #  void QSGSoftwarePainterNode::setPreferredRenderTarget(
    #      QQuickPaintedItem::RenderTarget target)
    ritual = (
        'ritual_ZN22QSGSoftwarePainterNode24setPreferredRenderTargetEN17QQu'
        'ickPaintedItem12RenderTargetE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSGSoftwarePainterNode24setPreferredRenderTargetE'
          'N17QQuickPaintedItem12RenderTargetE')
    self.uglySide.call(ritual, target.value)

  @overload(QSize)
  def setSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setSize(const QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGSoftwarePainterNode::setSize(const QSize &size)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode7setSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode7setSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload()
  @overload(QRect)
  def setDirty(self, dirtyRect: Optional[QRect] = None) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setDirty(const QRect
    &dirtyRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setDirty

    Parameters
    ----------

    dirtyRect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.
    """
    #  void QSGSoftwarePainterNode::setDirty(const QRect &dirtyRect)
    if dirtyRect is None:
      from ..QtCore import QRect
      dirtyRect = QRect()
    ritual = 'ritual_ZN22QSGSoftwarePainterNode8setDirtyERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode8setDirtyERK5QRect'
    self.uglySide.call(ritual, self._valueOf(dirtyRect))

  @overload(bool)
  def setOpaquePainting(self, opaque: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setOpaquePainting(bool opaque)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setOpaquePainting

    Parameters
    ----------

    opaque : bool
      Passed on as it is.
    """
    #  void QSGSoftwarePainterNode::setOpaquePainting(bool opaque)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode17setOpaquePaintingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode17setOpaquePaintingEb'
    self.uglySide.call(ritual, opaque)

  @overload(bool)
  def setLinearFiltering(self, linearFiltering: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setLinearFiltering(bool
    linearFiltering)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setLinearFiltering

    Parameters
    ----------

    linearFiltering : bool
      Passed on as it is.
    """
    #  void QSGSoftwarePainterNode::setLinearFiltering(bool linearFiltering)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode18setLinearFilteringEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode18setLinearFilteringEb'
    self.uglySide.call(ritual, linearFiltering)

  @overload(bool)
  def setMipmapping(self, mipmapping: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setMipmapping(bool mipmapping)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setMipmapping

    Parameters
    ----------

    mipmapping : bool
      Passed on as it is.
    """
    #  void QSGSoftwarePainterNode::setMipmapping(bool mipmapping)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode13setMipmappingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode13setMipmappingEb'
    self.uglySide.call(ritual, mipmapping)

  @overload(bool)
  def setSmoothPainting(self, s: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setSmoothPainting(bool s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setSmoothPainting

    Parameters
    ----------

    s : bool
      Passed on as it is.
    """
    #  void QSGSoftwarePainterNode::setSmoothPainting(bool s)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode17setSmoothPaintingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode17setSmoothPaintingEb'
    self.uglySide.call(ritual, s)

  @overload(QColor)
  def setFillColor(self, c: QColor) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setFillColor(const QColor &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setFillColor

    Parameters
    ----------

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGSoftwarePainterNode::setFillColor(const QColor &c)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode12setFillColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSGSoftwarePainterNode12setFillColorERK6QColor')
    self.uglySide.call(ritual, self._valueOf(c))

  @overload(float)
  def setContentsScale(self, s: float) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setContentsScale(qreal s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setContentsScale

    Parameters
    ----------

    s : float
      Passed on as it is.
    """
    #  void QSGSoftwarePainterNode::setContentsScale(qreal s)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode16setContentsScaleEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode16setContentsScaleEd'
    self.uglySide.call(ritual, s)

  @overload(bool)
  def setFastFBOResizing(self, dynamic: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setFastFBOResizing(bool
    dynamic)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setFastFBOResizing

    Parameters
    ----------

    dynamic : bool
      Passed on as it is.
    """
    #  void QSGSoftwarePainterNode::setFastFBOResizing(bool dynamic)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode18setFastFBOResizingEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QSGSoftwarePainterNode18setFastFBOResizingEb'
    self.uglySide.call(ritual, dynamic)

  @overload(QSize)
  def setTextureSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::setTextureSize(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#setTextureSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGSoftwarePainterNode::setTextureSize(const QSize &size)
    ritual = 'ritual_ZN22QSGSoftwarePainterNode14setTextureSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QSGSoftwarePainterNode14setTextureSizeERK5QSize')
    self.uglySide.call(ritual, self._valueOf(size))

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
    Qt's 'QSGSoftwarePainterNode::QSGSoftwarePainterNode(QQuickPaintedItem
    *item)': leans on 'vtable for QSGSoftwarePixmapTexture', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwarePainterNode.__init__' has no cute function yet. Qt's "
        "'QSGSoftwarePainterNode::QSGSoftwarePainterNode(QQuickPaintedItem "
        "*item)': leans on 'vtable for QSGSoftwarePixmapTexture', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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
    Calls Qt's 'void QSGSoftwarePainterNode::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#update
    """
    #  void QSGSoftwarePainterNode::update()
    self.uglySide.call('ritual_ZN22QSGSoftwarePainterNode6updateEv')

  @overload(QPainter)
  @overload(NoneType)
  def paint(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::paint(QPainter *painter)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwarePainterNode::paint(QPainter *painter)
    self.uglySide.call(
        'ritual_ZN22QSGSoftwarePainterNode5paintEP8QPainter',
        self._addressOf(painter),
    )

  @overload()
  def paint(self) -> None:
    """
    Calls Qt's 'void QSGSoftwarePainterNode::paint()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarepainternode.html#paint
    """
    #  void QSGSoftwarePainterNode::paint()
    self.uglySide.call('ritual_ZN22QSGSoftwarePainterNode5paintEv')
