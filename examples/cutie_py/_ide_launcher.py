"""IdeLauncher begins CutiePy: with the start window, to choose a
project, or with the last project, and goes between them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from ._ide_window import IdeWindow
from ._session import Session
from ._start_window import StartWindow
from ._wayland_session import WaylandSession

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class IdeLauncher:
  """
  Holds the windows of CutiePy, as Python must hold what it made for Qt
  to show: the 'StartWindow' and the 'IdeWindow' of the project open.

  'begin' opens a folder given; else, as the setting 'startWindow' says,
  the start window, or the last project as before. The start window
  opens the project chosen in an 'IdeWindow' and hides; File > Close
  Project in it closes it, asking first of what is not saved, and shows
  the start window again. The session file is read anew each time, as
  the window of a project writes it as it closes. On Wayland the two
  windows are named 'start' and 'project' for the compositor, which puts
  them back where they were, see 'WaylandSession'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __session_path__ = None
  __start_window__ = None
  __ide_window__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getStartWindow(self) -> StartWindow:
    """Gives the start window, made the first time it is asked for."""
    if self.__start_window__ is None:
      window = StartWindow()
      window.setOpenAction(self.openProject)
      window.setSetupAction(self._setUpEnvironment)
      WaylandSession.nameWindow(window, 'start')
      self.__start_window__ = window
    return self.__start_window__

  def getIdeWindow(self) -> Optional[IdeWindow]:
    """Gives the window of the project open, or None."""
    return self.__ide_window__

  def _loadSession(self) -> Session:
    """
    Reads the session file anew.

    Raises
    ------

    ValueError
      The file is not a session CutiePy wrote.
    """
    return Session.load(self.__session_path__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, sessionPath: Optional[str] = None) -> None:
    """Nothing shown yet; the session at a path, CutiePy's own by
    default; see 'begin'."""
    self.__session_path__ = sessionPath or Session.getDefaultPath()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def begin(self, folder: Optional[str] = None) -> None:
    """Opens a folder given; else the start window, or the last project
    where the setting 'startWindow' is off and there is one."""
    if folder is not None:
      self.openProject(os.path.abspath(folder))
      return
    session = self._loadSession()
    last = session.getFolder()
    if not session.getSettings().get('startWindow') and last and (
        os.path.isdir(last)):
      self.openProject(last)
      return
    self.showStart()

  def showStart(self) -> None:
    """Shows the start window, with the projects as the session has them
    now."""
    start = self.getStartWindow()
    start.setSession(self._loadSession())
    start.show()
    start.raise_()
    start.activateWindow()
    start.getSearchField().setFocus()

  def openProject(self, folder: str) -> None:
    """Opens a project in a window of its own, the start window hidden;
    a project open already is closed first, which may be refused."""
    if self.__ide_window__ is not None and not self.closeProject(False):
      return
    window = IdeWindow()
    window.setSession(self._loadSession())
    window.build()
    window.setCloseProjectAction(self.closeProject)
    window.restoreSession(folder)
    WaylandSession.nameWindow(window, 'project')
    window.show()
    self.__ide_window__ = window
    if self.__start_window__ is not None:
      self.__start_window__.hide()

  def _setUpEnvironment(self) -> None:
    """Makes the environment of the project open, see
    'IdeWindow.setUpEnvironment'."""
    if self.__ide_window__ is not None:
      self.__ide_window__.setUpEnvironment()

  def closeProject(self, showStart: bool = True) -> bool:
    """Closes the window of the project, asking first of what is not
    saved, and shows the start window; tells whether it closed."""
    window = self.__ide_window__
    if window is None:
      return True
    if showStart:
      self.showStart()
    if not window.close():
      if showStart:
        self.__start_window__.hide()
      return False
    window.deleteLater()
    self.__ide_window__ = None
    if showStart:
      self.showStart()
    return True
