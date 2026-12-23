"""
QJsonValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qjsonvalue.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', '__implicit_from__', written by hand on 2026-12-07 (the first,
#  its form taking an int, again on 2026-12-16), and '__doc__', written by
#  hand on 2026-12-16, and '__iter__', written by hand on 2026-12-17, and
#  'JsonFormat', written by hand on 2026-12-17, and '__init__',
#  '__implicit_from__', written by hand on 2026-12-22, and '__init__',
#  '__implicit_from__', '__doc__', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QJsonDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Optional

  from . import QByteArray, QByteArrayView, QDataStream, QDebug, QJsonArray
  from . import QJsonObject, QJsonParseError, QLatin1String, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QDataStream = WAIT['QDataStream']
  QDebug = WAIT['QDebug']
  QJsonArray = WAIT['QJsonArray']
  QJsonObject = WAIT['QJsonObject']
  QJsonParseError = WAIT['QJsonParseError']
  QLatin1String = WAIT['QLatin1String']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QJsonValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJsonValue: a plain Python object standing in front
  of one C++ QJsonValue.

  C++ hands a QJsonValue around as a copy, so every C++ QJsonValue behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJsonValue that has a ritual and that Python can
  call so far, 25 names in all: 'swap', 'fromVariant', 'toVariant',
  'fromJson', 'toJson', 'type', 'isNull', 'isBool', 'isDouble', 'isString',
  'isArray', 'isObject', 'isUndefined', 'toBool', 'toInt', 'toInteger',
  'toDouble', 'toString', 'toStringView', 'toArray', 'toObject',
  '__getitem__', '__eq__', '__ne__', '__rlshift__'. It can be made from
  Python, in 11 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonValue::QJsonValue(int n)': takes in Python what
    'QJsonValue::QJsonValue(qint64 v)' takes.
  - Qt's 'QJsonValue::QJsonValue(QJsonArray &&a)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QJsonValue::QJsonValue(QJsonObject &&o)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QJsonValue::QJsonValue(const char *s)': takes in Python what
    'QJsonValue::QJsonValue(const QString &s)' takes.
  - Qt's 'QJsonValue::~QJsonValue()': the destructor: Python removes its C++
    QJsonValue by it, and has no other use for it.
  - Qt's 'QJsonValue &QJsonValue::operator=(const QJsonValue &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QJsonValue::QJsonValue(QJsonValue &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QJsonValue &QJsonValue::operator=(QJsonValue &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'const QJsonValue QJsonValue::operator[](QStringView key) const':
    takes in Python what 'const QJsonValue QJsonValue::operator[](const
    QString &key) const' takes.

  What has no ritual
  ------------------

  1 of the 50 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QJsonValue is created at the first use, not by 'QJsonValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - None is the null of JSON, also where a function takes a QJsonValue:
    'QJsonValue(None)' and 'array.append(None)'. C++ makes an empty text of
    a 'nullptr' there. Written by hand.
  - A function giving a QJsonValue back gives a copy the ritual made for
    Python, in a new cute QJsonValue.
  - Qt's references to a value in a QJsonArray or a QJsonObject,
    QJsonValueConstRef and QJsonValueRef, make a QJsonValue, as their
    'operator QJsonValue()' does in C++: 'QJsonValue(ref)' gives a copy of
    the value, made at once, and every function taking a QJsonValue takes
    such a reference as well. Written by hand.
  """

  #  The enums Qt writes inside QJsonValue, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """The enum 'QJsonValue::Type' of Qt, with the 7 names Qt gives in it."""

    Null = Kee[int](0)
    Bool = Kee[int](1)
    Double = Kee[int](2)
    String = Kee[int](3)
    Array = Kee[int](4)
    Object = Kee[int](5)
    Undefined = Kee[int](128)

  #  The enum of QJsonDocument is a name of this class too: 'using
  #  JsonFormat = QJsonDocument::JsonFormat;'.
  JsonFormat = QJsonDocument.JsonFormat

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVariant)
  def fromVariant(variant: QVariant) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonValue::fromVariant(const QVariant &variant)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#fromVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonValue::fromVariant(const QVariant &variant)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValue11fromVariantERK8QVariant',
        CuteMixin._valueOf(variant),
    )
    return QJsonValue._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView)
  @overload(QByteArrayView, QJsonParseError)
  @overload(QByteArrayView, NoneType)
  def fromJson(
      json: QByteArrayView,
      error: Optional[QJsonParseError] = None,
  ) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QJsonValue::fromJson(QByteArrayView json,
    QJsonParseError *error)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#fromJson

    Parameters
    ----------

    json : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    error : Optional[QJsonParseError]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QJsonValue::fromJson(QByteArrayView json, QJsonParseError
    #      *error)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN10QJsonValue8fromJsonE14QByteArrayViewP15QJsonParseError',
        CuteMixin._valueOf(json), CuteMixin._addressOf(error),
    )
    return QJsonValue._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJsonValue'

  #  What C++ makes a QJsonValue of, unasked, where a QJsonValue is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QJsonValue is taken makes one of it; see
  #  'CuteSpace'. Also, written by hand on 2026-12-07, Qt's two references
  #  to a value, whose 'operator QJsonValue()' C++ calls unasked.
  __implicit_from__ = (
      'QJsonValue.Type', 'bool', 'float', 'int', 'str', 'QLatin1String',
      'QJsonArray', 'QJsonObject', 'QJsonValueConstRef', 'QJsonValueRef',
      'list', 'tuple', 'dict', 'NoneType',
  )

  #  Qt's '~QJsonValue()'. Naming it makes this a value class: Python owns
  #  every C++ QJsonValue behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QJsonValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QJsonValue::toVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QJsonValue::toVariant() const
    address = self.uglySide.call('ritual_ZNK10QJsonValue9toVariantEv')
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload()
  @overload(QJsonDocument.JsonFormat)
  def toJson(
      self,
      format: QJsonDocument.JsonFormat = QJsonDocument.JsonFormat.Indented,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QJsonValue::toJson(JsonFormat format) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toJson

    Parameters
    ----------

    format : QJsonDocument.JsonFormat
      Passed on as its number. May be left out, as in Qt: it is then
      QJsonDocument.JsonFormat.Indented.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QJsonValue::toJson(JsonFormat format) const
    address = self.uglySide.call(
        'ritual_ZNK10QJsonValue6toJsonEN13QJsonDocument10JsonFormatE',
        format.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QJsonValue::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QJsonValue::type() const
    return QJsonValue.Type(self.uglySide.call(
        'ritual_ZNK10QJsonValue4typeEv',
    ))

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isNull
    """
    #  bool QJsonValue::isNull() const
    return self.uglySide.call('ritual_ZNK10QJsonValue6isNullEv')

  def isBool(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isBool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isBool
    """
    #  bool QJsonValue::isBool() const
    return self.uglySide.call('ritual_ZNK10QJsonValue6isBoolEv')

  def isDouble(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isDouble
    """
    #  bool QJsonValue::isDouble() const
    return self.uglySide.call('ritual_ZNK10QJsonValue8isDoubleEv')

  def isString(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isString
    """
    #  bool QJsonValue::isString() const
    return self.uglySide.call('ritual_ZNK10QJsonValue8isStringEv')

  def isArray(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isArray
    """
    #  bool QJsonValue::isArray() const
    return self.uglySide.call('ritual_ZNK10QJsonValue7isArrayEv')

  def isObject(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isObject
    """
    #  bool QJsonValue::isObject() const
    return self.uglySide.call('ritual_ZNK10QJsonValue8isObjectEv')

  def isUndefined(self) -> bool:
    """
    Calls Qt's 'bool QJsonValue::isUndefined() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#isUndefined
    """
    #  bool QJsonValue::isUndefined() const
    return self.uglySide.call('ritual_ZNK10QJsonValue11isUndefinedEv')

  @overload()
  @overload(bool)
  def toBool(self, defaultValue: bool = False) -> bool:
    """
    Calls Qt's 'bool QJsonValue::toBool(bool defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toBool

    Parameters
    ----------

    defaultValue : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QJsonValue::toBool(bool defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK10QJsonValue6toBoolEb', defaultValue,
    )

  @overload()
  @overload(int)
  def toInt(self, defaultValue: int = 0) -> int:
    """
    Calls Qt's 'int QJsonValue::toInt(int defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toInt

    Parameters
    ----------

    defaultValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QJsonValue::toInt(int defaultValue) const
    return self.uglySide.call('ritual_ZNK10QJsonValue5toIntEi', defaultValue)

  @overload()
  @overload(int)
  def toInteger(self, defaultValue: int = 0) -> int:
    """
    Calls Qt's 'qint64 QJsonValue::toInteger(qint64 defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toInteger

    Parameters
    ----------

    defaultValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qint64 QJsonValue::toInteger(qint64 defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK10QJsonValue9toIntegerEx', defaultValue,
    )

  @overload()
  @overload(float)
  def toDouble(self, defaultValue: float = 0.0) -> float:
    """
    Calls Qt's 'double QJsonValue::toDouble(double defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toDouble

    Parameters
    ----------

    defaultValue : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  double QJsonValue::toDouble(double defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK10QJsonValue8toDoubleEd', defaultValue,
    )

  @overload()
  def toString(self) -> str:
    """
    Calls Qt's 'QString QJsonValue::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJsonValue::toString() const
    return self.uglySide.call('ritual_ZNK10QJsonValue8toStringEv')

  @overload(str)
  def toString(self, defaultValue: str) -> str:
    """
    Calls Qt's 'QString QJsonValue::toString(const QString &defaultValue)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toString

    Parameters
    ----------

    defaultValue : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJsonValue::toString(const QString &defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK10QJsonValue8toStringERK7QString', defaultValue,
    )

  @overload()
  @overload(str)
  def toStringView(self, defaultValue: Optional[str] = None) -> str:
    """
    Calls Qt's 'QAnyStringView QJsonValue::toStringView(QAnyStringView
    defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toStringView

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
    #  QAnyStringView QJsonValue::toStringView(QAnyStringView defaultValue)
    #      const
    return self.uglySide.call(
        'ritual_ZNK10QJsonValue12toStringViewE14QAnyStringView',
        defaultValue,
    )

  @overload()
  def toArray(self) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QJsonValue::toArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toArray

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QJsonValue::toArray() const
    address = self.uglySide.call('ritual_ZNK10QJsonValue7toArrayEv')
    from . import QJsonArray
    return QJsonArray._cuteOwning(address)

  @overload(QJsonArray)
  def toArray(self, defaultValue: QJsonArray) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QJsonValue::toArray(const QJsonArray
    &defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toArray

    Parameters
    ----------

    defaultValue : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QJsonValue::toArray(const QJsonArray &defaultValue) const
    address = self.uglySide.call(
        'ritual_ZNK10QJsonValue7toArrayERK10QJsonArray',
        self._valueOf(defaultValue),
    )
    from . import QJsonArray
    return QJsonArray._cuteOwning(address)

  @overload()
  def toObject(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QJsonValue::toObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toObject

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QJsonValue::toObject() const
    address = self.uglySide.call('ritual_ZNK10QJsonValue8toObjectEv')
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  @overload(QJsonObject)
  def toObject(self, defaultValue: QJsonObject) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QJsonValue::toObject(const QJsonObject
    &defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#toObject

    Parameters
    ----------

    defaultValue : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QJsonValue::toObject(const QJsonObject &defaultValue)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10QJsonValue8toObjectERK11QJsonObject',
        self._valueOf(defaultValue),
    )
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

  def __copy__(self) -> QJsonValue:
    """
    Gives a new QJsonValue made by Qt's copy constructor: a C++ QJsonValue of
    its own, which Python owns, holding what this one holds.
    """
    return QJsonValue(self)

  def __deepcopy__(self, memo: dict) -> QJsonValue:
    """As '__copy__': C++ copies a QJsonValue whole."""
    return QJsonValue(self)

  @overload(str)
  def __getitem__(self, key: str) -> QJsonValue:
    """
    Calls Qt's 'const QJsonValue QJsonValue::operator[](const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator[]

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  const QJsonValue QJsonValue::operator[](const QString &key) const
    address = self.uglySide.call('ritual_ZNK10QJsonValueixERK7QString', key)
    return QJsonValue._cuteOwning(address)

  @overload(QLatin1String)
  def __getitem__(self, key: QLatin1String) -> QJsonValue:
    """
    Calls Qt's 'const QJsonValue QJsonValue::operator[](QLatin1StringView
    key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator[]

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
    #  const QJsonValue QJsonValue::operator[](QLatin1StringView key) const
    address = self.uglySide.call(
        'ritual_ZNK10QJsonValueixE13QLatin1String', self._valueOf(key),
    )
    return QJsonValue._cuteOwning(address)

  @overload(int)
  def __getitem__(self, i: int) -> QJsonValue:
    """
    Calls Qt's 'const QJsonValue QJsonValue::operator[](qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  const QJsonValue QJsonValue::operator[](qsizetype i) const
    address = self.uglySide.call('ritual_ZNK10QJsonValueixEx', i)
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
  def __eq__(self, rhs: QJsonValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QJsonValue &lhs, const QJsonValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator==

    Parameters
    ----------

    rhs : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool operator==(const QJsonValue &lhs, const QJsonValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK10QJsonValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QJsonValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJsonValue &lhs, const QJsonValue
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator!=

    Parameters
    ----------

    rhs : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  bool operator!=(const QJsonValue &lhs, const QJsonValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK10QJsonValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, a0: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug a0, const QJsonValue &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator<<

    Parameters
    ----------

    a0 : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug a0, const QJsonValue &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebugRK10QJsonValue',
        CuteMixin._valueOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QJsonValue
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QJsonValue &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZlsR11QDataStreamRK10QJsonValue',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
  @overload(Type)
  def __init__(self, a0: Type = Type.Null) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(Type a0)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    a0 : Type
      Passed on as its number. May be left out, as in Qt: it is then
      Type.Null.
    """
    #  QJsonValue::QJsonValue(Type a0)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1ENS_4TypeE', a0.value,
    ))

  @overload(bool)
  def __init__(self, b: bool) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(bool b)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  QJsonValue::QJsonValue(bool b)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1Eb', b,
    ))

  @overload(float)
  def __init__(self, n: float) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(double n)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    n : float
      Passed on as it is.
    """
    #  QJsonValue::QJsonValue(double n)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1Ed', n,
    ))

  @overload(int)
  def __init__(self, n: int) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(qint64 v)', which
    is called at the first use. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    n : int
      Passed on as it is.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 63 - 1, which a QJsonValue
      does not hold.
    """
    #  QJsonValue::QJsonValue(qint64 v)
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(n, {
        'qlonglong': 'ritual_ZN10QJsonValueC1Ex',
    })
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', ritual, n,
    ))

  @overload(str)
  def __init__(self, s: str) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(const QString
    &s)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QJsonValue::QJsonValue(const QString &s)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1ERK7QString', s,
    ))

  @overload(QLatin1String)
  def __init__(self, s: QLatin1String) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(QLatin1StringView
    s)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    s : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QJsonValue::QJsonValue(QLatin1StringView s)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1E13QLatin1String',
        self._valueOf(s),
    ))

  @overload(NoneType)
  def __init__(self, a0: None) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(Type a0)' with
    'Null', which is called at the first use: None is the null of JSON, as in
    a list or a dict that is made a QJsonArray or a QJsonObject. Written by
    hand on 2026-12-22: it was an empty text, what C++ makes of a 'nullptr'
    by Qt's form for a 'const char *', as QJsonValue has none for a
    'nullptr'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    a0 : None
      Nothing is passed on.
    """
    #  QJsonValue::QJsonValue(Type a0)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1ENS_4TypeE',
        QJsonValue.Type.Null.value,
    ))

  @overload(QJsonArray)
  @overload(list)
  @overload(tuple)
  def __init__(self, a: QJsonArray) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(const QJsonArray
    &a)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    a : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own. A list or a tuple of values is made one first.
    """
    from . import QJsonArray
    if not isinstance(a, QJsonArray):
      a = QJsonArray(a)
    #  QJsonValue::QJsonValue(const QJsonArray &a)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1ERK10QJsonArray', self._valueOf(a),
    ))

  @overload(QJsonObject)
  @overload(dict)
  def __init__(self, o: QJsonObject) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(const QJsonObject
    &o)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    o : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own. A dict of values is made one first.
    """
    from . import QJsonObject
    if not isinstance(o, QJsonObject):
      o = QJsonObject(o)
    #  QJsonValue::QJsonValue(const QJsonObject &o)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1ERK11QJsonObject',
        self._valueOf(o),
    ))

  @overload(THIS)
  def __init__(self, other: QJsonValue) -> None:
    """
    Notes what was given, for Qt's 'QJsonValue::QJsonValue(const QJsonValue
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#QJsonValue

    Parameters
    ----------

    other : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  QJsonValue::QJsonValue(const QJsonValue &other)
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QJsonValueC1ERKS_', self._valueOf(other),
    ))

  @overload(WAIT['QJsonValueConstRef'])
  def __init__(self, ref: QJsonValueConstRef) -> None:
    """
    Makes the copy of the value a reference stands for, as C++ makes it
    with Qt's 'QJsonValue QJsonValueConstRef::operator QJsonValue() const',
    or with that of 'QJsonValueRef' for one: 'QJsonValue(ref)'. Written by
    hand on 2026-12-07, on the ritual of the operator in the ritual file
    of the reference's class.

    The copy is made at once, not at the first use, as in C++: a reference
    reads its QJsonArray or QJsonObject, which may change before then.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsonvalueconstref.html#operator-QJsonValue

    Parameters
    ----------

    ref : QJsonValueConstRef
      A QJsonValueConstRef or a QJsonValueRef. Qt reads the value it stands
      for; it stays Python's own.
    """
    from . import QJsonValueRef
    if isinstance(ref, QJsonValueRef):
      #  QJsonValue QJsonValueRef::operator QJsonValue() const
      name = 'ritual_ZNK13QJsonValueRefcv10QJsonValueEv'
    else:
      #  QJsonValue QJsonValueConstRef::operator QJsonValue() const
      name = 'ritual_ZNK18QJsonValueConstRefcv10QJsonValueEv'
    self._noteCreation(QJsonValue, lambda: Rituals.callFrom(
        'QtCore', name, self._valueOf(ref),
    ))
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

  @overload(THIS)
  def swap(self, other: QJsonValue) -> None:
    """
    Calls Qt's 'void QJsonValue::swap(QJsonValue &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonvalue.html#swap

    Parameters
    ----------

    other : QJsonValue
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QJsonValue::swap(QJsonValue &other)
    self.uglySide.call(
        'ritual_ZN10QJsonValue4swapERS_', self._valueOf(other),
    )
