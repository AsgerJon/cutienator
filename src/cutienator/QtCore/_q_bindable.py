"""
QBindable stands for the binding of one property of a QObject.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import itertools
import sys
import threading
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ._q_untyped_bindable import QUntypedBindable
from ._q_untyped_property_binding import QUntypedPropertyBinding
from ._q_meta_property import QMetaProperty
from ._q_object import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from . import QMetaType, QVariant

#  The flags of QMetaType::TypeFlag telling a pointer, one to a QObject,
#  and an enum.
IS_POINTER = 0x800
POINTER_TO_QOBJECT = 0x8
ENUMERATION = 0x10
#  The type of C an enum or flags of each size is written as.
ENUMS = {1: ctypes.c_byte, 2: ctypes.c_short, 4: ctypes.c_int,
         8: ctypes.c_longlong}
#  The functions of C of Qt's 'BindingFunctionVTable': the call
#  evaluating a binding (the meta-type, the data of the property, the
#  functor), the destructor of a functor, and its move.
CALL_TYPE = ctypes.CFUNCTYPE(
    ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
DESTROY_TYPE = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
MOVE_TYPE = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)


class _BindingFunctionVTable(ctypes.Structure):
  """Qt's 'QtPrivate::BindingFunctionVTable', as C lays it out."""
  _fields_ = [('call', CALL_TYPE), ('destroy', DESTROY_TYPE),
              ('moveConstruct', MOVE_TYPE), ('size', ctypes.c_ssize_t)]


