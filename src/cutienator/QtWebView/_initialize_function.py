"""
Qt's function 'QtWebView::initialize', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload()
  def initialize() -> None:
    """
    Calls Qt's 'void QtWebView::initialize()', which a program calls right
    before it makes its application, so that the engine showing the pages is
    found ready. Where Qt's libraries are opened while a program runs, as
    Python opens them, Qt does this by itself as the application is made, and
    the function does nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwebview.html#initialize
    """
    #  void QtWebView::initialize()
    Rituals.callFrom('QtWebView', 'ritual_cute_web_view_initialize')


initialize = _Function.initialize
