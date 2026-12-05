"""
QV4::Encode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4staticvalue_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Encode to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Encode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Encode: a plain Python object standing in front
  of one C++ QV4::Encode.

  C++ hands a QV4::Encode around as a copy, so every C++ QV4::Encode behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::Encode that has a ritual and that Python can
  call so far, 3 names in all: 'undefined', 'null', 'smallestNumber'. It can
  be made from Python, in 6 ways; see '__init__'. The data members of Qt's
  QV4::Encode that Python can read are attributes, 1 in all: 'val'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Encode::Encode(uint i)': takes in Python what
    'QV4::Encode::Encode(int i)' takes.
  - Qt's 'QV4::Encode::Encode(ReturnedValue v)': takes in Python what
    'QV4::Encode::Encode(int i)' takes.
  - Qt's 'ReturnedValue QV4::Encode::operator unsigned long long() const': an
    operator Python has no name for.
  - Qt's 'QV4::Encode::~Encode()': the destructor: Python removes its C++
    QV4::Encode by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 1 a template; 1 not a gap.

  What to expect
  --------------

  - The C++ QV4::Encode is created at the first use, not by
    'QV4::Encode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Encode back gives a copy the ritual made for
    Python, in a new cute QV4::Encode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def undefined() -> int:
    """
    Calls Qt's 'ReturnedValue QV4::Encode::undefined()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#undefined
    """
    #  ReturnedValue QV4::Encode::undefined()
    return Rituals.callFrom('QtQml', 'ritual_ZN3QV46Encode9undefinedEv')

  @staticmethod
  def null() -> int:
    """
    Calls Qt's 'ReturnedValue QV4::Encode::null()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#null
    """
    #  ReturnedValue QV4::Encode::null()
    return Rituals.callFrom('QtQml', 'ritual_ZN3QV46Encode4nullEv')

  @staticmethod
  @overload(float)
  def smallestNumber(d: float) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::Encode::smallestNumber(double d)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#smallestNumber

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  ReturnedValue QV4::Encode::smallestNumber(double d)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46Encode14smallestNumberEd', d,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Encode'

  #  What C++ makes a QV4::Encode of, unasked, where a QV4::Encode is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QV4::Encode is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QV4.StaticValue',)

  #  Qt's '~QV4::Encode()'. Naming it makes this a value class: Python owns
  #  every C++ QV4::Encode behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV46EncodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Encode, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  val = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @val.GET
  def _getVal(self) -> int:
    """
    Reads Qt's data member 'quint64 QV4::Encode::val'.
    """
    #  reads the data member quint64 QV4::Encode::val
    return self.uglySide.call('ritual_get_3QV46Encode3val')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @val.SET
  def _setVal(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QV4::Encode::val'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('val', value, int)
    #  writes the data member quint64 QV4::Encode::val
    self.uglySide.call('ritual_set_3QV46Encode3val', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Encode:
    """
    Gives a new QV4::Encode made by Qt's copy constructor: a C++ QV4::Encode
    of its own, which Python owns, holding what this one holds.
    """
    return Encode(self)

  def __deepcopy__(self, memo: dict) -> Encode:
    """As '__copy__': C++ copies a QV4::Encode whole."""
    return Encode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def __init__(self, b: bool) -> None:
    """
    Notes what was given, for Qt's 'QV4::Encode::Encode(bool b)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#Encode

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  QV4::Encode::Encode(bool b)
    self._noteCreation(Encode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46EncodeC1Eb', b,
    ))

  @overload(float)
  def __init__(self, d: float) -> None:
    """
    Notes what was given, for Qt's 'QV4::Encode::Encode(double d)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#Encode

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  QV4::Encode::Encode(double d)
    self._noteCreation(Encode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46EncodeC1Ed', d,
    ))

  @overload(int)
  def __init__(self, i: int) -> None:
    """
    Notes what was given, for Qt's 'QV4::Encode::Encode(int i)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#Encode

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  QV4::Encode::Encode(int i)
    self._noteCreation(Encode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46EncodeC1Ei', i,
    ))

  @overload(WAIT['QV4.StaticValue'])
  def __init__(self, v: QV4.StaticValue) -> None:
    """
    Notes what was given, for Qt's 'QV4::Encode::Encode(StaticValue v)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#Encode

    Parameters
    ----------

    v : QV4.StaticValue
      Passed on as a value: Qt reads the C++ QV4::StaticValue, which stays
      Python's own.
    """
    #  QV4::Encode::Encode(StaticValue v)
    self._noteCreation(Encode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46EncodeC1ENS_11StaticValueE',
        self._valueOf(v),
    ))

  @overload(NoneType)
  def __init__(self, o: Optional[QV4.StaticValue]) -> None:
    """
    Notes what was given, for Qt's 'QV4::Encode::Encode(StaticValue *o)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#Encode

    Parameters
    ----------

    o : Optional[QV4.StaticValue]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::Encode::Encode(StaticValue *o)
    self._noteCreation(Encode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46EncodeC1EPNS_11StaticValueE',
        self._addressOf(o),
    ))

  @overload(THIS)
  def __init__(self, other: Encode) -> None:
    """
    Notes what was given, for Qt's 'QV4::Encode::Encode(const QV4::Encode
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-encode.html#Encode

    Parameters
    ----------

    other : Encode
      Passed on as a value: Qt reads the C++ QV4::Encode, which stays
      Python's own.
    """
    #  QV4::Encode::Encode(const QV4::Encode &other)
    self._noteCreation(Encode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46EncodeC1ERKS0_', self._valueOf(other),
    ))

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
