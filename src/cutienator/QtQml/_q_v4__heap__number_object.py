"""
QV4::Heap::NumberObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4object_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::Heap::NumberObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class NumberObject(QV4.Heap.Object):
  """
  The cute side of Qt's QV4::Heap::NumberObject: a plain Python object
  standing in front of one C++ QV4::Heap::NumberObject.

  It is built on the cute 'QV4::Heap::Object', as Qt's
  QV4::Heap::NumberObject is built on Qt's QV4::Heap::Object, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::NumberObject that has a ritual and that
  Python can call so far, 1 name in all: 'init'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QV4::Heap::NumberObject that Python can read are
  attributes, 1 in all: 'value'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::NumberObject is created at the first use, not by
    'QV4::Heap::NumberObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::NumberObject.
  - Each name of Qt's QV4::Heap::NumberObject that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::NumberObject'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::NumberObject, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> float:
    """
    Reads Qt's data member 'double QV4::Heap::NumberObject::value'.
    """
    #  reads the data member double QV4::Heap::NumberObject::value
    return self.uglySide.call('ritual_get_3QV44Heap12NumberObject5value')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: float) -> None:
    """
    Writes Qt's data member 'double QV4::Heap::NumberObject::value'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('value', value, int, float)
    #  writes the data member double QV4::Heap::NumberObject::value
    self.uglySide.call('ritual_set_3QV44Heap12NumberObject5value', value)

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
    Qt's 'QV4::Heap::NumberObject::NumberObject()': the compiler refuses its
    ritual as it would be written here: call to deleted function 'operator
    new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.NumberObject.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::NumberObject::NumberObject()': the compiler refuses "
        "its ritual as it would be written here: call to deleted function "
        "'operator new'.")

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

  @overload()
  def init(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::NumberObject::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-numberobject.html#init
    """
    #  void QV4::Heap::NumberObject::init()
    self.uglySide.call('ritual_ZN3QV44Heap12NumberObject4initEv')

  @overload(float)
  def init(self, val: float) -> None:
    """
    Calls Qt's 'void QV4::Heap::NumberObject::init(double val)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-numberobject.html#init

    Parameters
    ----------

    val : float
      Passed on as it is.
    """
    #  void QV4::Heap::NumberObject::init(double val)
    self.uglySide.call('ritual_ZN3QV44Heap12NumberObject4initEd', val)
