"""
QV4::DefaultClassConstructorFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::DefaultClassConstructorFunction to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DefaultClassConstructorFunction(QV4.FunctionObject):
  """
  The cute side of Qt's QV4::DefaultClassConstructorFunction: a plain Python
  object standing in front of one C++ QV4::DefaultClassConstructorFunction.

  It is built on the cute 'QV4::FunctionObject', as Qt's
  QV4::DefaultClassConstructorFunction is built on Qt's QV4::FunctionObject,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::DefaultClassConstructorFunction that has a
  ritual and that Python can call so far, 6 names in all: '__dataTest',
  'd_unchecked', 'd', 'scope', 'virtualCallAsConstructor', 'virtualCall'.
  None can be made from Python: one comes out of a function of another class
  that gives one back.

  What has no ritual
  ------------------

  5 of the 11 functions Qt declares: 3 forbidden; 1 not a gap; 1 leans on
  'QV4.

  What to expect
  --------------

  - The C++ QV4::DefaultClassConstructorFunction is created at the first use,
    not by 'QV4::DefaultClassConstructorFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::DefaultClassConstructorFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QV4.FunctionObject, QV4.Value, int, QV4.Value)
  @overload(QV4.FunctionObject, QV4.Value, int, NoneType)
  @overload(QV4.FunctionObject, NoneType, int, QV4.Value)
  @overload(QV4.FunctionObject, NoneType, int, NoneType)
  @overload(NoneType, QV4.Value, int, QV4.Value)
  @overload(NoneType, QV4.Value, int, NoneType)
  @overload(NoneType, NoneType, int, QV4.Value)
  @overload(NoneType, NoneType, int, NoneType)
  def virtualCallAsConstructor(
      f: Optional[QV4.FunctionObject],
      argv: Optional[QV4.Value],
      argc: int,
      newTarget: Optional[QV4.Value],
  ) -> int:
    """
    Calls Qt's 'ReturnedValue
    QV4::DefaultClassConstructorFunction::virtualCallAsConstructor(const
    FunctionObject *a0, const Value *argv, int argc, const Value *a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-defaultclassconstructorfunction.html

    Parameters
    ----------

    f : Optional[QV4.FunctionObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argv : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.

    newTarget : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ReturnedValue
    #      QV4::DefaultClassConstructorFunction::virtualCallAsConstructor(
    #      const FunctionObject *a0, const Value *argv, int argc, const Value
    #      *a3)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV431DefaultClassConstructorFunction24virtualCallAsConst'
        'ructorEPKNS_14FunctionObjectEPKNS_5ValueEiS6_',
        CuteMixin._addressOf(f), CuteMixin._addressOf(argv), argc,
        CuteMixin._addressOf(newTarget),
    )

  @staticmethod
  @overload(QV4.FunctionObject, QV4.Value, QV4.Value, int)
  @overload(QV4.FunctionObject, QV4.Value, NoneType, int)
  @overload(QV4.FunctionObject, NoneType, QV4.Value, int)
  @overload(QV4.FunctionObject, NoneType, NoneType, int)
  @overload(NoneType, QV4.Value, QV4.Value, int)
  @overload(NoneType, QV4.Value, NoneType, int)
  @overload(NoneType, NoneType, QV4.Value, int)
  @overload(NoneType, NoneType, NoneType, int)
  def virtualCall(
      f: Optional[QV4.FunctionObject],
      thisObject: Optional[QV4.Value],
      argv: Optional[QV4.Value],
      argc: int,
  ) -> int:
    """
    Calls Qt's 'ReturnedValue
    QV4::DefaultClassConstructorFunction::virtualCall(const FunctionObject
    *f, const Value *thisObject, const Value *argv, int argc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-defaultclassconstructorfunction.html

    Parameters
    ----------

    f : Optional[QV4.FunctionObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    thisObject : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argv : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.
    """
    #  ReturnedValue QV4::DefaultClassConstructorFunction::virtualCall(const
    #      FunctionObject *f, const Value *thisObject, const Value *argv, int
    #      argc)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV431DefaultClassConstructorFunction11virtualCallEPKNS_1'
        '4FunctionObjectEPKNS_5ValueES6_i',
        CuteMixin._addressOf(f), CuteMixin._addressOf(thisObject),
        CuteMixin._addressOf(argv), argc,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::DefaultClassConstructorFunction'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def d_unchecked(
      self,
  ) -> Optional[QV4.Heap.DefaultClassConstructorFunction]:
    """
    Calls Qt's 'QV4::Heap::DefaultClassConstructorFunction
    *QV4::DefaultClassConstructorFunction::d_unchecked() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-defaultclassconstructorfunction.html

    Returns
    -------

    Optional[QV4.Heap.DefaultClassConstructorFunction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::DefaultClassConstructorFunction
    #      *QV4::DefaultClassConstructorFunction::d_unchecked() const
    address = self.uglySide.call(
        'ritual_ZNK3QV431DefaultClassConstructorFunction11d_uncheckedEv',
    )
    return QV4.Heap.DefaultClassConstructorFunction._cuteAt(address)

  def d(self) -> Optional[QV4.Heap.DefaultClassConstructorFunction]:
    """
    Calls Qt's 'QV4::Heap::DefaultClassConstructorFunction
    *QV4::DefaultClassConstructorFunction::d() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-defaultclassconstructorfunction.html#d

    Returns
    -------

    Optional[QV4.Heap.DefaultClassConstructorFunction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::DefaultClassConstructorFunction
    #      *QV4::DefaultClassConstructorFunction::d() const
    address = self.uglySide.call(
        'ritual_ZNK3QV431DefaultClassConstructorFunction1dEv',
    )
    return QV4.Heap.DefaultClassConstructorFunction._cuteAt(address)

  def scope(self) -> Optional[QV4.Heap.ExecutionContext]:
    """
    Calls Qt's 'Heap::ExecutionContext
    *QV4::DefaultClassConstructorFunction::scope() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-defaultclassconstructorfunction.html#scope

    Returns
    -------

    Optional[QV4.Heap.ExecutionContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::ExecutionContext *QV4::DefaultClassConstructorFunction::scope()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV431DefaultClassConstructorFunction5scopeEv',
    )
    return QV4.Heap.ExecutionContext._cuteAt(address)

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

  def __dataTest(self) -> None:
    """
    Calls Qt's 'void QV4::DefaultClassConstructorFunction::__dataTest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-defaultclassconstructorfunction.html
    """
    #  void QV4::DefaultClassConstructorFunction::__dataTest()
    self.uglySide.call(
        'ritual_ZN3QV431DefaultClassConstructorFunction10__dataTestEv',
    )
