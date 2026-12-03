"""NativeWindow gives the system's own window of a widget or window."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class NativeWindow:
  """
  Gives the system's own window of a QWidget or QWindow, as a system's
  library takes it where it acts on one window: on macOS the NSView of
  PyObjC, on Windows the number of the window, its HWND, as PyWinRT's
  interop functions take it, elsewhere the number Qt gives, as 'winId'.

    view = NativeWindow.handleOf(widget)
    view.window().setTitle_('Now playing')        # macOS, PyObjC

  What to expect
  --------------

  - Asking makes the window of the system, as 'winId' does in Qt.
  - On macOS, PyObjC must be installed; where it is not, asking raises
    NotImplementedError, naming the package; see 'NativeLibrary'.
  - Anything but a QWidget or QWindow raises worktoy's TypeException.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def handleOf(widget: Any) -> Any:
    """
    Gives the system's own window of a QWidget or QWindow; see the
    class.

    Raises
    ------

    TypeException
      Not a QWidget or QWindow.
    """
    from ..QtGui import QWindow
    from ..QtWidgets import QWidget
    if not isinstance(widget, (QWidget, QWindow)):
      raise TypeException('widget', widget, QWidget, QWindow)
    number = widget.winId()
    if sys.platform == 'darwin':
      from ._native_library import NativeLibrary
      objc = NativeLibrary.load('objc', 'pyobjc-core',
                                'the NSView of a widget on macOS')
      return objc.objc_object(c_void_p=number)
    return number
