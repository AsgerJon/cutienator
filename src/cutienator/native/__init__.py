"""
The 'cutienator.native' package lets a program of cutienator use the
system's own libraries through the projects that reach them from
Python: PyObjC on macOS, PyWinRT on Windows, and D-Bus, which cutienator
has itself, on Linux. They are optional: 'pip install
cutienator[native]' installs PyObjC's core on macOS and PyWinRT's
runtime on Windows; the frameworks and namespaces a program uses are
installed by it, as 'pyobjc-framework-MediaPlayer' or
'winrt-Windows.Media.Control'. Without them cutienator works, and only
what uses them raises NotImplementedError, naming the package.

  from winrt.windows.media.control import (
      GlobalSystemMediaTransportControlsSessionManager as Sessions)
  from cutienator.native import MainThread, NativeTasks

  def onSessions(sessions):
    playing = sessions.get_current_session()
    ...

  NativeTasks.later(Sessions.request_async(), onSessions)

What it gives:

- 'MainThread': runs a function in the thread of Qt's loop, from any
  thread, as events of the systems come in threads of their own.
- 'NativeTasks': awaits what a library gives to be awaited, beside Qt's
  loop, as PyWinRT's operations.
- 'CuteLoop': runs coroutines of asyncio on Qt's own loop, where they may
  work with windows: 'asyncio.run(main(), loop_factory=CuteLoop)'.
- 'CuteSelector': what 'CuteLoop' has Qt watch its sockets by.
- 'NativeValue': turns values of cutienator into plain values of Python,
  which the libraries take.
- 'NativeWindow': the system's own window of a widget, as PyObjC's
  NSView or Windows' HWND.
- 'NativeLibrary': brings in a module of the libraries when cutienator
  uses it. Where one is not installed, nothing fails until it is used,
  which raises NotImplementedError naming the package to install.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._native_library import NativeLibrary
from ._main_thread import MainThread
from ._native_tasks import NativeTasks
from ._cute_selector import CuteSelector
from ._cute_loop import CuteLoop
from ._native_value import NativeValue
from ._native_window import NativeWindow

__all__ = (
    'NativeLibrary',
    'MainThread',
    'NativeTasks',
    'CuteSelector',
    'CuteLoop',
    'NativeValue',
    'NativeWindow',
)
