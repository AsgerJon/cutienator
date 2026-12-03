"""DBusWire writes the messages of the carrier between programs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import json
import struct
from typing import TYPE_CHECKING

from ..cute import CuteNumber
from ._d_bus_typed import DBusTyped
from ._d_bus_types import DBusTypes

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple


class DBusWire:
  """
  Writes and reads the messages the carrier sends between programs
  where no D-Bus runs, as on Windows and macOS; see 'DBusCarrier'. A
  message is a dict of JSON, sent as its length in four bytes and its
  text. Each value in it is written by the type its hint names, the
  same types as D-Bus has, and goes with its signature, so the program
  reading it reads it in exactly that type:

  - bool, a whole number of any size, float and text as JSON has them;
  - bytes as {'b64': ...}; an object path or a signature as its text;
  - an array or a struct as a list; a dict as a list of [key, value];
  - a variant ('v') as {'sig': ..., 'value': ...}: the signature of what
    it holds, as 'DBusTyped' names it or Python's type guesses it.

  An open file ('h') does not go over the carrier: only D-Bus passes
  files between programs.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def toWire(value: Any, hint: Any) -> Any:
    """
    Gives a value of Python as the carrier writes it, by its hint; see
    the class. The value fits its hint; see 'DBusTypes.fits'.

    Raises
    ------

    TypeError
      The hint names an open file, which the carrier does not pass.
    """
    from . import QDBusObjectPath, QDBusSignature, QDBusUnixFileDescriptor
    if DBusTypes._isAny(hint):
      if isinstance(value, DBusTyped):
        inner, innerHint = value.getValue(), value.getHint()
      else:
        inner = DBusTypes.readValue(value, hint)
        innerHint = DBusTypes.guessHint(inner)
      return {'sig': DBusTypes.signatureOf(innerHint),
              'value': DBusWire.toWire(inner, innerHint)}
    if hint is QDBusUnixFileDescriptor:
      raise TypeError('An open file goes from program to program over '
                      'D-Bus only, not over the carrier.')
    if hint is bool:
      return bool(value)
    if hint is float:
      return float(value)
    if hint is int or (isinstance(hint, type) and issubclass(
        hint, CuteNumber)):
      return int(value)
    if hint is str:
      return str(value)
    if hint is bytes:
      return {'b64': base64.b64encode(bytes(value)).decode('ascii')}
    if hint is QDBusObjectPath:
      return value if isinstance(value, str) else value.path()
    if hint is QDBusSignature:
      return value if isinstance(value, str) else value.signature()
    origin, inside = DBusTypes._readHint(hint)
    if origin is dict:
      keyHint, valueHint = inside if inside else (str, object)
      return [[DBusWire.toWire(key, keyHint),
               DBusWire.toWire(each, valueHint)]
              for key, each in value.items()]
    if origin is list or (origin is tuple and len(inside) == 2
                          and inside[1] is Ellipsis):
      element = inside[0] if inside else object
      return [DBusWire.toWire(each, element) for each in value]
    if origin is tuple:
      return [DBusWire.toWire(each, kind)
              for each, kind in zip(value, inside)]
    return value

  @staticmethod
  def fromWire(data: Any, hint: Any) -> Any:
    """Gives a value the carrier wrote as Python has it, by its hint:
    the way back of 'toWire'."""
    from . import QDBusObjectPath, QDBusSignature
    if DBusTypes._isAny(hint):
      innerHint = DBusTypes.hintOf(data['sig'])
      return DBusWire.fromWire(data['value'], innerHint)
    if hint is bytes:
      return base64.b64decode(data['b64'])
    if hint is QDBusObjectPath:
      return QDBusObjectPath(data)
    if hint is QDBusSignature:
      return QDBusSignature(data)
    if hint is float:
      return float(data)
    origin, inside = DBusTypes._readHint(hint)
    if origin is dict:
      keyHint, valueHint = inside if inside else (str, object)
      return {DBusWire.fromWire(key, keyHint):
              DBusWire.fromWire(each, valueHint) for key, each in data}
    if origin is list:
      element = inside[0] if inside else object
      return [DBusWire.fromWire(each, element) for each in data]
    if origin is tuple:
      if len(inside) == 2 and inside[1] is Ellipsis:
        return (*(DBusWire.fromWire(each, inside[0]) for each in data),)
      return (*(DBusWire.fromWire(each, kind)
                for each, kind in zip(data, inside)),)
    return data

  @staticmethod
  def writeValues(values: List[Any], hints: List[Any]) -> Dict[str, Any]:
    """Gives values and their signatures as a message carries them:
    {'sigs': [...], 'args': [...]}."""
    return {'sigs': [DBusTypes.signatureOf(hint) for hint in hints],
            'args': [DBusWire.toWire(value, hint)
                     for value, hint in zip(values, hints)]}

  @staticmethod
  def readValues(message: Dict[str, Any]) -> List[Any]:
    """Gives the values a message carries, each by its signature."""
    return [DBusWire.fromWire(value, DBusTypes.hintOf(signature))
            for value, signature in zip(message.get('args', []),
                                        message.get('sigs', []))]

  @staticmethod
  def frame(message: Dict[str, Any]) -> bytes:
    """Gives a message as the carrier sends it: its length in four
    bytes, then its text."""
    text = json.dumps(message, separators=(',', ':')).encode('utf-8')
    return struct.pack('>I', len(text)) + text

  @staticmethod
  def readFrames(buffer: bytes) -> Tuple[List[Dict[str, Any]], bytes]:
    """Gives the whole messages at the front of what was read, and what
    is left of a message not yet whole."""
    messages = []  # type: List[Dict[str, Any]]
    while len(buffer) >= 4:
      length = struct.unpack('>I', buffer[:4])[0]
      if len(buffer) < 4 + length:
        break
      messages.append(json.loads(buffer[4:4 + length].decode('utf-8')))
      buffer = buffer[4 + length:]
    return messages, buffer
