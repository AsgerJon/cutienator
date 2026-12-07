"""
QtPrivate::BindingFunctionVTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost, save
#  'createFor', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class BindingFunctionVTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtPrivate::BindingFunctionVTable: a plain Python
  object standing in front of one C++ QtPrivate::BindingFunctionVTable.

  C++ hands a QtPrivate::BindingFunctionVTable around as a copy, so every C++
  QtPrivate::BindingFunctionVTable behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::BindingFunctionVTable has a ritual yet: its
  one function, 'createFor', is written by hand, see 'What to expect'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QtPrivate::BindingFunctionVTable that Python can read are attributes, 1 in
  all: 'size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::BindingFunctionVTable::~BindingFunctionVTable()': the
    destructor: Python removes its C++ QtPrivate::BindingFunctionVTable by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 1 a template; 1 forbidden.

  What to expect
  --------------

  - The C++ QtPrivate::BindingFunctionVTable is created at the first use, not
    by 'QtPrivate::BindingFunctionVTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::BindingFunctionVTable back gives a copy
    the ritual made for Python, in a new cute
    QtPrivate::BindingFunctionVTable.
  - Qt's template choosing its types at the call, 'createFor', is written by
    hand, in Python on 'ctypes' and on no ritual: the classes are the
    arguments, as 'createFor<Functor, int>()' is 'createFor(type(function),
    int)'. The table it gives is no copy: it lives as long as the program,
    and the cute object stands for it. Its functor is a reference to a
    callable of Python, as 'ctypes.py_object(function)' holds one, and
    Python holds the callable as long as Qt keeps the binding made of it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::BindingFunctionVTable'

  #  Qt's '~QtPrivate::BindingFunctionVTable()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::BindingFunctionVTable behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate21BindingFunctionVTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::BindingFunctionVTable, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QtPrivate::BindingFunctionVTable::size'.
    """
    #  reads the data member const qsizetype
    #      QtPrivate::BindingFunctionVTable::size
    return self.uglySide.call(
        'ritual_get_9QtPrivate21BindingFunctionVTable4size',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BindingFunctionVTable:
    """
    Gives a new QtPrivate::BindingFunctionVTable made by Qt's copy
    constructor: a C++ QtPrivate::BindingFunctionVTable of its own, which
    Python owns, holding what this one holds.
    """
    return BindingFunctionVTable(self)

  def __deepcopy__(self, memo: dict) -> BindingFunctionVTable:
    """As '__copy__': C++ copies a QtPrivate::BindingFunctionVTable whole."""
    return BindingFunctionVTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: BindingFunctionVTable) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::BindingFunctionVTable::BindingFunctionVTable(const
    QtPrivate::BindingFunctionVTable &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-bindingfunctionvtable.html

    Parameters
    ----------

    other : BindingFunctionVTable
      Passed on as a value: Qt reads the C++
      QtPrivate::BindingFunctionVTable, which stays Python's own.
    """
    #  QtPrivate::BindingFunctionVTable::BindingFunctionVTable(const
    #      QtPrivate::BindingFunctionVTable &other)
    self._noteCreation(BindingFunctionVTable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate21BindingFunctionVTableC1ERKS0_',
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
  @overload(type)
  @overload(type, type)
  def createFor(
      cls: type,
      propertyType: Optional[type] = None,
  ) -> BindingFunctionVTable:
    """
    Gives Qt's table of the functions of a binding for a class of
    callables of Python, as Qt's template 'BindingFunctionVTable
    QtPrivate::BindingFunctionVTable::createFor<Callable, PropertyType>()'
    gives one for a class of functors of C++. The classes C++ writes in
    angle brackets are the arguments: 'createFor<Functor, int>()' is
    'createFor(type(function), int)'. Written by hand, in Python on
    'ctypes', on no ritual: Qt's function is one the C++ compiler runs
    for each class, and no library holds it.

    Qt knows the functor of a binding by its address alone, and the table
    tells it how to call, move and remove one. A functor of a class of
    Python at an address is a reference to the object, as
    'ctypes.py_object(function)' holds one, and 'size' is the size of an
    address. Qt moves the functor into the binding it makes of it, as
    'QUntypedPropertyBinding(metaType, table.uglySide.getAddress(),
    ctypes.py_object(function), location)': from then on Python holds the
    object as long as Qt keeps the binding, and lets go of it when Qt
    removes the binding.

    Qt's own words: Qt documents no private class.

    The two forms
    -------------

    - 'createFor(cls, propertyType)', Qt's typed form: Qt calls the
      object with nothing, and it gives the value of the property, which
      is written as 'propertyType' the way
      'QtPrivate.FunctorCallBase.call_internal' writes one, for the
      classes named there. Where the property holds an equal value
      already, nothing is written and Qt is told nothing changed. C++
      fixes the type of the property with the table; here Qt says it at
      each call, and for a property of another type than 'propertyType'
      nothing is written: 'TypeError', kept as below.
    - 'createFor(cls)', Qt's untyped form: Qt calls the object with
      the QMetaType of the property and its data, a cute QMetaType and a
      cute QUntypedPropertyData standing for the data where it is, and
      the object writes the value itself and gives True where it changed
      it, else False.

    What the object raises, and what it gives that is no value of
    'propertyType' or no bool, is kept by 'Rituals.keepException' and
    raised where Python was; Qt is told nothing changed.

    Parameters
    ----------

    cls : type
      The class of the functor, C++'s 'Callable': one whose objects can
      be called, as 'type(function)' of a function.

    propertyType : Optional[type]
      The class of the value of the property, C++'s 'PropertyType'. Left
      out for the untyped form.

    Returns
    -------

    BindingFunctionVTable
      The cute object standing for the table. The table itself is made
      once for each pair of classes and lives as long as the program, as
      C++'s constant 'bindingFunctionVTable<Callable, PropertyType>'
      does, so a binding may hold its address.

    Raises
    ------

    TypeError
      Objects of 'cls' cannot be called, or Qt has no QMetaType for
      'propertyType'; see 'QMetaType.fromType'.
    """
    from ..cute import CuteNumber
    from . import QMetaType, QObject, QtPrivate, QUntypedPropertyData
    if not any('__call__' in vars(base) for base in cls.__mro__):
      infoSpec = """Qt's 'BindingFunctionVTable::createFor' takes the
      class of a functor, and an object of '%s' cannot be called."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    tables = vars(BindingFunctionVTable).get('__function_tables__', None)
    if tables is None:
      #  Each table made, by its pair of classes, kept as long as the
      #  program runs: C++ holds only its address.
      tables = dict()
      type.__setattr__(BindingFunctionVTable, '__function_tables__', tables)
    key = (cls, propertyType)
    if key in tables:
      return tables[key][0]
    isObject = propertyType is not None and issubclass(propertyType, QObject)
    if propertyType is None or isObject:
      #  A QObject is a property by its address, which needs no QMetaType.
      metaType = None
    elif (issubclass(propertyType, CuteNumber)
          and propertyType.__qt_type__ is not None):
      metaType = QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id',
          propertyType.__qt_type__.encode()))
    else:
      metaType = QMetaType.fromType(propertyType)
    #  The flag of QMetaType::TypeFlag telling the address of a QObject.
    pointerToQObject = QMetaType.TypeFlag.PointerToQObject.value
    #  The objects Qt holds, each by the address of the functor Qt moved
    #  it to: held from the move until Qt removes that functor.
    held = dict()

    def call(metaTypeAddress: int, data: int, functor: int) -> bool:
      """Evaluates a binding for Qt: calls the object the functor at the
      address refers to, and says whether the value changed."""
      try:
        pointer = ctypes.c_void_p.from_address(functor).value
        function = ctypes.cast(pointer, ctypes.py_object).value
        if not isinstance(function, cls):
          infoSpec = """Qt called a binding by the table of '%s' with a
          functor that is a '%s'."""
          info = infoSpec % (cls.__name__, type(function).__name__)
          raise TypeError(' '.join(info.split()))
        #  A QMetaType is the one address C++ hands over in its place.
        slot = ctypes.c_void_p(metaTypeAddress)
        asked = QMetaType._cuteInside(ctypes.addressof(slot), slot)
        if propertyType is None:
          changed = function(
              QMetaType(asked), QUntypedPropertyData._cuteInside(data, None))
          if not isinstance(changed, bool):
            infoSpec = """The untyped function of a binding says whether
            it changed the value, True or False, and it gave %r."""
            raise TypeError(' '.join((infoSpec % (changed,)).split()))
          return changed
        #  C++ fixes the type of the property with the table as it
        #  compiles. Here Qt says it at each call, and a value is never
        #  written as another type than the property holds.
        if isObject:
          fits = bool(asked.flags().value & pointerToQObject)
        else:
          fits = asked.id() == metaType.id()
        if not fits:
          infoSpec = """Qt evaluates a binding of a '%s' by the table
          'createFor' made for a '%s': nothing is written."""
          info = infoSpec % (asked.name(), propertyType.__name__)
          raise TypeError(' '.join(info.split()))
        given = function()
        write = QtPrivate.FunctorCallBase.call_internal
        if isObject:
          scratch = ctypes.c_void_p(None)
          argv = (ctypes.c_void_p * 1)(ctypes.addressof(scratch))
          write(argv, lambda: given, propertyType)
          there = ctypes.c_void_p.from_address(data)
          if there.value == scratch.value:
            return False
          there.value = scratch.value
          return True
        if given is None:
          infoSpec = """The function of a binding gave None, and Qt has
          to be given a '%s'."""
          raise TypeError(' '.join(
              (infoSpec % propertyType.__name__).split()))
        #  A value of the type Qt makes, which the value given is written
        #  to as 'propertyType', compared with the property and copied.
        place = metaType.create()
        try:
          argv = (ctypes.c_void_p * 1)(place)
          write(argv, lambda: given, propertyType)
          if metaType.equals(data, place):
            return False
          metaType.destruct(data)
          metaType.construct(data, place)
          return True
        finally:
          metaType.destroy(place)
      except BaseException as exception:
        Rituals.keepException(exception)
        return False

    def destroy(functor: int) -> None:
      """Lets go of the object of a functor Qt removes."""
      held.pop(functor, None)

    def moveConstruct(target: int, source: int) -> None:
      """Moves a functor for Qt: the reference is copied to the new
      address, and the object held for it from here on. The functor
      moved from stays its owner's, as 'ctypes.py_object' holds its
      own."""
      try:
        pointer = ctypes.c_void_p.from_address(source).value
        function = ctypes.cast(pointer, ctypes.py_object).value
        ctypes.c_void_p.from_address(target).value = pointer
        held[target] = function
      except BaseException as exception:
        Rituals.keepException(exception)

    #  The functions of C, in the order Qt's table has them, and the
    #  table: three addresses and the size of a functor, each as wide as
    #  an address. All are kept with the table: C++ holds only addresses.
    functions = (
        ctypes.CFUNCTYPE(
            ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p,
            ctypes.c_void_p)(call),
        ctypes.CFUNCTYPE(None, ctypes.c_void_p)(destroy),
        ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)(
            moveConstruct),
    )
    table = (ctypes.c_void_p * 4)(
        *(ctypes.cast(function, ctypes.c_void_p).value
          for function in functions),
        ctypes.sizeof(ctypes.py_object))
    cuteTable = BindingFunctionVTable._cuteInside(
        ctypes.addressof(table), (table, functions, held))
    tables[key] = (cuteTable, table, functions, held)
    return cuteTable
