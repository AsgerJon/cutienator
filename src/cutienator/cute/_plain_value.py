"""
PlainValue gives Python's own number for a number of another library, and
Python's own list for what is a list in all but its class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-24 (the ledger's P257); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import array
import operator
from collections.abc import ItemsView, KeysView, Mapping, Sequence
from collections.abc import ValuesView
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  What is handed to Qt as it is. A class built on one of these, as numpy's
#  'float64' on 'float', is one of these.
_PLAIN = (int, float, str, bytes, bytearray, type(None))
#  What has a place for each element and is no list all the same.
_NO_LIST = (list, tuple, str, bytes, bytearray, memoryview, Mapping)
#  The order of a dict is that of its keys, its values and its pairs.
_ORDERED = (Sequence, KeysView, ValuesView, ItemsView)


class PlainValue:
  """
  Python has two ways for an object to say that it is a number: it gives a
  whole one by '__index__', as every list asks of what stands in its
  brackets, or one with a fraction by '__float__', as the functions of 'math'
  ask. The numbers of numpy say it so, and 'Decimal' and 'Fraction' do. Where
  a function of Qt takes a number it takes these too:

    x, y = numpy.array([10, 20])
    painter.drawPoint(x, y)
    spinBox.setValue(Decimal('1.5'))

  And where it takes a list it takes what holds a number of things in an
  order: an array of numpy, a 'range', a 'deque', the keys or values of a
  dict.

    comboBox.addItems(prices.keys())
    barSet.append(numpy.array([1.0, 2.5]))

  You never use this class. 'CuteSpace' asks it where no signature takes a
  call as it is written, 'Signal' where no form takes what is emitted, and
  the lists of Qt for each of their items.

  What to expect
  --------------

  - A number for a number: one with a fraction is never made whole, so
    'QPoint(numpy.float32(1.5), 0)' is refused as 'QPoint(1.5, 0)' is.
  - An object of Qt that has a number, as a QKeyCombination, is only itself,
    and so is a member of an enumerating class.
  - A set has no order and an iterator no length: neither is taken for a
    list. 'list(...)' says it is meant.
  - An array is read whole and copied. What Python makes of its elements goes
    to Qt, as 'tolist' gives them.

  Written by hand on 2026-12-24 (the ledger's P257).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _isCute(value: Any) -> bool:
    """Says whether an object is one of cutienator's own."""
    from . import CuteFlags, CuteJoin, CuteMixin, CuteNum, CuteNumber
    return isinstance(
        value, (CuteMixin, CuteNum, CuteFlags, CuteJoin, CuteNumber))

  @staticmethod
  def ofNumber(value: Any) -> Any:
    """
    Gives the number of Python an object stands for, and the very same object
    where it stands for none, or is one.

    Parameters
    ----------

    value : Any
      What a program handed over.
    """
    if isinstance(value, _PLAIN):
      return value
    kind = type(value)
    if getattr(value, 'shape', None) == () and hasattr(kind, 'item'):
      #  One number of an array: numpy's, and those of the libraries that do
      #  as it does. Its 'bool' has none of the two ways.
      found = value.item()
      if isinstance(found, (int, float)):
        return found
    if hasattr(kind, '__len__') or PlainValue._isCute(value):
      return value
    if hasattr(kind, '__index__'):
      return operator.index(value)
    if hasattr(kind, '__float__'):
      return float(value)
    return value

  @staticmethod
  def ofList(value: Any) -> Any:
    """
    Gives the list of Python an object stands for, and the very same object
    where it stands for none, or is a list or a tuple.

    Parameters
    ----------

    value : Any
      What a program handed over.
    """
    if isinstance(value, _NO_LIST) or PlainValue._isCute(value):
      return value
    shape = getattr(value, 'shape', None)
    if isinstance(shape, tuple) and shape and hasattr(value, 'tolist'):
      return value.tolist()
    if isinstance(value, (array.array, *_ORDERED)):
      return [*value]
    return value
