"""
QQmlJSMetaEnum binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSMetaEnum to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QQmlJSMetaEnum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSMetaEnum: a plain Python object standing in
  front of one C++ QQmlJSMetaEnum.

  C++ hands a QQmlJSMetaEnum around as a copy, so every C++ QQmlJSMetaEnum
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSMetaEnum that has a ritual and that Python can
  call so far, 24 names in all: 'isValid', 'name', 'setName', 'alias',
  'setAlias', 'isFlag', 'setIsFlag', 'isScoped', 'setIsScoped', 'isQml',
  'setIsQml', 'addKey', 'keys', 'addValue', 'values', 'hasValues', 'value',
  'hasKey', 'typeName', 'setTypeName', 'lineNumber', 'setLineNumber',
  '__eq__', '__ne__'. It can be made from Python, in 3 ways; see '__init__'.
  The data members of Qt's QQmlJSMetaEnum that Python can read are
  attributes, 9 in all: 'm_keys', 'm_values', 'm_name', 'm_alias',
  'm_typeName', 'm_lineNumber', 'm_isFlag', 'm_isScoped', 'm_isQml'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSharedPointer<const QQmlJSScope> QQmlJSMetaEnum::type() const':
    gives a type Python has no way to take yet.
  - Qt's 'void QQmlJSMetaEnum::setType(const QSharedPointer<const
    QQmlJSScope> &type)': names 'QSharedPointer<const QQmlJSScope>', which
    has no cute class yet.
  - Qt's 'QQmlJSMetaEnum::~QQmlJSMetaEnum()': the destructor: Python removes
    its C++ QQmlJSMetaEnum by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlJSMetaEnum is created at the first use, not by
    'QQmlJSMetaEnum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSMetaEnum back gives a copy the ritual made for
    Python, in a new cute QQmlJSMetaEnum.
  - Each name of Qt's QQmlJSMetaEnum that has no cute function yet,
    'setType', 'type', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSMetaEnum'

  #  Qt's '~QQmlJSMetaEnum()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJSMetaEnum behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QQmlJSMetaEnumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSMetaEnum, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_keys = Field()
  m_values = Field()
  m_name = Field()
  m_alias = Field()
  m_typeName = Field()
  m_lineNumber = Field()
  m_isFlag = Field()
  m_isScoped = Field()
  m_isQml = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keys.GET
  def _getM_keys(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSMetaEnum::m_keys' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlJSMetaEnum. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QQmlJSMetaEnum::m_keys
    address = self.uglySide.call('ritual_get_14QQmlJSMetaEnum6m_keys')
    return QStringList._cuteInside(address, self)

  @m_values.GET
  def _getM_values(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QQmlJSMetaEnum::m_values' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlJSMetaEnum. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> QQmlJSMetaEnum::m_values
    address = self.uglySide.call('ritual_get_14QQmlJSMetaEnum8m_values')
    return QList[int]._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSMetaEnum::m_name'.
    """
    #  reads the data member QString QQmlJSMetaEnum::m_name
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum6m_name')

  @m_alias.GET
  def _getM_alias(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSMetaEnum::m_alias'.
    """
    #  reads the data member QString QQmlJSMetaEnum::m_alias
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum7m_alias')

  @m_typeName.GET
  def _getM_typeName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlJSMetaEnum::m_typeName'.
    """
    #  reads the data member QString QQmlJSMetaEnum::m_typeName
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum10m_typeName')

  @m_lineNumber.GET
  def _getM_lineNumber(self) -> int:
    """
    Reads Qt's data member 'int QQmlJSMetaEnum::m_lineNumber'.
    """
    #  reads the data member int QQmlJSMetaEnum::m_lineNumber
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum12m_lineNumber')

  @m_isFlag.GET
  def _getM_isFlag(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaEnum::m_isFlag'.
    """
    #  reads the data member bool QQmlJSMetaEnum::m_isFlag
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum8m_isFlag')

  @m_isScoped.GET
  def _getM_isScoped(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaEnum::m_isScoped'.
    """
    #  reads the data member bool QQmlJSMetaEnum::m_isScoped
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum10m_isScoped')

  @m_isQml.GET
  def _getM_isQml(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlJSMetaEnum::m_isQml'.
    """
    #  reads the data member bool QQmlJSMetaEnum::m_isQml
    return self.uglySide.call('ritual_get_14QQmlJSMetaEnum7m_isQml')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaEnum::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#isValid
    """
    #  bool QQmlJSMetaEnum::isValid() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum7isValidEv')

  def name(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaEnum::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaEnum::name() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum4nameEv')

  def alias(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaEnum::alias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#alias

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaEnum::alias() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum5aliasEv')

  def isFlag(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaEnum::isFlag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#isFlag
    """
    #  bool QQmlJSMetaEnum::isFlag() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum6isFlagEv')

  def isScoped(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaEnum::isScoped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#isScoped
    """
    #  bool QQmlJSMetaEnum::isScoped() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum8isScopedEv')

  def isQml(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaEnum::isQml() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#isQml
    """
    #  bool QQmlJSMetaEnum::isQml() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum5isQmlEv')

  def keys(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSMetaEnum::keys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#keys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSMetaEnum::keys() const
    address = self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum4keysEv')
    return QStringList._cuteOwning(address)

  def values(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QQmlJSMetaEnum::values() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#values

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QQmlJSMetaEnum::values() const
    address = self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum6valuesEv')
    return QList[int]._cuteOwning(address)

  def hasValues(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaEnum::hasValues() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#hasValues
    """
    #  bool QQmlJSMetaEnum::hasValues() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum9hasValuesEv')

  @overload(str)
  def value(self, key: str) -> int:
    """
    Calls Qt's 'int QQmlJSMetaEnum::value(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#value

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QQmlJSMetaEnum::value(const QString &key) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlJSMetaEnum5valueERK7QString', key,
    )

  @overload(str)
  def hasKey(self, key: str) -> bool:
    """
    Calls Qt's 'bool QQmlJSMetaEnum::hasKey(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#hasKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJSMetaEnum::hasKey(const QString &key) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlJSMetaEnum6hasKeyERK7QString', key,
    )

  def typeName(self) -> str:
    """
    Calls Qt's 'QString QQmlJSMetaEnum::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#typeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSMetaEnum::typeName() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum8typeNameEv')

  def lineNumber(self) -> int:
    """
    Calls Qt's 'int QQmlJSMetaEnum::lineNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#lineNumber
    """
    #  int QQmlJSMetaEnum::lineNumber() const
    return self.uglySide.call('ritual_ZNK14QQmlJSMetaEnum10lineNumberEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keys.SET
  def _setM_keys(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSMetaEnum::m_keys'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_keys', value, QStringList)
    #  writes the data member QStringList QQmlJSMetaEnum::m_keys
    self.uglySide.call(
        'ritual_set_14QQmlJSMetaEnum6m_keys', self._valueOf(value),
    )

  @m_values.SET
  def _setM_values(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QQmlJSMetaEnum::m_values'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_values', value, QList[int])
    #  writes the data member QList<int> QQmlJSMetaEnum::m_values
    self.uglySide.call(
        'ritual_set_14QQmlJSMetaEnum8m_values', self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSMetaEnum::m_name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QQmlJSMetaEnum::m_name
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum6m_name', value)

  @m_alias.SET
  def _setM_alias(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSMetaEnum::m_alias'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_alias', value, str)
    #  writes the data member QString QQmlJSMetaEnum::m_alias
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum7m_alias', value)

  @m_typeName.SET
  def _setM_typeName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlJSMetaEnum::m_typeName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_typeName', value, str)
    #  writes the data member QString QQmlJSMetaEnum::m_typeName
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum10m_typeName', value)

  @m_lineNumber.SET
  def _setM_lineNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlJSMetaEnum::m_lineNumber'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_lineNumber', value, int)
    #  writes the data member int QQmlJSMetaEnum::m_lineNumber
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum12m_lineNumber', value)

  @m_isFlag.SET
  def _setM_isFlag(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaEnum::m_isFlag'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isFlag', value, bool)
    #  writes the data member bool QQmlJSMetaEnum::m_isFlag
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum8m_isFlag', value)

  @m_isScoped.SET
  def _setM_isScoped(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaEnum::m_isScoped'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isScoped', value, bool)
    #  writes the data member bool QQmlJSMetaEnum::m_isScoped
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum10m_isScoped', value)

  @m_isQml.SET
  def _setM_isQml(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlJSMetaEnum::m_isQml'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isQml', value, bool)
    #  writes the data member bool QQmlJSMetaEnum::m_isQml
    self.uglySide.call('ritual_set_14QQmlJSMetaEnum7m_isQml', value)

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaEnum::setName(const QString &name)
    self.uglySide.call('ritual_ZN14QQmlJSMetaEnum7setNameERK7QString', name)

  @overload(str)
  def setAlias(self, alias: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setAlias(const QString &alias)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setAlias

    Parameters
    ----------

    alias : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaEnum::setAlias(const QString &alias)
    self.uglySide.call(
        'ritual_ZN14QQmlJSMetaEnum8setAliasERK7QString', alias,
    )

  @overload(bool)
  def setIsFlag(self, isFlag: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setIsFlag(bool isFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setIsFlag

    Parameters
    ----------

    isFlag : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaEnum::setIsFlag(bool isFlag)
    self.uglySide.call('ritual_ZN14QQmlJSMetaEnum9setIsFlagEb', isFlag)

  @overload(bool)
  def setIsScoped(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setIsScoped(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setIsScoped

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaEnum::setIsScoped(bool v)
    self.uglySide.call('ritual_ZN14QQmlJSMetaEnum11setIsScopedEb', v)

  @overload(bool)
  def setIsQml(self, v: bool) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setIsQml(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setIsQml

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QQmlJSMetaEnum::setIsQml(bool v)
    self.uglySide.call('ritual_ZN14QQmlJSMetaEnum8setIsQmlEb', v)

  @overload(str)
  def setTypeName(self, typeName: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setTypeName(const QString &typeName)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setTypeName

    Parameters
    ----------

    typeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaEnum::setTypeName(const QString &typeName)
    self.uglySide.call(
        'ritual_ZN14QQmlJSMetaEnum11setTypeNameERK7QString', typeName,
    )

  @overload(int)
  def setLineNumber(self, lineNumber: int) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::setLineNumber(int lineNumber)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#setLineNumber

    Parameters
    ----------

    lineNumber : int
      Passed on as it is.
    """
    #  void QQmlJSMetaEnum::setLineNumber(int lineNumber)
    self.uglySide.call(
        'ritual_ZN14QQmlJSMetaEnum13setLineNumberEi', lineNumber,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSMetaEnum:
    """
    Gives a new QQmlJSMetaEnum made by Qt's copy constructor: a C++
    QQmlJSMetaEnum of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSMetaEnum(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSMetaEnum:
    """As '__copy__': C++ copies a QQmlJSMetaEnum whole."""
    return QQmlJSMetaEnum(self)

  @overload(THIS)
  def __eq__(self, b: QQmlJSMetaEnum) -> bool:
    """
    Calls Qt's 'bool operator==(const QQmlJSMetaEnum &a, const QQmlJSMetaEnum
    &b)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#operator==

    Parameters
    ----------

    b : QQmlJSMetaEnum
      Passed on as a value: Qt reads the C++ QQmlJSMetaEnum, which stays
      Python's own.
    """
    #  bool operator==(const QQmlJSMetaEnum &a, const QQmlJSMetaEnum &b)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZeqRK14QQmlJSMetaEnumS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, b: QQmlJSMetaEnum) -> bool:
    """
    Calls Qt's 'bool operator!=(const QQmlJSMetaEnum &a, const QQmlJSMetaEnum
    &b)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#operator!=

    Parameters
    ----------

    b : QQmlJSMetaEnum
      Passed on as a value: Qt reads the C++ QQmlJSMetaEnum, which stays
      Python's own.
    """
    #  bool operator!=(const QQmlJSMetaEnum &a, const QQmlJSMetaEnum &b)
    return Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZneRK14QQmlJSMetaEnumS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(b),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSMetaEnum::QQmlJSMetaEnum()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#QQmlJSMetaEnum
    """
    #  QQmlJSMetaEnum::QQmlJSMetaEnum()
    self._noteCreation(QQmlJSMetaEnum, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN14QQmlJSMetaEnumC1Ev',
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSMetaEnum::QQmlJSMetaEnum(QString
    name)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#QQmlJSMetaEnum

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QQmlJSMetaEnum::QQmlJSMetaEnum(QString name)
    self._noteCreation(QQmlJSMetaEnum, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN14QQmlJSMetaEnumC1E7QString', name,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSMetaEnum) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSMetaEnum::QQmlJSMetaEnum(const
    QQmlJSMetaEnum &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#QQmlJSMetaEnum

    Parameters
    ----------

    other : QQmlJSMetaEnum
      Passed on as a value: Qt reads the C++ QQmlJSMetaEnum, which stays
      Python's own.
    """
    #  QQmlJSMetaEnum::QQmlJSMetaEnum(const QQmlJSMetaEnum &other)
    self._noteCreation(QQmlJSMetaEnum, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN14QQmlJSMetaEnumC1ERKS_',
        self._valueOf(other),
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

  @overload(str)
  def addKey(self, key: str) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::addKey(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#addKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSMetaEnum::addKey(const QString &key)
    self.uglySide.call('ritual_ZN14QQmlJSMetaEnum6addKeyERK7QString', key)

  @overload(int)
  def addValue(self, value: int) -> None:
    """
    Calls Qt's 'void QQmlJSMetaEnum::addValue(int value)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsmetaenum.html#addValue

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QQmlJSMetaEnum::addValue(int value)
    self.uglySide.call('ritual_ZN14QQmlJSMetaEnum8addValueEi', value)

  @staticmethod
  def setType(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSMetaEnum::setType(const QSharedPointer<const
    QQmlJSScope> &type)': names 'QSharedPointer<const QQmlJSScope>', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaEnum.setType' has no cute function yet. Qt's 'void "
        "QQmlJSMetaEnum::setType(const QSharedPointer<const QQmlJSScope> "
        "&type)': names 'QSharedPointer<const QQmlJSScope>', which has no "
        "cute class yet.")

  @staticmethod
  def type(*__, **_) -> Never:
    """
    Qt's 'QSharedPointer<const QQmlJSScope> QQmlJSMetaEnum::type() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSMetaEnum.type' has no cute function yet. Qt's "
        "'QSharedPointer<const QQmlJSScope> QQmlJSMetaEnum::type() const': "
        "gives a type Python has no way to take yet.")


#  Qt's 'QHash<QString, QQmlJSMetaEnum>', which 'QHash[str, QQmlJSMetaEnum]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QHash.createSpecialization(
    str, QQmlJSMetaEnum, 'value',
    make='ritual_map_make_QHash_QString_QQmlJSMetaEnum',
    put='ritual_map_put_QHash_QString_QQmlJSMetaEnum',
    size='ritual_map_size_QHash_QString_QQmlJSMetaEnum',
    key='ritual_map_key_QHash_QString_QQmlJSMetaEnum',
    value='ritual_map_value_QHash_QString_QQmlJSMetaEnum',
    has='ritual_map_has_QHash_QString_QQmlJSMetaEnum',
    get='ritual_map_get_QHash_QString_QQmlJSMetaEnum',
    drop='ritual_map_drop_QHash_QString_QQmlJSMetaEnum',
)
