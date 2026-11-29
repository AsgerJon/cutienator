"""
QV4::Heap::DefaultClassConstructorFunction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4functionobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::DefaultClassConstructorFunction to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DefaultClassConstructorFunction(QV4.Heap.FunctionObject, QV4.Heap.DefaultClassConstructorFunctionData):
  """
  The cute side of Qt's QV4::Heap::DefaultClassConstructorFunction: a plain
  Python object standing in front of one C++
  QV4::Heap::DefaultClassConstructorFunction.

  It is built on the cute 'QV4::Heap::FunctionObject', as Qt's
  QV4::Heap::DefaultClassConstructorFunction is built on Qt's
  QV4::Heap::FunctionObject, and has everything that class has. It is built
  on the cute 'QV4::Heap::DefaultClassConstructorFunctionData' as well, as
  Qt's QV4::Heap::DefaultClassConstructorFunction is built on Qt's
  QV4::Heap::DefaultClassConstructorFunctionData too, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::DefaultClassConstructorFunction that has
  a ritual and that Python can call so far, 2 names in all: 'markObjects',
  'init'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's
  QV4::Heap::DefaultClassConstructorFunction that Python can read are
  attributes, 1 in all: 'isDerivedConstructor'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::DefaultClassConstructorFunction is created at the
    first use, not by 'QV4::Heap::DefaultClassConstructorFunction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::DefaultClassConstructorFunction.
  - Each name of Qt's QV4::Heap::DefaultClassConstructorFunction that has no
    cute function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QV4.Heap.Base, WAIT['QV4.MarkStack'])
  @overload(QV4.Heap.Base, NoneType)
  @overload(NoneType, WAIT['QV4.MarkStack'])
  @overload(NoneType, NoneType)
  def markObjects(
      b: Optional[QV4.Heap.Base],
      stack: Optional[QV4.MarkStack],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Heap::DefaultClassConstructorFunction::markObjects(Heap::Base *b,
    MarkStack *stack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-defaultclassconstructorfunction.html

    Parameters
    ----------

    b : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QV4::Heap::DefaultClassConstructorFunction::markObjects(Heap::Base
    #      *b, MarkStack *stack)
    Rituals.call(
        'ritual_ZN3QV44Heap31DefaultClassConstructorFunction11markObjectsEP'
        'NS0_4BaseEPNS_9MarkStackE',
        CuteMixin._addressOf(b), CuteMixin._addressOf(stack),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::DefaultClassConstructorFunction'

  #  Qt's QV4::Heap::DefaultClassConstructorFunction is built on more than
  #  one class. The part of a C++ QV4::Heap::DefaultClassConstructorFunction
  #  that belongs to a class after the first begins somewhere inside the
  #  object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QV4::Heap::DefaultClassConstructorFunctionData':
          'ritual_cast_QV4_Heap_DefaultClassConstructorFunction_QV4_Heap_DefaultClassConstructorFunctionData',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::DefaultClassConstructorFunction,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  isDerivedConstructor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isDerivedConstructor.GET
  def _getIsDerivedConstructor(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Heap::DefaultClassConstructorFunction::isDerivedConstructor'.
    """
    #  reads the data member bool
    #      QV4::Heap::DefaultClassConstructorFunction::isDerivedConstructor
    return self.uglySide.call(
        'ritual_get_3QV44Heap31DefaultClassConstructorFunction20isDerivedCo'
        'nstructor',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isDerivedConstructor.SET
  def _setIsDerivedConstructor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Heap::DefaultClassConstructorFunction::isDerivedConstructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDerivedConstructor', value, bool)
    #  writes the data member bool
    #      QV4::Heap::DefaultClassConstructorFunction::isDerivedConstructor
    self.uglySide.call(
        'ritual_set_3QV44Heap31DefaultClassConstructorFunction20isDerivedCo'
        'nstructor',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QV4::Heap::DefaultClassConstructorFunction::
    DefaultClassConstructorFunction()': the compiler refuses its ritual as it
    would be written here: call to deleted function 'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.DefaultClassConstructorFunction.__init__' has no cute "
        "function yet. Qt's "
        "'QV4::Heap::DefaultClassConstructorFunction::DefaultClassConstructo"
        "rFunction()': the compiler refuses its ritual as it would be "
        "written here: call to deleted function 'operator new'.")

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

  @overload(WAIT['QV4.ExecutionContext'])
  @overload(NoneType)
  def init(self, scope: Optional[QV4.ExecutionContext]) -> None:
    """
    Calls Qt's 'void
    QV4::Heap::DefaultClassConstructorFunction::init(QV4::ExecutionContext
    *scope)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-defaultclassconstructorfunction.html#init

    Parameters
    ----------

    scope : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::DefaultClassConstructorFunction::init(QV4::
    #      ExecutionContext *scope)
    self.uglySide.call(
        'ritual_ZN3QV44Heap31DefaultClassConstructorFunction4initEPNS_16Exe'
        'cutionContextE',
        self._addressOf(scope),
    )
