"""
Qt's function 'QQuickOpenGLUtils::resetOpenGLState', which belongs to no
class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ...cute import MetaCute
from ...occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload()
  def resetOpenGLState() -> None:
    """
    Calls Qt's 'void QQuickOpenGLUtils::resetOpenGLState()': sets the current
    OpenGL context back to what Qt Quick expects, after OpenGL calls of a
    program's own, as in 'beforeRendering' of a QQuickWindow. Only what Qt
    Quick changes itself is set back. With no current context it does
    nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickopenglutils.html#resetOpenGLState
    """
    #  void QQuickOpenGLUtils::resetOpenGLState()
    Rituals.callFrom('QtQuick', 'ritual_cute_reset_open_gl_state')


resetOpenGLState = _Function.resetOpenGLState
