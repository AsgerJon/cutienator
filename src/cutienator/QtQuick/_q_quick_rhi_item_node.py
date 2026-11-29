"""
QQuickRhiItemNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickrhiitem_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickRhiItemNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGSimpleTextureNode, QSGTextureProvider

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QRhiCommandBuffer
  from . import QQuickRhiItemRenderer, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickRhiItemRenderer = WAIT['QQuickRhiItemRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRhiItemNode(QSGTextureProvider, QSGSimpleTextureNode):
  """
  The cute side of Qt's QQuickRhiItemNode: a plain Python object standing in
  front of one C++ QQuickRhiItemNode.

  It is built on the cute 'QSGTextureProvider', as Qt's QQuickRhiItemNode is
  built on Qt's QSGTextureProvider, and has everything that class has. It is
  built on the cute 'QSGSimpleTextureNode' as well, as Qt's QQuickRhiItemNode
  is built on Qt's QSGSimpleTextureNode too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QQuickRhiItemNode that has a ritual and that Python
  can call so far, 11 names in all: 'metaObject', 'texture', 'sync',
  'queryCommandBuffer', 'resetColorBufferObjects',
  'resetRenderTargetObjects', 'isValid', 'scheduleUpdate', 'hasRenderer',
  'setRenderer', 'render'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickRhiItemNode that Python can read are attributes, 8 in all: 'm_item',
  'm_window', 'm_pixelSize', 'm_dpr', 'm_rhi', 'm_renderPending',
  'm_colorTexture', 'm_resolveTexture'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickRhiItemNode::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickRhiItemNode::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickRhiItemNode.

  What to expect
  --------------

  - The C++ QQuickRhiItemNode is created at the first use, not by
    'QQuickRhiItemNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRhiItemNode.
  - Qt tells when it has removed the C++ QQuickRhiItemNode. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickRhiItemNode that has no cute function yet,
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
  __qt_class__ = 'QQuickRhiItemNode'

  #  Qt's QQuickRhiItemNode is built on more than one class. The part of a
  #  C++ QQuickRhiItemNode that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QSGSimpleTextureNode':
          'ritual_cast_QQuickRhiItemNode_QSGSimpleTextureNode',
  }

  #  A C++ QQuickRhiItemNode Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRhiItemNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRhiItemNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_window = Field()
  m_pixelSize = Field()
  m_dpr = Field()
  m_rhi = Field()
  m_renderPending = Field()
  m_colorTexture = Field()
  m_resolveTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickRhiItem]:
    """
    Reads Qt's data member 'QQuickRhiItem * QQuickRhiItemNode::m_item'.
    """
    #  reads the data member QQuickRhiItem * QQuickRhiItemNode::m_item
    address = self.uglySide.call('ritual_get_17QQuickRhiItemNode6m_item')
    from . import QQuickRhiItem
    return QQuickRhiItem._cuteAt(address)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * QQuickRhiItemNode::m_window'.
    """
    #  reads the data member QQuickWindow * QQuickRhiItemNode::m_window
    address = self.uglySide.call('ritual_get_17QQuickRhiItemNode8m_window')
    from . import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_pixelSize.GET
  def _getM_pixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickRhiItemNode::m_pixelSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickRhiItemNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QQuickRhiItemNode::m_pixelSize
    address = self.uglySide.call(
        'ritual_get_17QQuickRhiItemNode11m_pixelSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_dpr.GET
  def _getM_dpr(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickRhiItemNode::m_dpr'.
    """
    #  reads the data member qreal QQuickRhiItemNode::m_dpr
    return self.uglySide.call('ritual_get_17QQuickRhiItemNode5m_dpr')

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QQuickRhiItemNode::m_rhi'.
    """
    #  reads the data member QRhi * QQuickRhiItemNode::m_rhi
    address = self.uglySide.call('ritual_get_17QQuickRhiItemNode5m_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_renderPending.GET
  def _getM_renderPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickRhiItemNode::m_renderPending'.
    """
    #  reads the data member bool QQuickRhiItemNode::m_renderPending
    return self.uglySide.call(
        'ritual_get_17QQuickRhiItemNode15m_renderPending',
    )

  @m_colorTexture.GET
  def _getM_colorTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QQuickRhiItemNode::m_colorTexture'.
    """
    #  reads the data member QRhiTexture * QQuickRhiItemNode::m_colorTexture
    address = self.uglySide.call(
        'ritual_get_17QQuickRhiItemNode14m_colorTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_resolveTexture.GET
  def _getM_resolveTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuickRhiItemNode::m_resolveTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuickRhiItemNode::m_resolveTexture
    address = self.uglySide.call(
        'ritual_get_17QQuickRhiItemNode16m_resolveTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickRhiItemNode::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickRhiItemNode::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickRhiItemNode10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def texture(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QQuickRhiItemNode::texture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#texture

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QQuickRhiItemNode::texture() const
    ritual = 'ritual_ZNK17QQuickRhiItemNode7textureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickRhiItemNode7textureEv'
    address = self.uglySide.call(ritual)
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickRhiItemNode::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#isValid
    """
    #  bool QQuickRhiItemNode::isValid() const
    return self.uglySide.call('ritual_ZNK17QQuickRhiItemNode7isValidEv')

  def hasRenderer(self) -> bool:
    """
    Calls Qt's 'bool QQuickRhiItemNode::hasRenderer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#hasRenderer
    """
    #  bool QQuickRhiItemNode::hasRenderer() const
    return self.uglySide.call('ritual_ZNK17QQuickRhiItemNode11hasRendererEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QQuickRhiItem) -> None:
    """
    Writes Qt's data member 'QQuickRhiItem * QQuickRhiItemNode::m_item'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickRhiItem
    if not isinstance(value, (QQuickRhiItem, NoneType)):
      raise TypeException('m_item', value, QQuickRhiItem, NoneType)
    #  writes the data member QQuickRhiItem * QQuickRhiItemNode::m_item
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode6m_item', self._addressOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * QQuickRhiItemNode::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * QQuickRhiItemNode::m_window
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode8m_window', self._addressOf(value),
    )

  @m_pixelSize.SET
  def _setM_pixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickRhiItemNode::m_pixelSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_pixelSize', value, QSize)
    #  writes the data member QSize QQuickRhiItemNode::m_pixelSize
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode11m_pixelSize', self._valueOf(value),
    )

  @m_dpr.SET
  def _setM_dpr(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickRhiItemNode::m_dpr'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dpr', value, int, float)
    #  writes the data member qreal QQuickRhiItemNode::m_dpr
    self.uglySide.call('ritual_set_17QQuickRhiItemNode5m_dpr', value)

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QQuickRhiItemNode::m_rhi'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QQuickRhiItemNode::m_rhi
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode5m_rhi', self._addressOf(value),
    )

  @m_renderPending.SET
  def _setM_renderPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickRhiItemNode::m_renderPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderPending', value, bool)
    #  writes the data member bool QQuickRhiItemNode::m_renderPending
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode15m_renderPending', value,
    )

  @m_colorTexture.SET
  def _setM_colorTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuickRhiItemNode::m_colorTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_colorTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QQuickRhiItemNode::m_colorTexture
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode14m_colorTexture',
        self._addressOf(value),
    )

  @m_resolveTexture.SET
  def _setM_resolveTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuickRhiItemNode::m_resolveTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_resolveTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuickRhiItemNode::m_resolveTexture
    self.uglySide.call(
        'ritual_set_17QQuickRhiItemNode16m_resolveTexture',
        self._addressOf(value),
    )

  @overload(QQuickRhiItemRenderer)
  @overload(NoneType)
  def setRenderer(self, r: Optional[QQuickRhiItemRenderer]) -> None:
    """
    Calls Qt's 'void QQuickRhiItemNode::setRenderer(QQuickRhiItemRenderer
    *r)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#setRenderer

    Parameters
    ----------

    r : Optional[QQuickRhiItemRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickRhiItemNode::setRenderer(QQuickRhiItemRenderer *r)
    self.uglySide.call(
        'ritual_ZN17QQuickRhiItemNode11setRendererEP21QQuickRhiItemRenderer',
        self._addressOf(r),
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
    Qt's 'QQuickRhiItemNode::QQuickRhiItemNode(QQuickRhiItem *item)': leans
    on 'QQuickRhiItemNode::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickRhiItemNode.__init__' has no cute function yet. Qt's "
        "'QQuickRhiItemNode::QQuickRhiItemNode(QQuickRhiItem *item)': leans "
        "on 'QQuickRhiItemNode::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def sync(self) -> None:
    """
    Calls Qt's 'void QQuickRhiItemNode::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#sync
    """
    #  void QQuickRhiItemNode::sync()
    self.uglySide.call('ritual_ZN17QQuickRhiItemNode4syncEv')

  def queryCommandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Calls Qt's 'QRhiCommandBuffer *QQuickRhiItemNode::queryCommandBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemnode.html#queryCommandBuffer

    Returns
    -------

    Optional[QRhiCommandBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiCommandBuffer *QQuickRhiItemNode::queryCommandBuffer()
    address = self.uglySide.call(
        'ritual_ZN17QQuickRhiItemNode18queryCommandBufferEv',
    )
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  def resetColorBufferObjects(self) -> None:
    """
    Calls Qt's 'void QQuickRhiItemNode::resetColorBufferObjects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemnode.html#resetColorBufferObjects
    """
    #  void QQuickRhiItemNode::resetColorBufferObjects()
    self.uglySide.call(
        'ritual_ZN17QQuickRhiItemNode23resetColorBufferObjectsEv',
    )

  def resetRenderTargetObjects(self) -> None:
    """
    Calls Qt's 'void QQuickRhiItemNode::resetRenderTargetObjects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemnode.html#resetRenderTargetObjects
    """
    #  void QQuickRhiItemNode::resetRenderTargetObjects()
    self.uglySide.call(
        'ritual_ZN17QQuickRhiItemNode24resetRenderTargetObjectsEv',
    )

  def scheduleUpdate(self) -> None:
    """
    Calls Qt's 'void QQuickRhiItemNode::scheduleUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrhiitemnode.html#scheduleUpdate
    """
    #  void QQuickRhiItemNode::scheduleUpdate()
    self.uglySide.call('ritual_ZN17QQuickRhiItemNode14scheduleUpdateEv')

  def render(self) -> None:
    """
    Calls Qt's 'void QQuickRhiItemNode::render()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrhiitemnode.html#render
    """
    #  void QQuickRhiItemNode::render()
    self.uglySide.call('ritual_ZN17QQuickRhiItemNode6renderEv')
