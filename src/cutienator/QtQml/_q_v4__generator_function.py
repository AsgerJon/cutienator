"""
QV4::GeneratorFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4generatorobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::GeneratorFunction to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class GeneratorFunction(QV4.ArrowFunction):
  """
  The cute side of Qt's QV4::GeneratorFunction: a plain Python object
  standing in front of one C++ QV4::GeneratorFunction.

  It is built on the cute 'QV4::ArrowFunction', as Qt's
  QV4::GeneratorFunction is built on Qt's QV4::ArrowFunction, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::GeneratorFunction that has a ritual and that
  Python can call so far, 5 names in all: '__dataTest', 'd_unchecked', 'd',
  'defaultInternalClass', 'create'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 3 forbidden; 2 leans on 'QV4; 1 not a
  gap.

  What to expect
  --------------

  - The C++ QV4::GeneratorFunction is created at the first use, not by
    'QV4::GeneratorFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::GeneratorFunction.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QV4.EngineBase'])
  @overload(NoneType)
  def defaultInternalClass(
      e: Optional[QV4.EngineBase],
  ) -> Optional[QV4.Heap.InternalClass]:
    """
    Calls Qt's 'Heap::InternalClass
    *QV4::GeneratorFunction::defaultInternalClass(QV4::EngineBase *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-generatorfunction.html#defaultInternalClass

    Parameters
    ----------

    e : Optional[QV4.EngineBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QV4.Heap.InternalClass]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::InternalClass
    #      *QV4::GeneratorFunction::defaultInternalClass(QV4::EngineBase *e)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV417GeneratorFunction20defaultInternalClassEPNS_10Engin'
        'eBaseE',
        CuteMixin._addressOf(e),
    )
    return QV4.Heap.InternalClass._cuteAt(address)

  @staticmethod
  @overload(WAIT['QV4.ExecutionContext'], WAIT['QV4.Function'])
  @overload(WAIT['QV4.ExecutionContext'], NoneType)
  @overload(NoneType, WAIT['QV4.Function'])
  @overload(NoneType, NoneType)
  def create(
      scope: Optional[QV4.ExecutionContext],
      function: Optional[QV4.Function],
  ) -> Optional[QV4.Heap.FunctionObject]:
    """
    Calls Qt's 'Heap::FunctionObject
    *QV4::GeneratorFunction::create(ExecutionContext *scope, Function
    *function)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-generatorfunction.html#create

    Parameters
    ----------

    scope : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    function : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QV4.Heap.FunctionObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::FunctionObject *QV4::GeneratorFunction::create(ExecutionContext
    #      *scope, Function *function)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV417GeneratorFunction6createEPNS_16ExecutionContextEPNS'
        '_8FunctionE',
        CuteMixin._addressOf(scope), CuteMixin._addressOf(function),
    )
    return QV4.Heap.FunctionObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::GeneratorFunction'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def d_unchecked(self) -> Optional[QV4.Heap.GeneratorFunction]:
    """
    Calls Qt's 'QV4::Heap::GeneratorFunction
    *QV4::GeneratorFunction::d_unchecked() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-generatorfunction.html#d_unchecked

    Returns
    -------

    Optional[QV4.Heap.GeneratorFunction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::GeneratorFunction *QV4::GeneratorFunction::d_unchecked()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV417GeneratorFunction11d_uncheckedEv',
    )
    return QV4.Heap.GeneratorFunction._cuteAt(address)

  def d(self) -> Optional[QV4.Heap.GeneratorFunction]:
    """
    Calls Qt's 'QV4::Heap::GeneratorFunction *QV4::GeneratorFunction::d()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-generatorfunction.html#d

    Returns
    -------

    Optional[QV4.Heap.GeneratorFunction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::GeneratorFunction *QV4::GeneratorFunction::d() const
    address = self.uglySide.call('ritual_ZNK3QV417GeneratorFunction1dEv')
    return QV4.Heap.GeneratorFunction._cuteAt(address)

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
    Calls Qt's 'void QV4::GeneratorFunction::__dataTest()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-generatorfunction.html#__dataTest
    """
    #  void QV4::GeneratorFunction::__dataTest()
    self.uglySide.call('ritual_ZN3QV417GeneratorFunction10__dataTestEv')
