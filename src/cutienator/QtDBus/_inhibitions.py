"""Inhibitions keep the computer from sleeping, and the screen on."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import itertools
import os
import sys
import threading
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional, Set, Tuple

#  The states of 'SetThreadExecutionState' of Windows.
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002
#  The libraries of macOS, the types of its assertions of power, and the
#  encoding of its strings.
MAC_CORE = '/System/Library/Frameworks/CoreFoundation.framework/' \
           'CoreFoundation'
MAC_IOKIT = '/System/Library/Frameworks/IOKit.framework/IOKit'
MAC_ASSERTIONS = {'idle': b'PreventUserIdleDisplaySleep',
                  'sleep': b'PreventUserIdleSystemSleep'}
MAC_UTF8 = 0x08000100
MAC_LEVEL_ON = 255
#  The kinds an inhibition keeps from happening.
KINDS = ('idle', 'sleep')


class Inhibitions:
  """
  Keeps the computer from what the user's idling brings, where no D-Bus
  runs, as on Windows and macOS, as the desktop does on Linux for
  'Inhibit' of 'org.freedesktop.ScreenSaver', of
  'org.freedesktop.PowerManagement.Inhibit' and of
  'org.freedesktop.login1', as a player of video asks while it plays:

  - 'idle': the screen saver, the screen going dark and locking, and the
    computer going to sleep.
  - 'sleep': the computer going to sleep; the screen may go dark.

  'inhibit' gives a number, 'release' takes it back; while any of a kind
  is held, the system is kept from it:

  - Windows: 'SetThreadExecutionState', called from the thread of Qt's
    loop, which lasts as long as the program.
  - macOS: an assertion of power of IOKit for each,
    'PreventUserIdleDisplaySleep' or 'PreventUserIdleSystemSleep', named
    by who asked and why, as 'pmset -g assertions' lists them.
  - Elsewhere, as on Linux with no D-Bus running, nothing can keep it:
    'inhibit' raises NotImplementedError.

  Only idling is kept from: the user may still put the computer to
  sleep or lock the screen. 'setBackend' puts a function in the place
  of the system's, called with the kinds held each time they change, as
  tests do.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The one of the program.
  __shared_inhibitions__ = None

  #  Private Variables
  #  What is held, by number: its kind, who and why, and its assertion on
  #  macOS; the next number; the function in the place of the system's;
  #  the functions told as what is held changes.
  __held_inhibitions__ = None
  __next_numbers__ = None
  __apply_function__ = None
  __held_listeners__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """Nothing held; see 'shared'."""
    self.__held_inhibitions__ = {}
    self.__next_numbers__ = itertools.count(1)
    self.__held_listeners__ = []

  @classmethod
  def shared(cls) -> Inhibitions:
    """Gives the inhibitions of the program, made at the first ask."""
    if cls.__shared_inhibitions__ is None:
      cls.__shared_inhibitions__ = cls()
    return cls.__shared_inhibitions__

  def setBackend(self, apply: Optional[Callable]) -> None:
    """Puts a function in the place of the system's, called with the
    set of kinds held each time it changes; None puts the system's
    back."""
    self.__apply_function__ = apply

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def inhibit(self, kind: str, who: str, why: str) -> int:
    """
    Keeps the system from a kind of idling until 'release' takes the
    number given back; see the class.

    Raises
    ------

    ValueError
      The kind is neither 'idle' nor 'sleep'.

    NotImplementedError
      This system has no means of its own for it that cutienator knows.

    OSError
      The system refused.
    """
    if kind not in KINDS:
      raise ValueError("An inhibition keeps from 'idle' or 'sleep', not "
                       "%r." % (kind,))
    assertion = None
    if self.__apply_function__ is None and sys.platform == 'darwin':
      assertion = self._assertMac(kind, '%s: %s' % (who, why))
    number = next(self.__next_numbers__)
    self.__held_inhibitions__[number] = (kind, who, why, assertion)
    try:
      self._apply()
    except BaseException:
      self.__held_inhibitions__.pop(number, None)
      raise
    return number

  def release(self, number: int) -> bool:
    """Gives back what 'inhibit' gave; False when it holds nothing."""
    held = self.__held_inhibitions__.pop(number, None)
    if held is None:
      return False
    if held[3] is not None:
      self._releaseMac(held[3])
    self._apply()
    return True

  def kindsHeld(self) -> Set[str]:
    """Gives the kinds held now."""
    return {held[0] for held in self.__held_inhibitions__.values()}

  def isHeld(self, kind: str) -> bool:
    """Says whether a kind is held now."""
    return kind in self.kindsHeld()

  def listen(self, listener: Callable) -> None:
    """Calls the function with the kinds held each time they change."""
    if listener not in self.__held_listeners__:
      self.__held_listeners__.append(listener)

  def releaseOnClose(self, kind: str, who: str, why: str) -> int:
    """
    Keeps the system from a kind of idling until the number of a file
    this gives is closed, as 'Inhibit' of 'org.freedesktop.login1'
    gives one: a pipe, whose other end a thread of its own reads until
    the file is closed, and then gives the inhibition back in the thread
    of Qt's loop.

    Raises
    ------

    ValueError, NotImplementedError, OSError
      As 'inhibit'.
    """
    from ..native import MainThread
    number = self.inhibit(kind, who, why)
    reading, writing = os.pipe()

    def wait() -> None:
      try:
        while os.read(reading, 64):
          pass
      except OSError:
        #  The other end went as the program closed it, as on Windows.
        pass
      finally:
        os.close(reading)
      MainThread.call(self.release, number)

    threading.Thread(target=wait, daemon=True,
                     name='cutienator inhibition %d' % number).start()
    return writing

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _apply(self) -> None:
    """
    Has the system keep from what is held now, and tells those
    listening.

    Raises
    ------

    NotImplementedError
      This system has no means of its own for it that cutienator knows.

    OSError
      Windows refused.
    """
    kinds = self.kindsHeld()
    if self.__apply_function__ is not None:
      self.__apply_function__(set(kinds))
    elif sys.platform == 'win32':
      self._applyWindows(kinds)
    elif sys.platform != 'darwin':
      infoSpec = """Keeping the computer awake is the desktop's on Linux,
      through D-Bus ('org.freedesktop.ScreenSaver'), which is not
      connected."""
      raise NotImplementedError(' '.join(infoSpec.split()))
    for listener in [*self.__held_listeners__]:
      listener(set(kinds))

  @staticmethod
  def _applyWindows(kinds: Set[str]) -> None:
    """
    Has Windows keep from what is held: its state of the thread of Qt's
    loop.

    Raises
    ------

    OSError
      Windows refused.
    """
    import ctypes
    state = ES_CONTINUOUS
    if kinds:
      state |= ES_SYSTEM_REQUIRED
    if 'idle' in kinds:
      state |= ES_DISPLAY_REQUIRED
    function = ctypes.windll.kernel32.SetThreadExecutionState
    function.argtypes = (ctypes.c_uint32,)
    function.restype = ctypes.c_uint32
    if not function(state):
      raise ctypes.WinError()

  @staticmethod
  def _assertMac(kind: str, name: str) -> int:
    """
    Makes an assertion of power of macOS, and gives its number.

    Raises
    ------

    OSError
      IOKit refused.
    """
    import ctypes
    core = ctypes.CDLL(MAC_CORE)
    iokit = ctypes.CDLL(MAC_IOKIT)
    core.CFStringCreateWithCString.argtypes = (
        ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32)
    core.CFStringCreateWithCString.restype = ctypes.c_void_p
    core.CFRelease.argtypes = (ctypes.c_void_p,)
    iokit.IOPMAssertionCreateWithName.argtypes = (
        ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_uint32))
    iokit.IOPMAssertionCreateWithName.restype = ctypes.c_int
    kindText = core.CFStringCreateWithCString(
        None, MAC_ASSERTIONS[kind], MAC_UTF8)
    nameText = core.CFStringCreateWithCString(
        None, name.encode('utf-8'), MAC_UTF8)
    number = ctypes.c_uint32(0)
    try:
      done = iokit.IOPMAssertionCreateWithName(
          kindText, MAC_LEVEL_ON, nameText, ctypes.byref(number))
    finally:
      core.CFRelease(kindText)
      core.CFRelease(nameText)
    if done != 0:
      raise OSError('IOKit refused the assertion of power: %d' % done)
    return number.value

  @staticmethod
  def _releaseMac(number: int) -> None:
    """Releases an assertion of power of macOS."""
    import ctypes
    iokit = ctypes.CDLL(MAC_IOKIT)
    iokit.IOPMAssertionRelease.argtypes = (ctypes.c_uint32,)
    iokit.IOPMAssertionRelease(number)
