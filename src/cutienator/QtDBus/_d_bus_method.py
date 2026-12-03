"""DBusMethod is a method of another program on D-Bus, as Python calls it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional

  from ._d_bus_remote import DBusRemote


class DBusMethod:
  """
  A method of another program on D-Bus, as a QDBusInterface gives it by
  its name:

    names = bus.ListNames()                  # waits for the answer
    bus.ListNames.later(onNames)             # does not wait
    bus.GetNameOwner.later(onOwner, 'org.example.Notes', failed=onError)

  Called, it waits for the answer and gives it: None for nothing, the
  value for one, a tuple for more. 'later' gives back at once, and calls
  'callback' with the values of the answer when it comes, as Qt's loop
  runs: none, one, or each of more. An answer that is an error goes to
  'failed', as a RuntimeError naming it, or, with no 'failed', is raised
  where Python was. See 'DBusRemote'.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The remote calling it, and the name of the method.
  __method_remote__ = None
  __method_name__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, remote: DBusRemote, name: str) -> None:
    """The method of the name, called through the remote."""
    self.__method_remote__ = remote
    self.__method_name__ = name

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, *args: Any) -> Any:
    """Calls the method and waits for its answer; see the class."""
    return self.__method_remote__.call(self.__method_name__, args)

  def __repr__(self) -> str:
    """Names the method."""
    return '<DBusMethod %s>' % self.__method_name__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def later(self, callback: Callable, *args: Any,
            failed: Optional[Callable] = None) -> None:
    """Calls the method without waiting; 'callback' gets the values of
    the answer when it comes, 'failed' the RuntimeError of an error;
    see the class."""
    self.__method_remote__.callLater(
        self.__method_name__, callback, args, failed)
