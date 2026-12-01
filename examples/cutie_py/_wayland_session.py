"""WaylandSession lets the compositor of Wayland put the windows of Cute
IDE back where they were."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtGui import QGuiApplication, QNativeInterface

from ._session import Session

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Mapping

  from cutienator.QtWidgets import QWidget


class WaylandSession:
  """
  Lets the compositor of Wayland put the windows of CutiePy back where
  they were. Wayland gives a program no say in where its windows go, so
  'restoreGeometry' brings back their sizes alone. Through Wayland's
  'xdg-session-management' (KWin has it), the compositor keeps a session
  of a program's windows instead, each by a name the program gives it
  before it first shows, and puts each back at the next start of that
  session.

  'getArguments' gives the arguments for QApplication: those given, and
  '-session' with the id kept, where one is kept and Qt runs on Wayland.
  'keepId' writes down the id the compositor gave, once QApplication is
  made. 'nameWindow' names a window before it first shows. Off Wayland,
  or with a compositor without the protocol, Qt starts no session:
  nothing is kept, and the names go to no one.

  The id is kept in 'wayland_session.txt' beside the session of Cute
  IDE. Deleted, the compositor starts a new session, the windows where
  it puts new ones.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getDefaultPath() -> str:
    """Gives where the id is kept: beside the session of CutiePy."""
    folder = os.path.dirname(Session.getDefaultPath())
    return os.path.join(folder, 'wayland_session.txt')

  @staticmethod
  def isWayland(environment: Optional[Mapping[str, str]] = None) -> bool:
    """Tells whether Qt will run on Wayland, before QApplication is made:
    there is a display of Wayland, and 'QT_QPA_PLATFORM' names none or
    Wayland first."""
    environment = os.environ if environment is None else environment
    if not environment.get('WAYLAND_DISPLAY'):
      return False
    platform = environment.get('QT_QPA_PLATFORM', '')
    return not platform or platform.startswith('wayland')

  @staticmethod
  def nameWindow(widget: QWidget, name: str) -> None:
    """
    Names a window for the compositor of Wayland, which puts it back
    where it was when a window of that name shows again in the session.
    It takes effect only before the window first shows: Qt gives the
    name to the compositor as it shows. Off Wayland it does nothing.

    Raises
    ------

    RuntimeError
      On Wayland, Qt gave no 'QWaylandWindow' for the window.
    """
    if QGuiApplication.platformName() != 'wayland':
      return
    widget.winId()
    #  The template 'QWindow::nativeInterface<QWaylandWindow>()' asks
    #  'resolveInterface' with the name and revision of the interface.
    address = widget.windowHandle().resolveInterface('QWaylandWindow', 1)
    if address is None:
      raise RuntimeError("Qt gave no 'QWaylandWindow' for the window "
                         "'%s' on Wayland." % name)
    WaylandWindow = QNativeInterface.Private.QWaylandWindow
    WaylandWindow._cuteAt(address).setSessionRestoreId(name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __id_path__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """Gives the file the id is kept in."""
    return self.__id_path__

  def readId(self) -> str:
    """Gives the id kept, or '' when none is."""
    try:
      with open(self.__id_path__, encoding='utf-8') as kept:
        return kept.read().strip()
    except FileNotFoundError:
      return ''

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, path: Optional[str] = None) -> None:
    """The id kept at a path, beside the session of CutiePy by
    default."""
    self.__id_path__ = path or self.getDefaultPath()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getArguments(self, arguments: List[str],
                   environment: Optional[Mapping[str, str]] = None,
                   ) -> List[str]:
    """Gives the arguments for QApplication: those given, and '-session'
    with the id kept, where one is kept, Qt runs on Wayland and they name
    no session already."""
    arguments = list(arguments)
    kept = self.readId()
    if kept and '-session' not in arguments and self.isWayland(
        environment):
      arguments += ['-session', kept]
    return arguments

  def keepId(self, application: QGuiApplication) -> None:
    """Writes down the id of the session the compositor gave, for the
    next start; on Wayland only, and only when there is one."""
    if QGuiApplication.platformName() != 'wayland':
      return
    given = application.sessionId()
    if not given or given == self.readId():
      return
    os.makedirs(os.path.dirname(self.__id_path__), exist_ok=True)
    with open(self.__id_path__, 'w', encoding='utf-8') as kept:
      kept.write(given + '\n')
