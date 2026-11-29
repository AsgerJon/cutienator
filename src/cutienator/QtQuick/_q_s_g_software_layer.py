"""
QSGSoftwareLayer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarelayer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGSoftwareLayer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGLayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRectF, QSize
  from ..QtGui import QImage, QPixmap
  from . import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareLayer(QSGLayer):
  """
  The cute side of Qt's QSGSoftwareLayer: a plain Python object standing in
  front of one C++ QSGSoftwareLayer.

  It is built on the cute 'QSGLayer', as Qt's QSGSoftwareLayer is built on
  Qt's QSGLayer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwareLayer that has a ritual and that Python
  can call so far, 22 names in all: 'metaObject', 'pixmap', 'comparisonKey',
  'textureSize', 'hasAlphaChannel', 'hasMipmaps', 'updateTexture', 'setItem',
  'setRect', 'setSize', 'scheduleUpdate', 'toImage', 'setLive',
  'setRecursive', 'setFormat', 'setHasMipmaps', 'setDevicePixelRatio',
  'setMirrorHorizontal', 'setMirrorVertical', 'setSamples',
  'markDirtyTexture', 'invalidated'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QSGSoftwareLayer that Python can read are attributes, 13 in all:
  'm_item', 'm_context', 'm_renderer', 'm_rect', 'm_size', 'm_pixmap',
  'm_device_pixel_ratio', 'm_mirrorHorizontal', 'm_mirrorVertical', 'm_live',
  'm_grab', 'm_recursive', 'm_dirtyTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGSoftwareLayer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSGSoftwareLayer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGSoftwareLayer::~QSGSoftwareLayer()': the destructor: Python
    never removes a C++ QSGSoftwareLayer.

  What has no ritual
  ------------------

  5 of the 30 functions Qt declares: 2 not a gap; 2 leans on
  'QSGSoftwareLayer; 1 leans on 'QSGSoftwarePixmapRenderer.

  What to expect
  --------------

  - The C++ QSGSoftwareLayer is created at the first use, not by
    'QSGSoftwareLayer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwareLayer.
  - Qt tells when it has removed the C++ QSGSoftwareLayer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGSoftwareLayer that has no cute function yet,
    '__init__', 'grab', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwareLayer'

  #  A C++ QSGSoftwareLayer Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGSoftwareLayer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareLayer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_context = Field()
  m_renderer = Field()
  m_rect = Field()
  m_size = Field()
  m_pixmap = Field()
  m_device_pixel_ratio = Field()
  m_mirrorHorizontal = Field()
  m_mirrorVertical = Field()
  m_live = Field()
  m_grab = Field()
  m_recursive = Field()
  m_dirtyTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode * QSGSoftwareLayer::m_item'.
    """
    #  reads the data member QSGNode * QSGSoftwareLayer::m_item
    address = self.uglySide.call('ritual_get_16QSGSoftwareLayer6m_item')
    from . import QSGNode
    return QSGNode._cuteAt(address)

  @m_context.GET
  def _getM_context(self) -> Optional[QSGRenderContext]:
    """
    Reads Qt's data member 'QSGRenderContext * QSGSoftwareLayer::m_context'.
    """
    #  reads the data member QSGRenderContext * QSGSoftwareLayer::m_context
    address = self.uglySide.call('ritual_get_16QSGSoftwareLayer9m_context')
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[QSGSoftwarePixmapRenderer]:
    """
    Reads Qt's data member 'QSGSoftwarePixmapRenderer *
    QSGSoftwareLayer::m_renderer'.
    """
    #  reads the data member QSGSoftwarePixmapRenderer *
    #      QSGSoftwareLayer::m_renderer
    address = self.uglySide.call('ritual_get_16QSGSoftwareLayer10m_renderer')
    from . import QSGSoftwarePixmapRenderer
    return QSGSoftwarePixmapRenderer._cuteAt(address)

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGSoftwareLayer::m_rect' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGSoftwareLayer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QSGSoftwareLayer::m_rect
    address = self.uglySide.call('ritual_get_16QSGSoftwareLayer6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGSoftwareLayer::m_size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGSoftwareLayer. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QSGSoftwareLayer::m_size
    address = self.uglySide.call('ritual_get_16QSGSoftwareLayer6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_pixmap.GET
  def _getM_pixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QSGSoftwareLayer::m_pixmap' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGSoftwareLayer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPixmap QSGSoftwareLayer::m_pixmap
    address = self.uglySide.call('ritual_get_16QSGSoftwareLayer8m_pixmap')
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_device_pixel_ratio.GET
  def _getM_device_pixel_ratio(self) -> float:
    """
    Reads Qt's data member 'qreal QSGSoftwareLayer::m_device_pixel_ratio'.
    """
    #  reads the data member qreal QSGSoftwareLayer::m_device_pixel_ratio
    return self.uglySide.call(
        'ritual_get_16QSGSoftwareLayer20m_device_pixel_ratio',
    )

  @m_mirrorHorizontal.GET
  def _getM_mirrorHorizontal(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareLayer::m_mirrorHorizontal'.
    """
    #  reads the data member bool QSGSoftwareLayer::m_mirrorHorizontal
    return self.uglySide.call(
        'ritual_get_16QSGSoftwareLayer18m_mirrorHorizontal',
    )

  @m_mirrorVertical.GET
  def _getM_mirrorVertical(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareLayer::m_mirrorVertical'.
    """
    #  reads the data member bool QSGSoftwareLayer::m_mirrorVertical
    return self.uglySide.call(
        'ritual_get_16QSGSoftwareLayer16m_mirrorVertical',
    )

  @m_live.GET
  def _getM_live(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareLayer::m_live'.
    """
    #  reads the data member bool QSGSoftwareLayer::m_live
    return self.uglySide.call('ritual_get_16QSGSoftwareLayer6m_live')

  @m_grab.GET
  def _getM_grab(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareLayer::m_grab'.
    """
    #  reads the data member bool QSGSoftwareLayer::m_grab
    return self.uglySide.call('ritual_get_16QSGSoftwareLayer6m_grab')

  @m_recursive.GET
  def _getM_recursive(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareLayer::m_recursive'.
    """
    #  reads the data member bool QSGSoftwareLayer::m_recursive
    return self.uglySide.call('ritual_get_16QSGSoftwareLayer11m_recursive')

  @m_dirtyTexture.GET
  def _getM_dirtyTexture(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareLayer::m_dirtyTexture'.
    """
    #  reads the data member bool QSGSoftwareLayer::m_dirtyTexture
    return self.uglySide.call(
        'ritual_get_16QSGSoftwareLayer14m_dirtyTexture',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGSoftwareLayer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGSoftwareLayer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QSGSoftwareLayer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def pixmap(self) -> QPixmap:
    """
    Calls Qt's 'const QPixmap &QSGSoftwareLayer::pixmap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#pixmap

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  const QPixmap &QSGSoftwareLayer::pixmap() const
    address = self.uglySide.call('ritual_ZNK16QSGSoftwareLayer6pixmapEv')
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  def comparisonKey(self) -> int:
    """
    Calls Qt's 'qint64 QSGSoftwareLayer::comparisonKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#comparisonKey
    """
    #  qint64 QSGSoftwareLayer::comparisonKey() const
    ritual = 'ritual_ZNK16QSGSoftwareLayer13comparisonKeyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGSoftwareLayer13comparisonKeyEv'
    return self.uglySide.call(ritual)

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSGSoftwareLayer::textureSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGSoftwareLayer::textureSize() const
    ritual = 'ritual_ZNK16QSGSoftwareLayer11textureSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGSoftwareLayer11textureSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def hasAlphaChannel(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareLayer::hasAlphaChannel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#hasAlphaChannel
    """
    #  bool QSGSoftwareLayer::hasAlphaChannel() const
    ritual = 'ritual_ZNK16QSGSoftwareLayer15hasAlphaChannelEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGSoftwareLayer15hasAlphaChannelEv'
    return self.uglySide.call(ritual)

  def hasMipmaps(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareLayer::hasMipmaps() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#hasMipmaps
    """
    #  bool QSGSoftwareLayer::hasMipmaps() const
    ritual = 'ritual_ZNK16QSGSoftwareLayer10hasMipmapsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGSoftwareLayer10hasMipmapsEv'
    return self.uglySide.call(ritual)

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QSGSoftwareLayer::toImage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QSGSoftwareLayer::toImage() const
    ritual = 'ritual_ZNK16QSGSoftwareLayer7toImageEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QSGSoftwareLayer7toImageEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode * QSGSoftwareLayer::m_item'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSGNode
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('m_item', value, QSGNode, NoneType)
    #  writes the data member QSGNode * QSGSoftwareLayer::m_item
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer6m_item',
        self._addressOf(value, 'QSGNode'),
    )

  @m_context.SET
  def _setM_context(self, value: QSGRenderContext) -> None:
    """
    Writes Qt's data member 'QSGRenderContext * QSGSoftwareLayer::m_context'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGRenderContext
    if not isinstance(value, (QSGRenderContext, NoneType)):
      raise TypeException('m_context', value, QSGRenderContext, NoneType)
    #  writes the data member QSGRenderContext * QSGSoftwareLayer::m_context
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer9m_context', self._addressOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: QSGSoftwarePixmapRenderer) -> None:
    """
    Writes Qt's data member 'QSGSoftwarePixmapRenderer *
    QSGSoftwareLayer::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGSoftwarePixmapRenderer
    if not isinstance(value, (QSGSoftwarePixmapRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, QSGSoftwarePixmapRenderer, NoneType)
    #  writes the data member QSGSoftwarePixmapRenderer *
    #      QSGSoftwareLayer::m_renderer
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer10m_renderer', self._addressOf(value),
    )

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGSoftwareLayer::m_rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF QSGSoftwareLayer::m_rect
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer6m_rect', self._valueOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGSoftwareLayer::m_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGSoftwareLayer::m_size
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer6m_size', self._valueOf(value),
    )

  @m_pixmap.SET
  def _setM_pixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QSGSoftwareLayer::m_pixmap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_pixmap', value, QPixmap)
    #  writes the data member QPixmap QSGSoftwareLayer::m_pixmap
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer8m_pixmap', self._valueOf(value),
    )

  @m_device_pixel_ratio.SET
  def _setM_device_pixel_ratio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGSoftwareLayer::m_device_pixel_ratio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_device_pixel_ratio', value, int, float)
    #  writes the data member qreal QSGSoftwareLayer::m_device_pixel_ratio
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer20m_device_pixel_ratio', value,
    )

  @m_mirrorHorizontal.SET
  def _setM_mirrorHorizontal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareLayer::m_mirrorHorizontal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrorHorizontal', value, bool)
    #  writes the data member bool QSGSoftwareLayer::m_mirrorHorizontal
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer18m_mirrorHorizontal', value,
    )

  @m_mirrorVertical.SET
  def _setM_mirrorVertical(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareLayer::m_mirrorVertical'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mirrorVertical', value, bool)
    #  writes the data member bool QSGSoftwareLayer::m_mirrorVertical
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer16m_mirrorVertical', value,
    )

  @m_live.SET
  def _setM_live(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareLayer::m_live'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_live', value, bool)
    #  writes the data member bool QSGSoftwareLayer::m_live
    self.uglySide.call('ritual_set_16QSGSoftwareLayer6m_live', value)

  @m_grab.SET
  def _setM_grab(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareLayer::m_grab'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_grab', value, bool)
    #  writes the data member bool QSGSoftwareLayer::m_grab
    self.uglySide.call('ritual_set_16QSGSoftwareLayer6m_grab', value)

  @m_recursive.SET
  def _setM_recursive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareLayer::m_recursive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recursive', value, bool)
    #  writes the data member bool QSGSoftwareLayer::m_recursive
    self.uglySide.call('ritual_set_16QSGSoftwareLayer11m_recursive', value)

  @m_dirtyTexture.SET
  def _setM_dirtyTexture(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareLayer::m_dirtyTexture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyTexture', value, bool)
    #  writes the data member bool QSGSoftwareLayer::m_dirtyTexture
    self.uglySide.call(
        'ritual_set_16QSGSoftwareLayer14m_dirtyTexture', value,
    )

  @overload(QSGNode)
  @overload(NoneType)
  def setItem(self, item: Optional[QSGNode]) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setItem(QSGNode *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setItem

    Parameters
    ----------

    item : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareLayer::setItem(QSGNode *item)
    ritual = 'ritual_ZN16QSGSoftwareLayer7setItemEP7QSGNode'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer7setItemEP7QSGNode'
    self.uglySide.call(ritual, self._addressOf(item, 'QSGNode'))

  @overload(QRectF)
  def setRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setRect(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGSoftwareLayer::setRect(const QRectF &rect)
    ritual = 'ritual_ZN16QSGSoftwareLayer7setRectERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer7setRectERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QSize)
  def setSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setSize(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGSoftwareLayer::setSize(const QSize &size)
    ritual = 'ritual_ZN16QSGSoftwareLayer7setSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer7setSizeERK5QSize'
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(bool)
  def setLive(self, live: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setLive(bool live)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setLive

    Parameters
    ----------

    live : bool
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setLive(bool live)
    ritual = 'ritual_ZN16QSGSoftwareLayer7setLiveEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer7setLiveEb'
    self.uglySide.call(ritual, live)

  @overload(bool)
  def setRecursive(self, recursive: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setRecursive(bool recursive)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setRecursive

    Parameters
    ----------

    recursive : bool
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setRecursive(bool recursive)
    ritual = 'ritual_ZN16QSGSoftwareLayer12setRecursiveEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer12setRecursiveEb'
    self.uglySide.call(ritual, recursive)

  @overload(QSGLayer.Format)
  def setFormat(self, a0: QSGLayer.Format) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setFormat(Format a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setFormat

    Parameters
    ----------

    a0 : QSGLayer.Format
      Passed on as its number.
    """
    #  void QSGSoftwareLayer::setFormat(Format a0)
    ritual = 'ritual_ZN16QSGSoftwareLayer9setFormatEN8QSGLayer6FormatE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer9setFormatEN8QSGLayer6FormatE'
    self.uglySide.call(ritual, a0.value)

  @overload(bool)
  def setHasMipmaps(self, a0: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setHasMipmaps(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setHasMipmaps

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setHasMipmaps(bool a0)
    ritual = 'ritual_ZN16QSGSoftwareLayer13setHasMipmapsEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer13setHasMipmapsEb'
    self.uglySide.call(ritual, a0)

  @overload(float)
  def setDevicePixelRatio(self, ratio: float) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setDevicePixelRatio(qreal ratio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setDevicePixelRatio

    Parameters
    ----------

    ratio : float
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setDevicePixelRatio(qreal ratio)
    ritual = 'ritual_ZN16QSGSoftwareLayer19setDevicePixelRatioEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer19setDevicePixelRatioEd'
    self.uglySide.call(ritual, ratio)

  @overload(bool)
  def setMirrorHorizontal(self, mirror: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setMirrorHorizontal(bool mirror)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setMirrorHorizontal

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setMirrorHorizontal(bool mirror)
    ritual = 'ritual_ZN16QSGSoftwareLayer19setMirrorHorizontalEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer19setMirrorHorizontalEb'
    self.uglySide.call(ritual, mirror)

  @overload(bool)
  def setMirrorVertical(self, mirror: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setMirrorVertical(bool mirror)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setMirrorVertical

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setMirrorVertical(bool mirror)
    ritual = 'ritual_ZN16QSGSoftwareLayer17setMirrorVerticalEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer17setMirrorVerticalEb'
    self.uglySide.call(ritual, mirror)

  @overload(int)
  def setSamples(self, a0: int) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::setSamples(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#setSamples

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QSGSoftwareLayer::setSamples(int a0)
    ritual = 'ritual_ZN16QSGSoftwareLayer10setSamplesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer10setSamplesEi'
    self.uglySide.call(ritual, a0)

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
    Qt's 'QSGSoftwareLayer::QSGSoftwareLayer(QSGRenderContext
    *renderContext)': leans on
    'QSGSoftwareLayer::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareLayer.__init__' has no cute function yet. Qt's "
        "'QSGSoftwareLayer::QSGSoftwareLayer(QSGRenderContext "
        "*renderContext)': leans on "
        "'QSGSoftwareLayer::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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
    Calls Qt's 'bool QSGSoftwareLayer::updateTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#updateTexture
    """
    #  bool QSGSoftwareLayer::updateTexture()
    return self.uglySide.call('ritual_ZN16QSGSoftwareLayer13updateTextureEv')

  def scheduleUpdate(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::scheduleUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#scheduleUpdate
    """
    #  void QSGSoftwareLayer::scheduleUpdate()
    ritual = 'ritual_ZN16QSGSoftwareLayer14scheduleUpdateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer14scheduleUpdateEv'
    self.uglySide.call(ritual)

  def markDirtyTexture(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::markDirtyTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarelayer.html#markDirtyTexture
    """
    #  void QSGSoftwareLayer::markDirtyTexture()
    ritual = 'ritual_ZN16QSGSoftwareLayer16markDirtyTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer16markDirtyTextureEv'
    self.uglySide.call(ritual)

  def invalidated(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareLayer::invalidated()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgsoftwarelayer.html#invalidated
    """
    #  void QSGSoftwareLayer::invalidated()
    ritual = 'ritual_ZN16QSGSoftwareLayer11invalidatedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QSGSoftwareLayer11invalidatedEv'
    self.uglySide.call(ritual)

  @staticmethod
  def grab(*__, **_) -> Never:
    """
    Qt's 'void QSGSoftwareLayer::grab()': leans on
    'QSGSoftwarePixmapRenderer::render(QPaintDevice*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareLayer.grab' has no cute function yet. Qt's 'void "
        "QSGSoftwareLayer::grab()': leans on "
        "'QSGSoftwarePixmapRenderer::render(QPaintDevice*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
