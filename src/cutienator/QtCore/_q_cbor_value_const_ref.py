"""
QCborValueConstRef binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcborvalue.h, Qt 6.12.0. Changes made here are lost, save 'tag',
#  written by hand on 2026-12-07, and '__iter__', written by hand on
#  2026-12-17, and '__doc__', '__find_rituals__', '__init__', '_getI',
#  '_setI', written by hand on 2026-12-18, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ._container_part import ContainerPart
from . import QCborSimpleType, QCborValue, Qt
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, Never, Optional

  from . import QByteArray, QCborArray, QCborMap, QCborStreamWriter
  from . import QDateTime, QJsonValue, QLatin1String, QRegularExpression
  from . import QUrl, QUuid, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QCborArray = WAIT['QCborArray']
  QCborMap = WAIT['QCborMap']
  QCborStreamWriter = WAIT['QCborStreamWriter']
  QDateTime = WAIT['QDateTime']
  QLatin1String = WAIT['QLatin1String']
  QRegularExpression = WAIT['QRegularExpression']
  QUrl = WAIT['QUrl']
  QUuid = WAIT['QUuid']


class QCborValueConstRef(ContainerPart, metaclass=MetaCute):
  """
  The cute side of Qt's QCborValueConstRef: a plain Python object standing in
  front of one C++ QCborValueConstRef.

  C++ hands a QCborValueConstRef around as a copy, so every C++
  QCborValueConstRef behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCborValueConstRef that has a ritual and that Python
  can call so far, 57 names in all: 'type', 'isInteger', 'isByteArray',
  'isString', 'isArray', 'isMap', 'isTag', 'isFalse', 'isTrue', 'isBool',
  'isNull', 'isUndefined', 'isDouble', 'isDateTime', 'isUrl',
  'isRegularExpression', 'isUuid', 'isInvalid', 'isContainer',
  'isSimpleType', 'toSimpleType', 'taggedValue', 'toInteger', 'toBool',
  'toDouble', 'toByteArray', 'toString', 'toStringView', 'toDateTime',
  'toUrl', 'toRegularExpression', 'toUuid', 'toArray', 'toMap',
  '__getitem__', 'compare', 'toVariant', 'toJsonValue', 'toCbor',
  'toDiagnosticNotation', 'concrete', 'comparesEqual_helper',
  'compareThreeWay_helper', '__eq__', '__ne__', '__lt__', '__gt__', '__le__',
  '__ge__', 'concreteType', 'concreteBoolean', 'concreteDouble',
  'concreteIntegral', 'concreteByteArray', 'concreteString',
  'concreteStringView', 'tag'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QCborValueConstRef that Python can
  read are attributes, 1 in all: 'i'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool operator==(const QCborValue &lhs, const QCborValueConstRef
    &rhs)': takes in Python what 'bool operator==(const QCborValueConstRef
    &lhs, const QCborValue &rhs)' takes.
  - Qt's 'bool operator!=(const QCborValue &lhs, const QCborValueConstRef
    &rhs)': takes in Python what 'bool operator!=(const QCborValueConstRef
    &lhs, const QCborValue &rhs)' takes.
  - Qt's 'bool operator<(const QCborValue &lhs, const QCborValueConstRef
    &rhs)': takes in Python what 'bool operator>(const QCborValueConstRef
    &lhs, const QCborValue &rhs)' takes.
  - Qt's 'bool operator>(const QCborValue &lhs, const QCborValueConstRef
    &rhs)': takes in Python what 'bool operator<(const QCborValueConstRef
    &lhs, const QCborValue &rhs)' takes.
  - Qt's 'bool operator<=(const QCborValue &lhs, const QCborValueConstRef
    &rhs)': takes in Python what 'bool operator>=(const QCborValueConstRef
    &lhs, const QCborValue &rhs)' takes.
  - Qt's 'bool operator>=(const QCborValue &lhs, const QCborValueConstRef
    &rhs)': takes in Python what 'bool operator<=(const QCborValueConstRef
    &lhs, const QCborValue &rhs)' takes.
  - Qt's 'QCborValueConstRef::~QCborValueConstRef()': the destructor: Python
    removes its C++ QCborValueConstRef by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 84 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QCborValueConstRef is created at the first use, not by
    'QCborValueConstRef(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCborValueConstRef back gives a copy the ritual made
    for Python, in a new cute QCborValueConstRef.
  - Qt's 'QCborValue QCborValueConstRef::operator QCborValue() const' is
    'QCborValue(ref)', a copy of the value made at once, and every function
    taking a QCborValue takes a QCborValueConstRef as well, as in C++; see
    'QCborValue.__init__'. Written by hand.
  - A tag of CBOR, Qt's 'QCborTag', an enum with no names, is a whole
    number from 0 to 2 ** 64 - 1, as in 'QCborValue.tag'. Written by hand.
  - It stands at a place of the QCborArray or QCborMap it was taken from,
    which it holds, and is looked for in it before each use: it reads what
    the container holds at that place now, and where the container has no
    value there any more, each use raises 'IndexError', where C++ reads
    without a look; see 'ContainerPart'. A copy is made without a look.
    Written by hand on 2026-12-18.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(THIS, THIS)
  def comparesEqual_helper(
      lhs: QCborValueConstRef,
      rhs: QCborValueConstRef,
  ) -> bool:
    """
    Calls Qt's 'bool
    QCborValueConstRef::comparesEqual_helper(QCborValueConstRef lhs,
    QCborValueConstRef rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#comparesEqual_helper

    Parameters
    ----------

    lhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool QCborValueConstRef::comparesEqual_helper(QCborValueConstRef lhs,
    #      QCborValueConstRef rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRef20comparesEqual_helperES_S_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )

  @staticmethod
  @overload(THIS, QCborValue)
  def comparesEqual_helper(lhs: QCborValueConstRef, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool
    QCborValueConstRef::comparesEqual_helper(QCborValueConstRef lhs, const
    QCborValue &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#comparesEqual_helper

    Parameters
    ----------

    lhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool QCborValueConstRef::comparesEqual_helper(QCborValueConstRef lhs,
    #      const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRef20comparesEqual_helperES_RK10QCborVal'
        'ue',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )

  @staticmethod
  @overload(THIS, THIS)
  def compareThreeWay_helper(
      lhs: QCborValueConstRef,
      rhs: QCborValueConstRef,
  ) -> Qt.strong_ordering:
    """
    Calls Qt's 'Qt::strong_ordering
    QCborValueConstRef::compareThreeWay_helper(QCborValueConstRef lhs,
    QCborValueConstRef rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#compareThreeWay_helper

    Parameters
    ----------

    lhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    Returns
    -------

    Qt.strong_ordering
      A new cute Qt::strong_ordering around the copy Qt gave back. Python
      owns it.
    """
    #  Qt::strong_ordering
    #      QCborValueConstRef::compareThreeWay_helper(QCborValueConstRef lhs,
    #      QCborValueConstRef rhs)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRef22compareThreeWay_helperES_S_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )
    return Qt.strong_ordering._cuteOwning(address)

  @staticmethod
  @overload(THIS, QCborValue)
  def compareThreeWay_helper(
      lhs: QCborValueConstRef,
      rhs: QCborValue,
  ) -> Qt.strong_ordering:
    """
    Calls Qt's 'Qt::strong_ordering
    QCborValueConstRef::compareThreeWay_helper(QCborValueConstRef lhs, const
    QCborValue &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#compareThreeWay_helper

    Parameters
    ----------

    lhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.

    Returns
    -------

    Qt.strong_ordering
      A new cute Qt::strong_ordering around the copy Qt gave back. Python
      owns it.
    """
    #  Qt::strong_ordering
    #      QCborValueConstRef::compareThreeWay_helper(QCborValueConstRef lhs,
    #      const QCborValue &rhs)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRef22compareThreeWay_helperES_RK10QCborV'
        'alue',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )
    return Qt.strong_ordering._cuteOwning(address)

  @staticmethod
  @overload(THIS)
  def concreteType(that: QCborValueConstRef) -> QCborValue.Type:
    """
    Calls Qt's 'QCborValue::Type
    QCborValueConstRef::concreteType(QCborValueConstRef that)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteType

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    Returns
    -------

    QCborValue.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCborValue.Type(number)'
      gives.
    """
    #  QCborValue::Type QCborValueConstRef::concreteType(QCborValueConstRef
    #      that)
    return QCborValue.Type(Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRef12concreteTypeES_',
        CuteMixin._valueOf(that),
    ))

  @staticmethod
  @overload(THIS, bool)
  def concreteBoolean(that: QCborValueConstRef, defaultValue: bool) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::concreteBoolean(QCborValueConstRef
    that, bool defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteBoolean

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    defaultValue : bool
      Passed on as it is.
    """
    #  bool QCborValueConstRef::concreteBoolean(QCborValueConstRef that, bool
    #      defaultValue)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRef15concreteBooleanES_b',
        CuteMixin._valueOf(that), defaultValue,
    )

  @staticmethod
  @overload(THIS, float)
  def concreteDouble(that: QCborValueConstRef, defaultValue: float) -> float:
    """
    Calls Qt's 'double QCborValueConstRef::concreteDouble(QCborValueConstRef
    that, double defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteDouble

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    defaultValue : float
      Passed on as it is.
    """
    #  double QCborValueConstRef::concreteDouble(QCborValueConstRef that,
    #      double defaultValue)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRef14concreteDoubleES_d',
        CuteMixin._valueOf(that), defaultValue,
    )

  @staticmethod
  @overload(THIS, int)
  def concreteIntegral(that: QCborValueConstRef, defaultValue: int) -> int:
    """
    Calls Qt's 'qint64
    QCborValueConstRef::concreteIntegral(QCborValueConstRef that, qint64
    defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteIntegral

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    defaultValue : int
      Passed on as it is.
    """
    #  qint64 QCborValueConstRef::concreteIntegral(QCborValueConstRef that,
    #      qint64 defaultValue)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRef16concreteIntegralES_x',
        CuteMixin._valueOf(that), defaultValue,
    )

  @staticmethod
  @overload(THIS, QByteArray)
  def concreteByteArray(
      that: QCborValueConstRef,
      defaultValue: QByteArray,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QCborValueConstRef::concreteByteArray(QCborValueConstRef that, const
    QByteArray &defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteByteArray

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    defaultValue : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCborValueConstRef::concreteByteArray(QCborValueConstRef
    #      that, const QByteArray &defaultValue)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRef17concreteByteArrayES_RK10QByteArray',
        CuteMixin._valueOf(that), CuteMixin._valueOf(defaultValue),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(THIS, str)
  def concreteString(that: QCborValueConstRef, defaultValue: str) -> str:
    """
    Calls Qt's 'QString QCborValueConstRef::concreteString(QCborValueConstRef
    that, const QString &defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteString

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    defaultValue : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCborValueConstRef::concreteString(QCborValueConstRef that,
    #      const QString &defaultValue)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRef14concreteStringES_RK7QString',
        CuteMixin._valueOf(that), defaultValue,
    )

  @staticmethod
  @overload(THIS, str)
  def concreteStringView(that: QCborValueConstRef, defaultValue: str) -> str:
    """
    Calls Qt's 'QAnyStringView
    QCborValueConstRef::concreteStringView(QCborValueConstRef that,
    QAnyStringView defaultValue)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#concreteStringView

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    defaultValue : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QAnyStringView
    #      QCborValueConstRef::concreteStringView(QCborValueConstRef that,
    #      QAnyStringView defaultValue)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRef18concreteStringViewES_14QAnyStringVi'
        'ew',
        CuteMixin._valueOf(that), defaultValue,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCborValueConstRef'

  #  The rituals that look where one stands in its container; see
  #  'ContainerPart'.
  __find_rituals__ = {
      'QCborArray': 'ritual_cute_cbor_value_const_ref_find_in_array',
      'QCborMap': 'ritual_cute_cbor_value_const_ref_find_in_map',
  }

  #  Qt's '~QCborValueConstRef()'. Naming it makes this a value class: Python
  #  owns every C++ QCborValueConstRef behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QCborValueConstRefD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCborValueConstRef, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  i = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @i.GET
  def _getI(self) -> int:
    """
    Reads Qt's data member 'qsizetype QCborValueConstRef::i'.
    """
    #  reads the data member qsizetype QCborValueConstRef::i
    return self._getBareSide().call('ritual_get_18QCborValueConstRef1i')

  def type(self) -> QCborValue.Type:
    """
    Calls Qt's 'QCborValue::Type QCborValueConstRef::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#type

    Returns
    -------

    QCborValue.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCborValue.Type(number)'
      gives.
    """
    #  QCborValue::Type QCborValueConstRef::type() const
    return QCborValue.Type(self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef4typeEv',
    ))

  def isInteger(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isInteger() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isInteger
    """
    #  bool QCborValueConstRef::isInteger() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef9isIntegerEv')

  def isByteArray(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isByteArray() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#isByteArray
    """
    #  bool QCborValueConstRef::isByteArray() const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef11isByteArrayEv',
    )

  def isString(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isString
    """
    #  bool QCborValueConstRef::isString() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef8isStringEv')

  def isArray(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isArray
    """
    #  bool QCborValueConstRef::isArray() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef7isArrayEv')

  def isMap(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isMap
    """
    #  bool QCborValueConstRef::isMap() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef5isMapEv')

  def isTag(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isTag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isTag
    """
    #  bool QCborValueConstRef::isTag() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef5isTagEv')

  def isFalse(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isFalse() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isFalse
    """
    #  bool QCborValueConstRef::isFalse() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef7isFalseEv')

  def isTrue(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isTrue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isTrue
    """
    #  bool QCborValueConstRef::isTrue() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef6isTrueEv')

  def isBool(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isBool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isBool
    """
    #  bool QCborValueConstRef::isBool() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef6isBoolEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isNull
    """
    #  bool QCborValueConstRef::isNull() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef6isNullEv')

  def isUndefined(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isUndefined() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#isUndefined
    """
    #  bool QCborValueConstRef::isUndefined() const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef11isUndefinedEv',
    )

  def isDouble(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isDouble
    """
    #  bool QCborValueConstRef::isDouble() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef8isDoubleEv')

  def isDateTime(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isDateTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isDateTime
    """
    #  bool QCborValueConstRef::isDateTime() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef10isDateTimeEv')

  def isUrl(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isUrl
    """
    #  bool QCborValueConstRef::isUrl() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef5isUrlEv')

  def isRegularExpression(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isRegularExpression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#isRegularExpression
    """
    #  bool QCborValueConstRef::isRegularExpression() const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef19isRegularExpressionEv',
    )

  def isUuid(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isUuid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isUuid
    """
    #  bool QCborValueConstRef::isUuid() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef6isUuidEv')

  def isInvalid(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isInvalid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#isInvalid
    """
    #  bool QCborValueConstRef::isInvalid() const
    return self.uglySide.call('ritual_ZNK18QCborValueConstRef9isInvalidEv')

  def isContainer(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isContainer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#isContainer
    """
    #  bool QCborValueConstRef::isContainer() const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef11isContainerEv',
    )

  @overload()
  def isSimpleType(self) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isSimpleType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#isSimpleType
    """
    #  bool QCborValueConstRef::isSimpleType() const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef12isSimpleTypeEv',
    )

  @overload(QCborSimpleType)
  def isSimpleType(self, st: QCborSimpleType) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::isSimpleType(QCborSimpleType st)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#isSimpleType

    Parameters
    ----------

    st : QCborSimpleType
      Passed on as its number.
    """
    #  bool QCborValueConstRef::isSimpleType(QCborSimpleType st) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef12isSimpleTypeE15QCborSimpleType',
        st.value,
    )

  @overload()
  @overload(QCborSimpleType)
  def toSimpleType(
      self,
      defaultValue: QCborSimpleType = QCborSimpleType.Undefined,
  ) -> QCborSimpleType:
    """
    Calls Qt's 'QCborSimpleType
    QCborValueConstRef::toSimpleType(QCborSimpleType defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#toSimpleType

    Parameters
    ----------

    defaultValue : QCborSimpleType
      Passed on as its number. May be left out, as in Qt: it is then
      QCborSimpleType.Undefined.

    Returns
    -------

    QCborSimpleType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCborSimpleType(number)'
      gives.
    """
    #  QCborSimpleType QCborValueConstRef::toSimpleType(QCborSimpleType
    #      defaultValue) const
    return QCborSimpleType(self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef12toSimpleTypeE15QCborSimpleType',
        defaultValue.value,
    ))

  @overload()
  @overload(QCborValue)
  def taggedValue(
      self,
      defaultValue: Optional[QCborValue] = None,
  ) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborValueConstRef::taggedValue(const QCborValue
    &defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#taggedValue

    Parameters
    ----------

    defaultValue : Optional[QCborValue]
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own. May be left out, as in Qt: a new 'QCborValue()' is then passed on.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborValueConstRef::taggedValue(const QCborValue
    #      &defaultValue) const
    if defaultValue is None:
      defaultValue = QCborValue()
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef11taggedValueERK10QCborValue',
        self._valueOf(defaultValue),
    )
    return QCborValue._cuteOwning(address)

  @overload()
  @overload(int)
  def toInteger(self, defaultValue: int = 0) -> int:
    """
    Calls Qt's 'qint64 QCborValueConstRef::toInteger(qint64 defaultValue)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toInteger

    Parameters
    ----------

    defaultValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  qint64 QCborValueConstRef::toInteger(qint64 defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef9toIntegerEx', defaultValue,
    )

  @overload()
  @overload(bool)
  def toBool(self, defaultValue: bool = False) -> bool:
    """
    Calls Qt's 'bool QCborValueConstRef::toBool(bool defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toBool

    Parameters
    ----------

    defaultValue : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QCborValueConstRef::toBool(bool defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef6toBoolEb', defaultValue,
    )

  @overload()
  @overload(float)
  def toDouble(self, defaultValue: float = 0.0) -> float:
    """
    Calls Qt's 'double QCborValueConstRef::toDouble(double defaultValue)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toDouble

    Parameters
    ----------

    defaultValue : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  double QCborValueConstRef::toDouble(double defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef8toDoubleEd', defaultValue,
    )

  @overload()
  @overload(QByteArray)
  def toByteArray(
      self,
      defaultValue: Optional[QByteArray] = None,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QCborValueConstRef::toByteArray(const QByteArray
    &defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#toByteArray

    Parameters
    ----------

    defaultValue : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCborValueConstRef::toByteArray(const QByteArray
    #      &defaultValue) const
    if defaultValue is None:
      from . import QByteArray
      defaultValue = QByteArray()
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef11toByteArrayERK10QByteArray',
        self._valueOf(defaultValue),
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(str)
  def toString(self, defaultValue: Optional[str] = None) -> str:
    """
    Calls Qt's 'QString QCborValueConstRef::toString(const QString
    &defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toString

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
    #  QString QCborValueConstRef::toString(const QString &defaultValue)
    #      const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef8toStringERK7QString', defaultValue,
    )

  @overload()
  @overload(str)
  def toStringView(self, defaultValue: Optional[str] = None) -> str:
    """
    Calls Qt's 'QAnyStringView
    QCborValueConstRef::toStringView(QAnyStringView defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#toStringView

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
    #  QAnyStringView QCborValueConstRef::toStringView(QAnyStringView
    #      defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef12toStringViewE14QAnyStringView',
        defaultValue,
    )

  @overload()
  @overload(QDateTime)
  def toDateTime(
      self,
      defaultValue: Optional[QDateTime] = None,
  ) -> QDateTime:
    """
    Calls Qt's 'QDateTime QCborValueConstRef::toDateTime(const QDateTime
    &defaultValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toDateTime

    Parameters
    ----------

    defaultValue : Optional[QDateTime]
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own. May be left out, as in Qt: a new 'QDateTime()' is then passed on.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QCborValueConstRef::toDateTime(const QDateTime
    #      &defaultValue) const
    if defaultValue is None:
      from . import QDateTime
      defaultValue = QDateTime()
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef10toDateTimeERK9QDateTime',
        self._valueOf(defaultValue),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload()
  @overload(QUrl)
  def toUrl(self, defaultValue: Optional[QUrl] = None) -> QUrl:
    """
    Calls Qt's 'QUrl QCborValueConstRef::toUrl(const QUrl &defaultValue)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toUrl

    Parameters
    ----------

    defaultValue : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QCborValueConstRef::toUrl(const QUrl &defaultValue) const
    if defaultValue is None:
      from . import QUrl
      defaultValue = QUrl()
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef5toUrlERK4QUrl',
        self._valueOf(defaultValue),
    )
    from . import QUrl
    return QUrl._cuteOwning(address)

  @overload()
  @overload(QRegularExpression)
  def toRegularExpression(
      self,
      defaultValue: Optional[QRegularExpression] = None,
  ) -> QRegularExpression:
    """
    Calls Qt's 'QRegularExpression
    QCborValueConstRef::toRegularExpression(const QRegularExpression
    &defaultValue) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#toRegularExpression

    Parameters
    ----------

    defaultValue : Optional[QRegularExpression]
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own. May be left out, as in Qt: a new 'QRegularExpression()'
      is then passed on.

    Returns
    -------

    QRegularExpression
      A new cute QRegularExpression around the copy Qt gave back. Python owns
      it.
    """
    #  QRegularExpression QCborValueConstRef::toRegularExpression(const
    #      QRegularExpression &defaultValue) const
    if defaultValue is None:
      from . import QRegularExpression
      defaultValue = QRegularExpression()
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef19toRegularExpressionERK18QRegularEx'
        'pression',
        self._valueOf(defaultValue),
    )
    from . import QRegularExpression
    return QRegularExpression._cuteOwning(address)

  @overload()
  @overload(QUuid)
  def toUuid(self, defaultValue: Optional[QUuid] = None) -> QUuid:
    """
    Calls Qt's 'QUuid QCborValueConstRef::toUuid(const QUuid &defaultValue)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toUuid

    Parameters
    ----------

    defaultValue : Optional[QUuid]
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
      May be left out, as in Qt: a new 'QUuid()' is then passed on.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QCborValueConstRef::toUuid(const QUuid &defaultValue) const
    if defaultValue is None:
      from . import QUuid
      defaultValue = QUuid()
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef6toUuidERK5QUuid',
        self._valueOf(defaultValue),
    )
    from . import QUuid
    return QUuid._cuteOwning(address)

  @overload()
  def toArray(self) -> QCborArray:
    """
    Calls Qt's 'QCborArray QCborValueConstRef::toArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toArray

    Returns
    -------

    QCborArray
      A new cute QCborArray around the copy Qt gave back. Python owns it.
    """
    #  QCborArray QCborValueConstRef::toArray() const
    address = self.uglySide.call('ritual_ZNK18QCborValueConstRef7toArrayEv')
    from . import QCborArray
    return QCborArray._cuteOwning(address)

  @overload(QCborArray)
  def toArray(self, a: QCborArray) -> QCborArray:
    """
    Calls Qt's 'QCborArray QCborValueConstRef::toArray(const QCborArray &a)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toArray

    Parameters
    ----------

    a : QCborArray
      Passed on as a value: Qt reads the C++ QCborArray, which stays Python's
      own.

    Returns
    -------

    QCborArray
      A new cute QCborArray around the copy Qt gave back. Python owns it.
    """
    #  QCborArray QCborValueConstRef::toArray(const QCborArray &a) const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef7toArrayERK10QCborArray',
        self._valueOf(a),
    )
    from . import QCborArray
    return QCborArray._cuteOwning(address)

  @overload()
  def toMap(self) -> QCborMap:
    """
    Calls Qt's 'QCborMap QCborValueConstRef::toMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toMap

    Returns
    -------

    QCborMap
      A new cute QCborMap around the copy Qt gave back. Python owns it.
    """
    #  QCborMap QCborValueConstRef::toMap() const
    address = self.uglySide.call('ritual_ZNK18QCborValueConstRef5toMapEv')
    from . import QCborMap
    return QCborMap._cuteOwning(address)

  @overload(QCborMap)
  def toMap(self, m: QCborMap) -> QCborMap:
    """
    Calls Qt's 'QCborMap QCborValueConstRef::toMap(const QCborMap &m) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toMap

    Parameters
    ----------

    m : QCborMap
      Passed on as a value: Qt reads the C++ QCborMap, which stays Python's
      own.

    Returns
    -------

    QCborMap
      A new cute QCborMap around the copy Qt gave back. Python owns it.
    """
    #  QCborMap QCborValueConstRef::toMap(const QCborMap &m) const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef5toMapERK8QCborMap', self._valueOf(m),
    )
    from . import QCborMap
    return QCborMap._cuteOwning(address)

  @overload(QCborValue)
  def compare(self, other: QCborValue) -> int:
    """
    Calls Qt's 'int QCborValueConstRef::compare(const QCborValue &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#compare

    Parameters
    ----------

    other : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  int QCborValueConstRef::compare(const QCborValue &other) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef7compareERK10QCborValue',
        self._valueOf(other),
    )

  def toVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QCborValueConstRef::toVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QCborValueConstRef::toVariant() const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef9toVariantEv',
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  def toJsonValue(self) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QCborValueConstRef::toJsonValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#toJsonValue

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QCborValueConstRef::toJsonValue() const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef11toJsonValueEv',
    )
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  @overload()
  @overload(QCborValue.EncodingOptions)
  def toCbor(
      self,
      opt: QCborValue.EncodingOptions = (
          QCborValue.EncodingOptions.NoTransformation),
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QCborValueConstRef::toCbor(QCborValue::EncodingOptions opt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toCbor

    Parameters
    ----------

    opt : QCborValue.EncodingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QCborValue.EncodingOptions.NoTransformation.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCborValueConstRef::toCbor(QCborValue::EncodingOptions opt)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef6toCborE6QFlagsIN10QCborValue14Encod'
        'ingOptionEE',
        opt.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QCborStreamWriter)
  @overload(QCborStreamWriter, QCborValue.EncodingOptions)
  def toCbor(
      self,
      writer: QCborStreamWriter,
      opt: QCborValue.EncodingOptions = (
          QCborValue.EncodingOptions.NoTransformation),
  ) -> None:
    """
    Calls Qt's 'void QCborValueConstRef::toCbor(QCborStreamWriter &writer,
    QCborValue::EncodingOptions opt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#toCbor

    Parameters
    ----------

    writer : QCborStreamWriter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    opt : QCborValue.EncodingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QCborValue.EncodingOptions.NoTransformation.
    """
    #  void QCborValueConstRef::toCbor(QCborStreamWriter &writer,
    #      QCborValue::EncodingOptions opt) const
    self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef6toCborER17QCborStreamWriter6QFlagsI'
        'N10QCborValue14EncodingOptionEE',
        self._addressOf(writer), opt.value,
    )

  @overload()
  @overload(QCborValue.DiagnosticNotationOptions)
  def toDiagnosticNotation(
      self,
      opt: QCborValue.DiagnosticNotationOptions = (
          QCborValue.DiagnosticNotationOptions.Compact),
  ) -> str:
    """
    Calls Qt's 'QString QCborValueConstRef::toDiagnosticNotation(QCborValue::
    DiagnosticNotationOptions opt) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#toDiagnosticNotation

    Parameters
    ----------

    opt : QCborValue.DiagnosticNotationOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QCborValue.DiagnosticNotationOptions.Compact.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCborValueConstRef::toDiagnosticNotation(QCborValue::
    #      DiagnosticNotationOptions opt) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef20toDiagnosticNotationE6QFlagsIN10QC'
        'borValue24DiagnosticNotationOptionEE',
        opt.value,
    )

  @overload()
  def concrete(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborValueConstRef::concrete() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#concrete

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborValueConstRef::concrete() const
    address = self.uglySide.call('ritual_ZNK18QCborValueConstRef8concreteEv')
    return QCborValue._cuteOwning(address)

  @staticmethod
  @overload(THIS)
  def concrete(that: QCborValueConstRef) -> QCborValue:
    """
    Calls Qt's 'QCborValue QCborValueConstRef::concrete(QCborValueConstRef
    that)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#concrete

    Parameters
    ----------

    that : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QCborValueConstRef::concrete(QCborValueConstRef that)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRef8concreteES_',
        CuteMixin._valueOf(that),
    )
    return QCborValue._cuteOwning(address)

  @overload(THIS)
  def concrete(self, *args: object, **kwargs: object) -> QCborValue:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QCborValueConstRef.concrete(...)',
    which calls Qt's 'static QCborValue
    QCborValueConstRef::concrete(QCborValueConstRef that)'.
    """
    return QCborValueConstRef.concrete(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @i.SET
  def _setI(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QCborValueConstRef::i'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('i', value, int)
    #  writes the data member qsizetype QCborValueConstRef::i
    self._getBareSide().call('ritual_set_18QCborValueConstRef1i', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCborValueConstRef:
    """
    Gives a new QCborValueConstRef made by Qt's copy constructor: a C++
    QCborValueConstRef of its own, which Python owns, holding what this one
    holds.
    """
    return QCborValueConstRef(self)

  def __deepcopy__(self, memo: dict) -> QCborValueConstRef:
    """As '__copy__': C++ copies a QCborValueConstRef whole."""
    return QCborValueConstRef(self)

  @overload(str)
  def __getitem__(self, key: str) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborValueConstRef::operator[](const QString
    &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator[]

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborValueConstRef::operator[](const QString &key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRefixERK7QString', key,
    )
    return QCborValue._cuteOwning(address)

  @overload(QLatin1String)
  def __getitem__(self, key: QLatin1String) -> QCborValue:
    """
    Calls Qt's 'const QCborValue
    QCborValueConstRef::operator[](QLatin1StringView key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator[]

    Parameters
    ----------

    key : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborValueConstRef::operator[](QLatin1StringView key)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK18QCborValueConstRefixE13QLatin1String',
        self._valueOf(key),
    )
    return QCborValue._cuteOwning(address)

  @overload(int)
  def __getitem__(self, key: int) -> QCborValue:
    """
    Calls Qt's 'const QCborValue QCborValueConstRef::operator[](qint64 key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator[]

    Parameters
    ----------

    key : int
      Passed on as it is.

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  const QCborValue QCborValueConstRef::operator[](qint64 key) const
    address = self.uglySide.call('ritual_ZNK18QCborValueConstRefixEx', key)
    return QCborValue._cuteOwning(address)

  def __iter__(self) -> Iterator[Any]:
    """
    Gives the values of the array this one holds, or the keys of the map, as
    a loop over a QCborArray or a QCborMap gives them. Written by hand:
    Python asks '[]' for 0, 1, 2 and on where there is no '__iter__', and Qt
    gives an undefined value for each place past the last, without end.

    Raises
    ------

    TypeError
      It holds no array and no map.
    """
    if self.isArray():
      return iter(self.toArray())
    if self.isMap():
      return iter(self.toMap())
    infoSpec = """This '%s' holds no array and no map, so there is nothing
    to go over."""
    raise TypeError(' '.join((infoSpec % type(self).__name__).split()))

  @overload(THIS)
  def __eq__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborValueConstRef &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator==

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator==(const QCborValueConstRef &lhs, const
    #      QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK18QCborValueConstRefS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __eq__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QCborValueConstRef &lhs, const
    QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator==

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator==(const QCborValueConstRef &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK18QCborValueConstRefRK10QCborValue',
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
  def __ne__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborValueConstRef &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator!=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator!=(const QCborValueConstRef &lhs, const
    #      QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK18QCborValueConstRefS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __ne__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QCborValueConstRef &lhs, const
    QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator!=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator!=(const QCborValueConstRef &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK18QCborValueConstRefRK10QCborValue',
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

  @overload(THIS)
  def __lt__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborValueConstRef &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator<

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator<(const QCborValueConstRef &lhs, const QCborValueConstRef
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK18QCborValueConstRefS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __lt__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator<(const QCborValueConstRef &lhs, const
    QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator<

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator<(const QCborValueConstRef &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK18QCborValueConstRefRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborValueConstRef &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator>

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator>(const QCborValueConstRef &lhs, const QCborValueConstRef
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK18QCborValueConstRefS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __gt__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator>(const QCborValueConstRef &lhs, const
    QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator>

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator>(const QCborValueConstRef &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK18QCborValueConstRefRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborValueConstRef &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator<=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator<=(const QCborValueConstRef &lhs, const
    #      QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK18QCborValueConstRefS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __le__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator<=(const QCborValueConstRef &lhs, const
    QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator<=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator<=(const QCborValueConstRef &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK18QCborValueConstRefRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QCborValueConstRef) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborValueConstRef &lhs, const
    QCborValueConstRef &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator>=

    Parameters
    ----------

    rhs : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  bool operator>=(const QCborValueConstRef &lhs, const
    #      QCborValueConstRef &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK18QCborValueConstRefS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload(QCborValue)
  def __ge__(self, rhs: QCborValue) -> bool:
    """
    Calls Qt's 'bool operator>=(const QCborValueConstRef &lhs, const
    QCborValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#operator>=

    Parameters
    ----------

    rhs : QCborValue
      Passed on as a value: Qt reads the C++ QCborValue, which stays Python's
      own.
    """
    #  bool operator>=(const QCborValueConstRef &lhs, const QCborValue &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK18QCborValueConstRefRK10QCborValue',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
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
  def __init__(self, a0: QCborValueConstRef) -> None:
    """
    Calls Qt's 'QCborValueConstRef::QCborValueConstRef(const
    QCborValueConstRef &a0)' at once, as C++ does: Qt reads what it is handed
    as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#QCborValueConstRef

    Parameters
    ----------

    a0 : QCborValueConstRef
      Passed on as a value: Qt reads the C++ QCborValueConstRef, which stays
      Python's own.
    """
    #  QCborValueConstRef::QCborValueConstRef(const QCborValueConstRef &a0)
    self._noteCreation(QCborValueConstRef, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN18QCborValueConstRefC1ERKS_',
        a0._getBareSide().getAddress(),
    ))
    #  The copy stands where the one copied stands.
    self._standOn(*(a0.__stands_on__ or ()))
    self._getBareSide()

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCborValueConstRef::QCborValueConstRef()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborvalueconstref.html#QCborValueConstRef
    """
    #  QCborValueConstRef::QCborValueConstRef()
    self._noteCreation(QCborValueConstRef, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QCborValueConstRefC1Ev',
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

  @overload()
  @overload(int)
  def tag(self, defaultValue: int = 2 ** 64 - 1) -> int:
    """
    Calls Qt's 'QCborTag QCborValueConstRef::tag(QCborTag defaultValue)
    const'. Written by hand on 2026-12-07: Qt's 'QCborTag' is an enum with
    no names, a tag of CBOR of 64 bits, and is an int here, as in
    'QCborValue.tag'.

    Qt's own words: https://doc.qt.io/qt-6/qcborvalueconstref.html#tag

    Parameters
    ----------

    defaultValue : int
      The tag given back where the value is no tagged value. May be left
      out, as in Qt: it is then Qt's 'QCborTag(-1)', 2 ** 64 - 1.

    Returns
    -------

    int
      The tag, from 0 to 2 ** 64 - 1; compare it with a member of
      'QCborKnownTags' with '==', as in C++.

    Raises
    ------

    TypeError
      'defaultValue' is a bool or a member of an enum.

    OverflowError
      'defaultValue' is out of the range 0 to 2 ** 64 - 1.
    """
    number = QCborValue._cuteTagNumber(
        'QCborValueConstRef::tag', defaultValue)
    #  QCborTag QCborValueConstRef::tag(QCborTag defaultValue) const
    return self.uglySide.call(
        'ritual_ZNK18QCborValueConstRef3tagE8QCborTag', number,
    )
