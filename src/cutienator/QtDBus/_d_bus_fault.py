"""DBusFault is an error of D-Bus, as Python raises it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class DBusFault(RuntimeError):
  """
  An error of D-Bus, with its name, as 'org.freedesktop.DBus.Error.
  UnknownMethod', and its text: what a call answered with an error
  raises, and what a service raises to answer a call with one. It is a
  RuntimeError, as an answer that is an error was before it.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The name of the error and its text; and what the program's own code
  #  raised, for a service whose method raised, which is raised where
  #  Python is once the caller has its answer.
  __fault_name__ = None
  __fault_text__ = None
  __program_error__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, name: str, text: str,
               programError: Optional[BaseException] = None) -> None:
    """The error of the name, with its text, and what the program's own
    code raised, when it did."""
    RuntimeError.__init__(self, '%s: %s' % (name, text))
    self.__fault_name__ = name
    self.__fault_text__ = text
    self.__program_error__ = programError

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """Gives the name of the error."""
    return self.__fault_name__

  def getText(self) -> str:
    """Gives the text of the error."""
    return self.__fault_text__

  def keepProgramError(self) -> None:
    """Keeps what the program's own code raised, if it did, to be raised
    where Python is, as 'Rituals.keepException' keeps it: once the
    caller has its answer."""
    if self.__program_error__ is not None:
      from ..occult import Rituals
      Rituals.keepException(self.__program_error__)
