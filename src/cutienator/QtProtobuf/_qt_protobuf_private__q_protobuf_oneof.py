"""
QtProtobufPrivate::QProtobufOneof binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobuf/qprotobufoneof.h, Qt 6.12.0. Changes made here are lost, save
#  'isEqual', 'value', '_findOneofType', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class QProtobufOneof(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtProtobufPrivate::QProtobufOneof: a plain Python
  object standing in front of one C++ QtProtobufPrivate::QProtobufOneof.

  C++ hands a QtProtobufPrivate::QProtobufOneof around as a copy, so every
  C++ QtProtobufPrivate::QProtobufOneof behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QtProtobufPrivate::QProtobufOneof that has a ritual
  and that Python can call so far, 11 names in all: 'swap', 'fieldNumber',
  'holdsField', 'ensureMetaType', 'ensureRawValue', '__eq__', '__ne__',
  'setValue', 'rawValue', 'isEqual', 'value'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtProtobufPrivate::QProtobufOneof::~QProtobufOneof()': the
    destructor: Python removes its C++ QtProtobufPrivate::QProtobufOneof by
    it, and has no other use for it.
  - Qt's 'QProtobufOneof &QtProtobufPrivate::QProtobufOneof::operator=(const
    QProtobufOneof &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QtProtobufPrivate::QProtobufOneof::QProtobufOneof(QProtobufOneof
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QProtobufOneof
    &QtProtobufPrivate::QProtobufOneof::operator=(QProtobufOneof &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVariant &QtProtobufPrivate::QProtobufOneof::rawValue()': takes in
    Python what 'const QVariant
    &QtProtobufPrivate::QProtobufOneof::rawValue() const' takes.

  What has no ritual
  ------------------

  7 of the 25 functions Qt declares: 5 a template; 2 the compiler refuses its
  ritual as it would be written here. 2 more templates, 'value' and the
  'isEqual' of a value that is no message, are called by hand on the rituals
  written by hand for them.

  What to expect
  --------------

  - The C++ QtProtobufPrivate::QProtobufOneof is created at the first use,
    not by 'QtProtobufPrivate::QProtobufOneof(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtProtobufPrivate::QProtobufOneof back gives a copy
    the ritual made for Python, in a new cute
    QtProtobufPrivate::QProtobufOneof.
  - Each name of Qt's QtProtobufPrivate::QProtobufOneof that has no cute
    function yet, 'd_func', 'message', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's template choosing a type at the call, 'value', is written by hand:
    the type is an argument, as 'value<QString>()' is 'value(str)', and it
    has to be the type the oneof holds, or 'TypeError' is raised.
  - Qt's template taking its type from an argument, 'isEqual', is written by
    hand: the type is that of the value given, as 'isEqual(5, 3)' asks for
    C++'s 'int' and 'isEqual(quint32(5), 3)' for protobuf's 'uint32'. A
    type Qt's template refuses, a message among them, is refused with
    'TypeError', and an int that C++'s 'int' does not hold with
    'OverflowError'. Neither reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMetaType, QMetaType)
  def ensureMetaType(lhs: QMetaType, rhs: QMetaType) -> None:
    """
    Calls Qt's 'void
    QtProtobufPrivate::QProtobufOneof::ensureMetaType(QMetaType lhs,
    QMetaType rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html

    Parameters
    ----------

    lhs : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    rhs : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QtProtobufPrivate::QProtobufOneof::ensureMetaType(QMetaType lhs,
    #      QMetaType rhs)
    Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivate14QProtobufOneof14ensureMetaTypeE9QMet'
        'aTypeS1_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtProtobufPrivate::QProtobufOneof'

  #  Qt's '~QtProtobufPrivate::QProtobufOneof()'. Naming it makes this a
  #  value class: Python owns every C++ QtProtobufPrivate::QProtobufOneof
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN17QtProtobufPrivate14QProtobufOneofD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def fieldNumber(self) -> int:
    """
    Calls Qt's 'int QtProtobufPrivate::QProtobufOneof::fieldNumber() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#fieldNumber
    """
    #  int QtProtobufPrivate::QProtobufOneof::fieldNumber() const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate14QProtobufOneof11fieldNumberEv',
    )

  @overload(int)
  def holdsField(self, fieldNumber: int) -> bool:
    """
    Calls Qt's 'bool QtProtobufPrivate::QProtobufOneof::holdsField(int
    fieldNumber) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#holdsField

    Parameters
    ----------

    fieldNumber : int
      Passed on as it is.
    """
    #  bool QtProtobufPrivate::QProtobufOneof::holdsField(int fieldNumber)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate14QProtobufOneof10holdsFieldEi',
        fieldNumber,
    )

  def rawValue(self) -> QVariant:
    """
    Calls Qt's 'const QVariant &QtProtobufPrivate::QProtobufOneof::rawValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#rawValue

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  const QVariant &QtProtobufPrivate::QProtobufOneof::rawValue() const
    address = self.uglySide.call(
        'ritual_ZNK17QtProtobufPrivate14QProtobufOneof8rawValueEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant, int)
  def setValue(self, value: QVariant, fieldNumber: int) -> None:
    """
    Calls Qt's 'void QtProtobufPrivate::QProtobufOneof::setValue(const
    QVariant &value, int fieldNumber)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#setValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    fieldNumber : int
      Passed on as it is.
    """
    #  void QtProtobufPrivate::QProtobufOneof::setValue(const QVariant
    #      &value, int fieldNumber)
    self.uglySide.call(
        'ritual_ZN17QtProtobufPrivate14QProtobufOneof8setValueERK8QVarianti',
        self._valueOf(value), fieldNumber,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QProtobufOneof:
    """
    Gives a new QtProtobufPrivate::QProtobufOneof made by Qt's copy
    constructor: a C++ QtProtobufPrivate::QProtobufOneof of its own, which
    Python owns, holding what this one holds.
    """
    return QProtobufOneof(self)

  def __deepcopy__(self, memo: dict) -> QProtobufOneof:
    """As '__copy__': C++ copies a QtProtobufPrivate::QProtobufOneof whole."""
    return QProtobufOneof(self)

  @overload(THIS)
  def __eq__(self, rhs: QProtobufOneof) -> bool:
    """
    Calls Qt's 'bool operator==(const QProtobufOneof &lhs, const
    QProtobufOneof &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#operator==

    Parameters
    ----------

    rhs : QProtobufOneof
      Passed on as a value: Qt reads the C++
      QtProtobufPrivate::QProtobufOneof, which stays Python's own.
    """
    #  bool operator==(const QProtobufOneof &lhs, const QProtobufOneof &rhs)
    return Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivateeqERKNS_14QProtobufOneofES2_',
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
  def __ne__(self, rhs: QProtobufOneof) -> bool:
    """
    Calls Qt's 'bool operator!=(const QProtobufOneof &lhs, const
    QProtobufOneof &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#operator!=

    Parameters
    ----------

    rhs : QProtobufOneof
      Passed on as a value: Qt reads the C++
      QtProtobufPrivate::QProtobufOneof, which stays Python's own.
    """
    #  bool operator!=(const QProtobufOneof &lhs, const QProtobufOneof &rhs)
    return Rituals.callFrom(
        'QtProtobuf',
        'ritual_ZN17QtProtobufPrivateneERKNS_14QProtobufOneofES2_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobufPrivate::QProtobufOneof::QProtobufOneof()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html
    """
    #  QtProtobufPrivate::QProtobufOneof::QProtobufOneof()
    self._noteCreation(QProtobufOneof, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN17QtProtobufPrivate14QProtobufOneofC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QProtobufOneof) -> None:
    """
    Notes what was given, for Qt's
    'QtProtobufPrivate::QProtobufOneof::QProtobufOneof(const QProtobufOneof
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html

    Parameters
    ----------

    other : QProtobufOneof
      Passed on as a value: Qt reads the C++
      QtProtobufPrivate::QProtobufOneof, which stays Python's own.
    """
    #  QtProtobufPrivate::QProtobufOneof::QProtobufOneof(const QProtobufOneof
    #      &other)
    self._noteCreation(QProtobufOneof, lambda: Rituals.callFrom(
        'QtProtobuf', 'ritual_ZN17QtProtobufPrivate14QProtobufOneofC1ERKS0_',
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

  @overload(THIS)
  def swap(self, other: QProtobufOneof) -> None:
    """
    Calls Qt's 'void QtProtobufPrivate::QProtobufOneof::swap(QProtobufOneof
    &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#swap

    Parameters
    ----------

    other : QProtobufOneof
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtProtobufPrivate::QProtobufOneof::swap(QProtobufOneof &other)
    self.uglySide.call(
        'ritual_ZN17QtProtobufPrivate14QProtobufOneof4swapERS0_',
        self._addressOf(other),
    )

  @overload(QMetaType)
  def ensureRawValue(self, metaType: QMetaType) -> None:
    """
    Calls Qt's 'void
    QtProtobufPrivate::QProtobufOneof::ensureRawValue(QMetaType metaType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html

    Parameters
    ----------

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QtProtobufPrivate::QProtobufOneof::ensureRawValue(QMetaType
    #      metaType)
    self.uglySide.call(
        'ritual_ZN17QtProtobufPrivate14QProtobufOneof14ensureRawValueE9QMet'
        'aType',
        self._valueOf(metaType),
    )

  @staticmethod
  def d_func(*__, **_) -> Never:
    """
    - Qt's 'QProtobufOneofPrivate
      *QtProtobufPrivate::QProtobufOneof::d_func()': the compiler refuses its
      ritual as it would be written here: unknown type name
      'QProtobufOneofPrivate'; did you mean
      'QtProtobufPrivate::QProtobufOneofPrivate'?.
    - Qt's 'const QProtobufOneofPrivate
      *QtProtobufPrivate::QProtobufOneof::d_func() const': the compiler
      refuses its ritual as it would be written here: unknown type name
      'QProtobufOneofPrivate'; did you mean
      'QtProtobufPrivate::QProtobufOneofPrivate'?.
    """
    raise NotImplementedError(
        "'QtProtobufPrivate.QProtobufOneof.d_func' has no cute function "
        "yet. Qt's 'QProtobufOneofPrivate "
        "*QtProtobufPrivate::QProtobufOneof::d_func()': the compiler "
        "refuses its ritual as it would be written here: unknown type name "
        "'QProtobufOneofPrivate'; did you mean "
        "'QtProtobufPrivate::QProtobufOneofPrivate'?. Qt's 'const "
        "QProtobufOneofPrivate *QtProtobufPrivate::QProtobufOneof::d_func() "
        "const': the compiler refuses its ritual as it would be written "
        "here: unknown type name 'QProtobufOneofPrivate'; did you mean "
        "'QtProtobufPrivate::QProtobufOneofPrivate'?.")

  @overload(object, int)
  def isEqual(self, otherValue: object, fieldNumber: int) -> bool:
    """
    Says whether the oneof holds, for the field 'fieldNumber', a value of
    the type of 'otherValue' that is equal to it, as Qt's template 'bool
    QtProtobufPrivate::QProtobufOneof::isEqual<T>(const T &otherValue, int
    fieldNumber) const' for a value that is no message. Written by hand:
    the type is that of the value given, as C++ takes it from the argument.
    A bool, an int, a float, a str, bytes and a QByteArray go by the rituals
    of the template for 'bool', 'int', 'double', 'QString' and 'QByteArray';
    for a sized number and an enum, Python runs Qt's own three lines: the
    number of the field, the type the oneof holds, then 'value'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#isEqual

    Parameters
    ----------

    otherValue : object
      The value, whose type says which type of C++ is meant; see 'value'.
      An int is C++'s 'int'. It is taken as it is given: the signature
      takes any object, so worktoy converts nothing on the way in.

    fieldNumber : int
      The number of the field.

    Returns
    -------

    bool
      False as well where the oneof holds a value of another type, as in
      C++: the int 5 is not equal to a 'quint32(5)' the oneof holds.

    Raises
    ------

    TypeError
      The type of 'otherValue' is one Qt's template refuses or Python
      cannot name; see 'value'. A message is among them: Qt's second
      template of this name takes a class of protobuf messages that
      'qtprotobufgen' wrote, and cutienator has no cute class of one.

    OverflowError
      'otherValue' is an int that C++'s 'int' does not hold (give a
      'qint64' for protobuf's 'sint64'), or 'fieldNumber' is one.
    """
    cls = type(otherValue)
    whole = (otherValue, fieldNumber) if cls is int else (fieldNumber,)
    for number in whole:
      if not -2 ** 31 <= number <= 2 ** 31 - 1:
        infoSpec = """Qt's 'QProtobufOneof::isEqual' takes C++'s 'int',
        which does not hold %d."""
        raise OverflowError(' '.join((infoSpec % number).split()))
    if cls is bytes:
      from ..QtCore import QByteArray
      otherValue = QByteArray(otherValue)
      cls = QByteArray
    if cls is bool:
      #  bool QtProtobufPrivate::QProtobufOneof::isEqual<bool>(const bool
      #      &otherValue, int fieldNumber) const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof7isEqualIbLb1EEEbRK'
          'T_i',
          otherValue, fieldNumber)
    if cls is int:
      #  bool QtProtobufPrivate::QProtobufOneof::isEqual<int>(const int
      #      &otherValue, int fieldNumber) const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof7isEqualIiLb1EEEbRK'
          'T_i',
          otherValue, fieldNumber)
    if cls is float:
      #  bool QtProtobufPrivate::QProtobufOneof::isEqual<double>(const
      #      double &otherValue, int fieldNumber) const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof7isEqualIdLb1EEEbRK'
          'T_i',
          otherValue, fieldNumber)
    if cls is str:
      #  bool QtProtobufPrivate::QProtobufOneof::isEqual<QString>(const
      #      QString &otherValue, int fieldNumber) const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof7isEqualI7QStringLb'
          '1EEEbRKT_i',
          otherValue, fieldNumber)
    if vars(cls).get('__qt_class__', None) == 'QByteArray':
      #  bool QtProtobufPrivate::QProtobufOneof::isEqual<QByteArray>(const
      #      QByteArray &otherValue, int fieldNumber) const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof7isEqualI10QByteArr'
          'ayLb1EEEbRKT_i',
          self._valueOf(otherValue), fieldNumber)
    #  Qt's own lines, for a type no ritual of the template was written
    #  for: the field, the type the oneof holds, and then the value.
    wanted = QProtobufOneof._findOneofType('isEqual', cls)
    if self.fieldNumber() != fieldNumber:
      return False
    if self.rawValue().typeId() != wanted:
      return False
    return bool(self.value(cls) == otherValue)

  @staticmethod
  def message(*__, **_) -> Never:
    """
    Qt's 'QtProtobufPrivate::QProtobufOneof::message': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QtProtobufPrivate.QProtobufOneof.message' has no cute function "
        "yet. Qt's 'QtProtobufPrivate::QProtobufOneof::message': a "
        "template: a pattern and no single function.")

  @staticmethod
  def _findOneofType(taker: str, cls: object) -> int:
    """Gives the number of the QMetaType of the type of C++ that a class
    of Python names where a oneof holds a value, for the function named
    'taker'; see 'value' for the classes. Written by hand: what Qt's
    templates refuse while C++ compiles ('if_oneof_value_type') is refused
    here, and so is what Python has no name for. The type of a sized
    number is asked of the ritual 'ritual_cute_oneof_number_type', as
    protobuf's whole numbers of 64 bits are another type of C++ on Linux
    than on macOS and Windows.

    Raises
    ------

    TypeError
      'cls' names no type a oneof holds a value of.
    """
    from ..cute import CuteFlags, CuteNum, CuteNumber
    from ..QtCore import QMetaType
    if cls in (bool, int, float, str, bytes):
      return QMetaType.fromType(cls).id()
    if isinstance(cls, type) and issubclass(cls, CuteNumber):
      if cls.__most__ is not None:
        found = Rituals.callFrom(
            'QtProtobuf', 'ritual_cute_oneof_number_type',
            (cls.__most__ - cls.__least__).bit_length(), cls.__least__ < 0)
        if found:
          return found
    elif isinstance(cls, type) and issubclass(cls, (CuteNum, CuteFlags)):
      #  Any enum, for Qt's template; Python finds the type of one that
      #  Qt's meta-objects know, and 'fromType' refuses another. Where
      #  they know the flags in the place of the enum, as 'QFlags<Qt::
      #  AlignmentFlag>', it is no enum for C++, and refused below.
      found = QMetaType.fromType(cls)
      if not (found.name() or '').startswith('QFlags<'):
        return found.id()
    elif isinstance(cls, type) and vars(cls).get(
        '__qt_class__', None) == 'QByteArray':
      return QMetaType.fromType(cls).id()
    infoSpec = """Qt's 'QProtobufOneof::%s' takes a value of a type of
    protobuf that is no message: a bool, an int, a float, a str, bytes or
    a QByteArray, a 'qint32', 'quint32', 'qint64' or 'quint64' of
    'cutienator.cute', or an enum of Qt, not its flags; not a '%s'."""
    name = getattr(cls, '__name__', None) or type(cls).__name__
    raise TypeError(' '.join((infoSpec % (taker, name)).split()))

  @overload(type)
  def value(self, cls: type) -> object:
    """
    Gives the value the oneof holds, as Qt's template 'T
    QtProtobufPrivate::QProtobufOneof::value<T>() const':
    'value<QString>()' is 'value(str)'. Written by hand: a template is no
    single function ClassGenerator can call. bool, int, float, str and bytes
    go by the rituals of the template for 'bool', 'int', 'double',
    'QString' and 'QByteArray'; a sized number is read where the QVariant
    of the oneof keeps it; an enum and a QByteArray come by
    'rawValue().value(cls)', which is what Qt's template runs.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprotobufprivate-qprotobufoneof.html#value

    Parameters
    ----------

    cls : type
      The type of the value, which has to be the very type the oneof
      holds:

      - bool, float (C++'s 'double'), str (a QString), bytes or the cute
        QByteArray;
      - int, for C++'s 'int', which is protobuf's 'sint32';
      - 'qint32', 'quint32', 'qint64' or 'quint64' of 'cutienator.cute',
        for protobuf's 'sint32', 'uint32', 'sint64' and 'uint64';
      - an enum of Qt that Qt's meta-objects know by itself (Q_ENUM).

      Python has no name yet for the other types Qt's template takes, so
      a oneof holding one cannot be asked for it: protobuf's 'int32',
      'int64', 'fixed32', 'fixed64', 'sfixed32' and 'sfixed64'
      ('QtProtobuf::int32' and so on, classes of their own in C++), C++'s
      'float', an enum Qt declares without Q_ENUM or whose flags alone
      its meta-objects know, and a class of messages without
      'Q_PROTOBUF_OBJECT'.

    Returns
    -------

    object
      The value, of 'cls'.

    Raises
    ------

    TypeError
      'cls' is a type Qt's template refuses or Python cannot name, or the
      oneof holds a value of another type, or nothing. Qt asks for the
      type the oneof holds and checks it only where it is built for
      debugging (elsewhere it converts, or gives an empty value); Python
      checks it at every call.
    """
    import ctypes
    from ..cute import CuteNumber
    wanted = QProtobufOneof._findOneofType('value', cls)
    box = self.rawValue()
    if not box.typeId():
      infoSpec = """The oneof holds nothing, so there is no '%s' to
      give."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if box.typeId() != wanted:
      from ..QtCore import QMetaType
      #  The type of C++ that 'cls' names, as 'double' for float: the two
      #  may have one name, as C++'s 'float' and Python's float.
      asked = QMetaType(wanted).name() or cls.__name__
      infoSpec = """Qt's 'QProtobufOneof::value' gives the value as the
      type the oneof holds, which is '%s', not as '%s', the type of C++
      that '%s' names."""
      info = infoSpec % (box.typeName(), asked, cls.__name__)
      raise TypeError(' '.join(info.split()))
    if cls is bool:
      #  bool QtProtobufPrivate::QProtobufOneof::value<bool>() const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof5valueIbLb1EEET_v')
    if cls is int:
      #  int QtProtobufPrivate::QProtobufOneof::value<int>() const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof5valueIiLb1EEET_v')
    if cls is float:
      #  double QtProtobufPrivate::QProtobufOneof::value<double>() const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof5valueIdLb1EEET_v')
    if cls is str:
      #  QString QtProtobufPrivate::QProtobufOneof::value<QString>() const
      return self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof5valueI7QStringLb1E'
          'EET_v')
    if cls is bytes:
      from ..QtCore import QByteArray
      #  QByteArray QtProtobufPrivate::QProtobufOneof::value<QByteArray>()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK17QtProtobufPrivate14QProtobufOneof5valueI10QByteArray'
          'Lb1EEET_v')
      return bytes(QByteArray._cuteOwning(address))
    if issubclass(cls, CuteNumber):
      #  The number as C keeps it, of the width and the sign of 'cls',
      #  read where the copy of the oneof's QVariant holds it.
      places = {
          2 ** 31 - 1: ctypes.c_int32, 2 ** 32 - 1: ctypes.c_uint32,
          2 ** 63 - 1: ctypes.c_int64, 2 ** 64 - 1: ctypes.c_uint64,
      }
      place = places[cls.__most__].from_address(box.constData())
      return cls(place.value)
    return box.value(cls)
