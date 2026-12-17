"""
QJsonValueRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qjsonvalue.h, Qt 6.12.0. Changes made here are lost, save
#  '__doc__', the class docstring, written by hand on 2026-12-07, and
#  '__eq__', '__ne__', written by hand on 2026-12-17, and '__iter__', written
#  by hand on 2026-12-17, and '__find_rituals__', '__doc__', '__init__',
#  written by hand on 2026-12-18, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QJsonValue, QJsonValueConstRef

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Optional

  from . import QJsonArray, QJsonObject, QLatin1String, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJsonArray = WAIT['QJsonArray']
  QJsonObject = WAIT['QJsonObject']
  QLatin1String = WAIT['QLatin1String']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QJsonValueRef(QJsonValueConstRef):
  """
  The cute side of Qt's QJsonValueRef: a plain Python object standing in
  front of one C++ QJsonValueRef.

  It is built on the cute 'QJsonValueConstRef', as Qt's QJsonValueRef is
  built on Qt's QJsonValueConstRef, and has everything that class has.

  C++ hands a QJsonValueRef around as a copy, so every C++ QJsonValueRef
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJsonValueRef that has a ritual and that Python can
  call so far, 20 names in all: 'toVariant', 'type', 'isNull', 'isBool',
  'isDouble', 'isString', 'isArray', 'isObject', 'isUndefined', 'toBool',
  'toInt', 'toInteger', 'toDouble', 'toString', 'toStringView', 'toArray',
  'toObject', '__getitem__', '__eq__', '__ne__'. It can be made from Python,
  in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonValueRef &QJsonValueRef::operator=(const QJsonValue &val)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QJsonValueRef &QJsonValueRef::operator=(const QJsonValueRef &val)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'bool operator==(const QJsonValueConstRef &lhs, const QJsonValueRef
    &rhs)': takes in Python what 'bool operator==(const QJsonValueRef &lhs,
    const QJsonValueConstRef &rhs)' takes.
  - Qt's 'bool operator!=(const QJsonValueConstRef &lhs, const QJsonValueRef
    &rhs)': takes in Python what 'bool operator!=(const QJsonValueRef &lhs,
    const QJsonValueConstRef &rhs)' takes.
  - Qt's 'QJsonValueRef::~QJsonValueRef()': the destructor: Python removes
    its C++ QJsonValueRef by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QJsonValueRef is created at the first use, not by
    'QJsonValueRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJsonValueRef back gives a copy the ritual made for
    Python, in a new cute QJsonValueRef.
  - Qt's 'QJsonValue QJsonValueRef::operator QJsonValue() const' is
    'QJsonValue(ref)', a copy of the value made at once, and every function
    taking a QJsonValue takes a QJsonValueRef as well, as in C++; see
    'QJsonValue.__init__'. Written by hand on 2026-12-07.
  - It stands at a place of the QJsonArray or QJsonObject it was taken from,
    which it holds, and is looked for in it before each use: it reads what
    the container holds at that place now, and where the container has no
    value there any more, each use raises 'IndexError', where C++ reads
    without a look; see 'ContainerPart'. A copy is made without a look.
    Written by hand on 2026-12-18.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJsonValueRef'

  #  The rituals that look where one stands in its container; see
  #  'ContainerPart'.
  __find_rituals__ = {
      'QJsonArray': 'ritual_cute_json_value_ref_find_in_array',
      'QJsonObject': 'ritual_cute_json_value_ref_find_in_object',
  }

  #  Qt's '~QJsonValueRef()'. Naming it makes this a value class: Python owns
  #  every C++ QJsonValueRef behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QJsonValueRefD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QJsonValueRef::toVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QJsonValueRef::toVariant() const
    address = self.uglySide.call('ritual_ZNK13QJsonValueRef9toVariantEv')
    from . import QVariant
    return QVariant._cuteOwning(address)

  def type(self) -> QJsonValue.Type:
    """
    Calls Qt's 'QJsonValue::Type QJsonValueRef::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#type

    Returns
    -------

    QJsonValue.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QJsonValue.Type(number)'
      gives.
    """
    #  QJsonValue::Type QJsonValueRef::type() const
    return QJsonValue.Type(self.uglySide.call(
        'ritual_ZNK13QJsonValueRef4typeEv',
    ))

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isNull
    """
    #  bool QJsonValueRef::isNull() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef6isNullEv')

  def isBool(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isBool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isBool
    """
    #  bool QJsonValueRef::isBool() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef6isBoolEv')

  def isDouble(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isDouble
    """
    #  bool QJsonValueRef::isDouble() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef8isDoubleEv')

  def isString(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isString
    """
    #  bool QJsonValueRef::isString() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef8isStringEv')

  def isArray(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isArray
    """
    #  bool QJsonValueRef::isArray() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef7isArrayEv')

  def isObject(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isObject
    """
    #  bool QJsonValueRef::isObject() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef8isObjectEv')

  def isUndefined(self) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::isUndefined() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#isUndefined
    """
    #  bool QJsonValueRef::isUndefined() const
    return self.uglySide.call('ritual_ZNK13QJsonValueRef11isUndefinedEv')

  @overload()
  @overload(bool)
  def toBool(self, defaultValue: bool = False) -> bool:
    """
    Calls Qt's 'bool QJsonValueRef::toBool(bool defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toBool

    Parameters
    ----------

    defaultValue : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QJsonValueRef::toBool(bool defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK13QJsonValueRef6toBoolEb', defaultValue,
    )

  @overload()
  @overload(int)
  def toInt(self, defaultValue: int = 0) -> int:
    """
    Calls Qt's 'int QJsonValueRef::toInt(int defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toInt

    Parameters
    ----------

    defaultValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QJsonValueRef::toInt(int defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK13QJsonValueRef5toIntEi', defaultValue,
    )

  @overload()
  @overload(int)
  def toInteger(self, defaultValue: int = 0) -> int:
    """
    Calls Qt's 'qint64 QJsonValueRef::toInteger(qint64 defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toInteger

    Parameters
    ----------

    defaultValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qint64 QJsonValueRef::toInteger(qint64 defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK13QJsonValueRef9toIntegerEx', defaultValue,
    )

  @overload()
  @overload(float)
  def toDouble(self, defaultValue: float = 0.0) -> float:
    """
    Calls Qt's 'double QJsonValueRef::toDouble(double defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toDouble

    Parameters
    ----------

    defaultValue : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  double QJsonValueRef::toDouble(double defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK13QJsonValueRef8toDoubleEd', defaultValue,
    )

  @overload()
  @overload(str)
  def toString(self, defaultValue: Optional[str] = None) -> str:
    """
    Calls Qt's 'QString QJsonValueRef::toString(const QString &defaultValue)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toString

    Parameters
    ----------

    defaultValue : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJsonValueRef::toString(const QString &defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK13QJsonValueRef8toStringERK7QString', defaultValue,
    )

  @overload()
  @overload(str)
  def toStringView(self, defaultValue: Optional[str] = None) -> str:
    """
    Calls Qt's 'QAnyStringView QJsonValueRef::toStringView(QAnyStringView
    defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toStringView

    Parameters
    ----------

    defaultValue : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QAnyStringView QJsonValueRef::toStringView(QAnyStringView
    #      defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK13QJsonValueRef12toStringViewE14QAnyStringView',
        defaultValue,
    )

  def toArray(self) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QJsonValueRef::toArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toArray

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QJsonValueRef::toArray() const
    address = self.uglySide.call('ritual_ZNK13QJsonValueRef7toArrayEv')
    from . import QJsonArray
    return QJsonArray._cuteOwning(address)

  def toObject(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QJsonValueRef::toObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#toObject

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QJsonValueRef::toObject() const
    address = self.uglySide.call('ritual_ZNK13QJsonValueRef8toObjectEv')
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QJsonValueRef:
    """
    Gives a new QJsonValueRef made by Qt's copy constructor: a C++
    QJsonValueRef of its own, which Python owns, holding what this one holds.
    """
    return QJsonValueRef(self)

  def __deepcopy__(self, memo: dict) -> QJsonValueRef:
    """As '__copy__': C++ copies a QJsonValueRef whole."""
    return QJsonValueRef(self)

  @overload(str)
  def __getitem__(self, key: str) -> QJsonValue:
    """
    Calls Qt's 'const QJsonValue QJsonValueRef::operator[](QStringView key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator[]

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  const QJsonValue QJsonValueRef::operator[](QStringView key) const
    address = self.uglySide.call(
        'ritual_ZNK13QJsonValueRefixE11QStringView', key,
    )
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def __getitem__(self, key: QLatin1String) -> QJsonValue:
    """
    Calls Qt's 'const QJsonValue QJsonValueRef::operator[](QLatin1StringView
    key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator[]

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  const QJsonValue QJsonValueRef::operator[](QLatin1StringView key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13QJsonValueRefixE13QLatin1String', self._valueOf(key),
    )
    return QJsonValue._cuteOwning(address)

  @overload(int)
  def __getitem__(self, i: int) -> QJsonValue:
    """
    Calls Qt's 'const QJsonValue QJsonValueRef::operator[](qsizetype i)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  const QJsonValue QJsonValueRef::operator[](qsizetype i) const
    address = self.uglySide.call('ritual_ZNK13QJsonValueRefixEx', i)
    return QJsonValue._cuteOwning(address)

  def __iter__(self) -> Iterator[Any]:
    """
    Gives the values of the array this one holds, or the keys of the object,
    as a loop over a QJsonArray or a QJsonObject gives them. Written by hand:
    Python asks '[]' for 0, 1, 2 and on where there is no '__iter__', and Qt
    gives an undefined value for each place past the last, without end.

    Raises
    ------

    TypeError
      It holds no array and no object.
    """
    if self.isArray():
      return iter(self.toArray())
    if self.isObject():
      return iter(self.toObject())
    infoSpec = """This '%s' holds no array and no object, so there is nothing
    to go over."""
    raise TypeError(' '.join((infoSpec % type(self).__name__).split()))

  @overload(THIS)
  def __eq__(self, rhs: QJsonValueRef) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonValueRef &lhs, const QJsonValueRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator==

    Parameters
    ----------

    rhs : QJsonValueRef
      Passed on as a value: Qt reads the C++ QJsonValueRef, which stays
      Python's own.
    """
    #  bool operator==(const QJsonValueRef &lhs, const QJsonValueRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QJsonValueRefS1_',
        self._valueOf(self), self._valueOf(rhs),
    )

  @overload(QJsonValueConstRef)
  def __eq__(self, rhs: QJsonValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonValueRef &lhs, const
    QJsonValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator==

    Parameters
    ----------

    rhs : QJsonValueConstRef
      Passed on as a value: Qt reads the C++ QJsonValueConstRef, which stays
      Python's own.
    """
    #  bool operator==(const QJsonValueRef &lhs, const QJsonValueConstRef
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QJsonValueRefRK18QJsonValueConstRef',
        self._valueOf(self), self._valueOf(rhs),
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
  def __ne__(self, rhs: QJsonValueRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonValueRef &lhs, const QJsonValueRef
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator!=

    Parameters
    ----------

    rhs : QJsonValueRef
      Passed on as a value: Qt reads the C++ QJsonValueRef, which stays
      Python's own.
    """
    #  bool operator!=(const QJsonValueRef &lhs, const QJsonValueRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QJsonValueRefS1_',
        self._valueOf(self), self._valueOf(rhs),
    )

  @overload(QJsonValueConstRef)
  def __ne__(self, rhs: QJsonValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonValueRef &lhs, const
    QJsonValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#operator!=

    Parameters
    ----------

    rhs : QJsonValueConstRef
      Passed on as a value: Qt reads the C++ QJsonValueConstRef, which stays
      Python's own.
    """
    #  bool operator!=(const QJsonValueRef &lhs, const QJsonValueConstRef
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QJsonValueRefRK18QJsonValueConstRef',
        self._valueOf(self), self._valueOf(rhs),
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

  @overload(THIS)
  def __init__(self, a0: QJsonValueRef) -> None:
    """
    Calls Qt's 'QJsonValueRef::QJsonValueRef(const QJsonValueRef &a0)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#QJsonValueRef

    Parameters
    ----------

    a0 : QJsonValueRef
      Passed on as a value: Qt reads the C++ QJsonValueRef, which stays
      Python's own.
    """
    #  QJsonValueRef::QJsonValueRef(const QJsonValueRef &a0)
    self._noteCreation(QJsonValueRef, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QJsonValueRefC1ERKS_', a0._getBareSide().getAddress(),
    ))
    #  The copy stands where the one copied stands.
    self._standOn(*(a0.__stands_on__ or ()))
    self._getBareSide()

  @overload(QJsonArray, int)
  @overload(NoneType, int)
  def __init__(self, array: Optional[QJsonArray], idx: int) -> None:
    """
    Calls Qt's 'QJsonValueRef::QJsonValueRef(QJsonArray *array, qsizetype
    idx)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#QJsonValueRef

    Parameters
    ----------

    array : Optional[QJsonArray]
      Lent: Qt reads the C++ QJsonArray, which stays Python's own, and this
      one holds it. None is passed on as no object.

    idx : int
      Passed on as it is.

    Raises
    ------

    IndexError
      'array' is None, or the QJsonArray has no value at 'idx', where C++
      would read without a look.
    """
    #  QJsonValueRef::QJsonValueRef(QJsonArray *array, qsizetype idx)
    self._noteCreation(QJsonValueRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QJsonValueRefC1EP10QJsonArrayx',
        self._lentAddressOf(array), idx,
    ))
    #  It stands in the QJsonArray, which it holds; see 'ContainerPart'.
    if array is not None:
      self._standOn(array)
    self._getUglySide()

  @overload(QJsonObject, int)
  def __init__(self, object: Optional[QJsonObject], idx: int) -> None:
    """
    Calls Qt's 'QJsonValueRef::QJsonValueRef(QJsonObject *object, qsizetype
    idx)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalueref.html#QJsonValueRef

    Parameters
    ----------

    object : Optional[QJsonObject]
      Lent: Qt reads the C++ QJsonObject, which stays Python's own, and this
      one holds it. None is passed on as no object.

    idx : int
      Passed on as it is.

    Raises
    ------

    IndexError
      'object' is None, or the QJsonObject has no value at 'idx', where C++
      would read without a look.
    """
    #  QJsonValueRef::QJsonValueRef(QJsonObject *object, qsizetype idx)
    self._noteCreation(QJsonValueRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QJsonValueRefC1EP11QJsonObjectx',
        self._lentAddressOf(object), idx,
    ))
    #  It stands in the QJsonObject, which it holds; see 'ContainerPart'.
    if object is not None:
      self._standOn(object)
    self._getUglySide()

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
