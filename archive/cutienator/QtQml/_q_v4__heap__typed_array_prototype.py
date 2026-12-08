"""
QV4::Heap::TypedArrayPrototype binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Heap::TypedArrayPrototype to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QV4


class TypedArrayPrototype(QV4.Heap.Object):
  """
  The cute side of Qt's QV4::Heap::TypedArrayPrototype: a plain Python object
  standing in front of one C++ QV4::Heap::TypedArrayPrototype.

  It is built on the cute 'QV4::Heap::Object', as Qt's
  QV4::Heap::TypedArrayPrototype is built on Qt's QV4::Heap::Object, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::TypedArrayPrototype that has a ritual and
  that Python can call so far, 1 name in all: 'init'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QV4::Heap::TypedArrayPrototype that Python can
  read are attributes, 1 in all: 'type'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 2 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::Heap::TypedArrayPrototype is created at the first use, not
    by 'QV4::Heap::TypedArrayPrototype(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::TypedArrayPrototype.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::TypedArrayPrototype'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::TypedArrayPrototype, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QV4.TypedArrayType:
    """
    Reads Qt's data member 'QV4::Heap::TypedArray::Type
    QV4::Heap::TypedArrayPrototype::type'.
    """
    #  reads the data member TypedArray::Type
    #      QV4::Heap::TypedArrayPrototype::type
    return QV4.TypedArrayType(self.uglySide.call(
        'ritual_get_3QV44Heap19TypedArrayPrototype4type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QV4.TypedArrayType) -> None:
    """
    Writes Qt's data member 'QV4::Heap::TypedArray::Type
    QV4::Heap::TypedArrayPrototype::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.TypedArrayType):
      raise TypeException('type', value, QV4.TypedArrayType)
    #  writes the data member TypedArray::Type
    #      QV4::Heap::TypedArrayPrototype::type
    self.uglySide.call(
        'ritual_set_3QV44Heap19TypedArrayPrototype4type', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(QV4.TypedArrayType)
  def init(self, t: QV4.TypedArrayType) -> None:
    """
    Calls Qt's 'void QV4::Heap::TypedArrayPrototype::init(TypedArray::Type
    t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-typedarrayprototype.html#init

    Parameters
    ----------

    t : QV4.TypedArrayType
      Passed on as its number.
    """
    #  void QV4::Heap::TypedArrayPrototype::init(TypedArray::Type t)
    self.uglySide.call(
        'ritual_ZN3QV44Heap19TypedArrayPrototype4initENS_14TypedArrayTypeE',
        t.value,
    )
