"""
QPlatformNativeInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformNativeInterface in
#  'qpa/qplatformnativeinterface.h', a folder of headers ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QVariant
  from . import QBackingStore, QCursor, QOpenGLContext, QPlatformWindow
  from . import QScreen, QWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QBackingStore = WAIT['QBackingStore']
  QByteArray = WAIT['QByteArray']
  QCursor = WAIT['QCursor']
  QOpenGLContext = WAIT['QOpenGLContext']
  QPlatformWindow = WAIT['QPlatformWindow']
  QScreen = WAIT['QScreen']
  QVariant = WAIT['QVariant']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformNativeInterface(QObject):
  """
  The cute side of Qt's QPlatformNativeInterface: what the platform of Qt
  (the part of it that talks to X11, Wayland, macOS or Windows) has of the
  system's own, as the connection to X11 or the handle of a window, for a
  program that hands it to a library of C. There is one in a program:
  'QGuiApplication.platformNativeInterface()'.

  It is built on the cute 'QObject', as Qt's QPlatformNativeInterface is
  built on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands it out. Python
  never removes the C++ QPlatformNativeInterface: it is Qt's own.

  What exists
  -----------

  Every function Qt's QPlatformNativeInterface offers a program, 17 names in
  all: 'tr', 'nativeResourceForIntegration', 'nativeResourceForContext',
  'nativeResourceForScreen', 'nativeResourceForWindow',
  'nativeResourceForBackingStore', 'nativeResourceForCursor',
  'nativeResourceFunctionForIntegration',
  'nativeResourceFunctionForContext', 'nativeResourceFunctionForScreen',
  'nativeResourceFunctionForWindow',
  'nativeResourceFunctionForBackingStore', 'platformFunction',
  'windowProperties', 'windowProperty', 'setWindowProperty' and the signal
  'windowPropertyChanged'.

  What to expect
  --------------

  - Each thing is asked for by a name, and each platform has names of its
    own, in Qt's source alone: 'display' and 'connection' on X11 ('xcb'),
    'display', 'compositor' and, for a window, 'surface' on Wayland, 'nsview'
    and 'nswindow' for a window on macOS ('cocoa'), 'handle' and 'getDC' for
    a window on Windows. 'QGuiApplication.platformName()' says which platform
    it is. A name the platform does not know gives None.
  - What comes back is an address, as a whole number, or None for none, as
    'ctypes.c_void_p' takes both. A few names give a plain number in the
    place of an address, as 'rootwindow' on X11: 0 is then None too, since
    C++ has no other way to say none.
  - The functions 'nativeResourceFunctionFor...' and 'platformFunction' give
    the address of a function of C++, which 'ctypes.CFUNCTYPE' makes a
    function of Python. Nothing says what it takes but Qt's source: called
    with anything else the program ends.
  - What an address stands for is the system's or Qt's own, and goes with
    the window, the screen or the program it was asked of. Nothing here can
    tell when it is gone.
  - Qt keeps properties of windows on Wayland alone. On every other platform
    'windowProperties' is empty, 'windowProperty' gives an empty QVariant,
    the one with a default too, and 'setWindowProperty' does nothing.
  - Qt removes the C++ QPlatformNativeInterface with the application. Every
    call on the cute object then raises 'RuntimeError', and nothing reaches
    C++. A program does not remove it: 'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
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
    Calls Qt's 'QString QPlatformNativeInterface::tr(const char *s, const
    char *c, int n)'.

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
    #  QString QPlatformNativeInterface::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_native_interface_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @classmethod
  def _checkNoWindow(cls, platform: str, resource: str) -> None:
    """
    Refuses to ask the platform for something of no window, where Qt would
    read the window without looking and end the program, by Qt's source; see
    '__no_window__'.

    Parameters
    ----------

    platform : str
      The platform of Qt: 'wayland'.

    resource : str
      What is asked for: 'display'.

    Raises
    ------

    ValueError
      The platform reads the window for it.
    """
    for name, answered in cls.__no_window__:
      if not platform.startswith(name) or resource.lower() in answered:
        continue
      infoSpec = """'%s' was asked for with None in the place of the window,
      and Qt's platform '%s' would read through it: what it gives without a
      window is %s."""
      given = ', '.join("'%s'" % one for one in answered) or 'nothing'
      info = infoSpec % (resource, platform, given)
      raise ValueError(' '.join(info.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformNativeInterface'
  #  The signal Qt declares in QPlatformNativeInterface; 'MetaCute' makes it
  #  a 'Signal'.
  __qt_signals__ = ('windowPropertyChanged',)

  #  A program may use a QPlatformNativeInterface and may not make one: Qt's
  #  platform plugin alone makes it. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the application'

  #  Each platform of Qt that reads the window of 'nativeResourceForWindow'
  #  without looking, by how its name begins, and the names it answers with
  #  no window all the same; see '_checkNoWindow'.
  __no_window__ = (
      ('xcb', ('display', 'connection', 'screen')),
      ('wayland', ('display', 'compositor')),
      ('cocoa', ()),
  )

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPlatformWindow)
  def windowProperties(self, window: QPlatformWindow) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QPlatformNativeInterface::windowProperties(
    QPlatformWindow *window) const': every property the platform has of a
    window, by its name.

    Parameters
    ----------

    window : QPlatformWindow
      What 'QWindow.handle()' gives. Passed on as the address of the C++
      object. None is refused: Wayland reads the window without looking.

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QPlatformNativeInterface::windowProperties(QPlatformWindow
    #      *window) const
    address = self.uglySide.call(
        'ritual_cute_native_interface_window_properties',
        self._lentAddressOf(window),
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  @overload(QPlatformWindow, str)
  def windowProperty(self, window: QPlatformWindow, name: str) -> QVariant:
    """
    Calls Qt's 'QVariant QPlatformNativeInterface::windowProperty(
    QPlatformWindow *window, const QString &name) const': one property the
    platform has of a window.

    Parameters
    ----------

    window : QPlatformWindow
      What 'QWindow.handle()' gives. Passed on as the address of the C++
      object. None is refused: Wayland reads the window without looking.

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back, an empty one where
      there is no such property. Python owns it.
    """
    #  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
    #      *window, const QString &name) const
    address = self.uglySide.call(
        'ritual_cute_native_interface_window_property',
        self._lentAddressOf(window), name,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QPlatformWindow, str, QVariant)
  def windowProperty(
      self,
      window: QPlatformWindow,
      name: str,
      defaultValue: QVariant,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QPlatformNativeInterface::windowProperty(
    QPlatformWindow *window, const QString &name, const QVariant
    &defaultValue) const': one property the platform has of a window, or the
    default, on Wayland. Every other platform of Qt gives an empty QVariant
    and not the default.

    Parameters
    ----------

    window : QPlatformWindow
      What 'QWindow.handle()' gives. Passed on as the address of the C++
      object. None is refused: Wayland reads the window without looking.

    name : str
      Passed on as it is: a QString is made of it for the call.

    defaultValue : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QPlatformNativeInterface::windowProperty(QPlatformWindow
    #      *window, const QString &name, const QVariant &defaultValue) const
    address = self.uglySide.call(
        'ritual_cute_native_interface_window_property_or',
        self._lentAddressOf(window), name, self._valueOf(defaultValue),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPlatformWindow, str, QVariant)
  def setWindowProperty(
      self,
      window: QPlatformWindow,
      name: str,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void QPlatformNativeInterface::setWindowProperty(
    QPlatformWindow *window, const QString &name, const QVariant &value)':
    on Wayland the system is told the property, where it takes any.

    Parameters
    ----------

    window : QPlatformWindow
      What 'QWindow.handle()' gives. Passed on as the address of the C++
      object. None is refused: Wayland reads the window without looking.

    name : str
      Passed on as it is: a QString is made of it for the call.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QPlatformNativeInterface::setWindowProperty(QPlatformWindow
    #      *window, const QString &name, const QVariant &value)
    self.uglySide.call(
        'ritual_cute_native_interface_set_window_property',
        self._lentAddressOf(window), name, self._valueOf(value),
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

  @overload(QByteArray)
  def nativeResourceForIntegration(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'void
    *QPlatformNativeInterface::nativeResourceForIntegration(const QByteArray
    &resource)': something of the system the whole program has, as 'display',
    its connection to X11 or Wayland.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address the platform gave back, as a number; None when it knows no
      such name.
    """
    #  void *QPlatformNativeInterface::nativeResourceForIntegration(const
    #      QByteArray &resource)
    return self.uglySide.call(
        'ritual_cute_native_interface_resource_for_integration',
        self._valueOf(resource),
    )

  @overload(QByteArray, QOpenGLContext)
  def nativeResourceForContext(
      self,
      resource: QByteArray,
      context: QOpenGLContext,
  ) -> Optional[int]:
    """
    Calls Qt's 'void
    *QPlatformNativeInterface::nativeResourceForContext(const QByteArray
    &resource, QOpenGLContext *context)': what the system has behind an
    OpenGL context, as 'eglcontext' on Wayland.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    context : QOpenGLContext
      Passed on as the address of the C++ object, which Qt reads for the call
      alone. One 'create()' was not called on, or failed on, gives None. None
      is refused.

    Returns
    -------

    Optional[int]
      The address the platform gave back, as a number; None when it knows no
      such name.
    """
    #  void *QPlatformNativeInterface::nativeResourceForContext(const
    #      QByteArray &resource, QOpenGLContext *context)
    return self.uglySide.call(
        'ritual_cute_native_interface_resource_for_context',
        self._valueOf(resource), self._lentAddressOf(context),
    )

  @overload(QByteArray, QScreen)
  def nativeResourceForScreen(
      self,
      resource: QByteArray,
      screen: QScreen,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformNativeInterface::nativeResourceForScreen(const
    QByteArray &resource, QScreen *screen)': something of the system by a
    screen, as 'output' on Wayland and 'handle' on Windows.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    screen : QScreen
      Passed on as the address of the C++ object, which Qt reads for the call
      alone. None is refused: Wayland reads the screen without looking.

    Returns
    -------

    Optional[int]
      The address the platform gave back, as a number; None when it knows no
      such name.
    """
    #  void *QPlatformNativeInterface::nativeResourceForScreen(const
    #      QByteArray &resource, QScreen *screen)
    return self.uglySide.call(
        'ritual_cute_native_interface_resource_for_screen',
        self._valueOf(resource), self._lentAddressOf(screen),
    )

  @overload(QByteArray, QWindow)
  @overload(QByteArray, NoneType)
  def nativeResourceForWindow(
      self,
      resource: QByteArray,
      window: Optional[QWindow],
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformNativeInterface::nativeResourceForWindow(const
    QByteArray &resource, QWindow *window)': what the system has behind a
    window, as 'surface' on Wayland, 'nsview' on macOS and 'handle' on
    Windows.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    window : Optional[QWindow]
      Passed on as the address of the C++ object, which Qt reads for the
      call alone. A window the system has nothing behind yet, before
      'create()' or 'show()', gives None for what is its own. None is for
      what belongs to no window, as 'display' and 'connection' on X11.

    Returns
    -------

    Optional[int]
      The address the platform gave back, as a number; None when it knows no
      such name.

    Raises
    ------

    ValueError
      None was given for the window, and the platform would read through it
      for this name; see '__no_window__'.
    """
    if window is None:
      from . import QGuiApplication
      self._checkNoWindow(
          QGuiApplication.platformName(), bytes(resource).decode('latin-1'))
    #  void *QPlatformNativeInterface::nativeResourceForWindow(const
    #      QByteArray &resource, QWindow *window)
    return self.uglySide.call(
        'ritual_cute_native_interface_resource_for_window',
        self._valueOf(resource), self._lentAddressOf(window),
    )

  @overload(QByteArray, QBackingStore)
  def nativeResourceForBackingStore(
      self,
      resource: QByteArray,
      backingStore: QBackingStore,
  ) -> Optional[int]:
    """
    Calls Qt's 'void
    *QPlatformNativeInterface::nativeResourceForBackingStore(const QByteArray
    &resource, QBackingStore *backingStore)': what the system has behind the
    picture of a window drawn by the processor, as 'getDC' on Windows.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    backingStore : QBackingStore
      Passed on as the address of the C++ object, which Qt reads for the call
      alone. None is refused.

    Returns
    -------

    Optional[int]
      The address the platform gave back, as a number; None when it knows no
      such name.
    """
    #  void *QPlatformNativeInterface::nativeResourceForBackingStore(const
    #      QByteArray &resource, QBackingStore *backingStore)
    return self.uglySide.call(
        'ritual_cute_native_interface_resource_for_backing_store',
        self._valueOf(resource), self._lentAddressOf(backingStore),
    )

  @overload(QByteArray, QCursor)
  def nativeResourceForCursor(
      self,
      resource: QByteArray,
      cursor: QCursor,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformNativeInterface::nativeResourceForCursor(const
    QByteArray &resource, const QCursor &cursor)': what the system has for
    the look of the pointer, as 'xcbcursor' on X11 and 'hcursor' on Windows.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    cursor : QCursor
      Passed on as a value: Qt reads the C++ QCursor, which stays Python's
      own.

    Returns
    -------

    Optional[int]
      The address the platform gave back, as a number; None when it knows no
      such name.
    """
    #  void *QPlatformNativeInterface::nativeResourceForCursor(const
    #      QByteArray &resource, const QCursor &cursor)
    return self.uglySide.call(
        'ritual_cute_native_interface_resource_for_cursor',
        self._valueOf(resource), self._valueOf(cursor),
    )

  @overload(QByteArray)
  def nativeResourceFunctionForIntegration(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForIntegrationFunction
    QPlatformNativeInterface::nativeResourceFunctionForIntegration(const
    QByteArray &resource)': the function of C++ that does something for the
    whole program, as 'setstartupid' on X11.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address of the function, as a number; None when the platform has
      none of that name.
    """
    #  NativeResourceForIntegrationFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForIntegration(
    #      const QByteArray &resource)
    return self.uglySide.call(
        'ritual_cute_native_interface_function_for_integration',
        self._valueOf(resource),
    )

  @overload(QByteArray)
  def nativeResourceFunctionForContext(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForContextFunction
    QPlatformNativeInterface::nativeResourceFunctionForContext(const
    QByteArray &resource)': the function of C++ that takes a QOpenGLContext
    and gives what the system has behind it, as 'glxcontext' on X11.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address of the function, as a number; None when the platform has
      none of that name.
    """
    #  NativeResourceForContextFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForContext(const
    #      QByteArray &resource)
    return self.uglySide.call(
        'ritual_cute_native_interface_function_for_context',
        self._valueOf(resource),
    )

  @overload(QByteArray)
  def nativeResourceFunctionForScreen(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForScreenFunction
    QPlatformNativeInterface::nativeResourceFunctionForScreen(const
    QByteArray &resource)': the function of C++ that does something for a
    screen, as 'setappusertime' on X11.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address of the function, as a number; None when the platform has
      none of that name.
    """
    #  NativeResourceForScreenFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForScreen(const
    #      QByteArray &resource)
    return self.uglySide.call(
        'ritual_cute_native_interface_function_for_screen',
        self._valueOf(resource),
    )

  @overload(QByteArray)
  def nativeResourceFunctionForWindow(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForWindowFunction
    QPlatformNativeInterface::nativeResourceFunctionForWindow(const
    QByteArray &resource)': the function of C++ that does something for a
    window, as 'setmargins' on Wayland.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address of the function, as a number; None when the platform has
      none of that name.
    """
    #  NativeResourceForWindowFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForWindow(const
    #      QByteArray &resource)
    return self.uglySide.call(
        'ritual_cute_native_interface_function_for_window',
        self._valueOf(resource),
    )

  @overload(QByteArray)
  def nativeResourceFunctionForBackingStore(
      self,
      resource: QByteArray,
  ) -> Optional[int]:
    """
    Calls Qt's 'NativeResourceForBackingStoreFunction
    QPlatformNativeInterface::nativeResourceFunctionForBackingStore(const
    QByteArray &resource)': the function of C++ that does something for a
    QBackingStore; no platform of Qt 6.12 has one.

    Parameters
    ----------

    resource : QByteArray
      The name of what is asked for. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address of the function, as a number; None when the platform has
      none of that name.
    """
    #  NativeResourceForBackingStoreFunction
    #      QPlatformNativeInterface::nativeResourceFunctionForBackingStore(
    #      const QByteArray &resource)
    return self.uglySide.call(
        'ritual_cute_native_interface_function_for_backing_store',
        self._valueOf(resource),
    )

  @overload(QByteArray)
  def platformFunction(self, function: QByteArray) -> Optional[int]:
    """
    Calls Qt's 'QFunctionPointer QPlatformNativeInterface::platformFunction(
    const QByteArray &function) const': a function of C++ the platform has
    under a name. 'QGuiApplication.platformFunction' asks for the same.

    Parameters
    ----------

    function : QByteArray
      The name of the function. Passed on as a value: Qt reads the C++
      QByteArray, which stays Python's own.

    Returns
    -------

    Optional[int]
      The address of the function, as a number; None when the platform has
      none of that name.
    """
    #  QFunctionPointer QPlatformNativeInterface::platformFunction(const
    #      QByteArray &function) const
    return self.uglySide.call(
        'ritual_cute_native_interface_platform_function',
        self._valueOf(function),
    )

  @overload(QPlatformWindow, str)
  def windowPropertyChanged(
      self,
      window: QPlatformWindow,
      propertyName: str,
  ) -> None:
    """
    Calls Qt's 'void QPlatformNativeInterface::windowPropertyChanged(
    QPlatformWindow *window, const QString &propertyName)': the signal
    Wayland sends as the system changes a property of a window.

    Parameters
    ----------

    window : QPlatformWindow
      Passed on as the address of the C++ object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlatformNativeInterface::windowPropertyChanged(QPlatformWindow
    #      *window, const QString &propertyName)
    self.uglySide.call(
        'ritual_cute_native_interface_window_property_changed',
        self._lentAddressOf(window), propertyName,
    )
