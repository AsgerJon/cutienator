"""
QIPv6Address binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qhostaddress.h, Qt 6.12.0. Changes made here are lost, save
#  '__getitem__', '__iter__', '__len__', written by hand on 2026-12-17 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator


class QIPv6Address(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIPv6Address: a plain Python object standing in front
  of one C++ QIPv6Address.

  C++ hands a QIPv6Address around as a copy, so every C++ QIPv6Address behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIPv6Address that has a ritual and that Python can
  call so far, 1 name in all: '__getitem__'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIPv6Address::~QIPv6Address()': the destructor: Python removes its
    C++ QIPv6Address by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QIPv6Address is created by 'QIPv6Address(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIPv6Address back gives a copy the ritual made for
    Python, in a new cute QIPv6Address.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIPv6Address'

  #  Qt's '~QIPv6Address()'. Naming it makes this a value class: Python owns
  #  every C++ QIPv6Address behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QIPv6AddressD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIPv6Address:
    """
    Gives a new QIPv6Address made by Qt's copy constructor: a C++
    QIPv6Address of its own, which Python owns, holding what this one holds.
    """
    return QIPv6Address(self)

  def __deepcopy__(self, memo: dict) -> QIPv6Address:
    """As '__copy__': C++ copies a QIPv6Address whole."""
    return QIPv6Address(self)

  @overload(int)
  def __getitem__(self, index: int) -> int:
    """
    Calls Qt's 'quint8 QIPv6Address::operator[](int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qipv6address.html#operator[]

    Parameters
    ----------

    index : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own. A
      negative one is counted from the end, as in a list of Python.
    """
    #  quint8 QIPv6Address::operator[](int index) const
    index = self._placeFromEnd(index, 16)
    return self.uglySide.call('ritual_ZNK12QIPv6AddressixEi', index)

  def __iter__(self) -> Iterator[int]:
    """Gives each of its 16 bytes, from the first to the last. Written by
    hand: Python asks '[]' for 0, 1, 2 and on where there is no '__iter__',
    and C++ never says that there are no more."""
    for index in range(16):
      yield self[index]

  def __len__(self) -> int:
    """Gives how many bytes it has. Written by hand."""
    return 16

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QIPv6Address::QIPv6Address()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qipv6address.html#QIPv6Address
    """
    #  QIPv6Address::QIPv6Address()
    self._noteCreation(QIPv6Address, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN12QIPv6AddressC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIPv6Address) -> None:
    """
    Calls Qt's 'QIPv6Address::QIPv6Address(const QIPv6Address &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qipv6address.html#QIPv6Address

    Parameters
    ----------

    other : QIPv6Address
      Passed on as a value: Qt reads the C++ QIPv6Address, which stays
      Python's own.
    """
    #  QIPv6Address::QIPv6Address(const QIPv6Address &other)
    self._noteCreation(QIPv6Address, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN12QIPv6AddressC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
