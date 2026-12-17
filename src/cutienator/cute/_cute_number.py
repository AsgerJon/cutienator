"""CuteNumber is a whole number of one size of C++."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import operator
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional


class CuteNumber(int):
  """
  A whole number of one size of C++, as Qt names it: 'quint32' is a
  number of 32 bits without a sign. Python's int has no size, so a
  signal, slot or D-Bus method of a program names one where the size
  matters, as a D-Bus standard that says 'uint32':

    @Slot
    def Notify(self, app: str, replaces: quint32, ...) -> quint32: ...

  A plain int of Python is handed as a 'qlonglong', 64 bits with a sign.

  The sizes, in 'cutienator.cute': qint8 (which D-Bus has not), quint8
  (D-Bus 'y'), qint16 ('n'), quint16 ('q'), qint32 ('i'), quint32 ('u'),
  qint64 ('x') and quint64 ('t'). Each is an int: 'quint32(5) + 1' is 6, a
  plain int. Made of a number its size cannot hold, as 'quint32(-1)', it
  raises OverflowError; a plain int is taken where one is named, when it
  fits.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The name Qt's meta-types give the type of C++, as 'uint', the
  #  letter D-Bus writes it by, as 'u', or None where D-Bus has no such
  #  number, and the least and most it holds.
  __qt_type__ = None
  __dbus_letter__ = None
  __least__ = None
  __most__ = None
  #  The class of each size by its '__qt_type__', as 'uint'.
  __sized_classes__ = dict()  # type: Dict[str, type]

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
  def chooseForm(
      cls,
      number: int,
      forms: Dict[str, str],
      plain: Optional[str] = None,
  ) -> str:
    """
    Gives the ritual a whole number goes to where Qt has one form of a
    function for each size, as 'QString::number(int)' and
    'QString::number(qlonglong)'. C++ picks the form by the type of the
    number; Python's int has no type that says it, so its value does:

    - A sized number, as 'quint32(5)', goes to the form of its size,
      where Qt has one.
    - Any other goes to the first form with a sign that holds it, else to
      the first one without: no number is cut down, and none refused that
      one of the forms holds.
    - Where the size is seen outside, as in the bytes of a QDataStream,
      'plain' names the one size of every number that is not sized.

    Parameters
    ----------

    number : int
      The number, as a program handed it.

    forms : Dict[str, str]
      The name of the ritual of each form, by the name Qt's meta-types
      give its type: {'int': 'ritual_...Ei', 'qlonglong': 'ritual_...Ex'},
      the narrowest first.

    plain : Optional[str]
      The type of a number that is not sized, as 'int'. None: the form is
      the one holding it.

    Returns
    -------

    str
      The name of the ritual.

    Raises
    ------

    OverflowError
      No form holds the number, or the one 'plain' names does not.
    """
    sizes = cls.__sized_classes__
    if isinstance(number, CuteNumber):
      if type(number).__qt_type__ in forms:
        return forms[type(number).__qt_type__]
    elif plain is not None:
      sized = sizes[plain]
      if sized.__least__ <= number <= sized.__most__:
        return forms[plain]
      for name in forms:
        if not sizes[name].__least__ <= number <= sizes[name].__most__:
          continue
        infoSpec = """An int of Python is C++'s '%s' here, which holds %d
        to %d, not %d: say the size of a number outside of it, as
        '%s(%d)'."""
        info = infoSpec % (
            plain, sized.__least__, sized.__most__, number,
            sizes[name].__name__, number)
        raise OverflowError(' '.join(info.split()))
    for signed in (True, False):
      for name, ritual in forms.items():
        sized = sizes[name]
        if signed is not (sized.__least__ < 0):
          continue
        if sized.__least__ <= number <= sized.__most__:
          return ritual
    infoSpec = """Qt takes a whole number from %d to %d here, not %d."""
    info = infoSpec % (
        min(sizes[name].__least__ for name in forms),
        max(sizes[name].__most__ for name in forms), number)
    raise OverflowError(info)

  @classmethod
  def readForm(
      cls,
      wanted: type,
      forms: Dict[str, str],
      plain: str,
      read: Callable[[str, int], Any],
  ) -> Any:
    """
    Gives the number Qt reads where C++ has it fill a variable, as 'quint16
    x; stream >> x;'. The other way of 'chooseForm': C++ picks the form by
    the type of the variable, and a number of Python cannot be filled, so
    the type is named: 'x = stream >> quint16'.

    Parameters
    ----------

    wanted : type
      A sized number, as 'quint16', which has Qt's form for its size; int,
      whose form 'plain' names; float, C++'s 'double'; bool; or a class of
      a program built on one of these. Where Qt has no form for a size the
      number is read by the 'plain' one, and has to fit.

    forms : Dict[str, str]
      The name of the ritual of each form, by the name Qt's meta-types
      give its type, as {'ushort': 'ritual_...ERt'}.

    plain : str
      The type an int of Python is read as, as 'int'.

    read : Callable[[str, int], Any]
      Calls a ritual with the address of the number it fills.

    Returns
    -------

    Any
      The number, of the type 'wanted'. NotImplemented where that is no
      type of a number, or one Qt has no form for.

    Raises
    ------

    OverflowError
      The number read does not fit the size named.
    """
    from ._signal import SIZED
    if issubclass(wanted, bool):
      name = 'bool'
    elif issubclass(wanted, CuteNumber):
      if wanted.__qt_type__ is None:
        return NotImplemented
      name = wanted.__qt_type__ if wanted.__qt_type__ in forms else plain
    elif issubclass(wanted, int):
      name = plain
    elif issubclass(wanted, float):
      name = 'double'
    else:
      return NotImplemented
    if name not in forms:
      return NotImplemented
    types = {**SIZED, 'bool': ctypes.c_bool, 'double': ctypes.c_double}
    place = types[name]()
    read(forms[name], ctypes.addressof(place))
    if wanted in (bool, int, float):
      return place.value
    return wanted(place.value)

  @staticmethod
  def nameOf(element: Any) -> Any:
    """Gives the name of a sized number, as 'quint32' of the class
    quint32, by which a list, a set and a map keep the numbers they hold;
    anything else as it is."""
    if isinstance(element, type) and issubclass(element, CuteNumber):
      return element.__name__
    return element

  @classmethod
  def makeSized(cls, name: str, qtType: str, letter: Optional[str],
                bits: int, signed: bool) -> type:
    """Gives the class of one size, as 'quint32': its name, the name
    Qt's meta-types give the type of C++, the letter of D-Bus, None where
    it has none, and its bits, with a sign or without."""
    least = -(1 << (bits - 1)) if signed else 0
    most = (1 << (bits - 1)) - 1 if signed else (1 << bits) - 1
    made = type(cls)(name, (cls,), {
        '__qt_type__': qtType,
        '__dbus_letter__': letter,
        '__least__': least,
        '__most__': most,
        '__module__': 'cutienator.cute',
        '__doc__': """A whole number of %d bits %s, Qt's '%s'%s; see
        'CuteNumber'.""" % (
            bits, 'with a sign' if signed else 'without a sign', name,
            '' if letter is None else ", D-Bus '%s'" % letter),
    })
    cls.__sized_classes__[qtType] = made
    return made
