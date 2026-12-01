"""
QV4::Heap::IndexedBuiltinFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::IndexedBuiltinFunction to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class IndexedBuiltinFunction(QV4.Heap.DynamicFunctionObject):
  """
  The cute side of Qt's QV4::Heap::IndexedBuiltinFunction: a plain Python
  object standing in front of one C++ QV4::Heap::IndexedBuiltinFunction.

  It is built on the cute 'QV4::Heap::DynamicFunctionObject', as Qt's
  QV4::Heap::IndexedBuiltinFunction is built on Qt's
  QV4::Heap::DynamicFunctionObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::IndexedBuiltinFunction that has a ritual
  and that Python can call so far, 1 name in all: 'init'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QV4::Heap::IndexedBuiltinFunction that
  Python can read are attributes, 1 in all: 'index'; see the section
  'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 2 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::Heap::IndexedBuiltinFunction is created at the first use,
    not by 'QV4::Heap::IndexedBuiltinFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::IndexedBuiltinFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::IndexedBuiltinFunction'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::IndexedBuiltinFunction, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QV4::Heap::IndexedBuiltinFunction::index'.
    """
    #  reads the data member qsizetype
    #      QV4::Heap::IndexedBuiltinFunction::index
    return self.uglySide.call(
        'ritual_get_3QV44Heap22IndexedBuiltinFunction5index',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QV4::Heap::IndexedBuiltinFunction::index'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member qsizetype
    #      QV4::Heap::IndexedBuiltinFunction::index
    self.uglySide.call(
        'ritual_set_3QV44Heap22IndexedBuiltinFunction5index', value,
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

  @overload(WAIT['QV4.ExecutionEngine'], int, int)
  @overload(WAIT['QV4.ExecutionEngine'], int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def init(
      self,
      engine: Optional[QV4.ExecutionEngine],
      index: int,
      call: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Heap::IndexedBuiltinFunction::init(QV4::ExecutionEngine *engine,
    qsizetype index, VTable::Call call)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-indexedbuiltinfunction.html#init

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    call : Optional[int]
      The address of a 'QV4::ReturnedValue (*)(const
      QV4::Heap::FunctionObject *, const QV4::Value *, const QV4::Value *,
      int)', which no cute class stands for, as a number: an int, passed on
      as it is. None is passed on as no address.
    """
    #  void QV4::Heap::IndexedBuiltinFunction::init(QV4::ExecutionEngine
    #      *engine, qsizetype index, VTable::Call call)
    self.uglySide.call(
        'ritual_ZN3QV44Heap22IndexedBuiltinFunction4initEPNS_15ExecutionEng'
        'ineExPFyPKNS_14FunctionObjectEPKNS_5ValueES9_iE',
        self._addressOf(engine), index, call,
    )