class QBindable(QUntypedBindable):
  """
  The binding of one property of a QObject, as Qt's 'QBindable<T>': its
  value can be read and written, and set to a binding, a function Qt
  calls again each time a property the function reads changes. Qt's
  'QBindable<T>' is a pattern for one class for each type of value, and
  so no class the dev tooling reads; this one class stands for all of
  them. Each 'bindable...' function of a cute class gives one, as
  'QTimer.bindableInterval':

    fast, slow = QTimer(), QTimer()
    slow.bindableInterval().setBinding(lambda: fast.interval() * 10)
    fast.setInterval(25)
    slow.interval()                    # 250, kept so by Qt

  It is made of a QObject and the name of a property declared bindable
  (Qt's 'BINDABLE'), as Qt's 'QBindable(QObject *obj, const char
  *property)':

    QBindable(timer, 'interval')

  This file is written by hand.

  What to expect
  --------------

  - 'value' and 'setValue' read and write the property as its getter
    and setter do, in the types the cute getter gives: a number, text, a
    member of an enum or flags of Qt, a QObject of its cute class, or a
    value class of Qt.
  - 'setBinding' takes a function of Python, called with nothing,
    giving the value; Qt calls it at once and again each time a
    bindable property it read changes, as for a binding of C++ made
    with 'Qt::makePropertyBinding'. It gives back the binding there was
    before. Writing the property by its setter or 'setValue' ends the
    binding, as in C++.
  - 'setBinding' takes a 'QUntypedPropertyBinding' too, as one 'binding'
    or 'takeBinding' gave, and gives back the binding there was before.
  - What the function of a binding raises is raised where Python was
    when Qt called it, by 'Rituals.keepException', as for every
    function Qt calls; the property keeps its value.
  - Everything of 'QUntypedBindable' is there: 'isValid', 'isReadOnly',
    'hasBinding', 'binding', 'takeBinding', 'metaType', 'onValueChanged',
    'subscribe', 'addNotifier'.
  - A wrong value is refused in Python, with 'TypeException'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Qt's table of the functions of a binding of Python, made once and
  #  held here with them, as C++ keeps only the address; the function of
  #  each binding there is and the bindable writing it, by its key; the
  #  next key. A binding holds the property's QMetaProperty, not the
  #  object, which it would keep from going.
  __binding_table__ = None
  __binding_functions__ = None
  __bound_functions__ = dict()  # type: Dict[int, Tuple[Callable, Any]]
  __bound_lock__ = threading.Lock()
  __next_keys__ = itertools.count(1)

  #  Private Variables
  #  The QObject, and the QMetaProperty of its property.
  __bound_object__ = None
  __bound_property__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, str)
  def __init__(self, obj: QObject, property: str) -> None:
    """
    The binding of the property of the object of that name, as Qt's
    'QBindable(QObject *obj, const char *property)'.

    Raises
    ------

    AttributeError
      The object has no property of that name.

    ValueError
      The property is not declared bindable.
    """
    meta = obj.metaObject()
    index = meta.indexOfProperty(property)
    if index < 0:
      infoSpec = """The '%s' has no property '%s'."""
      info = infoSpec % (type(obj).__name__, property)
      raise AttributeError(' '.join(info.split()))
    self._takeProperty(obj, meta.property(index))

  @overload(QObject, QMetaProperty)
  def __init__(self, obj: QObject, property: QMetaProperty) -> None:
    """
    The binding of the property of the object, as Qt's 'QBindable(QObject
    *obj, const QMetaProperty &property)'.

    Raises
    ------

    ValueError
      The property is not declared bindable.
    """
    self._takeProperty(obj, property)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def value(self) -> Any:
    """
    Gives the value of the property, as Qt's 'T QBindable::value()
    const' does; see the class.

    Raises
    ------

    RuntimeError
      The QBindable was made of nothing, 'QBindable()', and stands for
      no property: Qt gives a value of the type made of nothing there,
      and Python knows no type of a property that is not there.
    """
    property = self.__bound_property__
    if property is None:
      infoSpec = """This QBindable stands for no property, so it has no
      value: make it of an object and the name of a property, as
      'QBindable(obj, "objectName")'; 'isValid()' says whether it stands
      for one."""
      raise RuntimeError(' '.join(infoSpec.split()))
    return self._pythonOf(property, property.read(self.__bound_object__))

  def setValue(self, value: Any) -> None:
    """
    Writes the property, ending its binding, as Qt's 'void
    QBindable::setValue(const T &value)' does.

    Raises
    ------

    TypeException
      The value is not of the type of the property.

    RuntimeError
      The property cannot be written: it has no setter.
    """
    if self.isReadOnly():
      infoSpec = """The property '%s' cannot be written: Qt declares no
      setter for it."""
      info = infoSpec % self.__bound_property__.name()
      raise RuntimeError(' '.join(info.split()))
    property = self.__bound_property__
    variant = self._variantOf(property, value)
    if not property.write(self.__bound_object__, variant):
      raise TypeException(property.name(), value, self._readType(property))

  @overload(QUntypedPropertyBinding)
  def setBinding(self, binding: QUntypedPropertyBinding) -> Any:
    """
    Sets the binding of the property, as Qt's 'QPropertyBinding<T>
    QBindable::setBinding(const QPropertyBinding<T> &binding)' does, and
    gives back the binding there was before.

    Raises
    ------

    RuntimeError
      Qt refused the binding: the property cannot be written, or the
      binding gives a value of another type.
    """
    before = self.binding()
    if not QUntypedBindable.setBinding(self, binding):
      infoSpec = """Qt refused the binding of the property '%s': it
      cannot be written, or the binding gives a '%s' where the property
      holds a '%s'."""
      info = infoSpec % (self.__bound_property__.name(),
                         binding.valueMetaType().name(),
                         self.metaType().name())
      raise RuntimeError(' '.join(info.split()))
    return before

  @overload(Callable)
  def setBinding(self, function: Callable) -> Any:
    """
    Sets the binding of the property to a function of Python, as Qt's
    'QPropertyBinding<T> QBindable::setBinding(Functor f)' does, and
    gives back the binding there was before; see the class.

    Raises
    ------

    RuntimeError
      Qt refused the binding: the property cannot be written.
    """
    return self.setBinding(self._bindingOf(function))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _takeProperty(self, obj: QObject, property: QMetaProperty) -> None:
    """Stands for the binding of the property of the object, made by
    Qt's 'QMetaProperty::bindable'.

    Raises
    ------

    ValueError
      The property is not declared bindable.
    """
    if not property.isBindable():
      infoSpec = """The property '%s' of the '%s' is not bindable: Qt
      declares no 'BINDABLE' for it."""
      info = infoSpec % (property.name(), type(obj).__name__)
      raise ValueError(' '.join(info.split()))
    self.__bound_object__ = obj
    self.__bound_property__ = property
    QUntypedBindable.__init__(self, property.bindable(obj))
    self.uglySide

  @staticmethod
  def _isDuration(property: QMetaProperty) -> bool:
    """Says whether a property is a 'std::chrono' duration, which Python
    has as a whole number of its unit."""
    return 'chrono' in (property.metaType().name() or '')

  @staticmethod
  def _findEnumClass(property: QMetaProperty) -> Optional[type]:
    """Gives the cute class of the enum or flags of a property, found in
    the parts of Qt imported so far; None when there is none."""
    enum = property.enumerator()
    scope = enum.scope() or ''
    for moduleName in sorted(sys.modules):
      if not (moduleName.startswith('cutienator.Qt') and
              moduleName.count('.') == 1):
        continue
      owner = getattr(sys.modules[moduleName], scope, None)
      if owner is None:
        continue
      for name in (enum.name(), enum.enumName()):
        found = getattr(owner, name or '', None)
        if isinstance(found, type):
          return found
    return None

  @classmethod
  def _readType(cls, property: QMetaProperty) -> type:
    """
    Gives the type of Python the value of a property is: as a signal
    hands a value of its meta-type over, the cute class of an enum or
    flags, and a whole number for a duration.

    Raises
    ------

    TypeError
      Python cannot read a value of that type yet.
    """
    from ..cute import Signal
    if property.isEnumType():
      found = cls._findEnumClass(property)
      return int if found is None else found
    if cls._isDuration(property):
      return int
    return Signal._findPythonType(property.metaType().id())

  @classmethod
  def _pythonOf(cls, property: QMetaProperty, variant: QVariant) -> Any:
    """Gives the value of a QVariant of a property, in the type of Python
    of the property; see '_readType'."""
    from ..cute import Signal
    if cls._isDuration(property):
      return ctypes.c_longlong.from_address(variant.constData()).value
    given = cls._readType(property)
    read = Signal._makeReader(given, property.metaType().id())
    argv = (ctypes.c_void_p * 2)(None, variant.constData())
    return read(ctypes.addressof(argv), 1)

  @classmethod
  def _variantOf(cls, property: QMetaProperty, value: Any) -> QVariant:
    """
    Gives a new QVariant of the type of a property holding a value of
    Python.

    Raises
    ------

    TypeException
      The value is not of the type of the property.
    """
    from . import QVariant
    from ..cute import CuteValue
    metaType = property.metaType()
    name = property.name()
    given = cls._readType(property)
    flags = metaType.flags().value
    if flags & (IS_POINTER | POINTER_TO_QOBJECT):
      if value is None:
        held = ctypes.c_void_p(0)
      elif isinstance(value, given):
        pointee = (metaType.name() or '').replace('const ', '')
        held = ctypes.c_void_p(value._addressAs(pointee.rstrip('*').strip()))
      else:
        raise TypeException(name, value, given, type(None))
      return cls._variantAt(metaType, ctypes.addressof(held))
    if property.isEnumType() or cls._isDuration(property):
      if not isinstance(value, given) or isinstance(value, bool):
        raise TypeException(name, value, given)
      number = value if isinstance(value, int) else value.value
      held = ENUMS[metaType.sizeOf()](number)
      return cls._variantAt(metaType, ctypes.addressof(held))
    if given is float and isinstance(value, int) and not isinstance(
        value, bool):
      value = float(value)
    if given in (bool, int, float, str) and (
        not isinstance(value, given) or (
            given is int and isinstance(value, bool))):
      raise TypeException(name, value, given)
    #  A value class of Qt takes what Python has for it too, as a list
    #  of text for a QStringList, as its setter does; nothing else.
    if not isinstance(value, (given, list, tuple, dict, bytes, bytearray)):
      raise TypeException(name, value, given)
    try:
      variant = CuteValue.toVariant(value)
    except TypeError as typeError:
      raise TypeException(name, value, given) from typeError
    if variant.typeId() != metaType.id():
      variant = QVariant(variant)
      if not variant.convert(metaType):
        raise TypeException(name, value, given)
    return variant

  @staticmethod
  def _variantAt(metaType: QMetaType, address: int) -> QVariant:
    """Gives a new QVariant of a meta-type, a copy of the value at the
    address."""
    from . import QVariant
    made = Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', metaType.id(), address)
    return QVariant._cuteOwning(made)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  BINDINGS OF PYTHON   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getBindingTable(cls) -> _BindingFunctionVTable:
    """Gives Qt's table of the functions of a binding of Python, made
    once: its functor is the key of the function, 8 bytes."""
    if cls.__binding_table__ is None:
      functions = (CALL_TYPE(cls._evaluate), DESTROY_TYPE(cls._destroy),
                   MOVE_TYPE(cls._move))
      table = _BindingFunctionVTable(*functions, 8)
      type.__setattr__(cls, '__binding_functions__', functions)
      type.__setattr__(cls, '__binding_table__', table)
    return cls.__binding_table__

  def _bindingOf(self, function: Callable) -> QUntypedPropertyBinding:
    """Gives a new binding of the type of the property, calling the
    function of Python, as Qt's 'Qt::makePropertyBinding' does of a
    function of C++."""
    from . import QPropertyBindingSourceLocation
    cls = type(self)
    key = next(cls.__next_keys__)
    with cls.__bound_lock__:
      cls.__bound_functions__[key] = (function, self.__bound_property__)
    functor = bytearray(ctypes.c_uint64(key))
    table = cls._getBindingTable()
    binding = QUntypedPropertyBinding(
        self.__bound_property__.metaType(), ctypes.addressof(table), functor,
        QPropertyBindingSourceLocation())
    #  Qt moves the functor into the binding as it is made, at once.
    binding.uglySide
    return binding

  @classmethod
  def _evaluate(cls, _: Optional[int], data: Optional[int],
                functor: Optional[int]) -> bool:
    """
    Calls the function of a binding and writes what it gives into the
    data of the property, as Qt's evaluation of a binding does; says
    whether the value changed. What the function raises is kept by
    'Rituals.keepException', and the value stays.
    """
    try:
      key = ctypes.c_uint64.from_address(functor).value
      with cls.__bound_lock__:
        function, property = cls.__bound_functions__[key]
      variant = cls._variantOf(property, function())
      metaType = property.metaType()
      given = variant.constData()
      if metaType.equals(data, given):
        return False
      metaType.destruct(data)
      metaType.construct(data, given)
      return True
    except BaseException as exception:
      Rituals.keepException(exception)
      return False

  @classmethod
  def _destroy(cls, functor: Optional[int]) -> None:
    """Lets go of the function of a binding Qt removed."""
    key = ctypes.c_uint64.from_address(functor).value
    with cls.__bound_lock__:
      cls.__bound_functions__.pop(key, None)

  @staticmethod
  def _move(target: Optional[int], source: Optional[int]) -> None:
    """Moves the key of a function, as Qt moves a functor."""
    ctypes.memmove(target, source, 8)
