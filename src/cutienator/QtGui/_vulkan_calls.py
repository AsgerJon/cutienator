"""
What QVulkanFunctions and QVulkanDeviceFunctions have in common
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from ..cute import CuteMixin
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Set, Tuple


class VulkanCalls(CuteMixin):
  """
  The base of QVulkanFunctions and QVulkanDeviceFunctions, whose functions
  are those of Vulkan itself. Neither Qt nor Vulkan looks at what it is
  handed: in C++ a function the driver has not, a handle of 0, an address of
  nothing and a memory that is too short each end the program, or write over
  what is not theirs. So each function looks first, by the functions here.
  """

  #  The names Vulkan has been found to have a function for, or None before
  #  the first call.
  __found_names__: Optional[Set[str]] = None
  #  How many bytes a struct of Vulkan takes, by its name, each asked of C++
  #  once. 'void' is memory counted in bytes.
  __struct_sizes__: Dict[str, int] = {'void': 1}

  def _findVulkan(self, name: str) -> Optional[int]:
    """
    Gives the address of the function Vulkan has by a name, or None where it
    has none. Each of the two classes asks in its own way.

    Parameters
    ----------

    name : str
      The name, as 'vkCmdDraw'.
    """
    raise NotImplementedError(type(self).__name__)

  def _checkCall(self, name: str, **handles: int) -> None:
    """
    Looks whether a function can be called, before anything else of it runs.

    Parameters
    ----------

    name : str
      The name of the function. Vulkan is asked for it once.

    **handles : int
      Each handle the function reads without a look, by the name of its
      argument.

    Raises
    ------

    RuntimeError
      Qt has removed the functions.

    NotImplementedError
      The Vulkan of this machine has no such function: it is of a later
      version than the driver knows, or than 'setApiVersion' of the
      QVulkanInstance asked for.

    ValueError
      One of the handles is 0, 'VK_NULL_HANDLE'.
    """
    found = self.__found_names__
    if found is None or name not in found:
      #  This raises where the functions are gone.
      self.uglySide.getAddress()
      if self._findVulkan(name) is None:
        infoSpec = """The Vulkan of this machine has no '%s' here: it came
        with a later version of Vulkan than the driver knows or than
        'setApiVersion' of the QVulkanInstance asked for before 'create'. A
        device that is gone has none at all."""
        raise NotImplementedError(' '.join((infoSpec % name).split()))
      if found is None:
        found = self.__found_names__ = set()
      found.add(name)
    for key, handle in handles.items():
      if not handle:
        #  A handle of what is gone may be 0 by now: that is said first.
        self.uglySide.getAddress()
        infoSpec = """'%s' reads the handle '%s' without a look, and 0 is
        'VK_NULL_HANDLE', which stands for nothing."""
        raise ValueError(' '.join((infoSpec % (name, key)).split()))

  @classmethod
  def _sizeOf(cls, what: Any) -> int:
    """
    Gives how many bytes one piece of a memory takes.

    Parameters
    ----------

    what : Any
      The name of a struct of Vulkan, or a type of 'ctypes' for a handle or a
      number.
    """
    if not isinstance(what, str):
      return ctypes.sizeof(what)
    size = VulkanCalls.__struct_sizes__.get(what, None)
    if size is None:
      size = Rituals.callFrom(
          'QtGui', 'ritual_cute_vulkan_size_of', what.encode())
      VulkanCalls.__struct_sizes__[what] = size
    return size

  def _readFrom(
      self,
      name: str,
      memory: Any,
      what: Any,
      count: int = 1,
      empty: bool = False,
      writable: bool = False,
  ) -> Tuple[Optional[int], Any]:
    """
    Gives where a memory Vulkan reads begins, and what was made for the call,
    as 'CuteMixin._memoryOf', once it has been found to be long enough.

    Parameters
    ----------

    name : str
      The name of the argument.

    memory : Any
      What the function was given. An int is an address, and nothing is known
      of what lies there.

    what : Any
      What one piece is: the name of a struct of Vulkan, or the type of
      'ctypes' of a handle or a number, of which a list is taken too.

    count : int
      How many pieces Vulkan reads.

    empty : bool
      Whether Vulkan takes nothing in its place.

    writable : bool
      Whether Vulkan writes there; see '_writeTo'.

    Raises
    ------

    ValueError
      There is no memory and Vulkan would read it, or it is too short.

    TypeError
      It is no memory, or cannot be written where Vulkan writes.

    OverflowError
      It is an int no address can be.
    """
    maker = None if isinstance(what, str) else what
    address, kept = self._memoryOf(memory, maker, writable)
    if not address:
      if empty or not count:
        return None, None
      infoSpec = """Vulkan %s '%s' without a look, so it cannot be left out:
      it is memory for %s."""
      verb = 'writes to' if writable else 'reads'
      info = infoSpec % (verb, name, self._namePieces(what, count))
      raise ValueError(' '.join(info.split()))
    if kept is None:
      if not 0 < address < 1 << 8 * ctypes.sizeof(ctypes.c_void_p):
        infoSpec = "'%s' was given %d, which is no address."
        raise OverflowError(infoSpec % (name, address))
      return address, None
    size = len(kept) if isinstance(kept, bytes) else ctypes.sizeof(kept)
    if size < count * self._sizeOf(what):
      infoSpec = """'%s' is too short: it has %d bytes, and Vulkan %s %d
      there, for %s."""
      info = infoSpec % (
          name, size, 'writes' if writable else 'reads',
          count * self._sizeOf(what), self._namePieces(what, count))
      raise ValueError(' '.join(info.split()))
    return address, kept

  def _writeTo(
      self,
      name: str,
      memory: Any,
      what: Any,
      count: int = 1,
      empty: bool = False,
  ) -> Tuple[Optional[int], Any]:
    """Gives where a memory Vulkan writes begins, as '_readFrom' does for one
    it reads. It has to be a writable object or an address."""
    return self._readFrom(name, memory, what, count, empty, True)

  @staticmethod
  def _countAt(
      place: Tuple[int, Any],
      memory: Any,
      type_: Any = ctypes.c_uint32,
  ) -> int:
    """
    Gives how many pieces Vulkan may write into a memory, which it reads at
    another place: 'pPropertyCount' for 'pProperties'.

    Parameters
    ----------

    place : Tuple[int, Any]
      What '_writeTo' gave for that other place.

    memory : Any
      The memory for the pieces; None asks Vulkan how many there are, and
      then nothing is read.

    type_ : Any
      The type of 'ctypes' of the number.
    """
    if memory is None:
      return 0
    return type_.from_address(place[0]).value

  @staticmethod
  def _namePieces(what: Any, count: int) -> str:
    """Says for a message what a memory is for."""
    if what == 'void':
      return '%d of its bytes' % count
    if isinstance(what, str):
      return '%d %s%s' % (count, what, '' if count == 1 else ' in a row')
    info = '%d number%s of %d bits'
    return info % (count, '' if count == 1 else 's', 8 * ctypes.sizeof(what))

  def _encodeName(self, name: str) -> bytes:
    """
    Gives a name as C takes it.

    Raises
    ------

    ValueError
      It holds the letter of code 0, where C would end it.
    """
    if chr(0) in name:
      raise ValueError("A name with the letter of code 0 in it ends there "
                       "for Vulkan: %r" % name)
    return self._bytesOf(name)
