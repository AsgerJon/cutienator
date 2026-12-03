"""SignalEmitter emits a signal of an object when called."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class SignalEmitter:
  """
  Emits a signal of an object, by its name, when called with its
  values: what a D-Bus signal connected as '2changed(QString)' calls
  where no D-Bus runs, so the carrier emits the signal of the object as
  Qt would on D-Bus. Two of the same object and name are equal, so
  'disconnect' finds the connection 'connect' made.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The object and the name of its signal.
  __emitter_object__ = None
  __emitter_name__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, target: Any, name: str) -> None:
    """The signal of the name of the object."""
    self.__emitter_object__ = target
    self.__emitter_name__ = name

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, *values: Any) -> None:
    """Emits the signal with the values."""
    getattr(self.__emitter_object__, self.__emitter_name__).emit(*values)

  def __eq__(self, other: Any) -> bool:
    """Equal to an emitter of the same object and name."""
    if not isinstance(other, SignalEmitter):
      return NotImplemented
    return (self.__emitter_object__ is other.__emitter_object__
            and self.__emitter_name__ == other.__emitter_name__)

  def __hash__(self) -> int:
    """Hashed by the object and the name."""
    return hash((id(self.__emitter_object__), self.__emitter_name__))

  def __repr__(self) -> str:
    """Names the signal."""
    return '<SignalEmitter %s of %r>' % (self.__emitter_name__,
                                         self.__emitter_object__)
