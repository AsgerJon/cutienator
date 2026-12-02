"""
QDBusReply stands for the replies of Qt's D-Bus calls.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.mcls import BaseObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

  from . import QDBusError


class QDBusReply(BaseObject):
  """
  The reply of a call over D-Bus: the value the other program gave, or
  the error that came instead. Qt's 'QDBusReply<T>' is a pattern for one
  class for each kind of value, and so no class the dev tooling reads;
  this one class stands for all of them, as 'QList' stands for every
  kind of list. Functions of Qt that give a 'QDBusReply<T>' give one,
  as 'QDBusConnectionInterface.serviceOwner'.

    reply = bus.interface().serviceOwner('org.freedesktop.Notifications')
    if reply.isValid():
      print(reply.value())             # ':1.42'
    else:
      print(reply.error().message())

  This file is written by hand.

  What to expect
  --------------

  - 'isValid' says whether the call succeeded, as Qt's does.
  - 'value' gives the value of a call that succeeded: a 'str', a
    'bool', an 'int', a member of an enum, a 'QStringList' or a
    'QVariantMap', or None for a call that gives nothing, as
    'startService'. For a call that failed it raises 'RuntimeError',
    naming the error. Qt gives a value made from nothing instead, as an
    empty text or 0, which no program can tell from a real answer.
  - 'error' gives the 'QDBusError' of the reply, whose 'isValid' is
    False when the call succeeded, as Qt's is.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The value of a call that succeeded, and the error of the reply.
  __reply_value__ = None
  __reply_error__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, value: Any, error: QDBusError) -> None:
    """Holds the value of a reply and its error, as a function of Qt
    giving a 'QDBusReply<T>' made them; see 'cute_d_bus_reply.cpp'."""
    BaseObject.__init__(self)
    self.__reply_value__ = value
    self.__reply_error__ = error

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Shows the value of a reply that succeeded, else its error."""
    if self.isValid():
      return 'QDBusReply(%r)' % (self.__reply_value__,)
    error = self.__reply_error__
    return 'QDBusReply(error %s: %s)' % (error.name(), error.message())

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """Says whether the call succeeded, as Qt's 'bool
    QDBusReply::isValid() const' does: whether its error is none."""
    return not self.__reply_error__.isValid()

  def error(self) -> QDBusError:
    """Gives the error of the reply, as Qt's 'const QDBusError
    &QDBusReply::error() const' does; its 'isValid' is False when the
    call succeeded."""
    return self.__reply_error__

  def value(self) -> Any:
    """
    Gives the value the other program gave, as Qt's 'Type
    QDBusReply::value() const' does for a call that succeeded.

    Raises
    ------

    RuntimeError
      The call failed: the error is named. Qt would give a value made
      from nothing.
    """
    if not self.isValid():
      error = self.__reply_error__
      infoSpec = """The D-Bus call failed, so its reply has no value:
      %s: %s"""
      info = infoSpec % (error.name(), error.message())
      raise RuntimeError(' '.join(info.split()))
    return self.__reply_value__
