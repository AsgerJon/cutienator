"""SessionEvents tells when the computer sleeps and the screen locks."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import threading
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional

#  The messages of Windows the hidden window takes, and their kinds.
WM_QUERYENDSESSION = 0x0011
WM_POWERBROADCAST = 0x0218
WM_WTSSESSION_CHANGE = 0x02B1
PBT_APMSUSPEND = 0x0004
PBT_APMRESUMESUSPEND = 0x0007
PBT_APMRESUMEAUTOMATIC = 0x0012
WTS_SESSION_LOCK = 0x7
WTS_SESSION_UNLOCK = 0x8
NOTIFY_FOR_THIS_SESSION = 0
#  The notifications of macOS, each with the kind and value it tells.
MAC_WORKSPACE = (
    ('NSWorkspaceWillSleepNotification', 'sleep', True),
    ('NSWorkspaceDidWakeNotification', 'sleep', False),
    ('NSWorkspaceWillPowerOffNotification', 'shutdown', True),
)
MAC_DISTRIBUTED = (
    ('com.apple.screenIsLocked', 'lock', True),
    ('com.apple.screenIsUnlocked', 'lock', False),
)
#  The library of macOS that locks the screen, as the menu of the user
#  does.
MAC_LOGIN = '/System/Library/PrivateFrameworks/login.framework/Versions/' \
            'Current/login'


class SessionEvents:
  """
  Tells, where no D-Bus runs, what D-Bus tells on Linux of the session:
  that the computer goes to sleep and wakes, that it shuts down, and that
  the screen locks and unlocks. 'LoginTranslator' and
  'ScreenSaverTranslator' speak through it for 'org.freedesktop.login1'
  and 'org.freedesktop.ScreenSaver'.

    SessionEvents.shared().listen(lambda kind, value: ...)

  Each function listening is called in the thread of Qt's loop with the
  kind, 'sleep', 'shutdown' or 'lock', and True as it begins, False as
  it ends ('shutdown' only begins).

  - Windows: a hidden window of its own, in a thread of its own, takes
    the messages Windows sends every top-level window: of power
    ('WM_POWERBROADCAST'), of the session ('WM_WTSSESSION_CHANGE', once
    registered for them) and of the end of the session.
  - macOS: the notifications of NSWorkspace, of sleep, waking and power
    off, and the distributed ones of the screen locking, through PyObjC
    ('pyobjc-framework-Cocoa', installed by 'cutienator[native]').
  - Elsewhere, as on Linux with no D-Bus running, nothing tells these:
    no function listening is ever called.

  The watching starts as the first function listens. 'announce' tells
  the functions listening, as the watching does; a test calls it to act
  as the system. 'lockScreen' locks the screen.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The one of the program.
  __shared_events__ = None

  #  Private Variables
  #  The functions listening; whether the watching started; whether the
  #  screen is locked, as last told; what keeps the watching alive: the
  #  thread of the hidden window of Windows and its handle, or the
  #  observers of macOS.
  __event_listeners__ = None
  __watching_started__ = False
  __screen_locked__ = False
  __watch_thread__ = None
  __window_handle__ = None
  __mac_observers__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """Events with no function listening and no watching yet; see
    'shared'."""
    self.__event_listeners__ = []

  @classmethod
  def shared(cls) -> SessionEvents:
    """Gives the events of the program, made at the first ask."""
    if cls.__shared_events__ is None:
      cls.__shared_events__ = cls()
    return cls.__shared_events__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def listen(self, listener: Callable) -> None:
    """
    Calls the function with the kind and the value of each event; the
    watching of the system starts with the first.

    Raises
    ------

    NotImplementedError
      On macOS, PyObjC's Cocoa is not installed.

    OSError
      Windows refused the hidden window.
    """
    if listener not in self.__event_listeners__:
      self.__event_listeners__.append(listener)
    self.start()

  def unlisten(self, listener: Callable) -> bool:
    """Stops calling the function; False when it was not called."""
    if listener not in self.__event_listeners__:
      return False
    self.__event_listeners__.remove(listener)
    return True

  def isWatching(self) -> bool:
    """Says whether the system is watched: True once started on Windows
    and macOS."""
    return self.__watching_started__

  def isLocked(self) -> bool:
    """Says whether the screen is locked, as last told; False until
    told."""
    return self.__screen_locked__

  def announce(self, kind: str, value: bool) -> None:
    """Tells each function listening of an event; in the thread of
    Qt's loop."""
    if kind == 'lock':
      self.__screen_locked__ = bool(value)
    for listener in [*self.__event_listeners__]:
      listener(kind, bool(value))

  def start(self) -> None:
    """
    Starts watching the system, once; nothing where no system's own
    means are known. See 'listen'.

    Raises
    ------

    NotImplementedError
      On macOS, PyObjC's Cocoa is not installed.

    OSError
      Windows refused the hidden window.
    """
    if self.__watching_started__:
      return
    if sys.platform == 'win32':
      self._startWindows()
    elif sys.platform == 'darwin':
      self._startMac()
    else:
      return
    self.__watching_started__ = True

  @staticmethod
  def lockScreen() -> None:
    """
    Locks the screen, as the system's own menu does.

    Raises
    ------

    NotImplementedError
      The system has no means of its own for it that cutienator knows:
      on Linux the desktop locks it, through D-Bus.

    OSError
      The system refused.
    """
    import ctypes
    if sys.platform == 'win32':
      if not ctypes.windll.user32.LockWorkStation():
        raise ctypes.WinError()
      return
    if sys.platform == 'darwin':
      ctypes.CDLL(MAC_LOGIN).SACLockScreenImmediate()
      return
    infoSpec = """Locking the screen is the desktop's on Linux, through
    D-Bus ('org.freedesktop.ScreenSaver'), which is not connected."""
    raise NotImplementedError(' '.join(infoSpec.split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _tell(self, kind: str, value: bool) -> None:
    """Tells of an event from a thread of the system: queued to the
    thread of Qt's loop."""
    from ..native import MainThread
    MainThread.call(self.announce, kind, value)

  def _startWindows(self) -> None:
    """
    Makes the hidden window of Windows in a thread of its own, which
    runs its messages; see the class.

    Raises
    ------

    OSError
      Windows refused the window.
    """
    made = {}  # type: dict
    ready = threading.Event()
    thread = threading.Thread(target=self._runWindows,
                              args=(made, ready), daemon=True,
                              name='cutienator session events')
    thread.start()
    ready.wait(10)
    if made.get('error') is not None:
      raise made['error']
    if not made.get('window'):
      raise OSError('The hidden window of the session events was not '
                    'made in time.')
    self.__watch_thread__ = thread
    self.__window_handle__ = made['window']

  def _runWindows(self, made: dict, ready: threading.Event) -> None:
    """The thread of the hidden window: makes it and runs its messages
    for as long as the program runs."""
    import ctypes
    from ctypes import wintypes
    try:
      user32 = ctypes.WinDLL('user32', use_last_error=True)
      kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
      wtsapi32 = ctypes.WinDLL('wtsapi32', use_last_error=True)
      result = ctypes.c_ssize_t
      procedureType = ctypes.WINFUNCTYPE(
          result, wintypes.HWND, wintypes.UINT, wintypes.WPARAM,
          wintypes.LPARAM)

      class WindowClass(ctypes.Structure):
        """Windows' WNDCLASSW."""
        _fields_ = [('style', wintypes.UINT),
                    ('lpfnWndProc', procedureType),
                    ('cbClsExtra', ctypes.c_int),
                    ('cbWndExtra', ctypes.c_int),
                    ('hInstance', wintypes.HINSTANCE),
                    ('hIcon', wintypes.HICON),
                    ('hCursor', wintypes.HANDLE),
                    ('hbrBackground', wintypes.HBRUSH),
                    ('lpszMenuName', wintypes.LPCWSTR),
                    ('lpszClassName', wintypes.LPCWSTR)]

      user32.DefWindowProcW.argtypes = [
          wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
      user32.DefWindowProcW.restype = result
      user32.RegisterClassW.argtypes = [ctypes.POINTER(WindowClass)]
      user32.RegisterClassW.restype = wintypes.ATOM
      user32.CreateWindowExW.argtypes = [
          wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR,
          wintypes.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int,
          ctypes.c_int, wintypes.HWND, wintypes.HMENU, wintypes.HINSTANCE,
          wintypes.LPVOID]
      user32.CreateWindowExW.restype = wintypes.HWND
      user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG),
                                     wintypes.HWND, wintypes.UINT,
                                     wintypes.UINT]
      user32.GetMessageW.restype = wintypes.BOOL
      kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
      kernel32.GetModuleHandleW.restype = wintypes.HMODULE
      wtsapi32.WTSRegisterSessionNotification.argtypes = [
          wintypes.HWND, wintypes.DWORD]
      wtsapi32.WTSRegisterSessionNotification.restype = wintypes.BOOL

      def procedure(window: Any, message: int, wParam: int,
                    lParam: int) -> int:
        if message == WM_POWERBROADCAST:
          if wParam == PBT_APMSUSPEND:
            self._tell('sleep', True)
          elif wParam in (PBT_APMRESUMESUSPEND, PBT_APMRESUMEAUTOMATIC):
            self._tell('sleep', False)
          return 1
        if message == WM_WTSSESSION_CHANGE:
          if wParam == WTS_SESSION_LOCK:
            self._tell('lock', True)
          elif wParam == WTS_SESSION_UNLOCK:
            self._tell('lock', False)
          return 0
        if message == WM_QUERYENDSESSION:
          self._tell('shutdown', True)
          return 1
        return user32.DefWindowProcW(window, message, wParam, lParam)

      callback = procedureType(procedure)
      instance = kernel32.GetModuleHandleW(None)
      windowClass = WindowClass()
      windowClass.lpfnWndProc = callback
      windowClass.hInstance = instance
      windowClass.lpszClassName = 'CutienatorSessionEvents'
      user32.RegisterClassW(ctypes.byref(windowClass))
      window = user32.CreateWindowExW(
          0, windowClass.lpszClassName, 'cutienator session events', 0,
          0, 0, 0, 0, None, None, instance, None)
      if not window:
        raise ctypes.WinError(ctypes.get_last_error())
      if not wtsapi32.WTSRegisterSessionNotification(
          window, NOTIFY_FOR_THIS_SESSION):
        raise ctypes.WinError(ctypes.get_last_error())
      made['window'] = window
    except BaseException as error:
      made['error'] = error
      ready.set()
      return
    ready.set()
    message = wintypes.MSG()
    while user32.GetMessageW(ctypes.byref(message), None, 0, 0) > 0:
      user32.TranslateMessage(ctypes.byref(message))
      user32.DispatchMessageW(ctypes.byref(message))

  def _startMac(self) -> None:
    """
    Observes the notifications of macOS; see the class.

    Raises
    ------

    NotImplementedError
      PyObjC's Cocoa is not installed.
    """
    from ..native import NativeLibrary
    purpose = 'the events of sleep and of the screen lock on macOS'
    appKit = NativeLibrary.load('AppKit', 'pyobjc-framework-Cocoa',
                                purpose)
    foundation = NativeLibrary.load('Foundation', 'pyobjc-framework-Cocoa',
                                    purpose)
    observers = []  # type: List[Any]
    centers = (
        (appKit.NSWorkspace.sharedWorkspace().notificationCenter(),
         MAC_WORKSPACE),
        (foundation.NSDistributedNotificationCenter.defaultCenter(),
         MAC_DISTRIBUTED),
    )
    for center, told in centers:
      for name, kind, value in told:
        def observed(note: Any, kind: str = kind,
                     value: bool = value) -> None:
          self._tell(kind, value)

        observers.append((center, observed,
                          center.addObserverForName_object_queue_usingBlock_(
                              name, None, None, observed)))
    self.__mac_observers__ = observers
