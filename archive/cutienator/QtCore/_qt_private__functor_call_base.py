"""
QtPrivate::FunctorCallBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost, save
#  'call_internal', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class FunctorCallBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::FunctorCallBase: a plain Python object
  standing in front of one C++ QtPrivate::FunctorCallBase.

  C++ hands a QtPrivate::FunctorCallBase around as a copy, so every C++
  QtPrivate::FunctorCallBase behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::FunctorCallBase has a ritual yet: its one
  function, 'call_internal', is written by hand, see 'What to expect'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::FunctorCallBase::~FunctorCallBase()': the destructor:
    Python removes its C++ QtPrivate::FunctorCallBase by it, and has no other
    use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtPrivate::FunctorCallBase is created at the first use, not by
    'QtPrivate::FunctorCallBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::FunctorCallBase back gives a copy the
    ritual made for Python, in a new cute QtPrivate::FunctorCallBase.
  - Qt's template choosing a type at the call and taking a functor,
    'call_internal', is written by hand, on no ritual of its own: any
    callable of Python is taken and called at once, and the class of the
    value Qt asked for comes last, as 'call_internal<int>(args, fn)' is
    'call_internal(args, fn, int)', with None for C++'s 'void'. What the
    function gives is written where Qt asked for it, by the QMetaType of the
    class; what is no value of the class is refused with 'TypeError', and a
    whole number the number of C++ cannot hold with 'OverflowError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::FunctorCallBase'

  #  Qt's '~QtPrivate::FunctorCallBase()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::FunctorCallBase behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate15FunctorCallBaseD1Ev'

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

  def __copy__(self) -> FunctorCallBase:
    """
    Gives a new QtPrivate::FunctorCallBase made by Qt's copy constructor: a
    C++ QtPrivate::FunctorCallBase of its own, which Python owns, holding
    what this one holds.
    """
    return FunctorCallBase(self)

  def __deepcopy__(self, memo: dict) -> FunctorCallBase:
    """As '__copy__': C++ copies a QtPrivate::FunctorCallBase whole."""
    return FunctorCallBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::FunctorCallBase::FunctorCallBase()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-functorcallbase.html#FunctorCallBase
    """
    #  QtPrivate::FunctorCallBase::FunctorCallBase()
    self._noteCreation(FunctorCallBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15FunctorCallBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FunctorCallBase) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::FunctorCallBase::FunctorCallBase(const
    QtPrivate::FunctorCallBase &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-functorcallbase.html#FunctorCallBase

    Parameters
    ----------

    other : FunctorCallBase
      Passed on as a value: Qt reads the C++ QtPrivate::FunctorCallBase,
      which stays Python's own.
    """
    #  QtPrivate::FunctorCallBase::FunctorCallBase(const
    #      QtPrivate::FunctorCallBase &other)
    self._noteCreation(FunctorCallBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate15FunctorCallBaseC1ERKS0_',
        self._valueOf(other),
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

  @staticmethod
  @overload(object, Callable, type)
  @overload(object, Callable, type(None))
  def call_internal(
      args: object,
      fn: Callable,
      cls: Optional[type],
  ) -> None:
    """
    Calls a function and puts what it gives where Qt asked for it, as
    Qt's template 'void QtPrivate::FunctorCallBase::call_internal<R,
    Lambda>(void **args, Lambda &&fn)' does for the slot of a connection:
    'args[0]' is the place of the value a slot gives, a value of 'R' that
    Qt made already, or no address where Qt asked for none. The class C++
    writes in angle brackets comes last: 'call_internal<int>(args, fn)'
    is 'call_internal(args, fn, int)', and 'call_internal<void>(args,
    fn)' is 'call_internal(args, fn, None)'. Written by hand, as Qt's
    lines, on the ritual a slot of Python gives its value by
    ('ritual_cute_slot_give'), which writes by the QMetaType of the class
    ('QMetaType.fromType').

    The function is called once, before 'call_internal' returns, and not
    kept; what it raises is raised from here. With None for the class,
    and where the function gives None, C++'s 'void', nothing is written.

    Qt's own words: Qt documents no private class.

    What the value is written as
    ----------------------------

    - bool, int, float, str, bytes: C++'s 'bool', 'int', 'double',
      'QString', 'QByteArray'. The value given is made the class as
      worktoy's 'typeCast' does, without loss: 5 for a float, not 2.5
      for an int.
    - One of cutienator's sized numbers, as 'quint8': the number of C++
      of that width and sign.
    - list and dict: 'QVariantList' and 'QVariantMap'.
    - An enum or flags of Qt: a member of it, or a join of its flags.
    - A value class of Qt, as QUrl: an object of it, copied.
    - A QObject class: C++'s 'R' is then the address, 'cls *'; an object
      of the class, or None for no object.

    Parameters
    ----------

    args : object
      The array of addresses Qt hands a slot, of which the first is
      read: its address as an int, as Qt gives it, or an array of
      'ctypes.c_void_p' or other memory holding it. Not read where 'cls'
      is None.

    fn : Callable
      The function, called with nothing.

    cls : Optional[type]
      The class of the value Qt asked for; None, or the class of None,
      for C++'s 'void'.

    Raises
    ------

    TypeError
      Qt has no QMetaType for 'cls'; 'args' holds no array where one is
      read; or the function gave what is no value of 'cls'. Nothing is
      written then.

    OverflowError
      The function gave a whole number the number of C++ cannot hold:
      an 'int' of C++ holds 32 bits.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from worktoy.utilities import typeCast
    from ..cute import CuteFlags, CuteJoin, CuteNum, CuteNumber
    from ..cute import qint32, qint64
    from . import QMetaType, QObject, QVariant
    if cls is None or cls is type(None):
      #  C++'s 'void': Qt asked for no value, and 'args' is not read.
      fn()
      return
    isObject = issubclass(cls, QObject)
    isSized = issubclass(cls, CuteNumber) and cls.__qt_type__ is not None
    if isObject:
      target = None
    elif isSized:
      target = QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', cls.__qt_type__.encode()))
    else:
      target = QMetaType.fromType(cls)
    #  'kept' holds what was made of the memory given, until Qt is done.
    address, kept = CuteMixin._memoryOf(args, None, False)
    if not address:
      infoSpec = """Qt reads 'args[0]', the place of a '%s': 'args' is
      the array of addresses Qt hands a slot, and None holds none."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    place = ctypes.c_void_p.from_address(address).value
    made = given = fn()
    if given is None and not isObject:
      #  The function gave nothing, C++'s 'void': nothing is written.
      return
    qtClass = getattr(cls, '__qt_class__', None)
    plain = int if isSized else cls
    if isObject or isinstance(qtClass, str):
      #  An object or a value of a class of Qt goes as it is.
      fits = isinstance(given, cls) or (isObject and given is None)
    elif issubclass(cls, (CuteNum, CuteFlags)):
      #  A member of the enum, or a join of members of its flags, goes as
      #  its number, which Qt makes the enum of. A member of another enum
      #  does not, as in C++.
      isJoin = isinstance(given, CuteJoin) and issubclass(cls, CuteFlags)
      fits = isinstance(given, cls) or isJoin
      made = given.value if fits else None
    elif plain in (bool, int, float, str, bytes):
      try:
        made = typeCast(plain, given)
        fits = True
      except TypeError:
        fits = False
    else:
      fits = isinstance(given, cls)
    if fits and plain is int:
      #  A whole number of Python has no size: it is made the size of C++
      #  here, which raises 'OverflowError' for what the size cannot hold.
      made = (cls if isSized else qint32)(int(made))
    box = None
    if fits and not isObject and not isinstance(qtClass, str):
      #  A whole number in a list or a dict that no 'qlonglong' holds is
      #  refused: a QVariant would be made of another number.
      pending = [made] if isinstance(made, (list, dict)) else []
      while pending:
        each = pending.pop()
        if isinstance(each, dict):
          pending.extend(each.values())
        elif isinstance(each, (list, tuple)):
          pending.extend(each)
        elif isinstance(each, int) and not isinstance(
            each, (bool, CuteNumber)):
          qint64(each)
      #  The QVariant is held until Qt has copied what is in it. A list
      #  of text alone comes as a 'QStringList', and is made the
      #  'QVariantList' a list is written as.
      box = QVariant.fromValue(made)
      fits = box.typeId() == target.id() or box.convert(target)
    if not fits:
      infoSpec = """Qt asked for a '%s', and the function gave %r, a
      '%s'."""
      info = infoSpec % (cls.__name__, given, type(given).__name__)
      raise TypeError(' '.join(info.split()))
    if not place:
      #  Qt asked for no value: what the function gave is let go.
      return
    if isObject:
      found = None if given is None else given._addressAs(cls.__qt_class__)
      ctypes.c_void_p.from_address(place).value = found
      return
    source = given._addressAs(qtClass) if box is None else box.constData()
    Rituals.callFrom(
        'QtCore', 'ritual_cute_slot_give', address, target.id(), source)
