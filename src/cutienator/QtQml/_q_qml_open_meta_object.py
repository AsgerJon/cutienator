"""
QQmlOpenMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlopenmetaobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlOpenMetaObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
import builtins
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QAbstractDynamicMetaObject, QDynamicMetaObjectData
from ..QtCore import QHash, QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaPropertyBuilder, QObject, QVariant
  from . import QQmlOpenMetaObjectType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMetaPropertyBuilder = WAIT['QMetaPropertyBuilder']
  QObject = WAIT['QObject']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlOpenMetaObject(QAbstractDynamicMetaObject):
  """
  The cute side of Qt's QQmlOpenMetaObject: a plain Python object standing in
  front of one C++ QQmlOpenMetaObject.

  It is built on the cute 'QAbstractDynamicMetaObject', as Qt's
  QQmlOpenMetaObject is built on Qt's QAbstractDynamicMetaObject, and has
  everything that class has.

  C++ hands a QQmlOpenMetaObject around as a copy, so every C++
  QQmlOpenMetaObject behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlOpenMetaObject that has a ritual and that Python
  can call so far, 24 names in all: 'value', 'setValue', 'setValues',
  'valueRef', 'hasValue', 'count', 'name', 'object', 'initialValue',
  'setCached', 'autoCreatesProperties', 'setAutoCreatesProperties', 'type',
  'parent', 'emitPropertyNotification', 'unparent', 'metaCall',
  'createProperty', 'propertyRead', 'propertyWrite', 'propertyWriteValue',
  'propertyWritten', 'propertyCreated', 'checkedSetValue'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlOpenMetaObject that Python can read are attributes, 1 in all: 'd'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlOpenMetaObject::QQmlOpenMetaObject(QObject *a0, const
    QQmlRefPointer<QQmlOpenMetaObjectType> &a1)': names
    'QQmlRefPointer<QQmlOpenMetaObjectType>', which has no cute class yet.
  - Qt's 'QQmlOpenMetaObject::~QQmlOpenMetaObject()': the destructor: Python
    removes its C++ QQmlOpenMetaObject by it, and has no other use for it.
  - Qt's 'writes the data member QQmlOpenMetaObjectPrivate *
    QQmlOpenMetaObject::d': a data member of a type Python has no way to hand
    over yet.

  What to expect
  --------------

  - The C++ QQmlOpenMetaObject is created at the first use, not by
    'QQmlOpenMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlOpenMetaObject back gives a copy the ritual made
    for Python, in a new cute QQmlOpenMetaObject.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlOpenMetaObject'

  #  What C++ makes a QQmlOpenMetaObject of, unasked, where a
  #  QQmlOpenMetaObject is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlOpenMetaObject is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQmlOpenMetaObject Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlOpenMetaObject'

  #  The functions Qt calls itself that QQmlOpenMetaObject is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initialValue': (
          ('_ZN18QQmlOpenMetaObject12initialValueEi',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyRead': (
          ('_ZN18QQmlOpenMetaObject12propertyReadEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyWrite': (
          ('_ZN18QQmlOpenMetaObject13propertyWriteEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyWriteValue': (
          ('_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QVariant'),
           )),
      ),
      'propertyWritten': (
          ('_ZN18QQmlOpenMetaObject15propertyWrittenEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'propertyCreated': (
          ('_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaPropertyBuild'
           'er',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'address', 'QtCore:QMetaPropertyBuilder'),
           )),
      ),
  }

  #  Qt's '~QQmlOpenMetaObject()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlOpenMetaObject behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlOpenMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlOpenMetaObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlOpenMetaObjectPrivate *
    QQmlOpenMetaObject::d'.
    """
    #  reads the data member QQmlOpenMetaObjectPrivate *
    #      QQmlOpenMetaObject::d
    return self.uglySide.call('ritual_get_18QQmlOpenMetaObject1d')

  @overload(QByteArray)
  def value(self, a0: QByteArray) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlOpenMetaObject::value(const QByteArray &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#value

    Parameters
    ----------

    a0 : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlOpenMetaObject::value(const QByteArray &a0) const
    address = self.uglySide.call(
        'ritual_ZNK18QQmlOpenMetaObject5valueERK10QByteArray',
        self._valueOf(a0),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def value(self, a0: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlOpenMetaObject::value(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#value

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlOpenMetaObject::value(int a0) const
    address = self.uglySide.call(
        'ritual_ZNK18QQmlOpenMetaObject5valueEi', a0,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def hasValue(self, id: int) -> bool:
    """
    Calls Qt's 'bool QQmlOpenMetaObject::hasValue(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#hasValue

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  bool QQmlOpenMetaObject::hasValue(int a0) const
    return self.uglySide.call(
        'ritual_ZNK18QQmlOpenMetaObject8hasValueEi', id,
    )

  def count(self) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObject::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#count
    """
    #  int QQmlOpenMetaObject::count() const
    return self.uglySide.call('ritual_ZNK18QQmlOpenMetaObject5countEv')

  @overload(int)
  def name(self, idx: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QQmlOpenMetaObject::name(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#name

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QQmlOpenMetaObject::name(int a0) const
    address = self.uglySide.call(
        'ritual_ZNK18QQmlOpenMetaObject4nameEi', idx,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def object(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlOpenMetaObject::object() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#object

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlOpenMetaObject::object() const
    address = self.uglySide.call('ritual_ZNK18QQmlOpenMetaObject6objectEv')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def autoCreatesProperties(self) -> bool:
    """
    Calls Qt's 'bool QQmlOpenMetaObject::autoCreatesProperties() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#autoCreatesProperties
    """
    #  bool QQmlOpenMetaObject::autoCreatesProperties() const
    return self.uglySide.call(
        'ritual_ZNK18QQmlOpenMetaObject21autoCreatesPropertiesEv',
    )

  def type(self) -> Optional[QQmlOpenMetaObjectType]:
    """
    Calls Qt's 'QQmlOpenMetaObjectType *QQmlOpenMetaObject::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#type

    Returns
    -------

    Optional[QQmlOpenMetaObjectType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlOpenMetaObjectType *QQmlOpenMetaObject::type() const
    address = self.uglySide.call('ritual_ZNK18QQmlOpenMetaObject4typeEv')
    from . import QQmlOpenMetaObjectType
    return QQmlOpenMetaObjectType._cuteAt(address)

  def parent(self) -> Optional[QDynamicMetaObjectData]:
    """
    Calls Qt's 'QDynamicMetaObjectData *QQmlOpenMetaObject::parent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#parent

    Returns
    -------

    Optional[QDynamicMetaObjectData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDynamicMetaObjectData *QQmlOpenMetaObject::parent() const
    address = self.uglySide.call('ritual_ZNK18QQmlOpenMetaObject6parentEv')
    return QDynamicMetaObjectData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, QVariant)
  @overload(QByteArray, QVariant, bool)
  def setValue(
      self,
      name: QByteArray,
      val: QVariant,
      force: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlOpenMetaObject::setValue(const QByteArray &a0, const
    QVariant &a1, bool force)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#setValue

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    val : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQmlOpenMetaObject::setValue(const QByteArray &a0, const QVariant
    #      &a1, bool force)
    return self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject8setValueERK10QByteArrayRK8QVariantb',
        self._valueOf(name), self._valueOf(val), force,
    )

  @overload(int, QVariant)
  def setValue(self, id: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::setValue(int a0, const QVariant
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#setValue

    Parameters
    ----------

    id : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QQmlOpenMetaObject::setValue(int a0, const QVariant &a1)
    self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject8setValueEiRK8QVariant',
        id, self._valueOf(value),
    )

  @overload(QHash[QByteArray, QVariant])
  @overload(QHash[QByteArray, QVariant], bool)
  def setValues(
      self,
      values: QHash[QByteArray, QVariant],
      force: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::setValues(const QHash<QByteArray,
    QVariant> &a0, bool force)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#setValues

    Parameters
    ----------

    values : QHash[QByteArray, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQmlOpenMetaObject::setValues(const QHash<QByteArray, QVariant>
    #      &a0, bool force)
    self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject9setValuesERK5QHashI10QByteArray8QVar'
        'iantEb',
        self._valueOf(values), force,
    )

  @overload(bool)
  def setCached(self, c: bool) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::setCached(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#setCached

    Parameters
    ----------

    c : bool
      Passed on as it is.
    """
    #  void QQmlOpenMetaObject::setCached(bool a0)
    self.uglySide.call('ritual_ZN18QQmlOpenMetaObject9setCachedEb', c)

  @overload(bool)
  def setAutoCreatesProperties(self, autoCreate: bool) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::setAutoCreatesProperties(bool
    autoCreate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#setAutoCreatesProperties

    Parameters
    ----------

    autoCreate : bool
      Passed on as it is.
    """
    #  void QQmlOpenMetaObject::setAutoCreatesProperties(bool autoCreate)
    self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject24setAutoCreatesPropertiesEb',
        autoCreate,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlOpenMetaObject:
    """
    Gives a new QQmlOpenMetaObject made by Qt's copy constructor: a C++
    QQmlOpenMetaObject of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlOpenMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QQmlOpenMetaObject:
    """As '__copy__': C++ copies a QQmlOpenMetaObject whole."""
    return QQmlOpenMetaObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, QMetaObject)
  @overload(QObject, NoneType)
  @overload(NoneType, QMetaObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      obj: Optional[QObject],
      a1: Optional[QMetaObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlOpenMetaObject::QQmlOpenMetaObject(QObject *a0, const QMetaObject
    *a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#QQmlOpenMetaObject

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlOpenMetaObject::QQmlOpenMetaObject(QObject *a0, const QMetaObject
    #      *a1)
    self._noteCreation(QQmlOpenMetaObject, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlOpenMetaObjectC1EP7QObjectPK11QMetaObject',
        self._addressOf(obj, 'QObject'), self._addressOf(a1, 'QMetaObject'),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlOpenMetaObject) -> None:
    """
    Notes what was given, for Qt's
    'QQmlOpenMetaObject::QQmlOpenMetaObject(const QQmlOpenMetaObject
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#QQmlOpenMetaObject

    Parameters
    ----------

    other : QQmlOpenMetaObject
      Passed on as a value: Qt reads the C++ QQmlOpenMetaObject, which stays
      Python's own.
    """
    #  QQmlOpenMetaObject::QQmlOpenMetaObject(const QQmlOpenMetaObject
    #      &other)
    self._noteCreation(QQmlOpenMetaObject, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlOpenMetaObjectC1ERKS_',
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

  @overload(QByteArray)
  def valueRef(self, name: QByteArray) -> Optional[QVariant]:
    """
    Calls Qt's 'QVariant &QQmlOpenMetaObject::valueRef(const QByteArray
    &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#valueRef

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QVariant]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QVariant &QQmlOpenMetaObject::valueRef(const QByteArray &a0)
    address = self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject8valueRefERK10QByteArray',
        self._valueOf(name),
    )
    from ..QtCore import QVariant
    return QVariant._cuteAt(address)

  @overload(int)
  def initialValue(self, a0: int) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlOpenMetaObject::initialValue(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#initialValue

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlOpenMetaObject::initialValue(int a0)
    ritual = 'ritual_ZN18QQmlOpenMetaObject12initialValueEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlOpenMetaObject12initialValueEi'
    address = self.uglySide.call(ritual, a0)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(QByteArray)
  def emitPropertyNotification(self, propertyName: QByteArray) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::emitPropertyNotification(const
    QByteArray &propertyName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#emitPropertyNotification

    Parameters
    ----------

    propertyName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QQmlOpenMetaObject::emitPropertyNotification(const QByteArray
    #      &propertyName)
    self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject24emitPropertyNotificationERK10QByteA'
        'rray',
        self._valueOf(propertyName),
    )

  def unparent(self) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::unparent()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#unparent
    """
    #  void QQmlOpenMetaObject::unparent()
    self.uglySide.call('ritual_ZN18QQmlOpenMetaObject8unparentEv')

  @overload(QObject, QMetaObject.Call, int, builtins.object)
  @overload(NoneType, QMetaObject.Call, int, builtins.object)
  def metaCall(
      self,
      o: Optional[QObject],
      _c: QMetaObject.Call,
      _id: int,
      _a: object,
  ) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObject::metaCall(QObject *o,
    QMetaObject::Call _c, int _id, void **_a)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlopenmetaobject.html#metaCall

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    _c : QMetaObject.Call
      Passed on as its number.

    _id : int
      Passed on as it is.

    _a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QQmlOpenMetaObject::metaCall(QObject *o, QMetaObject::Call _c, int
    #      _id, void **_a)
    _a = self._memoryOf(_a, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN18QQmlOpenMetaObject8metaCallEP7QObjectN11QMetaObject4Cal'
        'lEiPPv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQmlOpenMetaObject8metaCallEP7QObjectN11QMetaObje'
          'ct4CallEiPPv')
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), _c.value, _id, _a[0],
    )

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def createProperty(self, name: Optional[str], a1: Optional[str]) -> int:
    """
    Calls Qt's 'int QQmlOpenMetaObject::createProperty(const char *a0, const
    char *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#createProperty

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    a1 : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QQmlOpenMetaObject::createProperty(const char *a0, const char *a1)
    ritual = 'ritual_ZN18QQmlOpenMetaObject14createPropertyEPKcS1_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlOpenMetaObject14createPropertyEPKcS1_'
    return self.uglySide.call(ritual, self._bytesOf(name), self._bytesOf(a1))

  @overload(int)
  def propertyRead(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::propertyRead(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#propertyRead

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlOpenMetaObject::propertyRead(int a0)
    ritual = 'ritual_ZN18QQmlOpenMetaObject12propertyReadEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlOpenMetaObject12propertyReadEi'
    self.uglySide.call(ritual, a0)

  @overload(int)
  def propertyWrite(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::propertyWrite(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#propertyWrite

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlOpenMetaObject::propertyWrite(int a0)
    ritual = 'ritual_ZN18QQmlOpenMetaObject13propertyWriteEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlOpenMetaObject13propertyWriteEi'
    self.uglySide.call(ritual, a0)

  @overload(int, QVariant)
  def propertyWriteValue(self, a0: int, value: QVariant) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlOpenMetaObject::propertyWriteValue(int a0, const
    QVariant &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#propertyWriteValue

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlOpenMetaObject::propertyWriteValue(int a0, const QVariant
    #      &a1)
    ritual = 'ritual_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVariant'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQmlOpenMetaObject18propertyWriteValueEiRK8QVaria'
          'nt')
    address = self.uglySide.call(ritual, a0, self._valueOf(value))
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(int)
  def propertyWritten(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::propertyWritten(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#propertyWritten

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlOpenMetaObject::propertyWritten(int a0)
    ritual = 'ritual_ZN18QQmlOpenMetaObject15propertyWrittenEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlOpenMetaObject15propertyWrittenEi'
    self.uglySide.call(ritual, a0)

  @overload(int, QMetaPropertyBuilder)
  def propertyCreated(self, a0: int, a1: QMetaPropertyBuilder) -> None:
    """
    Calls Qt's 'void QQmlOpenMetaObject::propertyCreated(int a0,
    QMetaPropertyBuilder &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#propertyCreated

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    a1 : QMetaPropertyBuilder
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QQmlOpenMetaObject::propertyCreated(int a0, QMetaPropertyBuilder
    #      &a1)
    ritual = (
        'ritual_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaPropertyBu'
        'ilder')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QQmlOpenMetaObject15propertyCreatedEiR20QMetaProp'
          'ertyBuilder')
    self.uglySide.call(ritual, a0, self._addressOf(a1))

  @overload(int, QVariant, bool)
  def checkedSetValue(
      self,
      index: int,
      value: QVariant,
      force: bool,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlOpenMetaObject::checkedSetValue(int index, const
    QVariant &value, bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlopenmetaobject.html#checkedSetValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    force : bool
      Passed on as it is.
    """
    #  bool QQmlOpenMetaObject::checkedSetValue(int index, const QVariant
    #      &value, bool force)
    return self.uglySide.call(
        'ritual_ZN18QQmlOpenMetaObject15checkedSetValueEiRK8QVariantb',
        index, self._valueOf(value), force,
    )
