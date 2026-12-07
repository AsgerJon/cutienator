"""
QWidgetWindow binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qwidgetwindow_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QWidgetWindow to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtGui import QWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QEvent, QMetaObject
  from ..QtGui import QAccessibleInterface, QCloseEvent, QDragLeaveEvent
  from ..QtGui import QDragMoveEvent, QDropEvent, QExposeEvent, QMouseEvent
  from ..QtGui import QMoveEvent, QNativeGestureEvent, QResizeEvent
  from ..QtGui import QTabletEvent, QTouchEvent, QWindowStateChangeEvent
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCloseEvent = WAIT['QCloseEvent']
  QDragLeaveEvent = WAIT['QDragLeaveEvent']
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QDropEvent = WAIT['QDropEvent']
  QEvent = WAIT['QEvent']
  QExposeEvent = WAIT['QExposeEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QMoveEvent = WAIT['QMoveEvent']
  QNativeGestureEvent = WAIT['QNativeGestureEvent']
  QResizeEvent = WAIT['QResizeEvent']
  QTabletEvent = WAIT['QTabletEvent']
  QTouchEvent = WAIT['QTouchEvent']
  QWidget = WAIT['QWidget']
  QWindowStateChangeEvent = WAIT['QWindowStateChangeEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWidgetWindow(QWindow):
  """
  The cute side of Qt's QWidgetWindow: a plain Python object standing in
  front of one C++ QWidgetWindow.

  It is built on the cute 'QWindow', as Qt's QWidgetWindow is built on Qt's
  QWindow, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWidgetWindow that has a ritual and that Python can
  call so far, 25 names in all: 'metaObject', 'd_func', 'widget',
  'accessibleRoot', 'focusObject', 'focusNextPrevChild', 'event',
  'closeEvent', 'handleNonClientAreaMouseEvent', 'handleTouchEvent',
  'handleMoveEvent', 'handleResizeEvent', 'handleDragEnterEvent',
  'handleDragMoveEvent', 'handleDragLeaveEvent', 'handleDropEvent',
  'handleExposeEvent', 'handleWindowStateChangedEvent', 'nativeEvent',
  'handleTabletEvent', 'handleGestureEvent', 'updateObjectName',
  'updateSize', 'updateMargins', 'updateNormalGeometry'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QWidgetWindow that Python can read are
  attributes, 3 in all: 'm_widget', 'm_implicit_mouse_grabber',
  'm_dragTarget'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWidgetWindow::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QWidgetWindow::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QWidgetWindowPrivate *QWidgetWindow::d_func() const': takes
    in Python what 'QWidgetWindowPrivate *QWidgetWindow::d_func()' takes.
  - Qt's 'QWidgetWindow::~QWidgetWindow()': the destructor: Python never
    removes a C++ QWidgetWindow.
  - Qt's 'writes the data member QPointer<QWidget> QWidgetWindow::m_widget':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QWidgetWindow::m_implicit_mouse_grabber': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QWidgetWindow::m_dragTarget': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  15 of the 44 functions Qt declares: 7 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 3 leans on
  'void QWidgetRepaintManager; 2 not a gap; 2 leans on 'QWidgetWindow; 1
  leans on 'lcWidgetShowHide()', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QWidgetWindow is created at the first use, not by
    'QWidgetWindow(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWidgetWindow.
  - Qt tells when it has removed the C++ QWidgetWindow. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QWidgetWindow that has no cute function yet,
    '__init__', 'getFocusWidget', 'handleContextMenuEvent',
    'handleDevicePixelRatioChange', 'handleEnterLeaveEvent',
    'handleFocusInEvent', 'handleKeyEvent', 'handleMouseEvent',
    'handleScreenChange', 'handleWheelEvent', 'scheduleRepaint',
    'setNativeWindowVisibility', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QWidgetWindow, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class FocusWidgets(CuteNum):
    """
    The enum 'QWidgetWindow::FocusWidgets' of Qt, with the 2 names Qt gives
    in it.
    """

    FirstFocusWidget = Kee[int](0)
    LastFocusWidget = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWidget, bool)
  @overload(NoneType, bool)
  def focusNextPrevChild(widget: Optional[QWidget], next: bool) -> None:
    """
    Calls Qt's 'void QWidgetWindow::focusNextPrevChild(QWidget *widget, bool
    next)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#focusNextPrevChild

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    next : bool
      Passed on as it is.
    """
    #  void QWidgetWindow::focusNextPrevChild(QWidget *widget, bool next)
    Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN13QWidgetWindow18focusNextPrevChildEP7QWidgetb',
        CuteMixin._addressOf(widget), next,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWidgetWindow'

  #  A C++ QWidgetWindow Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWidgetWindow'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWidgetWindow, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_widget = Field()
  m_implicit_mouse_grabber = Field()
  m_dragTarget = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.GET
  def _getM_widget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QWidgetWindow::m_widget'.
    """
    #  reads the data member QPointer<QWidget> QWidgetWindow::m_widget
    address = self.uglySide.call('ritual_get_13QWidgetWindow8m_widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @m_implicit_mouse_grabber.GET
  def _getM_implicit_mouse_grabber(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QWidgetWindow::m_implicit_mouse_grabber'.
    """
    #  reads the data member QPointer<QWidget>
    #      QWidgetWindow::m_implicit_mouse_grabber
    address = self.uglySide.call(
        'ritual_get_13QWidgetWindow24m_implicit_mouse_grabber',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @m_dragTarget.GET
  def _getM_dragTarget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QWidgetWindow::m_dragTarget'.
    """
    #  reads the data member QPointer<QWidget> QWidgetWindow::m_dragTarget
    address = self.uglySide.call('ritual_get_13QWidgetWindow12m_dragTarget')
    from . import QWidget
    return QWidget._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWidgetWindow::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWidgetWindow::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QWidgetWindow10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QWidgetWindow::widget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QWidgetWindow::widget() const
    address = self.uglySide.call('ritual_ZNK13QWidgetWindow6widgetEv')
    from . import QWidget
    return QWidget._cuteAt(address)

  def accessibleRoot(self) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface *QWidgetWindow::accessibleRoot() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#accessibleRoot

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface *QWidgetWindow::accessibleRoot() const
    ritual = 'ritual_ZNK13QWidgetWindow14accessibleRootEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QWidgetWindow14accessibleRootEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  def focusObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QWidgetWindow::focusObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#focusObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QWidgetWindow::focusObject() const
    ritual = 'ritual_ZNK13QWidgetWindow11focusObjectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QWidgetWindow11focusObjectEv'
    address = self.uglySide.call(ritual)
    return QObject._cuteAt(address)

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
    Qt's 'QWidgetWindow::QWidgetWindow(QWidget *widget)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'q_evaluateRhiConfig'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.__init__' has no cute function yet. Qt's "
        "'QWidgetWindow::QWidgetWindow(QWidget *widget)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'q_evaluateRhiConfig'.")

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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QWidgetWindowPrivate *QWidgetWindow::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QWidgetWindowPrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QWidgetWindowPrivate *QWidgetWindow::d_func()
    return self.uglySide.call('ritual_ZN13QWidgetWindow6d_funcEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QWidgetWindow::event(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWidgetWindow::event(QEvent *a0)
    return self.uglySide.call(
        'ritual_ZN13QWidgetWindow5eventEP6QEvent', self._addressOf(event),
    )

  @overload(QCloseEvent)
  @overload(NoneType)
  def closeEvent(self, event: Optional[QCloseEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::closeEvent(QCloseEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#closeEvent

    Parameters
    ----------

    event : Optional[QCloseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::closeEvent(QCloseEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow10closeEventEP11QCloseEvent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def handleNonClientAreaMouseEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleNonClientAreaMouseEvent(QMouseEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleNonClientAreaMouseEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleNonClientAreaMouseEvent(QMouseEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow29handleNonClientAreaMouseEventEP11QMouseE'
        'vent',
        self._addressOf(e),
    )

  @overload(QTouchEvent)
  @overload(NoneType)
  def handleTouchEvent(self, event: Optional[QTouchEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleTouchEvent(QTouchEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleTouchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleTouchEvent(QTouchEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow16handleTouchEventEP11QTouchEvent',
        self._addressOf(event),
    )

  @overload(QMoveEvent)
  @overload(NoneType)
  def handleMoveEvent(self, event: Optional[QMoveEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleMoveEvent(QMoveEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#handleMoveEvent

    Parameters
    ----------

    event : Optional[QMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleMoveEvent(QMoveEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow15handleMoveEventEP10QMoveEvent',
        self._addressOf(event),
    )

  @overload(QResizeEvent)
  @overload(NoneType)
  def handleResizeEvent(self, event: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleResizeEvent(QResizeEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleResizeEvent

    Parameters
    ----------

    event : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleResizeEvent(QResizeEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow17handleResizeEventEP12QResizeEvent',
        self._addressOf(event),
    )

  @overload(QDragMoveEvent)
  @overload(NoneType)
  @overload(QDragMoveEvent, QWidget)
  @overload(QDragMoveEvent, NoneType)
  @overload(NoneType, QWidget)
  @overload(NoneType, NoneType)
  def handleDragEnterEvent(
      self,
      event: Optional[QDragMoveEvent],
      widget: Optional[QWidget] = None,
  ) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleDragEnterEvent(QDragMoveEvent *a0,
    QWidget *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleDragEnterEvent

    Parameters
    ----------

    event : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QWidgetWindow::handleDragEnterEvent(QDragMoveEvent *a0, QWidget
    #      *widget)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow20handleDragEnterEventEP14QDragMoveEventP7'
        'QWidget',
        self._addressOf(event), self._addressOf(widget),
    )

  @overload(QDragMoveEvent)
  @overload(NoneType)
  def handleDragMoveEvent(self, event: Optional[QDragMoveEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleDragMoveEvent(QDragMoveEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleDragMoveEvent

    Parameters
    ----------

    event : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleDragMoveEvent(QDragMoveEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow19handleDragMoveEventEP14QDragMoveEvent',
        self._addressOf(event),
    )

  @overload(QDragLeaveEvent)
  @overload(NoneType)
  def handleDragLeaveEvent(self, event: Optional[QDragLeaveEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleDragLeaveEvent(QDragLeaveEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleDragLeaveEvent

    Parameters
    ----------

    event : Optional[QDragLeaveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleDragLeaveEvent(QDragLeaveEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow20handleDragLeaveEventEP15QDragLeaveEvent',
        self._addressOf(event),
    )

  @overload(QDropEvent)
  @overload(NoneType)
  def handleDropEvent(self, event: Optional[QDropEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleDropEvent(QDropEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#handleDropEvent

    Parameters
    ----------

    event : Optional[QDropEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleDropEvent(QDropEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow15handleDropEventEP10QDropEvent',
        self._addressOf(event),
    )

  @overload(QExposeEvent)
  @overload(NoneType)
  def handleExposeEvent(self, event: Optional[QExposeEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleExposeEvent(QExposeEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleExposeEvent

    Parameters
    ----------

    event : Optional[QExposeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleExposeEvent(QExposeEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow17handleExposeEventEP12QExposeEvent',
        self._addressOf(event),
    )

  @overload(QWindowStateChangeEvent)
  @overload(NoneType)
  def handleWindowStateChangedEvent(
      self,
      event: Optional[QWindowStateChangeEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QWidgetWindow::handleWindowStateChangedEvent(QWindowStateChangeEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleWindowStateChangedEvent

    Parameters
    ----------

    event : Optional[QWindowStateChangeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleWindowStateChangedEvent(
    #      QWindowStateChangeEvent *event)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow29handleWindowStateChangedEventEP23QWindow'
        'StateChangeEvent',
        self._addressOf(event),
    )

  @overload(QByteArray, object)
  def nativeEvent(
      self,
      eventType: QByteArray,
      message: object,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QWidgetWindow::nativeEvent(const QByteArray &eventType,
    void *message, qintptr *result)'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#nativeEvent

    Parameters
    ----------

    eventType : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    message : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QWidgetWindow::nativeEvent(const QByteArray &eventType, void
    #      *message, qintptr *result)
    message = self._memoryOf(message, None, True)
    result = ctypes.c_longlong()
    ritual = 'ritual_ZN13QWidgetWindow11nativeEventERK10QByteArrayPvPx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QWidgetWindow11nativeEventERK10QByteArrayPvPx'
    given = self.uglySide.call(
        ritual,
        self._valueOf(eventType), message[0], ctypes.addressof(result),
    )
    return given, result.value

  @overload(QTabletEvent)
  @overload(NoneType)
  def handleTabletEvent(self, event: Optional[QTabletEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleTabletEvent(QTabletEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleTabletEvent

    Parameters
    ----------

    event : Optional[QTabletEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleTabletEvent(QTabletEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow17handleTabletEventEP12QTabletEvent',
        self._addressOf(event),
    )

  @overload(QNativeGestureEvent)
  @overload(NoneType)
  def handleGestureEvent(self, e: Optional[QNativeGestureEvent]) -> None:
    """
    Calls Qt's 'void QWidgetWindow::handleGestureEvent(QNativeGestureEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#handleGestureEvent

    Parameters
    ----------

    e : Optional[QNativeGestureEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWidgetWindow::handleGestureEvent(QNativeGestureEvent *a0)
    self.uglySide.call(
        'ritual_ZN13QWidgetWindow18handleGestureEventEP19QNativeGestureEven'
        't',
        self._addressOf(e),
    )

  def updateObjectName(self) -> None:
    """
    Calls Qt's 'void QWidgetWindow::updateObjectName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#updateObjectName
    """
    #  void QWidgetWindow::updateObjectName()
    self.uglySide.call('ritual_ZN13QWidgetWindow16updateObjectNameEv')

  def updateSize(self) -> bool:
    """
    Calls Qt's 'bool QWidgetWindow::updateSize()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#updateSize
    """
    #  bool QWidgetWindow::updateSize()
    return self.uglySide.call('ritual_ZN13QWidgetWindow10updateSizeEv')

  def updateMargins(self) -> None:
    """
    Calls Qt's 'void QWidgetWindow::updateMargins()'.

    Qt's own words: https://doc.qt.io/qt-6/qwidgetwindow.html#updateMargins
    """
    #  void QWidgetWindow::updateMargins()
    self.uglySide.call('ritual_ZN13QWidgetWindow13updateMarginsEv')

  def updateNormalGeometry(self) -> None:
    """
    Calls Qt's 'void QWidgetWindow::updateNormalGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwidgetwindow.html#updateNormalGeometry
    """
    #  void QWidgetWindow::updateNormalGeometry()
    self.uglySide.call('ritual_ZN13QWidgetWindow20updateNormalGeometryEv')

  @staticmethod
  def getFocusWidget(*__, **_) -> Never:
    """
    Qt's 'QWidget *QWidgetWindow::getFocusWidget(FocusWidgets fw)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qt_tab_all_widgets'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.getFocusWidget' has no cute function yet. Qt's "
        "'QWidget *QWidgetWindow::getFocusWidget(FocusWidgets fw)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_tab_all_widgets'.")

  @staticmethod
  def handleContextMenuEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleContextMenuEvent(QContextMenuEvent *a0)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'qt_last_mouse_receiver'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleContextMenuEvent' has no cute function yet. "
        "Qt's 'void QWidgetWindow::handleContextMenuEvent(QContextMenuEvent "
        "*a0)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'qt_last_mouse_receiver'.")

  @staticmethod
  def handleDevicePixelRatioChange(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleDevicePixelRatioChange()': leans on 'void
    QWidgetRepaintManager::markDirty<QRect>(QRect const&, QWidget*,
    QWidgetRepaintManager::UpdateTime, QWidgetRepaintManager::BufferState)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleDevicePixelRatioChange' has no cute function "
        "yet. Qt's 'void QWidgetWindow::handleDevicePixelRatioChange()': "
        "leans on 'void QWidgetRepaintManager::markDirty<QRect>(QRect "
        "const&, QWidget*, QWidgetRepaintManager::UpdateTime, "
        "QWidgetRepaintManager::BufferState)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def handleEnterLeaveEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleEnterLeaveEvent(QEvent *a0)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'qt_last_mouse_receiver'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleEnterLeaveEvent' has no cute function yet. "
        "Qt's 'void QWidgetWindow::handleEnterLeaveEvent(QEvent *a0)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_last_mouse_receiver'.")

  @staticmethod
  def handleFocusInEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleFocusInEvent(QFocusEvent *a0)': leans on
    'QWidgetWindow::getFocusWidget(QWidgetWindow::FocusWidgets)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleFocusInEvent' has no cute function yet. Qt's "
        "'void QWidgetWindow::handleFocusInEvent(QFocusEvent *a0)': leans "
        "on 'QWidgetWindow::getFocusWidget(QWidgetWindow::FocusWidgets)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def handleKeyEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleKeyEvent(QKeyEvent *a0)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'qt_try_modal'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleKeyEvent' has no cute function yet. Qt's "
        "'void QWidgetWindow::handleKeyEvent(QKeyEvent *a0)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'qt_try_modal'.")

  @staticmethod
  def handleMouseEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleMouseEvent(QMouseEvent *a0)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qt_popup_down'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleMouseEvent' has no cute function yet. Qt's "
        "'void QWidgetWindow::handleMouseEvent(QMouseEvent *a0)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_popup_down'.")

  @staticmethod
  def handleScreenChange(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleScreenChange()': leans on 'void
    QWidgetRepaintManager::markDirty<QRect>(QRect const&, QWidget*,
    QWidgetRepaintManager::UpdateTime, QWidgetRepaintManager::BufferState)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleScreenChange' has no cute function yet. Qt's "
        "'void QWidgetWindow::handleScreenChange()': leans on 'void "
        "QWidgetRepaintManager::markDirty<QRect>(QRect const&, QWidget*, "
        "QWidgetRepaintManager::UpdateTime, "
        "QWidgetRepaintManager::BufferState)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def handleWheelEvent(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::handleWheelEvent(QWheelEvent *a0)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'qt_try_modal'.
    """
    raise NotImplementedError(
        "'QWidgetWindow.handleWheelEvent' has no cute function yet. Qt's "
        "'void QWidgetWindow::handleWheelEvent(QWheelEvent *a0)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_try_modal'.")

  @staticmethod
  def scheduleRepaint(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::scheduleRepaint()': leans on 'void
    QWidgetRepaintManager::markDirty<QRect>(QRect const&, QWidget*,
    QWidgetRepaintManager::UpdateTime, QWidgetRepaintManager::BufferState)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QWidgetWindow.scheduleRepaint' has no cute function yet. Qt's "
        "'void QWidgetWindow::scheduleRepaint()': leans on 'void "
        "QWidgetRepaintManager::markDirty<QRect>(QRect const&, QWidget*, "
        "QWidgetRepaintManager::UpdateTime, "
        "QWidgetRepaintManager::BufferState)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setNativeWindowVisibility(*__, **_) -> Never:
    """
    Qt's 'void QWidgetWindow::setNativeWindowVisibility(bool visible)': leans
    on 'lcWidgetShowHide()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWidgetWindow.setNativeWindowVisibility' has no cute function "
        "yet. Qt's 'void QWidgetWindow::setNativeWindowVisibility(bool "
        "visible)': leans on 'lcWidgetShowHide()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
