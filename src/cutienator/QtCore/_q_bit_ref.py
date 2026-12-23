"""
QBitRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbitarray.h, Qt 6.12.0. Changes made here are lost, save
#  '_standAt', '__bool__', '__init__', written by hand on 2026-12-23, and
#  '__eq__', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QBitArray


class QBitRef(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBitRef: a plain Python object standing in front of
  one C++ QBitRef.

  C++ hands a QBitRef around as a copy, so every C++ QBitRef behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBitRef that has a ritual and that Python can call
  so far, 1 name in all: '__bool__'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QBitRef::operator!() const': an operator Python has no name
    for.
  - Qt's 'QBitRef &QBitRef::operator=(const QBitRef &val)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QBitRef &QBitRef::operator=(bool val)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QBitRef::~QBitRef()': the destructor: Python removes its C++
    QBitRef by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QBitRef is created by 'QBitRef(...)' at once, as C++ creates it:
    Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBitRef back gives a copy the ritual made for Python,
    in a new cute QBitRef.
  - The C++ QBitRef is a reference to its QBitArray and a number, and reads
    the bit there without a look. So a cute one holds the QBitArray, as in
    'makeBits()[3]', and looks whether that still has the bit.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBitRef'

  #  Qt's '~QBitRef()'. Naming it makes this a value class: Python owns every
  #  C++ QBitRef behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QBitRefD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  Which bit of the QBitArray it stands on this is; see '_standAt'.
  __bit_place__ = None  # type: Optional[int]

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

  def __copy__(self) -> QBitRef:
    """
    Gives a new QBitRef made by Qt's copy constructor: a C++ QBitRef of its
    own, which Python owns, holding what this one holds.
    """
    return QBitRef(self)

  def __deepcopy__(self, memo: dict) -> QBitRef:
    """As '__copy__': C++ copies a QBitRef whole."""
    return QBitRef(self)

  def __eq__(self, other: Any) -> Any:
    """
    Compares the bit with a bool, a number or another bit, 'bits[2] ==
    True', as C++ does, which makes a bool of it there. Written by hand on
    2026-12-23 (the ledger's P228).
    """
    if isinstance(other, QBitRef):
      return bool(self) is bool(other)
    if isinstance(other, int):
      return bool(self) == other
    return NotImplemented

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool QBitRef::operator bool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitref.html#operator bool

    Raises
    ------

    IndexError
      The QBitArray has no such bit any more, as after 'clear', where C++
      reads memory that is not its own.
    """
    for bits in self.__stands_on__ or ():
      bits._placeAt(self.__bit_place__, bits.size())
    #  bool QBitRef::operator bool() const
    return self.uglySide.call('ritual_ZNK7QBitRefcvbEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QBitRef) -> None:
    """
    Calls Qt's 'QBitRef::QBitRef(const QBitRef &other)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbitref.html#QBitRef

    Parameters
    ----------

    other : QBitRef
      Passed on as a value: Qt reads the C++ QBitRef, which stays Python's
      own.
    """
    #  QBitRef::QBitRef(const QBitRef &other)
    self._noteCreation(QBitRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN7QBitRefC1ERKS_', self._valueOf(other),
    ))
    #  The copy reads the bit the one copied reads.
    self._standOn(*(other.__stands_on__ or ()))
    self.__bit_place__ = other.__bit_place__
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _standAt(self, bits: QBitArray, place: int) -> QBitRef:
    """
    Tells this one which bit of which QBitArray it reads, for as long as it
    lives: 'QBitArray.__getitem__' ends with it, and gives what this gives,
    this very one. See 'CuteMixin._standOn'. Written by hand on 2026-12-23
    (the ledger's P227).

    Parameters
    ----------

    bits : QBitArray
      The QBitArray, which this one holds from here on.

    place : int
      The number of the bit, which is there now.
    """
    self._standOn(bits)
    self.__bit_place__ = place
    return self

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
