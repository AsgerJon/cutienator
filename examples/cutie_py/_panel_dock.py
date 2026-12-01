"""PanelDock is the dock of a panel of CutiePy, named for Wayland when
it is pulled out as a window of its own."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtWidgets import QDockWidget

from ._wayland_session import WaylandSession


class PanelDock(QDockWidget):
  """
  The dock of a panel of CutiePy. Pulled out as a window of its own on
  Wayland, it is named for the compositor by its object name before it
  shows, so that the compositor puts it back where it was, see
  'WaylandSession'.

  Qt shows a dock pulled out before it tells 'topLevelChanged', too late
  for a name; it makes the window of the dock first, which the dock
  hears of as 'WinIdChange', and names it then. Docked again, the window
  is gone, and pulled out again, the new one is named in its turn.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def event(self, event: QEvent) -> bool:
    """Names the window of the dock as it is made, when the dock is a
    window of its own; then handles the event as a dock does."""
    if event.type() == QEvent.Type.WinIdChange and self.isWindow():
      WaylandSession.nameWindow(self, 'panel: %s' % self.objectName())
    return super().event(event)
