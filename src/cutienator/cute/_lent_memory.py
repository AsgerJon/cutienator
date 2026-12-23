"""
LentMemory gives a program the memory Qt lends it, and ends that in time.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23 (the ledger's P226); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import ctypes
import gc
import weakref
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


class LentMemory:
  """
  Some functions of Qt give the address of memory that is there for a while
  alone: a part of a file, until the file is closed ('QFile.map'), memory
  shared with another program, until it is let go of ('QSharedMemory.data'),
  and the pixels of a video frame, until 'unmap' ('QVideoFrame.bits'). A
  program is given a 'memoryview' of it, which reads and writes the memory
  itself:

    view = file.map(0, 16)
    header = bytes(view[:4])
    file.close()
    view[0]    #  ValueError: operation forbidden on released memoryview

  What to expect
  --------------

  - Before Qt takes the memory away, 'end' releases the view: using it then
    raises 'ValueError', as Python has it, and nothing is read that is not
    there.
  - What is made of a view, as the piece 'view[2:6]' or an array of numpy,
    reads the memory by itself, and Python releases none of it. While the
    program holds such a one 'end' raises 'BufferError', as Python's own
    'mmap' does, before Qt is called: the memory stays.
  - A view holds what lends the memory, and so does each piece of it.

  Written by hand on 2026-12-23 (the ledger's P226).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What was given of the memory at each address and is still held, weakly:
  #  each view, and the array of 'ctypes' under it, which every piece of the
  #  view holds.
  __given_views__ = dict()  # type: Dict[int, List[Tuple[Any, Any]]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _heldAt(cls, address: int) -> List[Tuple[Any, Any]]:
    """Gives the views of the memory at an address that are still held."""
    held = [
        (given, cells) for given, cells
        in cls.__given_views__.pop(address, ()) if cells() is not None]
    if held:
      cls.__given_views__[address] = held
    return held

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def lend(
      cls,
      holder: Any,
      address: Optional[int],
      size: int,
      writable: bool,
  ) -> Optional[memoryview]:
    """
    Gives a view of memory of Qt.

    Parameters
    ----------

    holder : Any
      What lends the memory: held for as long as the view is, or a piece of
      it.

    address : Optional[int]
      Where the memory begins. None where there is none, and None is given.

    size : int
      How many bytes there are.

    writable : bool
      Whether the program may write into it.

    Returns
    -------

    Optional[memoryview]
      The view, of the format 'B'.
    """
    if not address:
      return None
    cells = (ctypes.c_ubyte * size).from_address(address)
    cells.held = holder
    given = memoryview(cells).cast('B')
    if not writable:
      given = given.toreadonly()
    held = cls._heldAt(address)
    cls.__given_views__[address] = [
        *held, (weakref.ref(given), weakref.ref(cells))]
    return given

  @classmethod
  def addressOf(cls, view: Any) -> Optional[int]:
    """Gives the address of the memory a view was given of by 'lend', or None
    for any other object."""
    for address, held in list(cls.__given_views__.items()):
      if any(given() is view for given, _ in held):
        return address
    return None

  @classmethod
  def end(cls, *addresses: Optional[int]) -> None:
    """
    Releases the views of the memory at some addresses: Qt is about to take
    it away.

    Raises
    ------

    BufferError
      The program holds something else that reads the memory, as a piece of a
      view or an array of numpy. Qt is not to be called then.
    """
    for address in addresses:
      for given, cells in cls._heldAt(address):
        view = given()
        if view is not None:
          try:
            view.release()
          except BufferError:
            #  An array of numpy reads it through the view.
            pass
        del view
        if cells() is not None:
          #  What holds it may be a circle nothing else holds.
          gc.collect()
        if cells() is not None:
          infoSpec = """Qt is about to take this memory away, and something
          else of the program still reads it: a piece of the view, as
          'view[2:6]', or an array made of it. Let go of that first."""
          raise BufferError(' '.join(infoSpec.split()))
      cls.__given_views__.pop(address, None)
