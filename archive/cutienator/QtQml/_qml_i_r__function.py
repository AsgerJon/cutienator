"""
QmlIR::Function binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Function to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QmlIR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Function(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::Function: a plain Python object standing in
  front of one C++ QmlIR::Function.

  C++ hands a QmlIR::Function around as a copy, so every C++ QmlIR::Function
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QmlIR::Function that has a ritual and that Python
  can call so far, 2 names in all: 'formalsBegin', 'formalsEnd'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QmlIR::Function that Python can read are attributes, 6 in all: 'location',
  'nameIndex', 'isQmlFunction', 'index', 'returnType', 'next'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Function::~Function()': the destructor: Python removes its
    C++ QmlIR::Function by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::Function is created at the first use, not by
    'QmlIR::Function(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Function back gives a copy the ritual made for
    Python, in a new cute QmlIR::Function.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Function'

  #  Qt's '~QmlIR::Function()'. Naming it makes this a value class: Python
  #  owns every C++ QmlIR::Function behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR8FunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Function, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  location = Field()
  nameIndex = Field()
  isQmlFunction = Field()
  index = Field()
  returnType = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QmlIR::Function::location' in place: what it gives stands for the member
    itself, and a change made through it changes this QmlIR::Function. It
    keeps this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      QmlIR::Function::location
    address = self.uglySide.call('ritual_get_5QmlIR8Function8location')
    return QV4.CompiledData.Location._cuteInside(address, self)

  @nameIndex.GET
  def _getNameIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Function::nameIndex'.
    """
    #  reads the data member quint32 QmlIR::Function::nameIndex
    return self.uglySide.call('ritual_get_5QmlIR8Function9nameIndex')

  @isQmlFunction.GET
  def _getIsQmlFunction(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Function::isQmlFunction'.
    """
    #  reads the data member quint32 QmlIR::Function::isQmlFunction
    return self.uglySide.call('ritual_get_5QmlIR8Function13isQmlFunction')

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Function::index'.
    """
    #  reads the data member quint32 QmlIR::Function::index
    return self.uglySide.call('ritual_get_5QmlIR8Function5index')

  @returnType.GET
  def _getReturnType(self) -> QV4.CompiledData.ParameterType:
    """
    Reads Qt's data member 'QV4::CompiledData::ParameterType
    QmlIR::Function::returnType' in place: what it gives stands for the
    member itself, and a change made through it changes this QmlIR::Function.
    It keeps this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::ParameterType
    #      QmlIR::Function::returnType
    address = self.uglySide.call('ritual_get_5QmlIR8Function10returnType')
    return QV4.CompiledData.ParameterType._cuteInside(address, self)

  @next.GET
  def _getNext(self) -> Optional[Function]:
    """
    Reads Qt's data member 'QmlIR::Function * QmlIR::Function::next'.
    """
    #  reads the data member Function * QmlIR::Function::next
    address = self.uglySide.call('ritual_get_5QmlIR8Function4next')
    return Function._cuteAt(address)

  def formalsBegin(self) -> Optional[QmlIR.Parameter]:
    """
    Calls Qt's 'const Parameter *QmlIR::Function::formalsBegin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-function.html#formalsBegin

    Returns
    -------

    Optional[QmlIR.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QmlIR::Function::formalsBegin() const
    address = self.uglySide.call('ritual_ZNK5QmlIR8Function12formalsBeginEv')
    return QmlIR.Parameter._cuteAt(address)

  def formalsEnd(self) -> Optional[QmlIR.Parameter]:
    """
    Calls Qt's 'const Parameter *QmlIR::Function::formalsEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-function.html#formalsEnd

    Returns
    -------

    Optional[QmlIR.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QmlIR::Function::formalsEnd() const
    address = self.uglySide.call('ritual_ZNK5QmlIR8Function10formalsEndEv')
    return QmlIR.Parameter._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QmlIR::Function::location'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      QmlIR::Function::location
    self.uglySide.call(
        'ritual_set_5QmlIR8Function8location', self._valueOf(value),
    )

  @nameIndex.SET
  def _setNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Function::nameIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameIndex', value, int)
    #  writes the data member quint32 QmlIR::Function::nameIndex
    self.uglySide.call('ritual_set_5QmlIR8Function9nameIndex', value)

  @isQmlFunction.SET
  def _setIsQmlFunction(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Function::isQmlFunction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isQmlFunction', value, int)
    #  writes the data member quint32 QmlIR::Function::isQmlFunction
    self.uglySide.call('ritual_set_5QmlIR8Function13isQmlFunction', value)

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Function::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member quint32 QmlIR::Function::index
    self.uglySide.call('ritual_set_5QmlIR8Function5index', value)

  @returnType.SET
  def _setReturnType(self, value: QV4.CompiledData.ParameterType) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::ParameterType
    QmlIR::Function::returnType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.ParameterType):
      raise TypeException(
          'returnType', value, QV4.CompiledData.ParameterType)
    #  writes the data member QV4::CompiledData::ParameterType
    #      QmlIR::Function::returnType
    self.uglySide.call(
        'ritual_set_5QmlIR8Function10returnType', self._valueOf(value),
    )

  @next.SET
  def _setNext(self, value: Function) -> None:
    """
    Writes Qt's data member 'QmlIR::Function * QmlIR::Function::next'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Function, NoneType)):
      raise TypeException('next', value, Function, NoneType)
    #  writes the data member Function * QmlIR::Function::next
    self.uglySide.call(
        'ritual_set_5QmlIR8Function4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Function:
    """
    Gives a new QmlIR::Function made by Qt's copy constructor: a C++
    QmlIR::Function of its own, which Python owns, holding what this one
    holds.
    """
    return Function(self)

  def __deepcopy__(self, memo: dict) -> Function:
    """As '__copy__': C++ copies a QmlIR::Function whole."""
    return Function(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Function::Function()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-function.html#Function
    """
    #  QmlIR::Function::Function()
    self._noteCreation(Function, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR8FunctionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Function) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Function::Function(const
    QmlIR::Function &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-function.html#Function

    Parameters
    ----------

    other : Function
      Passed on as a value: Qt reads the C++ QmlIR::Function, which stays
      Python's own.
    """
    #  QmlIR::Function::Function(const QmlIR::Function &other)
    self._noteCreation(Function, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR8FunctionC1ERKS0_', self._valueOf(other),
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
