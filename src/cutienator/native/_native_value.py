"""NativeValue turns values of cutienator into the plain ones of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class NativeValue:
  """
  Turns a value of cutienator into the plain value of Python a system's
  library takes, as PyObjC on macOS and PyWinRT on Windows take str,
  bytes, numbers, lists and dicts and make their own of them:

    NSString.stringWithString_(NativeValue.toNative(text))

  - text, numbers, bool, bytes and None as they are;
  - a QVariant as what it holds, see 'CuteValue.fromVariant'; an
    invalid QVariant, as 'QSettings.value' gives for a missing key,
    None;
  - a list of Qt, a QStringList, a list or tuple: a list of each value
    turned; a QMap, a QHash or a dict: a dict of each key and value
    turned;
  - a QByteArray bytes; a QUrl its text; a sized number, as 'quint32',
    an int; an enum or flags of Qt the number Qt gives them.

  What to expect
  --------------

  - A value of none of these raises worktoy's TypeException: a cute
    object of another class has no plain value; hand it over by what it
    holds.
  - So does a QVariant 'CuteValue.fromVariant' gives back as it is, as
    one of a QUrl; the variable named in the error says the type it
    holds, as Qt names it.
  - A QMultiMap or a QMultiHash raises it too: a dict has one value at
    a key, and such a map may have more.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def toNative(value: Any) -> Any:
    """
    Gives the plain value of Python of a value; see the class.

    Raises
    ------

    TypeException
      The value has no plain value.
    """
    from ..cute import CuteFlags, CuteJoin, CuteNum, CuteNumber, CuteValue
    from ..QtCore import QByteArray, QHash, QList, QMap, QUrl, QVariant
    if value is None or isinstance(value, (bool, str, bytes, float)):
      return value
    if isinstance(value, CuteNumber):
      return int(value)
    if isinstance(value, int):
      return value
    if isinstance(value, (CuteNum, CuteFlags, CuteJoin)):
      return int(value.value)
    if isinstance(value, QVariant):
      held = CuteValue.fromVariant(value)
      if not isinstance(held, QVariant):
        return NativeValue.toNative(held)
      #  'fromVariant' gives back a QVariant it does not unwrap as it
      #  is, so turning that one again would never end.
      if not held.isValid():
        return None
      name = 'value, a QVariant holding %s,' % held.typeName()
      raise TypeException(name, held, str, int, float, bool, bytes,
                          list, dict)
    if isinstance(value, QByteArray):
      return bytes(value)
    if isinstance(value, QUrl):
      return value.toString()
    if isinstance(value, (QList, list, tuple)):
      return [NativeValue.toNative(each) for each in value]
    if isinstance(value, (QMap, QHash, dict)):
      return {NativeValue.toNative(key): NativeValue.toNative(each)
              for key, each in value.items()}
    raise TypeException('value', value, str, int, float, bool, bytes,
                        list, dict, QVariant, QList, QMap, QHash,
                        QByteArray, QUrl)
