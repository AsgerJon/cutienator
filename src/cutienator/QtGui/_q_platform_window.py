"""
QPlatformWindow binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformWindow in
#  'qpa/qplatformwindow.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QPlatformSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QEvent, QMargins, QPoint, QPointF, QRect, QRectF
  from ..QtCore import QSize
  from . import QIcon, QRegion, QScreen, QWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QEvent = WAIT['QEvent']
  QIcon = WAIT['QIcon']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QPlatformWindow(QPlatformSurface):
  """
  The cute side of Qt's QPlatformWindow: what the platform of Qt (the part
  of it that talks to X11, Wayland, macOS or Windows) has behind a QWindow:

    window.create()
    handle = window.handle()
    print(handle.geometry(), handle.frameMargins(), handle.isExposed())

  It is built on the cute 'QPlatformSurface', as Qt's QPlatformWindow is
  built on Qt's QPlatformSurface, and has everything that class has:
  'format', 'surface' and 'screen'.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  its public 'QWindow.handle()', by 'QSurface.surfaceHandle()' and by
  'parent()' here. Python never removes the C++ QPlatformWindow: it is Qt's
  own.

  What exists
  -----------

  Every function Qt's QPlatformWindow offers a program, 61 in all. Besides
  'format' and 'screen', which the cute 'QPlatformSurface' has: 'initialize',
  'window', 'parent', 'setGeometry', 'geometry', 'normalGeometry',
  'frameMargins', 'safeAreaMargins', 'setVisible', 'setWindowFlags',
  'setWindowState', 'winId', 'setParent', 'setWindowTitle', 'windowTitle',
  'setWindowFilePath', 'setWindowIcon', 'close', 'raise_', 'lower',
  'isExposed', 'isActive', 'isAncestorOf', 'isEmbedded', 'isForeignWindow',
  'mapToGlobal', 'mapToGlobalF', 'mapFromGlobal', 'mapFromGlobalF',
  'propagateSizeHints', 'setOpacity', 'setMask', 'requestActivateWindow',
  'handleContentOrientationChange', 'devicePixelRatio',
  'setKeyboardGrabEnabled', 'setMouseGrabEnabled', 'setWindowModified',
  'windowEvent', 'startSystemResize', 'startSystemMove',
  'setFrameStrutEventsEnabled', 'frameStrutEventsEnabled', 'setAlertState',
  'isAlertState', 'invalidateSurface', 'initialGeometry', 'requestUpdate',
  'hasPendingUpdateRequest', 'deliverUpdateRequest',
  'allowsIndependentThreadedRendering', 'windowMinimumSize',
  'windowMaximumSize', 'windowBaseSize', 'windowSizeIncrement',
  'windowGeometry', 'windowFrameGeometry', 'windowClosestAcceptableGeometry'
  and 'closestAcceptableGeometry'. Qt's 'raise' is 'raise_', as 'raise' is a
  word of Python's own.

  What to expect
  --------------

  - Geometry here is in the pixels of the screen itself, while QWindow
    counts in pixels that do not depend on the device: they differ by
    'devicePixelRatio' and by the scale Qt draws with.
  - What changes a window here changes the real one past the QWindow, which
    is not told, or is told later, by the system. 'QWindow.setGeometry',
    'QWindow.setTitle' and their like are what a program uses day to day:
    Qt calls the functions here itself for them.
  - Qt's own class does nothing for much of it, and each platform writes
    what it can do. Where one cannot, a question has the plainest answer
    (False, an empty rectangle) and a change is a warning of Qt's, as "This
    plugin does not support setParent!", or nothing.
  - Qt removes a QPlatformWindow with its window, and before that when
    'QWindow.destroy()' is called, when the window is closed, and when Qt
    makes the window anew, as for another screen. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. 'QWindow.handle()' gives the one of the moment.
  - The cute object holds the cute QWindow: the window lives as long as it
    is held.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++. None is refused wherever Qt reads an object without
    looking.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWindow, QRect, int, int)
  def initialGeometry(
      window: QWindow,
      initialGeometry: QRect,
      defaultWidth: int,
      defaultHeight: int,
  ) -> Tuple[QRect, Optional[QScreen]]:
    """
    Calls Qt's 'QRect QPlatformWindow::initialGeometry(const QWindow *w,
    const QRect &initialGeometry, int defaultWidth, int defaultHeight,
    const QScreen **resultingScreenReturn)': where a platform puts a window
    the program gave no place or size.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.

    initialGeometry : QRect
      Where the window is to be, in the pixels of the screen. Passed on as a
      value: Qt reads the C++ QRect, which stays Python's own.

    defaultWidth : int
      The width of a window with none of its own.

    defaultHeight : int
      The height of a window with none of its own.

    Returns
    -------

    Tuple[QRect, Optional[QScreen]]
      A new cute QRect, which Python owns, with the place and size Qt chose,
      and the cute QScreen it chose, which Qt leaves beside it through a
      pointer.
    """
    #  QRect QPlatformWindow::initialGeometry(const QWindow *w, const QRect
    #      &initialGeometry, int defaultWidth, int defaultHeight, const
    #      QScreen **resultingScreenReturn)
    place = ctypes.c_void_p()
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_window_initial_geometry',
        QPlatformWindow._lentAddressOf(window),
        QPlatformWindow._valueOf(initialGeometry),
        defaultWidth, defaultHeight, ctypes.addressof(place),
    )
    from ..QtCore import QRect
    from . import QScreen
    return QRect._cuteOwning(address), QScreen._cuteAt(place.value)

  @staticmethod
  @overload(QWindow, QRectF)
  def closestAcceptableGeometry(
      window: QWindow,
      nativeRect: QRectF,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QPlatformWindow::closestAcceptableGeometry(const
    QWindow *w, const QRectF &nativeRect)': the place and size nearest to
    the one given that the window takes, as a window of a QML program that
    keeps its shape.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.

    nativeRect : QRectF
      In the pixels of the screen. Passed on as a value: Qt reads the C++
      QRectF, which stays Python's own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back, the one given where
      the window takes any. Python owns it.
    """
    #  QRectF QPlatformWindow::closestAcceptableGeometry(const QWindow *w,
    #      const QRectF &nativeRect)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_window_closest_acceptable_geometry',
        QPlatformWindow._lentAddressOf(window),
        QPlatformWindow._valueOf(nativeRect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformWindow'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def window(self) -> QWindow:
    """
    Calls Qt's 'QWindow *QPlatformWindow::window() const'.

    Returns
    -------

    QWindow
      The cute QWindow this is behind.
    """
    #  QWindow *QPlatformWindow::window() const
    address = self.uglySide.call('ritual_cute_platform_window_window')
    from . import QWindow
    return QWindow._cuteAt(address)

  def parent(self) -> Optional[QPlatformWindow]:
    """
    Calls Qt's 'QPlatformWindow *QPlatformWindow::parent() const'.

    Returns
    -------

    Optional[QPlatformWindow]
      What the platform has behind the window this window is in, or None for
      a window of its own.
    """
    #  QPlatformWindow *QPlatformWindow::parent() const
    address = self.uglySide.call('ritual_cute_platform_window_parent')
    return QPlatformWindow._cuteAt(address)

  def geometry(self) -> QRect:
    """
    Calls Qt's 'QRect QPlatformWindow::geometry() const': where the window is
    and how large, without its frame, in the pixels of the screen.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformWindow::geometry() const
    address = self.uglySide.call('ritual_cute_platform_window_geometry')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def normalGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QPlatformWindow::normalGeometry() const': where the
    window goes back to when it fills the screen no longer, in the pixels of
    the screen.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back, one that is not valid
      where the platform does not know. Python owns it.
    """
    #  QRect QPlatformWindow::normalGeometry() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_normal_geometry')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def frameMargins(self) -> QMargins:
    """
    Calls Qt's 'QMargins QPlatformWindow::frameMargins() const': how wide the
    frame the system draws around the window is, in the pixels of the screen.

    Returns
    -------

    QMargins
      A new cute QMargins around the copy Qt gave back. Python owns it.
    """
    #  QMargins QPlatformWindow::frameMargins() const
    address = self.uglySide.call('ritual_cute_platform_window_frame_margins')
    from ..QtCore import QMargins
    return QMargins._cuteOwning(address)

  def safeAreaMargins(self) -> QMargins:
    """
    Calls Qt's 'QMargins QPlatformWindow::safeAreaMargins() const': how far
    in from each side of the window nothing of the system covers it, as the
    camera of a telephone does, in the pixels of the screen.

    Returns
    -------

    QMargins
      A new cute QMargins around the copy Qt gave back. Python owns it.
    """
    #  QMargins QPlatformWindow::safeAreaMargins() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_safe_area_margins')
    from ..QtCore import QMargins
    return QMargins._cuteOwning(address)

  def winId(self) -> int:
    """
    Calls Qt's 'WId QPlatformWindow::winId() const': the number the system
    knows the window by. Where a platform has none, Qt gives 1.
    """
    #  WId QPlatformWindow::winId() const
    return self.uglySide.call('ritual_cute_platform_window_win_id')

  def windowTitle(self) -> str:
    """
    Calls Qt's 'QString QPlatformWindow::windowTitle() const': the title of
    the window, as the platform has it.
    """
    #  QString QPlatformWindow::windowTitle() const
    return self.uglySide.call('ritual_cute_platform_window_window_title')

  def isExposed(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::isExposed() const': whether any of the
    window is to be seen, so that drawing it is of use.
    """
    #  bool QPlatformWindow::isExposed() const
    return self.uglySide.call('ritual_cute_platform_window_is_exposed')

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::isActive() const': whether the window
    is drawn as the one in use though the keyboard is not in it, as where it
    holds one of another program that has it. 'QWindow.isActive()' is the
    question a program asks.
    """
    #  bool QPlatformWindow::isActive() const
    return self.uglySide.call('ritual_cute_platform_window_is_active')

  def isEmbedded(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::isEmbedded() const': whether the window
    is inside one of another program.
    """
    #  bool QPlatformWindow::isEmbedded() const
    return self.uglySide.call('ritual_cute_platform_window_is_embedded')

  def isForeignWindow(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::isForeignWindow() const': whether the
    system's window was made by another than Qt, as the one
    'QWindow.fromWinId' gives.
    """
    #  bool QPlatformWindow::isForeignWindow() const
    return self.uglySide.call(
        'ritual_cute_platform_window_is_foreign_window')

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QPlatformWindow::devicePixelRatio() const': how many
    pixels of the screen the system has for one a program counts in. The
    scale Qt itself draws with comes on top.
    """
    #  qreal QPlatformWindow::devicePixelRatio() const
    return self.uglySide.call(
        'ritual_cute_platform_window_device_pixel_ratio')

  def frameStrutEventsEnabled(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::frameStrutEventsEnabled() const':
    whether the window is told of the mouse over its frame.
    """
    #  bool QPlatformWindow::frameStrutEventsEnabled() const
    return self.uglySide.call(
        'ritual_cute_platform_window_frame_strut_events_enabled')

  def isAlertState(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::isAlertState() const': whether the
    window is asking to be looked at, after 'setAlertState' or
    'QWindow.alert'.
    """
    #  bool QPlatformWindow::isAlertState() const
    return self.uglySide.call('ritual_cute_platform_window_is_alert_state')

  def hasPendingUpdateRequest(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::hasPendingUpdateRequest() const':
    whether 'QWindow.requestUpdate()' was called and the window has not been
    told to draw since.
    """
    #  bool QPlatformWindow::hasPendingUpdateRequest() const
    return self.uglySide.call(
        'ritual_cute_platform_window_has_pending_update_request')

  def allowsIndependentThreadedRendering(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::allowsIndependentThreadedRendering()
    const': whether a thread of its own may draw the window whenever it
    likes, as Qt Quick has one.
    """
    #  bool QPlatformWindow::allowsIndependentThreadedRendering() const
    return self.uglySide.call(
        'ritual_cute_platform_window_allows_independent_threaded_rendering')

  def windowMinimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformWindow::windowMinimumSize() const': the
    'minimumSize' of the QWindow, in the pixels of the screen.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPlatformWindow::windowMinimumSize() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_minimum_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def windowMaximumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformWindow::windowMaximumSize() const': the
    'maximumSize' of the QWindow, in the pixels of the screen.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPlatformWindow::windowMaximumSize() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_maximum_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def windowBaseSize(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformWindow::windowBaseSize() const': the
    'baseSize' of the QWindow, in the pixels of the screen.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPlatformWindow::windowBaseSize() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_base_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def windowSizeIncrement(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformWindow::windowSizeIncrement() const': the
    'sizeIncrement' of the QWindow, in the pixels of the screen.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPlatformWindow::windowSizeIncrement() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_size_increment')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def windowGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QPlatformWindow::windowGeometry() const': the
    'geometry' of the QWindow, in the pixels of the screen. 'geometry()' is
    what the platform has.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformWindow::windowGeometry() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_geometry')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def windowFrameGeometry(self) -> QRect:
    """
    Calls Qt's 'QRect QPlatformWindow::windowFrameGeometry() const': the
    'frameGeometry' of the QWindow, the window with its frame, in the pixels
    of the screen.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformWindow::windowFrameGeometry() const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_frame_geometry')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRect)
  def setGeometry(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setGeometry(const QRect &rect)': moves
    the window and sets its size.

    Parameters
    ----------

    rect : QRect
      In the pixels of the screen. Passed on as a value: Qt reads the C++
      QRect, which stays Python's own.
    """
    #  void QPlatformWindow::setGeometry(const QRect &rect)
    self.uglySide.call(
        'ritual_cute_platform_window_set_geometry', self._valueOf(rect))

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setVisible(bool visible)': shows or
    hides the window. The QWindow goes on answering what it answered before.

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QPlatformWindow::setVisible(bool visible)
    self.uglySide.call('ritual_cute_platform_window_set_visible', visible)

  @overload(Qt.WindowFlags)
  def setWindowFlags(self, flags: Qt.WindowFlags) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setWindowFlags(Qt::WindowFlags
    flags)': what sort of window it is, and what is in its frame.

    Parameters
    ----------

    flags : Qt.WindowFlags
      Passed on as its number.
    """
    #  void QPlatformWindow::setWindowFlags(Qt::WindowFlags flags)
    self.uglySide.call(
        'ritual_cute_platform_window_set_window_flags', flags.value)

  @overload(Qt.WindowStates)
  def setWindowState(self, state: Qt.WindowStates) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setWindowState(Qt::WindowStates
    state)': whether the window is put away, or fills the screen.

    Parameters
    ----------

    state : Qt.WindowStates
      Passed on as its number.
    """
    #  void QPlatformWindow::setWindowState(Qt::WindowStates state)
    self.uglySide.call(
        'ritual_cute_platform_window_set_window_state', state.value)

  @overload(THIS)
  @overload(NoneType)
  def setParent(self, window: Optional[QPlatformWindow]) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setParent(const QPlatformWindow
    *window)': puts the window inside another. 'parent()' asks the QWindow,
    which is not told.

    Parameters
    ----------

    window : Optional[QPlatformWindow]
      Passed on as the address of the C++ object. None is for a window of its
      own.
    """
    #  void QPlatformWindow::setParent(const QPlatformWindow *window)
    self.uglySide.call(
        'ritual_cute_platform_window_set_parent',
        self._lentAddressOf(window),
    )

  @overload(str)
  def setWindowTitle(self, title: str) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setWindowTitle(const QString &title)'.

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformWindow::setWindowTitle(const QString &title)
    self.uglySide.call('ritual_cute_platform_window_set_window_title', title)

  @overload(str)
  def setWindowFilePath(self, title: str) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setWindowFilePath(const QString
    &title)': the file the window shows, which macOS has beside the title.

    Parameters
    ----------

    title : str
      The path of the file, under the name Qt gives it. Passed on as it is: a
      QString is made of it for the call.
    """
    #  void QPlatformWindow::setWindowFilePath(const QString &title)
    self.uglySide.call(
        'ritual_cute_platform_window_set_window_file_path', title)

  @overload(QIcon)
  def setWindowIcon(self, icon: QIcon) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setWindowIcon(const QIcon &icon)'.

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.
    """
    #  void QPlatformWindow::setWindowIcon(const QIcon &icon)
    self.uglySide.call(
        'ritual_cute_platform_window_set_window_icon', self._valueOf(icon))

  @overload(float)
  def setOpacity(self, level: float) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setOpacity(qreal level)'.

    Parameters
    ----------

    level : float
      From 0.0, not to be seen, to 1.0. Passed on as it is.
    """
    #  void QPlatformWindow::setOpacity(qreal level)
    self.uglySide.call('ritual_cute_platform_window_set_opacity', level)

  @overload(QRegion)
  def setMask(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setMask(const QRegion &region)': the
    part of the window there is, so that one need not be a rectangle.

    Parameters
    ----------

    region : QRegion
      In the pixels of the screen. Passed on as a value: Qt reads the C++
      QRegion, which stays Python's own.
    """
    #  void QPlatformWindow::setMask(const QRegion &region)
    self.uglySide.call(
        'ritual_cute_platform_window_set_mask', self._valueOf(region))

  @overload(bool)
  def setKeyboardGrabEnabled(self, grab: bool) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::setKeyboardGrabEnabled(bool grab)':
    has every key go to this window, whichever one is in use, or ends that.

    Parameters
    ----------

    grab : bool
      Passed on as it is.

    Returns
    -------

    bool
      Whether the system did so.
    """
    #  bool QPlatformWindow::setKeyboardGrabEnabled(bool grab)
    return self.uglySide.call(
        'ritual_cute_platform_window_set_keyboard_grab_enabled', grab)

  @overload(bool)
  def setMouseGrabEnabled(self, grab: bool) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::setMouseGrabEnabled(bool grab)': has
    every move and press of the mouse go to this window, wherever it is, or
    ends that.

    Parameters
    ----------

    grab : bool
      Passed on as it is.

    Returns
    -------

    bool
      Whether the system did so.
    """
    #  bool QPlatformWindow::setMouseGrabEnabled(bool grab)
    return self.uglySide.call(
        'ritual_cute_platform_window_set_mouse_grab_enabled', grab)

  @overload(bool)
  def setWindowModified(self, modified: bool) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::setWindowModified(bool modified)':
    marks in the frame that what the window shows is not saved, as macOS
    does.

    Parameters
    ----------

    modified : bool
      Passed on as it is.

    Returns
    -------

    bool
      Whether the system has such a mark.
    """
    #  bool QPlatformWindow::setWindowModified(bool modified)
    return self.uglySide.call(
        'ritual_cute_platform_window_set_window_modified', modified)

  @overload(bool)
  def setFrameStrutEventsEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setFrameStrutEventsEnabled(bool
    enabled)': whether the window is told of the mouse over its frame.

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QPlatformWindow::setFrameStrutEventsEnabled(bool enabled)
    self.uglySide.call(
        'ritual_cute_platform_window_set_frame_strut_events_enabled',
        enabled,
    )

  @overload(bool)
  def setAlertState(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QPlatformWindow::setAlertState(bool enabled)': has the
    window ask to be looked at, as by blinking in the bar of the system, or
    ends that. 'QWindow.alert' does it for a time.

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QPlatformWindow::setAlertState(bool enabled)
    self.uglySide.call(
        'ritual_cute_platform_window_set_alert_state', enabled)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _surfaceOf(cls, address: int) -> QWindow:
    """
    Gives the cute QWindow a C++ QPlatformWindow is behind; see
    'QPlatformSurface._cuteAt'.
    """
    #  QWindow *QPlatformWindow::window() const
    surface = Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_window_window', address)
    from . import QWindow
    return QWindow._cuteAt(surface)

  @classmethod
  def _addressBehind(cls, surface: QWindow) -> Optional[int]:
    """
    Gives the address of the C++ QPlatformWindow a QWindow has now, or None;
    see 'QPlatformSurface._getUglySide'.
    """
    #  QPlatformWindow *QWindow::handle() const
    return surface.uglySide.call('ritual_cute_window_handle')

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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::initialize()', which Qt calls itself,
    once, for each window it makes. A platform may make the system's window
    there, so a program has no use for a second call.
    """
    #  void QPlatformWindow::initialize()
    self.uglySide.call('ritual_cute_platform_window_initialize')

  def close(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::close()': asks the window to close, as
    the cross in its frame does. Where the window does, Qt removes what this
    stands for, and every later call on it raises 'RuntimeError'.

    Returns
    -------

    bool
      Whether the window took it.
    """
    #  bool QPlatformWindow::close()
    return self.uglySide.call('ritual_cute_platform_window_close')

  def raise_(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::raise()': puts the window in front of
    the others.
    """
    #  void QPlatformWindow::raise()
    self.uglySide.call('ritual_cute_platform_window_raise')

  def lower(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::lower()': puts the window behind the
    others.
    """
    #  void QPlatformWindow::lower()
    self.uglySide.call('ritual_cute_platform_window_lower')

  @overload(THIS)
  def isAncestorOf(self, child: QPlatformWindow) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::isAncestorOf(const QPlatformWindow
    *child) const': whether the other window is inside this one, or inside
    one that is.

    Parameters
    ----------

    child : QPlatformWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.
    """
    #  bool QPlatformWindow::isAncestorOf(const QPlatformWindow *child) const
    return self.uglySide.call(
        'ritual_cute_platform_window_is_ancestor_of',
        self._lentAddressOf(child),
    )

  @overload(QPoint)
  def mapToGlobal(self, pos: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QPlatformWindow::mapToGlobal(const QPoint &pos)
    const': where a point of the window is on the screen.

    Parameters
    ----------

    pos : QPoint
      In the pixels of the screen, from the upper left corner of the window.
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QPlatformWindow::mapToGlobal(const QPoint &pos) const
    address = self.uglySide.call(
        'ritual_cute_platform_window_map_to_global', self._valueOf(pos))
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QPointF)
  def mapToGlobalF(self, pos: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QPlatformWindow::mapToGlobalF(const QPointF &pos)
    const': as 'mapToGlobal', with what lies between two pixels.

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QPlatformWindow::mapToGlobalF(const QPointF &pos) const
    address = self.uglySide.call(
        'ritual_cute_platform_window_map_to_global_f', self._valueOf(pos))
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QPoint)
  def mapFromGlobal(self, pos: QPoint) -> QPoint:
    """
    Calls Qt's 'QPoint QPlatformWindow::mapFromGlobal(const QPoint &pos)
    const': where a point of the screen is in the window.

    Parameters
    ----------

    pos : QPoint
      In the pixels of the screen. Passed on as a value: Qt reads the C++
      QPoint, which stays Python's own.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QPlatformWindow::mapFromGlobal(const QPoint &pos) const
    address = self.uglySide.call(
        'ritual_cute_platform_window_map_from_global', self._valueOf(pos))
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload(QPointF)
  def mapFromGlobalF(self, pos: QPointF) -> QPointF:
    """
    Calls Qt's 'QPointF QPlatformWindow::mapFromGlobalF(const QPointF &pos)
    const': as 'mapFromGlobal', with what lies between two pixels.

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QPlatformWindow::mapFromGlobalF(const QPointF &pos) const
    address = self.uglySide.call(
        'ritual_cute_platform_window_map_from_global_f', self._valueOf(pos))
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def propagateSizeHints(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::propagateSizeHints()': tells the system
    the least and the largest size of the window, and the steps between, as
    the QWindow has them.
    """
    #  void QPlatformWindow::propagateSizeHints()
    self.uglySide.call('ritual_cute_platform_window_propagate_size_hints')

  def requestActivateWindow(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::requestActivateWindow()': asks the
    system to make this the window in use.
    """
    #  void QPlatformWindow::requestActivateWindow()
    self.uglySide.call('ritual_cute_platform_window_request_activate_window')

  @overload(Qt.ScreenOrientation)
  def handleContentOrientationChange(
      self,
      orientation: Qt.ScreenOrientation,
  ) -> None:
    """
    Calls Qt's 'void QPlatformWindow::handleContentOrientationChange(
    Qt::ScreenOrientation orientation)': how what the window shows is
    turned, so that a telephone can turn what it draws over it.
    'QWindow.reportContentOrientationChange' calls it.

    Parameters
    ----------

    orientation : Qt.ScreenOrientation
      Passed on as its number.
    """
    #  void QPlatformWindow::handleContentOrientationChange(
    #      Qt::ScreenOrientation orientation)
    self.uglySide.call(
        'ritual_cute_platform_window_handle_content_orientation_change',
        orientation.value,
    )

  @overload(QEvent)
  def windowEvent(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::windowEvent(QEvent *event)', which Qt
    calls itself for every event a window gets, before the window.

    Parameters
    ----------

    event : QEvent
      Passed on as the address of the C++ object, which Qt reads and does not
      keep: it stays whose it was. None is refused: Qt reads the event
      without looking.

    Returns
    -------

    bool
      Whether the platform took the event, so that the window is to hear
      nothing of it.
    """
    #  bool QPlatformWindow::windowEvent(QEvent *event)
    return self.uglySide.call(
        'ritual_cute_platform_window_window_event',
        self._lentAddressOf(event),
    )

  @overload(Qt.Edges)
  def startSystemResize(self, edges: Qt.Edges) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::startSystemResize(Qt::Edges edges)':
    has the system change the size of the window as the mouse moves, as when
    its frame is dragged.

    Parameters
    ----------

    edges : Qt.Edges
      Passed on as its number.

    Returns
    -------

    bool
      Whether the system does so.
    """
    #  bool QPlatformWindow::startSystemResize(Qt::Edges edges)
    return self.uglySide.call(
        'ritual_cute_platform_window_start_system_resize', edges.value)

  def startSystemMove(self) -> bool:
    """
    Calls Qt's 'bool QPlatformWindow::startSystemMove()': has the system move
    the window with the mouse, as when its title is dragged.

    Returns
    -------

    bool
      Whether the system does so.
    """
    #  bool QPlatformWindow::startSystemMove()
    return self.uglySide.call(
        'ritual_cute_platform_window_start_system_move')

  def invalidateSurface(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::invalidateSurface()', which Qt calls
    itself where the memory a window is drawn into is to be made anew, while
    the window stays.
    """
    #  void QPlatformWindow::invalidateSurface()
    self.uglySide.call('ritual_cute_platform_window_invalidate_surface')

  def requestUpdate(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::requestUpdate()', which
    'QWindow.requestUpdate()' calls: has the platform tell the window to draw
    when the screen is ready for a new picture.
    """
    #  void QPlatformWindow::requestUpdate()
    self.uglySide.call('ritual_cute_platform_window_request_update')

  def deliverUpdateRequest(self) -> None:
    """
    Calls Qt's 'void QPlatformWindow::deliverUpdateRequest()', which the
    platform calls itself when the screen is ready: sends the window its
    event of the type 'QEvent.Type.UpdateRequest' at once.
    """
    #  void QPlatformWindow::deliverUpdateRequest()
    self.uglySide.call('ritual_cute_platform_window_deliver_update_request')

  @overload(QRectF)
  def windowClosestAcceptableGeometry(self, nativeRect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QPlatformWindow::windowClosestAcceptableGeometry(const
    QRectF &nativeRect) const': 'closestAcceptableGeometry' of this window.

    Parameters
    ----------

    nativeRect : QRectF
      In the pixels of the screen. Passed on as a value: Qt reads the C++
      QRectF, which stays Python's own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back, the one given where
      the window takes any. Python owns it.
    """
    #  QRectF QPlatformWindow::windowClosestAcceptableGeometry(const QRectF
    #      &nativeRect) const
    address = self.uglySide.call(
        'ritual_cute_platform_window_window_closest_acceptable_geometry',
        self._valueOf(nativeRect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)
