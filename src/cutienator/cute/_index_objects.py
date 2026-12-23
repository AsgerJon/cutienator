"""
IndexObjects finds the object of a program again that a QModelIndex was made
with.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class IndexObjects:
  """
  A model of a tree makes its indexes by 'createIndex(row, column, node)': in
  C++ the last one is a pointer to whatever the model keeps of the place, and
  'internalPointer()' of the index gives it back. In Python that is the
  object itself, as a node of a class of the program. Qt only hands the
  address on and never reads there.

  The object is the program's to keep, as in C++: it is found as long as it
  is there, and held by nothing here. A list, a dict and a set, which Python
  has no weak reference to, are held by the model. A tuple, a text or a
  number is refused: made for the call, it would be gone right after it. An
  int is an address, or the 'quintptr' of the other form, as in C++.

  Written by hand on 2026-12-22 (the ledger's P221).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def note(model: Any, thing: Any) -> int:
    """
    Notes an object a model makes an index with.

    Parameters
    ----------

    model : Any
      The cute model.

    thing : Any
      The object.

    Returns
    -------

    int
      The address that stands for it in the index.

    Raises
    ------

    TypeError
      The object is of a type of Python that is made for the call and gone
      after it.
    """
    address = id(thing)
    try:
      IndexObjects.__things__[address] = thing
      return address
    except TypeError:
      if not isinstance(thing, (list, dict, set)):
        infoSpec = """'createIndex' was handed a '%s', which nothing would
        find again: hand it an object the model keeps, as its node, or a
        number that says which it is."""
        info = infoSpec % type(thing).__name__
        raise TypeError(' '.join(info.split())) from None
    held = vars(model).setdefault('__index_held__', dict())
    held[address] = thing
    IndexObjects.__holders__[address] = model
    return address

  @staticmethod
  def find(address: Any) -> Any:
    """Gives the object noted under an address, or the address itself, as a
    number, where it stands for none that is there; None for None."""
    if address is None:
      return None
    found = IndexObjects.__things__.get(address, None)
    if found is not None:
      return found
    holder = IndexObjects.__holders__.get(address, None)
    if holder is None:
      return address
    return vars(holder)['__index_held__'].get(address, address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The objects, weakly, by their addresses.
  __things__ = weakref.WeakValueDictionary()  # type: Any
  #  The models holding those there is no weak reference to, the same way.
  __holders__ = weakref.WeakValueDictionary()  # type: Any
