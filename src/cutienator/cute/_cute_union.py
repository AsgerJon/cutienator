"""
CuteUnion is what the cute class of a union of C++ is built on
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ._cute_mixin import CuteMixin

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class CuteUnion(CuteMixin):
  """
  What the cute class of a union of C++ is built on, as
  'QQuickItem.ItemChangeData'.

  A union of C++ keeps all its members in one place and holds one of them at
  a time. Nothing in it says which: C++ reads the number 0.5 as the address
  of an object where it is asked for one. So the cute object remembers which
  member was written last, and reading another one raises ValueError.

  The object a member holds the address of is remembered as well. Once Qt
  has removed it, reading the member raises RuntimeError.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The members that hold the address of an object, by name. Provided by
  #  the cute class of the union.
  __object_members__: Tuple[str, ...] = ()

  #  Private Variables
  #  The name of the member written last, and the object it holds where one
  #  is known.
  __written_member__: Optional[str] = None
  __written_object__: Optional[Any] = None
  #  Where Qt handed the union to a function of the program: True for as long
  #  as the call lasts, then False. None for one the program made.
  __in_call__: Optional[bool] = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteMember(self, name: str, held: Optional[Any] = None) -> None:
    """Notes the member the program wrote, and the object in it, which this
    one holds from then on."""
    self.__written_member__ = name
    self.__written_object__ = held
    self.__in_call__ = None

  def _noteCopied(self, other: CuteUnion) -> None:
    """Notes what another one holds, as a copy of it holds the same. The
    copy is the program's own, also where it is made in a call of Qt: no
    '_endCall' tells it that the call is over."""
    name = other.__written_member__
    if other.__in_call__ and name in self.__object_members__:
      #  Read as long as it is there: the copy may outlast the call.
      getattr(other, name)
    self._noteMember(name, other.__written_object__)
    if other.__in_call__ is False:
      self.__in_call__ = False

  def _startCall(self, name: Optional[str]) -> None:
    """Notes the member Qt wrote before it handed this one to a function of
    the program; None where that is not known. See '_endCall'."""
    self._noteMember(name)
    self.__in_call__ = True

  def _endCall(self) -> None:
    """The call Qt handed this one for is over: an object it names that the
    program has not read may be gone from here on."""
    self.__in_call__ = False

  def _checkMember(self, name: str) -> None:
    """
    Looks whether a member is the one that was written last.

    Raises
    ------

    ValueError
      It is another one.
    """
    written = self.__written_member__
    if written == name:
      return
    infoSpec = """This %s holds %s, and '%s' is asked of it. C++ keeps the
    members of a union in one place, and would read the one as the other."""
    held = "no member that is known"
    if written is not None:
      held = "'%s'" % written
    info = infoSpec % (type(self).__name__, held, name)
    raise ValueError(' '.join(info.split()))

  def _objectIn(
      self, name: str, cuteClass: type, address: Optional[int],
  ) -> Optional[Any]:
    """
    Gives the object a member holds the address of.

    Parameters
    ----------

    name : str
      The name of the member.

    cuteClass : type
      The cute class C++ says the object is of.

    address : Optional[int]
      What the union holds, read as an address, or None for no address.

    Raises
    ------

    ValueError
      Another member was written last, and what it holds is no address.

    RuntimeError
      Qt has removed the object, or handed it over for a call that is over,
      in which the program did not read it.
    """
    if self.__written_member__ in self.__object_members__:
      if address is None:
        return None
    self._checkMember(name)
    held = self.__written_object__
    if held is not None:
      #  Raises where Qt has removed it.
      held.uglySide.getAddress()
      return held
    if self.__in_call__ is False:
      infoSpec = """Qt named the '%s' of this %s for one call alone, which
      is over, and may have removed it since. Read it in the function Qt
      hands this to."""
      info = infoSpec % (name, type(self).__name__)
      raise RuntimeError(' '.join(info.split()))
    held = cuteClass._cuteAt(address)
    self.__written_object__ = held
    return held

  def _checkFor(self, name: Optional[str]) -> None:
    """
    Looks whether a function of Qt that reads one member can be handed this.
    None is for one that reads none.

    Raises
    ------

    ValueError
      Another member was written last.

    RuntimeError
      Qt has removed the object the member names, or may have.
    """
    if name is None:
      return
    if name == self.__written_member__ and self.__in_call__:
      if self.__written_object__ is None:
        #  What Qt wrote for this call, which the program has not read.
        return
    if name in self.__object_members__:
      getattr(self, name)
    else:
      self._checkMember(name)
