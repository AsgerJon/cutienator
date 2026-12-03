"""DBusTyped is a value inside a variant of D-Bus, with its type."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class DBusTyped:
  """
  A value to go inside a variant of D-Bus ('v') as exactly the type its
  hint names, where the variant alone would guess: a property of type
  'u' read through 'org.freedesktop.DBus.Properties.Get' goes out as a
  'uint32', not as the 'int64' a plain int would. 'DBusTypes' writes it
  so for D-Bus, and 'DBusWire' for the carrier.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The value and its hint.
  __typed_value__ = None
  __typed_hint__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, value: Any, hint: Any) -> None:
    """The value, to go out as the type its hint names."""
    self.__typed_value__ = value
    self.__typed_hint__ = hint

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getValue(self) -> Any:
    """Gives the value."""
    return self.__typed_value__

  def getHint(self) -> Any:
    """Gives the hint naming its type."""
    return self.__typed_hint__

  def __repr__(self) -> str:
    """Shows the value and its hint."""
    return 'DBusTyped(%r, %r)' % (self.__typed_value__, self.__typed_hint__)
