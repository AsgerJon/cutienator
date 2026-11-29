"""
QV4::SetPrototype binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4setobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::SetPrototype to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class SetPrototype(QV4.WeakSetPrototype):
  """
  The cute side of Qt's QV4::SetPrototype: a plain Python object standing in
  front of one C++ QV4::SetPrototype.

  It is built on the cute 'QV4::WeakSetPrototype', as Qt's QV4::SetPrototype
  is built on Qt's QV4::WeakSetPrototype, and has everything that class has.

  What exists
  -----------

  No function of Qt's QV4::SetPrototype yet. None can be made from Python:
  one comes out of a function of another class that gives one back.

  What has no ritual
  ------------------

  10 of the 10 functions Qt declares: 9 leans on 'QV4; 1 the compiler refuses
  its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QV4::SetPrototype is created at the first use, not by
    'QV4::SetPrototype(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::SetPrototype.
  - Each name of Qt's QV4::SetPrototype that has no cute function yet,
    '__init__', 'method_clear', 'method_entries', 'method_forEach',
    'method_get_size', 'method_values', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::SetPrototype'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QV4::SetPrototype::SetPrototype()': the compiler refuses its ritual
    as it would be written here: call to implicitly-deleted default
    constructor of 'QV4::SetPrototype'.
    """
    raise NotImplementedError(
        "'QV4.SetPrototype.__init__' has no cute function yet. Qt's "
        "'QV4::SetPrototype::SetPrototype()': the compiler refuses its "
        "ritual as it would be written here: call to implicitly-deleted "
        "default constructor of 'QV4::SetPrototype'.")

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
  def method_clear(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::SetPrototype::method_clear(const FunctionObject
    *a0, const Value *thisObject, const Value *argv, int argc)': leans on
    'QV4::SetObject::static_vtbl', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.SetPrototype.method_clear' has no cute function yet. Qt's "
        "'ReturnedValue QV4::SetPrototype::method_clear(const "
        "FunctionObject *a0, const Value *thisObject, const Value *argv, "
        "int argc)': leans on 'QV4::SetObject::static_vtbl', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def method_entries(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::SetPrototype::method_entries(const
    FunctionObject *a0, const Value *thisObject, const Value *argv, int
    argc)': leans on 'QV4::SetIteratorObject::static_vtbl', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QV4.SetPrototype.method_entries' has no cute function yet. Qt's "
        "'ReturnedValue QV4::SetPrototype::method_entries(const "
        "FunctionObject *a0, const Value *thisObject, const Value *argv, "
        "int argc)': leans on 'QV4::SetIteratorObject::static_vtbl', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def method_forEach(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::SetPrototype::method_forEach(const
    FunctionObject *a0, const Value *thisObject, const Value *argv, int
    argc)': leans on 'QV4::SetObject::static_vtbl', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.SetPrototype.method_forEach' has no cute function yet. Qt's "
        "'ReturnedValue QV4::SetPrototype::method_forEach(const "
        "FunctionObject *a0, const Value *thisObject, const Value *argv, "
        "int argc)': leans on 'QV4::SetObject::static_vtbl', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def method_get_size(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::SetPrototype::method_get_size(const
    FunctionObject *a0, const Value *thisObject, const Value *argv, int
    argc)': leans on 'QV4::SetObject::static_vtbl', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.SetPrototype.method_get_size' has no cute function yet. Qt's "
        "'ReturnedValue QV4::SetPrototype::method_get_size(const "
        "FunctionObject *a0, const Value *thisObject, const Value *argv, "
        "int argc)': leans on 'QV4::SetObject::static_vtbl', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def method_values(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::SetPrototype::method_values(const FunctionObject
    *a0, const Value *thisObject, const Value *argv, int argc)': leans on
    'QV4::SetIteratorObject::static_vtbl', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.SetPrototype.method_values' has no cute function yet. Qt's "
        "'ReturnedValue QV4::SetPrototype::method_values(const "
        "FunctionObject *a0, const Value *thisObject, const Value *argv, "
        "int argc)': leans on 'QV4::SetIteratorObject::static_vtbl', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
