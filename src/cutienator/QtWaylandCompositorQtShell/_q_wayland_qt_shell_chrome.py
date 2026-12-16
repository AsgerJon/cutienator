"""
QWaylandQtShellChrome binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written first by the dev tooling from the records of
#  QtWaylandCompositorQtShell/qwaylandqtshellchrome.h, Qt 6.12.0, and kept by
#  hand, whole, since 2026-12-16: it is built on QQuickItem, of a package
#  ClassGenerator does not know this one to need. See
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRect
  from ..QtWaylandCompositor import QWaylandQuickShellSurfaceItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QWaylandQuickShellSurfaceItem = WAIT['QWaylandQuickShellSurfaceItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandQtShellChrome(QQuickItem):
  """
  The cute side of Qt's QWaylandQtShellChrome: a plain Python object standing
  in front of one C++ QWaylandQtShellChrome.

  It is built on the cute 'QQuickItem', as Qt's QWaylandQtShellChrome is
  built on Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandQtShellChrome that has a ritual and that
  Python can call so far, 61 names in all: 'metaObject', 'tr', 'hasTitleBar',
  'hasDecorations', 'currentWindowState', 'currentWindowFlags',
  'setMaximizedRect', 'maximizedRect', 'setShellSurfaceItem',
  'shellSurfaceItem', 'setTitleBar', 'titleBar', 'setLeftResizeHandle',
  'leftResizeHandle', 'setRightResizeHandle', 'rightResizeHandle',
  'setTopResizeHandle', 'topResizeHandle', 'setBottomResizeHandle',
  'bottomResizeHandle', 'setTopLeftResizeHandle', 'topLeftResizeHandle',
  'setBottomLeftResizeHandle', 'bottomLeftResizeHandle',
  'setTopRightResizeHandle', 'topRightResizeHandle',
  'setBottomRightResizeHandle', 'bottomRightResizeHandle', 'frameMarginLeft',
  'setFrameMarginLeft', 'frameMarginRight', 'setFrameMarginRight',
  'frameMarginTop', 'setFrameMarginTop', 'frameMarginBottom',
  'setFrameMarginBottom', 'currentWindowStateChanged',
  'currentWindowFlagsChanged', 'windowMetaInfoChanged',
  'shellSurfaceItemChanged', 'maximizedRectChanged', 'titleBarChanged',
  'leftResizeHandleChanged', 'rightResizeHandleChanged',
  'topResizeHandleChanged', 'bottomResizeHandleChanged',
  'topLeftResizeHandleChanged', 'bottomLeftResizeHandleChanged',
  'topRightResizeHandleChanged', 'bottomRightResizeHandleChanged',
  'activated', 'deactivated', 'clientDestroyed', 'frameMarginChanged',
  'raise_', 'lower', 'toggleMaximized', 'toggleMinimized',
  'toggleFullScreen', 'activate', 'deactivate'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaylandQtShellChrome::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWaylandQtShellChrome::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QWaylandQtShellChrome::~QWaylandQtShellChrome()': the destructor:
    Python never removes a C++ QWaylandQtShellChrome.

  What has no ritual
  ------------------

  27 of the 92 functions Qt declares: 27 not a gap.

  What to expect
  --------------

  - The C++ QWaylandQtShellChrome is created by 'QWaylandQtShellChrome(...)'
    at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandQtShellChrome.
  - Qt tells when it has removed the C++ QWaylandQtShellChrome. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QWaylandQtShellChrome::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#tr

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
    #  QString QWaylandQtShellChrome::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN21QWaylandQtShellChrome2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandQtShellChrome'
  #  The signals Qt declares in QWaylandQtShellChrome, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'currentWindowStateChanged', 'currentWindowFlagsChanged',
      'windowMetaInfoChanged', 'shellSurfaceItemChanged',
      'maximizedRectChanged', 'titleBarChanged', 'leftResizeHandleChanged',
      'rightResizeHandleChanged', 'topResizeHandleChanged',
      'bottomResizeHandleChanged', 'topLeftResizeHandleChanged',
      'bottomLeftResizeHandleChanged', 'topRightResizeHandleChanged',
      'bottomRightResizeHandleChanged', 'activated', 'deactivated',
      'clientDestroyed', 'frameMarginChanged',
  )

  #  What C++ makes a QWaylandQtShellChrome of, unasked, where a
  #  QWaylandQtShellChrome is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QWaylandQtShellChrome is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QWaylandQtShellChrome Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandQtShellChrome'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaylandQtShellChrome::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaylandQtShellChrome::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def hasTitleBar(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQtShellChrome::hasTitleBar() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#hasTitleBar
    """
    #  bool QWaylandQtShellChrome::hasTitleBar() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome11hasTitleBarEv',
    )

  def hasDecorations(self) -> bool:
    """
    Calls Qt's 'bool QWaylandQtShellChrome::hasDecorations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#hasDecorations
    """
    #  bool QWaylandQtShellChrome::hasDecorations() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome14hasDecorationsEv',
    )

  def currentWindowState(self) -> int:
    """
    Calls Qt's 'uint QWaylandQtShellChrome::currentWindowState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#currentWindowState
    """
    #  uint QWaylandQtShellChrome::currentWindowState() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome18currentWindowStateEv',
    )

  def currentWindowFlags(self) -> int:
    """
    Calls Qt's 'uint QWaylandQtShellChrome::currentWindowFlags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#currentWindowFlags
    """
    #  uint QWaylandQtShellChrome::currentWindowFlags() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome18currentWindowFlagsEv',
    )

  def maximizedRect(self) -> QRect:
    """
    Calls Qt's 'QRect QWaylandQtShellChrome::maximizedRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#maximizedRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QWaylandQtShellChrome::maximizedRect() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome13maximizedRectEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def shellSurfaceItem(self) -> Optional[QWaylandQuickShellSurfaceItem]:
    """
    Calls Qt's 'QWaylandQuickShellSurfaceItem
    *QWaylandQtShellChrome::shellSurfaceItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#shellSurfaceItem

    Returns
    -------

    Optional[QWaylandQuickShellSurfaceItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandQuickShellSurfaceItem
    #      *QWaylandQtShellChrome::shellSurfaceItem() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome16shellSurfaceItemEv',
    )
    from ..QtWaylandCompositor import QWaylandQuickShellSurfaceItem
    return QWaylandQuickShellSurfaceItem._cuteAt(address)

  def titleBar(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::titleBar() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#titleBar

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::titleBar() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome8titleBarEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def leftResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::leftResizeHandle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#leftResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::leftResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome16leftResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def rightResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::rightResizeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#rightResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::rightResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome17rightResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def topResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::topResizeHandle() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#topResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::topResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome15topResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def bottomResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::bottomResizeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#bottomResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::bottomResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome18bottomResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def topLeftResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::topLeftResizeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#topLeftResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::topLeftResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome19topLeftResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def bottomLeftResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::bottomLeftResizeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#bottomLeftResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::bottomLeftResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome22bottomLeftResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def topRightResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::topRightResizeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#topRightResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::topRightResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome20topRightResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def bottomRightResizeHandle(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QWaylandQtShellChrome::bottomRightResizeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#bottomRightResizeHandle

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QWaylandQtShellChrome::bottomRightResizeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome23bottomRightResizeHandleEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def frameMarginLeft(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellChrome::frameMarginLeft() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#frameMarginLeft
    """
    #  int QWaylandQtShellChrome::frameMarginLeft() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome15frameMarginLeftEv',
    )

  def frameMarginRight(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellChrome::frameMarginRight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#frameMarginRight
    """
    #  int QWaylandQtShellChrome::frameMarginRight() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome16frameMarginRightEv',
    )

  def frameMarginTop(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellChrome::frameMarginTop() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#frameMarginTop
    """
    #  int QWaylandQtShellChrome::frameMarginTop() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome14frameMarginTopEv',
    )

  def frameMarginBottom(self) -> int:
    """
    Calls Qt's 'int QWaylandQtShellChrome::frameMarginBottom() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#frameMarginBottom
    """
    #  int QWaylandQtShellChrome::frameMarginBottom() const
    return self.uglySide.call(
        'ritual_ZNK21QWaylandQtShellChrome17frameMarginBottomEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRect)
  def setMaximizedRect(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setMaximizedRect(const QRect
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setMaximizedRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWaylandQtShellChrome::setMaximizedRect(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome16setMaximizedRectERK5QRect',
        self._valueOf(rect),
    )

  @overload(QWaylandQuickShellSurfaceItem)
  @overload(NoneType)
  def setShellSurfaceItem(
      self,
      shellSurfaceItem: Optional[QWaylandQuickShellSurfaceItem],
  ) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellChrome::setShellSurfaceItem(QWaylandQuickShellSurfaceItem
    *shellSurfaceItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setShellSurfaceItem

    Parameters
    ----------

    shellSurfaceItem : Optional[QWaylandQuickShellSurfaceItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setShellSurfaceItem(
    #      QWaylandQuickShellSurfaceItem *shellSurfaceItem)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome19setShellSurfaceItemEP29QWaylandQ'
        'uickShellSurfaceItem',
        self._addressOf(shellSurfaceItem),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setTitleBar(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setTitleBar(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setTitleBar

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setTitleBar(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome11setTitleBarEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setLeftResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setLeftResizeHandle(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setLeftResizeHandle

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setLeftResizeHandle(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome19setLeftResizeHandleEP10QQuickIte'
        'm',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setRightResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setRightResizeHandle(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setRightResizeHandle

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setRightResizeHandle(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome20setRightResizeHandleEP10QQuickIt'
        'em',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setTopResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setTopResizeHandle(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setTopResizeHandle

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setTopResizeHandle(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome18setTopResizeHandleEP10QQuickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setBottomResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setBottomResizeHandle(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setBottomResizeHandle

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setBottomResizeHandle(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome21setBottomResizeHandleEP10QQuickI'
        'tem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setTopLeftResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setTopLeftResizeHandle(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setTopLeftResizeHandle

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setTopLeftResizeHandle(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome22setTopLeftResizeHandleEP10QQuick'
        'Item',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setBottomLeftResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellChrome::setBottomLeftResizeHandle(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setBottomLeftResizeHandle(QQuickItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome25setBottomLeftResizeHandleEP10QQu'
        'ickItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setTopRightResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellChrome::setTopRightResizeHandle(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setTopRightResizeHandle

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setTopRightResizeHandle(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome23setTopRightResizeHandleEP10QQuic'
        'kItem',
        self._addressOf(item),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setBottomRightResizeHandle(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellChrome::setBottomRightResizeHandle(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaylandQtShellChrome::setBottomRightResizeHandle(QQuickItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome26setBottomRightResizeHandleEP10QQ'
        'uickItem',
        self._addressOf(item),
    )

  @overload(int)
  def setFrameMarginLeft(self, left: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setFrameMarginLeft(int left)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setFrameMarginLeft

    Parameters
    ----------

    left : int
      Passed on as it is.
    """
    #  void QWaylandQtShellChrome::setFrameMarginLeft(int left)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome18setFrameMarginLeftEi', left,
    )

  @overload(int)
  def setFrameMarginRight(self, right: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setFrameMarginRight(int right)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setFrameMarginRight

    Parameters
    ----------

    right : int
      Passed on as it is.
    """
    #  void QWaylandQtShellChrome::setFrameMarginRight(int right)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome19setFrameMarginRightEi', right,
    )

  @overload(int)
  def setFrameMarginTop(self, top: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setFrameMarginTop(int top)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setFrameMarginTop

    Parameters
    ----------

    top : int
      Passed on as it is.
    """
    #  void QWaylandQtShellChrome::setFrameMarginTop(int top)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome17setFrameMarginTopEi', top,
    )

  @overload(int)
  def setFrameMarginBottom(self, bottom: int) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::setFrameMarginBottom(int
    bottom)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#setFrameMarginBottom

    Parameters
    ----------

    bottom : int
      Passed on as it is.
    """
    #  void QWaylandQtShellChrome::setFrameMarginBottom(int bottom)
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome20setFrameMarginBottomEi', bottom,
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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Calls Qt's 'QWaylandQtShellChrome::QWaylandQtShellChrome(QQuickItem
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#QWaylandQtShellChrome

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWaylandQtShellChrome::QWaylandQtShellChrome(QQuickItem *parent)
    self._noteCreation(QWaylandQtShellChrome, lambda: Rituals.callFrom(
        'QtWaylandCompositorQtShell',
        'ritual_ZN21QWaylandQtShellChromeC1EP10QQuickItem',
        self._addressOf(parent),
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

  def currentWindowStateChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::currentWindowStateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::currentWindowStateChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome25currentWindowStateChangedEv',
    )

  def currentWindowFlagsChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::currentWindowFlagsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::currentWindowFlagsChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome25currentWindowFlagsChangedEv',
    )

  def windowMetaInfoChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::windowMetaInfoChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#windowMetaInfoChanged
    """
    #  void QWaylandQtShellChrome::windowMetaInfoChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome21windowMetaInfoChangedEv',
    )

  def shellSurfaceItemChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::shellSurfaceItemChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#shellSurfaceItemChanged
    """
    #  void QWaylandQtShellChrome::shellSurfaceItemChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome23shellSurfaceItemChangedEv',
    )

  def maximizedRectChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::maximizedRectChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#maximizedRectChanged
    """
    #  void QWaylandQtShellChrome::maximizedRectChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome20maximizedRectChangedEv',
    )

  def titleBarChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::titleBarChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#titleBarChanged
    """
    #  void QWaylandQtShellChrome::titleBarChanged()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome15titleBarChangedEv')

  def leftResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::leftResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#leftResizeHandleChanged
    """
    #  void QWaylandQtShellChrome::leftResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome23leftResizeHandleChangedEv',
    )

  def rightResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::rightResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::rightResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome24rightResizeHandleChangedEv',
    )

  def topResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::topResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#topResizeHandleChanged
    """
    #  void QWaylandQtShellChrome::topResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome22topResizeHandleChangedEv',
    )

  def bottomResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::bottomResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::bottomResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome25bottomResizeHandleChangedEv',
    )

  def topLeftResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::topLeftResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::topLeftResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome26topLeftResizeHandleChangedEv',
    )

  def bottomLeftResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::bottomLeftResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::bottomLeftResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome29bottomLeftResizeHandleChangedEv',
    )

  def topRightResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::topRightResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::topRightResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome27topRightResizeHandleChangedEv',
    )

  def bottomRightResizeHandleChanged(self) -> None:
    """
    Calls Qt's 'void
    QWaylandQtShellChrome::bottomRightResizeHandleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html
    """
    #  void QWaylandQtShellChrome::bottomRightResizeHandleChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome30bottomRightResizeHandleChangedEv',
    )

  def activated(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::activated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#activated
    """
    #  void QWaylandQtShellChrome::activated()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome9activatedEv')

  def deactivated(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::deactivated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#deactivated
    """
    #  void QWaylandQtShellChrome::deactivated()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome11deactivatedEv')

  def clientDestroyed(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::clientDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#clientDestroyed
    """
    #  void QWaylandQtShellChrome::clientDestroyed()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome15clientDestroyedEv')

  def frameMarginChanged(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::frameMarginChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#frameMarginChanged
    """
    #  void QWaylandQtShellChrome::frameMarginChanged()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome18frameMarginChangedEv',
    )

  def raise_(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::raise()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#raise
    """
    #  void QWaylandQtShellChrome::raise()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome5raiseEv')

  def lower(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::lower()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#lower
    """
    #  void QWaylandQtShellChrome::lower()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome5lowerEv')

  def toggleMaximized(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::toggleMaximized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#toggleMaximized
    """
    #  void QWaylandQtShellChrome::toggleMaximized()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome15toggleMaximizedEv')

  def toggleMinimized(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::toggleMinimized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#toggleMinimized
    """
    #  void QWaylandQtShellChrome::toggleMinimized()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome15toggleMinimizedEv')

  def toggleFullScreen(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::toggleFullScreen()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#toggleFullScreen
    """
    #  void QWaylandQtShellChrome::toggleFullScreen()
    self.uglySide.call(
        'ritual_ZN21QWaylandQtShellChrome16toggleFullScreenEv',
    )

  def activate(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::activate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#activate
    """
    #  void QWaylandQtShellChrome::activate()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome8activateEv')

  def deactivate(self) -> None:
    """
    Calls Qt's 'void QWaylandQtShellChrome::deactivate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandqtshellchrome.html#deactivate
    """
    #  void QWaylandQtShellChrome::deactivate()
    self.uglySide.call('ritual_ZN21QWaylandQtShellChrome10deactivateEv')
