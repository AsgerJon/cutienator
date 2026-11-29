"""
QV4::TypedArrayOperations binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4typedarray_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::TypedArrayOperations to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class TypedArrayOperations(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::TypedArrayOperations: a plain Python object
  standing in front of one C++ QV4::TypedArrayOperations.

  C++ hands a QV4::TypedArrayOperations around as a copy, so every C++
  QV4::TypedArrayOperations behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::TypedArrayOperations yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::TypedArrayOperations that Python can read are attributes, 2 in all:
  'bytesPerElement', 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::TypedArrayOperations::~TypedArrayOperations()': the
    destructor: Python removes its C++ QV4::TypedArrayOperations by it, and
    has no other use for it.
  - Qt's 'reads the data member Read QV4::TypedArrayOperations::read': gives
    a type Python has no way to take yet.
  - Qt's 'reads the data member Write QV4::TypedArrayOperations::write':
    gives a type Python has no way to take yet.
  - Qt's 'reads the data member AtomicCompareExchange
    QV4::TypedArrayOperations::atomicCompareExchange': gives a type Python
    has no way to take yet.
  - Qt's 'reads the data member AtomicLoad
    QV4::TypedArrayOperations::atomicLoad': gives a type Python has no way to
    take yet.
  - Qt's 'reads the data member AtomicStore
    QV4::TypedArrayOperations::atomicStore': gives a type Python has no way
    to take yet.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QV4::TypedArrayOperations is created at the first use, not by
    'QV4::TypedArrayOperations(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::TypedArrayOperations back gives a copy the
    ritual made for Python, in a new cute QV4::TypedArrayOperations.
  - Each name of Qt's QV4::TypedArrayOperations that has no cute function
    yet, 'create', 'createWithAtomics', holds a function that raises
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
  __qt_class__ = 'QV4::TypedArrayOperations'

  #  Qt's '~QV4::TypedArrayOperations()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::TypedArrayOperations behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV420TypedArrayOperationsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::TypedArrayOperations, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  bytesPerElement = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bytesPerElement.GET
  def _getBytesPerElement(self) -> int:
    """
    Reads Qt's data member 'int QV4::TypedArrayOperations::bytesPerElement'.
    """
    #  reads the data member int QV4::TypedArrayOperations::bytesPerElement
    return self.uglySide.call(
        'ritual_get_3QV420TypedArrayOperations15bytesPerElement',
    )

  @name.GET
  def _getName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QV4::TypedArrayOperations::name'.
    """
    #  reads the data member const char * QV4::TypedArrayOperations::name
    chars = self.uglySide.call('ritual_get_3QV420TypedArrayOperations4name')
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @bytesPerElement.SET
  def _setBytesPerElement(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::TypedArrayOperations::bytesPerElement'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytesPerElement', value, int)
    #  writes the data member int QV4::TypedArrayOperations::bytesPerElement
    self.uglySide.call(
        'ritual_set_3QV420TypedArrayOperations15bytesPerElement', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QV4::TypedArrayOperations::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member const char * QV4::TypedArrayOperations::name
    self.uglySide.call(
        'ritual_set_3QV420TypedArrayOperations4name', self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> TypedArrayOperations:
    """
    Gives a new QV4::TypedArrayOperations made by Qt's copy constructor: a
    C++ QV4::TypedArrayOperations of its own, which Python owns, holding what
    this one holds.
    """
    return TypedArrayOperations(self)

  def __deepcopy__(self, memo: dict) -> TypedArrayOperations:
    """As '__copy__': C++ copies a QV4::TypedArrayOperations whole."""
    return TypedArrayOperations(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::TypedArrayOperations::TypedArrayOperations()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-typedarrayoperations.html#TypedArrayOperations
    """
    #  QV4::TypedArrayOperations::TypedArrayOperations()
    self._noteCreation(TypedArrayOperations, lambda: Rituals.call(
        'ritual_ZN3QV420TypedArrayOperationsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TypedArrayOperations) -> None:
    """
    Notes what was given, for Qt's
    'QV4::TypedArrayOperations::TypedArrayOperations(const
    QV4::TypedArrayOperations &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-typedarrayoperations.html#TypedArrayOperations

    Parameters
    ----------

    other : TypedArrayOperations
      Passed on as a value: Qt reads the C++ QV4::TypedArrayOperations, which
      stays Python's own.
    """
    #  QV4::TypedArrayOperations::TypedArrayOperations(const
    #      QV4::TypedArrayOperations &other)
    self._noteCreation(TypedArrayOperations, lambda: Rituals.call(
        'ritual_ZN3QV420TypedArrayOperationsC1ERKS0_', self._valueOf(other),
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
  def create(*__, **_) -> Never:
    """
    Qt's 'QV4::TypedArrayOperations::create': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QV4.TypedArrayOperations.create' has no cute function yet. Qt's "
        "'QV4::TypedArrayOperations::create': a template: a pattern and no "
        "single function.")

  @staticmethod
  def createWithAtomics(*__, **_) -> Never:
    """
    Qt's 'QV4::TypedArrayOperations::createWithAtomics': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QV4.TypedArrayOperations.createWithAtomics' has no cute function "
        "yet. Qt's 'QV4::TypedArrayOperations::createWithAtomics': a "
        "template: a pattern and no single function.")
