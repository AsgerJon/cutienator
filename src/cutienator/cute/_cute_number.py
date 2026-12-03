"""CuteNumber is a whole number of one size of C++."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import operator
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class CuteNumber(int):
  """
  A whole number of one size of C++, as Qt names it: 'quint32' is a
  number of 32 bits without a sign. Python's int has no size, so a
  signal, slot or D-Bus method of a program names one where the size
  matters, as a D-Bus standard that says 'uint32':

    @Slot
    def Notify(self, app: str, replaces: quint32, ...) -> quint32: ...

  A plain int of Python is handed as a 'qlonglong', 64 bits with a sign.

  The sizes, in 'cutienator.cute': quint8 (D-Bus 'y'), qint16 ('n'),
  quint16 ('q'), qint32 ('i'), quint32 ('u'), qint64 ('x') and quint64
  ('t'). Each is an int: 'quint32(5) + 1' is 6, a plain int. Made of a
  number its size cannot hold, as 'quint32(-1)', it raises
  OverflowError; a plain int is taken where one is named, when it fits.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The name Qt's meta-types give the type of C++, as 'uint', the
  #  letter D-Bus writes it by, as 'u', and the least and most it holds.
  __qt_type__ = None
  __dbus_letter__ = None
  __least__ = None
  __most__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __new__(cls, value: Any = 0) -> CuteNumber:
    """
    A number of the size of the class.

    Raises
    ------

    TypeError
      The value is no whole number, or the class names no size.

    OverflowError
      The size of the class cannot hold the number.
    """
    if cls.__qt_type__ is None:
      infoSpec = """'CuteNumber' names no size: use 'quint32' or
      another."""
      raise TypeError(' '.join(infoSpec.split()))
    number = operator.index(value)
    if not cls.holds(number):
      infoSpec = """A '%s' holds %d to %d, not %d."""
      info = infoSpec % (cls.__name__, cls.__least__, cls.__most__, number)
      raise OverflowError(info)
    return int.__new__(cls, number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Shows the number with its size, as 'quint32(5)'."""
    return '%s(%d)' % (type(self).__name__, int(self))

  def __str__(self) -> str:
    """Shows the number as an int shows it, as '5'."""
    return int.__repr__(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def holds(cls, value: Any) -> bool:
    """Says whether a value is a whole number the size holds: an int,
    not a bool, from the least to the most."""
    if isinstance(value, bool) or not isinstance(value, int):
      return False
    return cls.__least__ <= value <= cls.__most__

  @classmethod
  def makeSized(cls, name: str, qtType: str, letter: str,
                bits: int, signed: bool) -> type:
    """Gives the class of one size, as 'quint32': its name, the name
    Qt's meta-types give the type of C++, the letter of D-Bus, and its
    bits, with a sign or without."""
    least = -(1 << (bits - 1)) if signed else 0
    most = (1 << (bits - 1)) - 1 if signed else (1 << bits) - 1
    return type(cls)(name, (cls,), {
        '__qt_type__': qtType,
        '__dbus_letter__': letter,
        '__least__': least,
        '__most__': most,
        '__module__': 'cutienator.cute',
        '__doc__': """A whole number of %d bits %s, Qt's '%s', D-Bus
        '%s'; see 'CuteNumber'.""" % (
            bits, 'with a sign' if signed else 'without a sign', name,
            letter),
    })
