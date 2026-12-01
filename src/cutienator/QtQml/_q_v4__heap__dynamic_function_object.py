"""
QV4::Heap::DynamicFunctionObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::DynamicFunctionObject to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DynamicFunctionObject(QV4.Heap.FunctionObject, QV4.Heap.DynamicFunctionObjectData):
  """
  The cute side of Qt's QV4::Heap::DynamicFunctionObject: a plain Python
  object standing in front of one C++ QV4::Heap::DynamicFunctionObject.

  It is built on the cute 'QV4::Heap::FunctionObject', as Qt's
  QV4::Heap::DynamicFunctionObject is built on Qt's
  QV4::Heap::FunctionObject, and has everything that class has. It is built
  on the cute 'QV4::Heap::DynamicFunctionObjectData' as well, as Qt's
  QV4::Heap::DynamicFunctionObject is built on Qt's
  QV4::Heap::DynamicFunctionObjectData too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::DynamicFunctionObject that has a ritual
  and that Python can call so far, 1 name in all: 'init'. None can be made
  from Python: one comes out of a function of another class that gives one
  back.

  What has no ritual
  ------------------

  1 of the 2 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::Heap::DynamicFunctionObject is created at the first use, not
    by 'QV4::Heap::DynamicFunctionObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::DynamicFunctionObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::DynamicFunctionObject'

  #  Qt's QV4::Heap::DynamicFunctionObject is built on more than one class.
  #  The part of a C++ QV4::Heap::DynamicFunctionObject that belongs to a
  #  class after the first begins somewhere inside the object, and the ritual
  #  named for that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QV4::Heap::DynamicFunctionObjectData':
          'ritual_cast_QV4_Heap_DynamicFunctionObject_QV4_Heap_DynamicFunctionObjectData',
  }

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

  @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.String'], int)
  @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.String'], NoneType)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, int)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, NoneType)
  @overload(NoneType, WAIT['QV4.String'], int)
  @overload(NoneType, WAIT['QV4.String'], NoneType)
  @overload(NoneType, NoneType, int)
  @overload(NoneType, NoneType, NoneType)
  def init(
      self,
      engine: Optional[QV4.ExecutionEngine],
      name: Optional[QV4.String],
      call: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::DynamicFunctionObject::init(ExecutionEngine
    *engine, QV4::String *name, VTable::Call call)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-dynamicfunctionobject.html#init

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    call : Optional[int]
      The address of a 'QV4::ReturnedValue (*)(const
      QV4::Heap::FunctionObject *, const QV4::Value *, const QV4::Value *,
      int)', which no cute class stands for, as a number: an int, passed on
      as it is. None is passed on as no address.
    """
    #  void QV4::Heap::DynamicFunctionObject::init(ExecutionEngine *engine,
    #      QV4::String *name, VTable::Call call)
    self.uglySide.call(
        'ritual_ZN3QV44Heap21DynamicFunctionObject4initEPNS_15ExecutionEngi'
        'neEPNS_6StringEPFyPKNS_14FunctionObjectEPKNS_5ValueESB_iE',
        self._addressOf(engine), self._addressOf(name), call,
    )
