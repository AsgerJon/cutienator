"""
Qt's function 'Qt3DExtras::setupWindowSurface', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..Qt3DRender import API
from ..QtGui import QWindow


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QWindow, API)
  def setupWindowSurface(window: QWindow, api: API) -> None:
    """
    Calls Qt's 'void Qt3DExtras::setupWindowSurface(QWindow *window,
    Qt3DRender::API api) noexcept': makes a window of a program ready for
    Qt 3D to draw on, as Qt3DWindow does for itself, before it is shown. It
    sets the type and the format of its surface.

    Qt sets more, for the whole program: the default format of surfaces, and
    the variables of the environment 'QT3D_RENDERER' and 'QSG_RHI_BACKEND',
    by which Qt 3D and Qt Quick choose what draws. Where 'QSG_RHI_BACKEND'
    names one already, that is taken and 'api' is not.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-qt3dwindow.html

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object, which Qt does not keep.
      None is not taken: Qt writes into the window without a look.

    api : API
      What draws, a member of Qt3DRender.API. Passed on as its number.
    """
    #  void Qt3DExtras::setupWindowSurface(QWindow *window, Qt3DRender::API)
    #      noexcept
    Rituals.callFrom(
        'Qt3DExtras', 'ritual_cute_setup_window_surface',
        CuteMixin._lentAddressOf(window), api.value,
    )


setupWindowSurface = _Function.setupWindowSurface
