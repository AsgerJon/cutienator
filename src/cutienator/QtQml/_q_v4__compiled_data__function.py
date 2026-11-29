"""
QV4::CompiledData::Function binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::Function to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class Function(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::Function: a plain Python object
  standing in front of one C++ QV4::CompiledData::Function.

  C++ hands a QV4::CompiledData::Function around as a copy, so every C++
  QV4::CompiledData::Function behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::Function that has a ritual and
  that Python can call so far, 9 names in all:
  'lineAndStatementNumberOffset', 'labelInfosOffset', 'formalsTable',
  'lineAndStatementNumberTable', 'formalsBegin', 'formalsEnd', 'code',
  'calculateSize', 'align'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QV4::CompiledData::Function that
  Python can read are attributes, 4 in all: 'returnType', 'location',
  'flags', 'padding1'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const quint32_le *QV4::CompiledData::Function::localsTable()
    const': gives 'QSpecialInteger<QLittleEndianStorageType<unsigned int>>',
    which has no cute class yet.
  - Qt's 'const quint32_le *QV4::CompiledData::Function::labelInfoTable()
    const': gives 'QSpecialInteger<QLittleEndianStorageType<unsigned int>>',
    which has no cute class yet.
  - Qt's 'QV4::CompiledData::Function::~Function()': the destructor: Python
    removes its C++ QV4::CompiledData::Function by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::Function is created at the first use, not by
    'QV4::CompiledData::Function(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::Function back gives a copy the
    ritual made for Python, in a new cute QV4::CompiledData::Function.
  - Each name of Qt's QV4::CompiledData::Function that has no cute function
    yet, 'labelInfoTable', 'localsTable', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QV4::CompiledData::Function, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Flags(CuteNum):
    """
    The enum 'QV4::CompiledData::Function::Flags' of Qt, with the 4 names Qt
    gives in it.
    """

    IsStrict = Kee[int](1)
    IsArrowFunction = Kee[int](2)
    IsGenerator = Kee[int](4)
    IsClosureWrapper = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int, int, int, int)
  def calculateSize(
      nFormals: int,
      nLocals: int,
      nLinesAndStatements: int,
      labelInfoSize: int,
      codeSize: int,
  ) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::Function::calculateSize(int nFormals,
    int nLocals, int nLinesAndStatements, int labelInfoSize, int codeSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#calculateSize

    Parameters
    ----------

    nFormals : int
      Passed on as it is.

    nLocals : int
      Passed on as it is.

    nLinesAndStatements : int
      Passed on as it is.

    labelInfoSize : int
      Passed on as it is.

    codeSize : int
      Passed on as it is.
    """
    #  int QV4::CompiledData::Function::calculateSize(int nFormals, int
    #      nLocals, int nLinesAndStatements, int labelInfoSize, int codeSize)
    return Rituals.call(
        'ritual_ZN3QV412CompiledData8Function13calculateSizeEiiiii',
        nFormals, nLocals, nLinesAndStatements, labelInfoSize, codeSize,
    )

  @staticmethod
  @overload(int)
  def align(a: int) -> int:
    """
    Calls Qt's 'size_t QV4::CompiledData::Function::align(size_t a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#align

    Parameters
    ----------

    a : int
      Passed on as it is.
    """
    #  size_t QV4::CompiledData::Function::align(size_t a)
    return Rituals.call('ritual_ZN3QV412CompiledData8Function5alignEm', a)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::Function'

  #  Qt's '~QV4::CompiledData::Function()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::CompiledData::Function behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData8FunctionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::Function, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  returnType = Field()
  location = Field()
  flags = Field()
  padding1 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @returnType.GET
  def _getReturnType(self) -> QV4.CompiledData.ParameterType:
    """
    Reads Qt's data member 'QV4::CompiledData::ParameterType
    QV4::CompiledData::Function::returnType' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::CompiledData::Function. It keeps this object alive while it is held.
    """
    #  reads the data member ParameterType
    #      QV4::CompiledData::Function::returnType
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData8Function10returnType',
    )
    return QV4.CompiledData.ParameterType._cuteInside(address, self)

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Function::location' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::CompiledData::Function. It keeps this object alive while it is held.
    """
    #  reads the data member Location QV4::CompiledData::Function::location
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData8Function8location',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::CompiledData::Function::flags'.
    """
    #  reads the data member quint8 QV4::CompiledData::Function::flags
    return self.uglySide.call('ritual_get_3QV412CompiledData8Function5flags')

  @padding1.GET
  def _getPadding1(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::CompiledData::Function::padding1'.
    """
    #  reads the data member quint8 QV4::CompiledData::Function::padding1
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData8Function8padding1',
    )

  def lineAndStatementNumberOffset(self) -> int:
    """
    Calls Qt's 'size_t
    QV4::CompiledData::Function::lineAndStatementNumberOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html
    """
    #  size_t QV4::CompiledData::Function::lineAndStatementNumberOffset()
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function28lineAndStatementNumberOffse'
        'tEv',
    )

  def labelInfosOffset(self) -> int:
    """
    Calls Qt's 'size_t QV4::CompiledData::Function::labelInfosOffset()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#labelInfosOffset
    """
    #  size_t QV4::CompiledData::Function::labelInfosOffset() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function16labelInfosOffsetEv',
    )

  def formalsTable(self) -> Optional[QV4.CompiledData.Parameter]:
    """
    Calls Qt's 'const Parameter *QV4::CompiledData::Function::formalsTable()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#formalsTable

    Returns
    -------

    Optional[QV4.CompiledData.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QV4::CompiledData::Function::formalsTable() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function12formalsTableEv',
    )
    return QV4.CompiledData.Parameter._cuteAt(address)

  def lineAndStatementNumberTable(
      self,
  ) -> Optional[QV4.CompiledData.CodeOffsetToLineAndStatement]:
    """
    Calls Qt's 'const CodeOffsetToLineAndStatement
    *QV4::CompiledData::Function::lineAndStatementNumberTable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html

    Returns
    -------

    Optional[QV4.CompiledData.CodeOffsetToLineAndStatement]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const CodeOffsetToLineAndStatement
    #      *QV4::CompiledData::Function::lineAndStatementNumberTable() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function27lineAndStatementNumberTable'
        'Ev',
    )
    return QV4.CompiledData.CodeOffsetToLineAndStatement._cuteAt(address)

  def formalsBegin(self) -> Optional[QV4.CompiledData.Parameter]:
    """
    Calls Qt's 'const Parameter *QV4::CompiledData::Function::formalsBegin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#formalsBegin

    Returns
    -------

    Optional[QV4.CompiledData.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QV4::CompiledData::Function::formalsBegin() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function12formalsBeginEv',
    )
    return QV4.CompiledData.Parameter._cuteAt(address)

  def formalsEnd(self) -> Optional[QV4.CompiledData.Parameter]:
    """
    Calls Qt's 'const Parameter *QV4::CompiledData::Function::formalsEnd()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#formalsEnd

    Returns
    -------

    Optional[QV4.CompiledData.Parameter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Parameter *QV4::CompiledData::Function::formalsEnd() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function10formalsEndEv',
    )
    return QV4.CompiledData.Parameter._cuteAt(address)

  def code(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QV4::CompiledData::Function::code() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#code

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QV4::CompiledData::Function::code() const
    chars = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData8Function4codeEv',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @returnType.SET
  def _setReturnType(self, value: QV4.CompiledData.ParameterType) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::ParameterType
    QV4::CompiledData::Function::returnType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.ParameterType):
      raise TypeException(
          'returnType', value, QV4.CompiledData.ParameterType)
    #  writes the data member ParameterType
    #      QV4::CompiledData::Function::returnType
    self.uglySide.call(
        'ritual_set_3QV412CompiledData8Function10returnType',
        self._valueOf(value),
    )

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QV4::CompiledData::Function::location'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member Location QV4::CompiledData::Function::location
    self.uglySide.call(
        'ritual_set_3QV412CompiledData8Function8location',
        self._valueOf(value),
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::CompiledData::Function::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member quint8 QV4::CompiledData::Function::flags
    self.uglySide.call('ritual_set_3QV412CompiledData8Function5flags', value)

  @padding1.SET
  def _setPadding1(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::CompiledData::Function::padding1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding1', value, int)
    #  writes the data member quint8 QV4::CompiledData::Function::padding1
    self.uglySide.call(
        'ritual_set_3QV412CompiledData8Function8padding1', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Function:
    """
    Gives a new QV4::CompiledData::Function made by Qt's copy constructor: a
    C++ QV4::CompiledData::Function of its own, which Python owns, holding
    what this one holds.
    """
    return Function(self)

  def __deepcopy__(self, memo: dict) -> Function:
    """As '__copy__': C++ copies a QV4::CompiledData::Function whole."""
    return Function(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::CompiledData::Function::Function()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#Function
    """
    #  QV4::CompiledData::Function::Function()
    self._noteCreation(Function, lambda: Rituals.call(
        'ritual_ZN3QV412CompiledData8FunctionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Function) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::Function::Function(const QV4::CompiledData::Function
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-function.html#Function

    Parameters
    ----------

    other : Function
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Function,
      which stays Python's own.
    """
    #  QV4::CompiledData::Function::Function(const
    #      QV4::CompiledData::Function &other)
    self._noteCreation(Function, lambda: Rituals.call(
        'ritual_ZN3QV412CompiledData8FunctionC1ERKS1_', self._valueOf(other),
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
  def labelInfoTable(*__, **_) -> Never:
    """
    Qt's 'const quint32_le *QV4::CompiledData::Function::labelInfoTable()
    const': gives 'QSpecialInteger<QLittleEndianStorageType<unsigned int>>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.Function.labelInfoTable' has no cute function "
        "yet. Qt's 'const quint32_le "
        "*QV4::CompiledData::Function::labelInfoTable() const': gives "
        "'QSpecialInteger<QLittleEndianStorageType<unsigned int>>', which "
        "has no cute class yet.")

  @staticmethod
  def localsTable(*__, **_) -> Never:
    """
    Qt's 'const quint32_le *QV4::CompiledData::Function::localsTable()
    const': gives 'QSpecialInteger<QLittleEndianStorageType<unsigned int>>',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.Function.localsTable' has no cute function yet. "
        "Qt's 'const quint32_le *QV4::CompiledData::Function::localsTable() "
        "const': gives 'QSpecialInteger<QLittleEndianStorageType<unsigned "
        "int>>', which has no cute class yet.")
