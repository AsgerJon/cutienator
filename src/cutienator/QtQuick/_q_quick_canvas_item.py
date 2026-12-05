"""
QQuickCanvasItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickcanvasitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickCanvasItem to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject, QRect, QRectF, QSize, QSizeF
  from ..QtCore import QUrl
  from ..QtGui import QImage
  from ..QtQml import QJSValue, QQmlV4Function
  from . import QQuickCanvasContext, QSGNode, QSGTextureProvider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QQmlV4Function = WAIT['QQmlV4Function']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']
  QSize = WAIT['QSize']
  QSizeF = WAIT['QSizeF']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickCanvasItem(QQuickItem):
  """
  The cute side of Qt's QQuickCanvasItem: a plain Python object standing in
  front of one C++ QQuickCanvasItem.

  It is built on the cute 'QQuickItem', as Qt's QQuickCanvasItem is built on
  Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickCanvasItem that has a ritual and that Python
  can call so far, 50 names in all: 'metaObject', 'isAvailable',
  'contextType', 'context', 'canvasSize', 'tileSize', 'canvasWindow',
  'renderTarget', 'renderStrategy', 'rawContext', 'toImage', 'getContext',
  'requestAnimationFrame', 'cancelRequestAnimationFrame', 'requestPaint',
  'markDirty', 'save', 'toDataURL', 'isTextureProvider', 'textureProvider',
  'paint', 'painted', 'availableChanged', 'contextTypeChanged',
  'contextChanged', 'canvasSizeChanged', 'tileSizeChanged',
  'canvasWindowChanged', 'renderTargetChanged', 'renderStrategyChanged',
  'imageLoaded', 'loadImage', 'unloadImage', 'isImageLoaded',
  'isImageLoading', 'isImageError', 'sceneGraphInitialized',
  'checkAnimationCallbacks', 'invalidateSceneGraph', 'schedulePolish',
  'componentComplete', 'itemChange', 'updatePolish', 'updatePaintNode',
  'geometryChange', 'releaseResources', 'event', 'd_func', 'delayedCreate',
  'tiledRect'. None can be made from Python: one comes out of a function of
  another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickCanvasItem::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickCanvasItem::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickCanvasItem::~QQuickCanvasItem()': the destructor: Python
    never removes a C++ QQuickCanvasItem.
  - Qt's 'QQmlRefPointer<QQuickCanvasPixmap>
    QQuickCanvasItem::loadedPixmap(const QUrl &url, QSizeF sourceSize)':
    gives a type Python has no way to take yet.
  - Qt's 'const QQuickCanvasItemPrivate *QQuickCanvasItem::d_func() const':
    takes in Python what 'QQuickCanvasItemPrivate
    *QQuickCanvasItem::d_func()' takes.

  What has no ritual
  ------------------

  13 of the 68 functions Qt declares: 10 leans on 'QQuickCanvasItem; 2 not a
  gap; 1 Qt's library has no name for it, and its code in Qt's source does
  not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickCanvasItem is created at the first use, not by
    'QQuickCanvasItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickCanvasItem.
  - Qt tells when it has removed the C++ QQuickCanvasItem. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickCanvasItem that has no cute function yet,
    '__init__', 'createContext', 'initializeContext', 'isPaintConnected',
    'loadedPixmap', 'setCanvasSize', 'setCanvasWindow', 'setContextType',
    'setRenderStrategy', 'setRenderTarget', 'setTileSize', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickCanvasItem, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class RenderStrategy(CuteNum):
    """
    The enum 'QQuickCanvasItem::RenderStrategy' of Qt, with the 3 names Qt
    gives in it.
    """

    Immediate = Kee[int](0)
    Threaded = Kee[int](1)
    Cooperative = Kee[int](2)

  class RenderTarget(CuteNum):
    """
    The enum 'QQuickCanvasItem::RenderTarget' of Qt, with the 2 names Qt
    gives in it.
    """

    Image = Kee[int](0)
    FramebufferObject = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRectF, QSize)
  def tiledRect(window: QRectF, tileSize: QSize) -> QRect:
    """
    Calls Qt's 'QRect QQuickCanvasItem::tiledRect(const QRectF &window, const
    QSize &tileSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#tiledRect

    Parameters
    ----------

    window : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    tileSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QQuickCanvasItem::tiledRect(const QRectF &window, const QSize
    #      &tileSize)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickCanvasItem9tiledRectERK6QRectFRK5QSize',
        CuteMixin._valueOf(window), CuteMixin._valueOf(tileSize),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickCanvasItem'
  #  The signals Qt declares in QQuickCanvasItem, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'paint', 'painted', 'availableChanged', 'contextTypeChanged',
      'contextChanged', 'canvasSizeChanged', 'tileSizeChanged',
      'canvasWindowChanged', 'renderTargetChanged', 'renderStrategyChanged',
      'imageLoaded',
  )

  #  A C++ QQuickCanvasItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickCanvasItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickCanvasItem::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickCanvasItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isAvailable(self) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::isAvailable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#isAvailable
    """
    #  bool QQuickCanvasItem::isAvailable() const
    return self.uglySide.call('ritual_ZNK16QQuickCanvasItem11isAvailableEv')

  def contextType(self) -> str:
    """
    Calls Qt's 'QString QQuickCanvasItem::contextType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#contextType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickCanvasItem::contextType() const
    return self.uglySide.call('ritual_ZNK16QQuickCanvasItem11contextTypeEv')

  def context(self) -> QJSValue:
    """
    Calls Qt's 'QJSValue QQuickCanvasItem::context() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#context

    Returns
    -------

    QJSValue
      A new cute QJSValue around the copy Qt gave back. Python owns it.
    """
    #  QJSValue QQuickCanvasItem::context() const
    address = self.uglySide.call('ritual_ZNK16QQuickCanvasItem7contextEv')
    from ..QtQml import QJSValue
    return QJSValue._cuteOwning(address)

  def canvasSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QQuickCanvasItem::canvasSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#canvasSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QQuickCanvasItem::canvasSize() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem10canvasSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def tileSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuickCanvasItem::tileSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#tileSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuickCanvasItem::tileSize() const
    address = self.uglySide.call('ritual_ZNK16QQuickCanvasItem8tileSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def canvasWindow(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickCanvasItem::canvasWindow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#canvasWindow

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickCanvasItem::canvasWindow() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem12canvasWindowEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def renderTarget(self) -> RenderTarget:
    """
    Calls Qt's 'RenderTarget QQuickCanvasItem::renderTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#renderTarget

    Returns
    -------

    RenderTarget
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderTarget(number)'
      gives.
    """
    #  RenderTarget QQuickCanvasItem::renderTarget() const
    return QQuickCanvasItem.RenderTarget(self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem12renderTargetEv',
    ))

  def renderStrategy(self) -> RenderStrategy:
    """
    Calls Qt's 'RenderStrategy QQuickCanvasItem::renderStrategy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#renderStrategy

    Returns
    -------

    RenderStrategy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RenderStrategy(number)'
      gives.
    """
    #  RenderStrategy QQuickCanvasItem::renderStrategy() const
    return QQuickCanvasItem.RenderStrategy(self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem14renderStrategyEv',
    ))

  def rawContext(self) -> Optional[QQuickCanvasContext]:
    """
    Calls Qt's 'QQuickCanvasContext *QQuickCanvasItem::rawContext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#rawContext

    Returns
    -------

    Optional[QQuickCanvasContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickCanvasContext *QQuickCanvasItem::rawContext() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem10rawContextEv',
    )
    from . import QQuickCanvasContext
    return QQuickCanvasContext._cuteAt(address)

  @overload()
  @overload(QRectF)
  def toImage(self, rect: Optional[QRectF] = None) -> QImage:
    """
    Calls Qt's 'QImage QQuickCanvasItem::toImage(const QRectF &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#toImage

    Parameters
    ----------

    rect : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QQuickCanvasItem::toImage(const QRectF &rect) const
    if rect is None:
      from ..QtCore import QRectF
      rect = QRectF()
    address = self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem7toImageERK6QRectF',
        self._valueOf(rect),
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(str)
  @overload(str, QSizeF)
  def save(self, filename: str, imageSize: Optional[QSizeF] = None) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::save(const QString &filename, const
    QSizeF &imageSize) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#save

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    imageSize : Optional[QSizeF]
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own. May be left out, as in Qt: a new 'QSizeF()' is then passed on.
    """
    #  bool QQuickCanvasItem::save(const QString &filename, const QSizeF
    #      &imageSize) const
    if imageSize is None:
      from ..QtCore import QSizeF
      imageSize = QSizeF()
    return self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem4saveERK7QStringRK6QSizeF',
        filename, self._valueOf(imageSize),
    )

  @overload(str)
  def toDataURL(self, type: str) -> str:
    """
    Calls Qt's 'QString QQuickCanvasItem::toDataURL(const QString &type)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#toDataURL

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickCanvasItem::toDataURL(const QString &type) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem9toDataURLERK7QString', type,
    )

  def isTextureProvider(self) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::isTextureProvider() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#isTextureProvider
    """
    #  bool QQuickCanvasItem::isTextureProvider() const
    ritual = 'ritual_ZNK16QQuickCanvasItem17isTextureProviderEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickCanvasItem17isTextureProviderEv'
    return self.uglySide.call(ritual)

  def textureProvider(self) -> Optional[QSGTextureProvider]:
    """
    Calls Qt's 'QSGTextureProvider *QQuickCanvasItem::textureProvider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#textureProvider

    Returns
    -------

    Optional[QSGTextureProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTextureProvider *QQuickCanvasItem::textureProvider() const
    ritual = 'ritual_ZNK16QQuickCanvasItem15textureProviderEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QQuickCanvasItem15textureProviderEv'
    address = self.uglySide.call(ritual)
    from . import QSGTextureProvider
    return QSGTextureProvider._cuteAt(address)

  @overload(QUrl)
  def isImageLoaded(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::isImageLoaded(const QUrl &url) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#isImageLoaded

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQuickCanvasItem::isImageLoaded(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem13isImageLoadedERK4QUrl',
        self._valueOf(url),
    )

  @overload(QUrl)
  def isImageLoading(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::isImageLoading(const QUrl &url)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#isImageLoading

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQuickCanvasItem::isImageLoading(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem14isImageLoadingERK4QUrl',
        self._valueOf(url),
    )

  @overload(QUrl)
  def isImageError(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::isImageError(const QUrl &url) const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#isImageError

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQuickCanvasItem::isImageError(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK16QQuickCanvasItem12isImageErrorERK4QUrl',
        self._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Qt's 'QQuickCanvasItem::QQuickCanvasItem(QQuickItem *parent)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: no matching constructor for initialization of
    'QQuickItem'.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.__init__' has no cute function yet. Qt's "
        "'QQuickCanvasItem::QQuickCanvasItem(QQuickItem *parent)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: no matching constructor for "
        "initialization of 'QQuickItem'.")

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

  @overload(QQmlV4Function)
  @overload(NoneType)
  def getContext(self, args: Optional[QQmlV4Function]) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::getContext(QQmlV4FunctionPtr args)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#getContext

    Parameters
    ----------

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickCanvasItem::getContext(QQmlV4FunctionPtr args)
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem10getContextEP14QQmlV4Function',
        self._addressOf(args),
    )

  @overload(QQmlV4Function)
  @overload(NoneType)
  def requestAnimationFrame(self, args: Optional[QQmlV4Function]) -> None:
    """
    Calls Qt's 'void
    QQuickCanvasItem::requestAnimationFrame(QQmlV4FunctionPtr args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#requestAnimationFrame

    Parameters
    ----------

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickCanvasItem::requestAnimationFrame(QQmlV4FunctionPtr args)
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem21requestAnimationFrameEP14QQmlV4Functi'
        'on',
        self._addressOf(args),
    )

  @overload(QQmlV4Function)
  @overload(NoneType)
  def cancelRequestAnimationFrame(
      self,
      args: Optional[QQmlV4Function],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickCanvasItem::cancelRequestAnimationFrame(QQmlV4FunctionPtr args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#cancelRequestAnimationFrame

    Parameters
    ----------

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickCanvasItem::cancelRequestAnimationFrame(QQmlV4FunctionPtr
    #      args)
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem27cancelRequestAnimationFrameEP14QQmlV4'
        'Function',
        self._addressOf(args),
    )

  def requestPaint(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::requestPaint()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#requestPaint
    """
    #  void QQuickCanvasItem::requestPaint()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem12requestPaintEv')

  @overload()
  @overload(QRectF)
  def markDirty(self, dirtyRect: Optional[QRectF] = None) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::markDirty(const QRectF &dirtyRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#markDirty

    Parameters
    ----------

    dirtyRect : Optional[QRectF]
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own. May be left out, as in Qt: a new 'QRectF()' is then passed on.
    """
    #  void QQuickCanvasItem::markDirty(const QRectF &dirtyRect)
    if dirtyRect is None:
      from ..QtCore import QRectF
      dirtyRect = QRectF()
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem9markDirtyERK6QRectF',
        self._valueOf(dirtyRect),
    )

  @overload(QRect)
  def paint(self, region: QRect) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::paint(const QRect &region)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#paint

    Parameters
    ----------

    region : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QQuickCanvasItem::paint(const QRect &region)
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem5paintERK5QRect', self._valueOf(region),
    )

  def painted(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::painted()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#painted
    """
    #  void QQuickCanvasItem::painted()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem7paintedEv')

  def availableChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::availableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#availableChanged
    """
    #  void QQuickCanvasItem::availableChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem16availableChangedEv')

  def contextTypeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::contextTypeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#contextTypeChanged
    """
    #  void QQuickCanvasItem::contextTypeChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem18contextTypeChangedEv')

  def contextChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::contextChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#contextChanged
    """
    #  void QQuickCanvasItem::contextChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem14contextChangedEv')

  def canvasSizeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::canvasSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#canvasSizeChanged
    """
    #  void QQuickCanvasItem::canvasSizeChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem17canvasSizeChangedEv')

  def tileSizeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::tileSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#tileSizeChanged
    """
    #  void QQuickCanvasItem::tileSizeChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem15tileSizeChangedEv')

  def canvasWindowChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::canvasWindowChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#canvasWindowChanged
    """
    #  void QQuickCanvasItem::canvasWindowChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem19canvasWindowChangedEv')

  def renderTargetChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::renderTargetChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#renderTargetChanged
    """
    #  void QQuickCanvasItem::renderTargetChanged()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem19renderTargetChangedEv')

  def renderStrategyChanged(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::renderStrategyChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#renderStrategyChanged
    """
    #  void QQuickCanvasItem::renderStrategyChanged()
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem21renderStrategyChangedEv',
    )

  def imageLoaded(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::imageLoaded()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#imageLoaded
    """
    #  void QQuickCanvasItem::imageLoaded()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem11imageLoadedEv')

  @overload(QUrl)
  @overload(QUrl, QSizeF)
  def loadImage(
      self,
      url: QUrl,
      sourceSize: Optional[QSizeF] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::loadImage(const QUrl &url, QSizeF
    sourceSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#loadImage

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    sourceSize : Optional[QSizeF]
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own. May be left out, as in Qt: a new 'QSizeF()' is then passed on.
    """
    #  void QQuickCanvasItem::loadImage(const QUrl &url, QSizeF sourceSize)
    if sourceSize is None:
      from ..QtCore import QSizeF
      sourceSize = QSizeF()
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem9loadImageERK4QUrl6QSizeF',
        self._valueOf(url), self._valueOf(sourceSize),
    )

  @overload(QUrl)
  def unloadImage(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::unloadImage(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#unloadImage

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QQuickCanvasItem::unloadImage(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem11unloadImageERK4QUrl',
        self._valueOf(url),
    )

  def sceneGraphInitialized(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::sceneGraphInitialized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#sceneGraphInitialized
    """
    #  void QQuickCanvasItem::sceneGraphInitialized()
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem21sceneGraphInitializedEv',
    )

  def checkAnimationCallbacks(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::checkAnimationCallbacks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#checkAnimationCallbacks
    """
    #  void QQuickCanvasItem::checkAnimationCallbacks()
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem23checkAnimationCallbacksEv',
    )

  def invalidateSceneGraph(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::invalidateSceneGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#invalidateSceneGraph
    """
    #  void QQuickCanvasItem::invalidateSceneGraph()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem20invalidateSceneGraphEv')

  def schedulePolish(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::schedulePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#schedulePolish
    """
    #  void QQuickCanvasItem::schedulePolish()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem14schedulePolishEv')

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#componentComplete
    """
    #  void QQuickCanvasItem::componentComplete()
    ritual = 'ritual_ZN16QQuickCanvasItem17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickCanvasItem17componentCompleteEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      value: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::itemChange(QQuickItem::ItemChange a0,
    const QQuickItem::ItemChangeData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    value : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickCanvasItem::itemChange(QQuickItem::ItemChange a0, const
    #      QQuickItem::ItemChangeData &a1)
    ritual = (
        'ritual_ZN16QQuickCanvasItem10itemChangeEN10QQuickItem10ItemChangeE'
        'RKNS0_14ItemChangeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QQuickCanvasItem10itemChangeEN10QQuickItem10ItemC'
          'hangeERKNS0_14ItemChangeDataE')
    self.uglySide.call(ritual, change.value, self._valueOf(value))

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::updatePolish()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#updatePolish
    """
    #  void QQuickCanvasItem::updatePolish()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem12updatePolishEv')

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      oldNode: Optional[QSGNode],
      a1: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickCanvasItem::updatePaintNode(QSGNode *a0,
    UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#updatePaintNode

    Parameters
    ----------

    oldNode : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickCanvasItem::updatePaintNode(QSGNode *a0,
    #      UpdatePaintNodeData *a1)
    address = self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem15updatePaintNodeEP7QSGNodePN10QQuickIt'
        'em19UpdatePaintNodeDataE',
        self._addressOf(oldNode, 'QSGNode'), self._addressOf(a1),
    )
    from . import QSGNode
    return QSGNode._cuteAt(address)

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::geometryChange(const QRectF
    &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickCanvasItem::geometryChange(const QRectF &newGeometry, const
    #      QRectF &oldGeometry)
    self.uglySide.call(
        'ritual_ZN16QQuickCanvasItem14geometryChangeERK6QRectFS2_',
        self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#releaseResources
    """
    #  void QQuickCanvasItem::releaseResources()
    ritual = 'ritual_ZN16QQuickCanvasItem16releaseResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickCanvasItem16releaseResourcesEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickCanvasItem::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickCanvasItem::event(QEvent *event)
    ritual = 'ritual_ZN16QQuickCanvasItem5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QQuickCanvasItem5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQuickCanvasItemPrivate *QQuickCanvasItem::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickcanvasitem.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQuickCanvasItemPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QQuickCanvasItemPrivate *QQuickCanvasItem::d_func()
    return self.uglySide.call('ritual_ZN16QQuickCanvasItem6d_funcEv')

  def delayedCreate(self) -> None:
    """
    Calls Qt's 'void QQuickCanvasItem::delayedCreate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcanvasitem.html#delayedCreate
    """
    #  void QQuickCanvasItem::delayedCreate()
    self.uglySide.call('ritual_ZN16QQuickCanvasItem13delayedCreateEv')

  @staticmethod
  def createContext(*__, **_) -> Never:
    """
    Qt's 'bool QQuickCanvasItem::createContext(const QString &contextType)':
    leans on 'QQuickCanvasItem::contextChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.createContext' has no cute function yet. Qt's "
        "'bool QQuickCanvasItem::createContext(const QString "
        "&contextType)': leans on 'QQuickCanvasItem::contextChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def initializeContext(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::initializeContext(QQuickCanvasContext
    *context, const QVariantMap &args)': leans on
    'QQuickCanvasItem::contextChanged()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.initializeContext' has no cute function yet. "
        "Qt's 'void QQuickCanvasItem::initializeContext(QQuickCanvasContext "
        "*context, const QVariantMap &args)': leans on "
        "'QQuickCanvasItem::contextChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def isPaintConnected(*__, **_) -> Never:
    """
    Qt's 'bool QQuickCanvasItem::isPaintConnected()': leans on
    'QQuickCanvasItem::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.isPaintConnected' has no cute function yet. Qt's "
        "'bool QQuickCanvasItem::isPaintConnected()': leans on "
        "'QQuickCanvasItem::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def loadedPixmap(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQuickCanvasPixmap>
    QQuickCanvasItem::loadedPixmap(const QUrl &url, QSizeF sourceSize)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.loadedPixmap' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQuickCanvasPixmap> "
        "QQuickCanvasItem::loadedPixmap(const QUrl &url, QSizeF "
        "sourceSize)': gives a type Python has no way to take yet.")

  @staticmethod
  def setCanvasSize(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::setCanvasSize(const QSizeF &a0)': leans on
    'QQuickCanvasItem::canvasSizeChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.setCanvasSize' has no cute function yet. Qt's "
        "'void QQuickCanvasItem::setCanvasSize(const QSizeF &a0)': leans on "
        "'QQuickCanvasItem::canvasSizeChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setCanvasWindow(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::setCanvasWindow(const QRectF &rect)': leans
    on 'QQuickCanvasItem::canvasWindowChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.setCanvasWindow' has no cute function yet. Qt's "
        "'void QQuickCanvasItem::setCanvasWindow(const QRectF &rect)': "
        "leans on 'QQuickCanvasItem::canvasWindowChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setContextType(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::setContextType(const QString &contextType)':
    leans on 'QQuickCanvasItem::contextChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.setContextType' has no cute function yet. Qt's "
        "'void QQuickCanvasItem::setContextType(const QString "
        "&contextType)': leans on 'QQuickCanvasItem::contextChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setRenderStrategy(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::setRenderStrategy(RenderStrategy strategy)':
    leans on 'QQuickCanvasItem::renderStrategyChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.setRenderStrategy' has no cute function yet. "
        "Qt's 'void QQuickCanvasItem::setRenderStrategy(RenderStrategy "
        "strategy)': leans on 'QQuickCanvasItem::renderStrategyChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setRenderTarget(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::setRenderTarget(RenderTarget target)': leans
    on 'QQuickCanvasItem::renderTargetChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.setRenderTarget' has no cute function yet. Qt's "
        "'void QQuickCanvasItem::setRenderTarget(RenderTarget target)': "
        "leans on 'QQuickCanvasItem::renderTargetChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setTileSize(*__, **_) -> Never:
    """
    Qt's 'void QQuickCanvasItem::setTileSize(const QSize &a0)': leans on
    'QQuickCanvasItem::tileSizeChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickCanvasItem.setTileSize' has no cute function yet. Qt's "
        "'void QQuickCanvasItem::setTileSize(const QSize &a0)': leans on "
        "'QQuickCanvasItem::tileSizeChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
