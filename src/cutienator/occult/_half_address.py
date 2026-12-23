"""
HalfAddress is the address of a cute object that stands for two C++ objects.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23 (the ledger's P222); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import os
import re
import weakref
from typing import TYPE_CHECKING

from ._ritual_places import RitualPlaces

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional, Tuple


class HalfAddress:
  """
  What is given for the address of a cute object that stands for two C++
  objects, as one of 'class Worker(QObject, QRunnable)', where nobody has
  said which of the two is meant. No ritual is ever handed one:
  'Rituals.callFrom' and 'Ugly.call' settle it first, by 'settle'.

    pool.start(worker)
    #  'ritual_ZN11QThreadPool5startEP9QRunnablei' takes a QRunnable there,
    #  so it is handed the address of the QRunnable of the worker

  Which one a ritual takes its name says; see 'RitualPlaces'. Of a ritual
  written by hand, whose name does not, its ritual file says it, or the class
  of Qt in its name, as 'ritual_list_add_QRunnable_ptr'. Where nothing does
  it is refused: C++ would read an object of one class as one of another.

  It holds the address of the first C++ object, is equal to that number and
  has its hash, so that a table keyed by addresses finds what it holds by
  either, and 'int' gives the number. But it is no 'int' itself: 'ctypes'
  takes any 'int' for an address, and refuses this with 'TypeError', as
  where it is laid into an array of 'ctypes.c_void_p' and nobody said which
  one is meant. The class of Qt is named there, which gives a plain number:

    CuteMixin._valueOf(view, 'QByteArrayView')

  See 'CuteHalves', which makes the objects.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Whether a class of a program stands for two C++ objects at all: until
  #  then no call is looked at.
  __in_use__ = False  # type: bool

  #  Private Variables
  #  The address of the first C++ object.
  __first_address__ = 0  # type: int
  #  The cute object, held weakly: its own Ugly holds this.
  __front_side__ = None  # type: Any
  #  What gives the address of the one meant once that is known, as
  #  'CuteMixin._addressOf', which hands the object over as well; None for a
  #  bare address.
  __hand_over__ = None  # type: Optional[Callable]
  #  Whether the half meant is looked at before Qt is handed it; see
  #  'CuteMixin._valueOf'.
  __looks_at_value__ = False  # type: bool

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __int__(self) -> int:
    """Gives the address of the first C++ object."""
    return self.__first_address__

  def __index__(self) -> int:
    """Gives the same where Python wants a whole number, as 'hex' does."""
    return self.__first_address__

  def __bool__(self) -> bool:
    """Says whether there is an address, as its number would."""
    return bool(self.__first_address__)

  def __hash__(self) -> int:
    """Gives the hash of the number."""
    return hash(self.__first_address__)

  def __eq__(self, other: Any) -> bool:
    """Says whether the other is the same address, as a number or as one of
    these."""
    if isinstance(other, (int, HalfAddress)):
      return self.__first_address__ == int(other)
    return NotImplemented

  def __repr__(self) -> str:
    """Shows it as what it is, which is no number."""
    return '<%s %#x>' % (type(self).__name__, self.__first_address__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def of(
      cls,
      front: Any,
      handOver: Optional[Callable] = None,
      address: Optional[int] = None,
  ) -> HalfAddress:
    """
    Gives one. Whether the first C++ object is still there is not asked: Qt
    removes each by itself, and it may be the other that is meant.

    Parameters
    ----------

    front : Any
      The cute object.

    handOver : Optional[Callable]
      Called with the cute side of the C++ object meant and the class of Qt
      it is meant as, None for one of its own class; gives its address.

    address : Optional[int]
      The address of the first C++ object, where its Ugly is not there yet.
    """
    if address is None:
      address = front.uglySide.__cpp_address__
    self = cls()
    self.__first_address__ = int(address)
    self.__front_side__ = weakref.ref(front)
    self.__hand_over__ = handOver
    return self

  @classmethod
  def settle(
      cls, partName: str, ritualName: str, args: Tuple) -> Tuple:
    """
    Gives the arguments of a ritual with a plain address in the place of
    each of these.

    Parameters
    ----------

    partName : str
      The part of Qt the ritual is seen from.

    ritualName : str
      The name of the ritual.

    args : Tuple
      What it is handed, the object it is called on first.

    Raises
    ------

    TypeError
      Nothing says which of the two C++ objects the ritual takes, or it
      takes neither.
    """
    return (*(
        arg._settleAt(partName, ritualName, place, len(args))
        if type(arg) is cls else arg for place, arg in enumerate(args)),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sideAt(
      self,
      partName: str,
      ritualName: str,
      place: int,
      count: int,
  ) -> Tuple[Any, Optional[str]]:
    """
    Gives the cute side of the C++ object a ritual takes at a place: the
    object itself for the first, or what stands for the other, see
    'CuteMixin._halfAs'; and the class of Qt it is taken as, where the name
    of the ritual says it.

    Raises
    ------

    TypeError
      See 'settle'.
    """
    front = self.__front_side__()
    named = RitualPlaces.classAt(ritualName, place, count)
    if named is not None:
      side = front._halfAs(named)
    else:
      side, named = self._sideByHand(
          front, partName, ritualName, place, count)
    if side is None:
      infoSpec = """A '%s' stands for %s, and nothing says which of them the
      ritual '%s' takes at place %d."""
      names = ' and '.join(
          'a C++ %s' % one.__name__ for one in front._halfClasses())
      info = infoSpec % (type(front).__name__, names, ritualName, place)
      raise TypeError(' '.join(info.split()))
    return side, named

  @staticmethod
  def _sideByHand(
      front: Any,
      partName: str,
      ritualName: str,
      place: int,
      count: int,
  ) -> Tuple[Any, Optional[str]]:
    """
    Gives the cute side a ritual takes whose name has no function of C++ in
    it, and the class of Qt it is taken as, where that is said: what its
    ritual file declares it to take there, as 'QObject *menu'; that of the
    one class of Qt its name names, as 'ritual_take_QObject'; or that of the
    class whose ritual file it is in; or, for what the ritual is called on,
    the object itself, whose functions run on the first. None where nothing
    says it.
    """
    from . import Rituals
    key = (Rituals._findPart(ritualName, partName), ritualName)
    ritualFile = str(Rituals.__ritual_files__.get(key, ''))
    declared = RitualPlaces.declaredAt(ritualFile, ritualName, place, count)
    if declared is not None and front._halfAs(declared) is not None:
      return front._halfAs(declared), declared
    fileName = os.path.basename(ritualFile)
    moduleName = '_%s' % fileName.partition('.')[0]
    words = re.split(r'__|[^A-Za-z0-9]', ritualName)
    byWord, byFile = set(), set()
    for one in front._halfClasses():
      for each in one.__mro__:
        named = vars(each).get('__qt_class__', None)
        if not isinstance(named, str):
          continue
        if named.rpartition('::')[2] in words:
          byWord.add(one)
        if each.__module__.rpartition('.')[2] == moduleName:
          byFile.add(one)
    for found in (byWord, byFile):
      if len(found) == 1:
        return front._halfAs(found.pop().__qt_class__), None
    return (front if place == 0 else None), None

  def _settleAt(
      self, partName: str, ritualName: str, place: int, count: int) -> int:
    """Gives the plain address a ritual takes at a place; see 'settle'."""
    front = self.__front_side__()
    if front is None:
      #  Its Ugly lets go of the first C++ object: none else is asked then.
      return int(self)
    side, named = self.sideAt(partName, ritualName, place, count)
    if self.__looks_at_value__ and side.__looks_at_value__:
      side._lookBeforeHanding()
    qtClass = side._mainClass().__qt_class__ if named is None else named
    if self.__hand_over__ is None and side is not front:
      return side._addressAs(qtClass)
    if self.__hand_over__ is None:
      #  Its Ugly may not be there yet: Qt is told to watch it before.
      from . import Rituals
      ugly = front.__ugly_side__
      if ugly is not None:
        #  Raises where Qt has removed it.
        ugly.getAddress()
      castRitual = front._findCast(qtClass)
      if castRitual is None:
        return int(self)
      return Rituals.callFrom(partName, castRitual, int(self))
    if side is not front and side._findCast(qtClass) is None:
      qtClass = None
    return self.__hand_over__(side, qtClass)
