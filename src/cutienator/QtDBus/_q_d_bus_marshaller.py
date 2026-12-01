"""
QDBusMarshaller binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusargument_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusMarshaller to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QDBusArgumentPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusMarshaller(QDBusArgumentPrivate):
  """
  The cute side of Qt's QDBusMarshaller: a plain Python object standing in
  front of one C++ QDBusMarshaller.

  It is built on the cute 'QDBusArgumentPrivate', as Qt's QDBusMarshaller is
  built on Qt's QDBusArgumentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusMarshaller that has a ritual and that Python
  can call so far, 3 names in all: 'error', 'appendRegisteredType',
  'unregisteredTypeError'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QDBusMarshaller that Python can read are attributes, 6 in all: 'parent',
  'ba', 'errorString', 'closeCode', 'ok', 'skipSignature'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member char QDBusMarshaller::closeCode': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  37 of the 40 functions Qt declares: 33 leans on 'qdbus_resolve_me(char
  const*)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken; 4 forbidden.

  What to expect
  --------------

  - The C++ QDBusMarshaller is created at the first use, not by
    'QDBusMarshaller(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusMarshaller.
  - Each name of Qt's QDBusMarshaller that has no cute function yet,
    '__init__', 'append', 'appendCrossMarshalling', 'appendVariantInternal',
    'beginArray', 'beginCommon', 'beginMap', 'beginMapEntry',
    'beginStructure', 'close', 'currentSignature', 'endArray', 'endCommon',
    'endMap', 'endMapEntry', 'endStructure', 'open', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusMarshaller'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusMarshaller, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  parent = Field()
  ba = Field()
  errorString = Field()
  closeCode = Field()
  ok = Field()
  skipSignature = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.GET
  def _getParent(self) -> Optional[QDBusMarshaller]:
    """
    Reads Qt's data member 'QDBusMarshaller * QDBusMarshaller::parent'.
    """
    #  reads the data member QDBusMarshaller * QDBusMarshaller::parent
    address = self.uglySide.call('ritual_get_15QDBusMarshaller6parent')
    return QDBusMarshaller._cuteAt(address)

  @ba.GET
  def _getBa(self) -> Optional[QByteArray]:
    """
    Reads Qt's data member 'QByteArray * QDBusMarshaller::ba'.
    """
    #  reads the data member QByteArray * QDBusMarshaller::ba
    address = self.uglySide.call('ritual_get_15QDBusMarshaller2ba')
    from ..QtCore import QByteArray
    return QByteArray._cuteAt(address)

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QDBusMarshaller::errorString'.
    """
    #  reads the data member QString QDBusMarshaller::errorString
    return self.uglySide.call('ritual_get_15QDBusMarshaller11errorString')

  @closeCode.GET
  def _getCloseCode(self) -> str:
    """
    Reads Qt's data member 'char QDBusMarshaller::closeCode'.
    """
    #  reads the data member char QDBusMarshaller::closeCode
    letter = self.uglySide.call('ritual_get_15QDBusMarshaller9closeCode')
    return letter.decode('latin-1')

  @ok.GET
  def _getOk(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusMarshaller::ok'.
    """
    #  reads the data member bool QDBusMarshaller::ok
    return self.uglySide.call('ritual_get_15QDBusMarshaller2ok')

  @skipSignature.GET
  def _getSkipSignature(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusMarshaller::skipSignature'.
    """
    #  reads the data member bool QDBusMarshaller::skipSignature
    return self.uglySide.call('ritual_get_15QDBusMarshaller13skipSignature')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.SET
  def _setParent(self, value: QDBusMarshaller) -> None:
    """
    Writes Qt's data member 'QDBusMarshaller * QDBusMarshaller::parent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QDBusMarshaller, NoneType)):
      raise TypeException('parent', value, QDBusMarshaller, NoneType)
    #  writes the data member QDBusMarshaller * QDBusMarshaller::parent
    self.uglySide.call(
        'ritual_set_15QDBusMarshaller6parent', self._addressOf(value),
    )

  @ba.SET
  def _setBa(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray * QDBusMarshaller::ba'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, (QByteArray, NoneType)):
      raise TypeException('ba', value, QByteArray, NoneType)
    #  writes the data member QByteArray * QDBusMarshaller::ba
    self.uglySide.call(
        'ritual_set_15QDBusMarshaller2ba', self._addressOf(value),
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusMarshaller::errorString'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QDBusMarshaller::errorString
    self.uglySide.call('ritual_set_15QDBusMarshaller11errorString', value)

  @ok.SET
  def _setOk(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusMarshaller::ok'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ok', value, bool)
    #  writes the data member bool QDBusMarshaller::ok
    self.uglySide.call('ritual_set_15QDBusMarshaller2ok', value)

  @skipSignature.SET
  def _setSkipSignature(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusMarshaller::skipSignature'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipSignature', value, bool)
    #  writes the data member bool QDBusMarshaller::skipSignature
    self.uglySide.call('ritual_set_15QDBusMarshaller13skipSignature', value)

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
    Qt's
    'QDBusMarshaller::QDBusMarshaller(QDBusConnection::ConnectionCapabilities
    flags)': leans on 'qdbus_resolve_me(char const*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.__init__' has no cute function yet. Qt's "
        "'QDBusMarshaller::QDBusMarshaller(QDBusConnection::ConnectionCapabi"
        "lities flags)': leans on 'qdbus_resolve_me(char const*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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
  def error(self, message: str) -> None:
    """
    Calls Qt's 'void QDBusMarshaller::error(const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusmarshaller.html#error

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusMarshaller::error(const QString &message)
    self.uglySide.call(
        'ritual_ZN15QDBusMarshaller5errorERK7QString', message,
    )

  @overload(QVariant)
  def appendRegisteredType(self, arg: QVariant) -> bool:
    """
    Calls Qt's 'bool QDBusMarshaller::appendRegisteredType(const QVariant
    &arg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmarshaller.html#appendRegisteredType

    Parameters
    ----------

    arg : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QDBusMarshaller::appendRegisteredType(const QVariant &arg)
    return self.uglySide.call(
        'ritual_ZN15QDBusMarshaller20appendRegisteredTypeERK8QVariant',
        self._valueOf(arg),
    )

  @overload(QMetaType)
  def unregisteredTypeError(self, t: QMetaType) -> None:
    """
    Calls Qt's 'void QDBusMarshaller::unregisteredTypeError(QMetaType t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbusmarshaller.html#unregisteredTypeError

    Parameters
    ----------

    t : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QDBusMarshaller::unregisteredTypeError(QMetaType t)
    self.uglySide.call(
        'ritual_ZN15QDBusMarshaller21unregisteredTypeErrorE9QMetaType',
        self._valueOf(t),
    )

  @staticmethod
  def append(*__, **_) -> Never:
    """
    - Qt's 'void QDBusMarshaller::append(uchar arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(bool arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(short arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(ushort arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(int arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(uint arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(qlonglong arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(qulonglong arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(double arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(const QString &arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(const QDBusObjectPath &arg)': leans
      on 'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(const QDBusSignature &arg)': leans
      on 'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(const QDBusUnixFileDescriptor
      &arg)': leans on 'qdbus_resolve_me(char const*)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'void QDBusMarshaller::append(const QStringList &arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'void QDBusMarshaller::append(const QByteArray &arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    - Qt's 'bool QDBusMarshaller::append(const QDBusVariant &arg)': leans on
      'qdbus_resolve_me(char const*)', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.append' has no cute function yet. Qt's 'void "
        "QDBusMarshaller::append(uchar arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(bool arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(short arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(ushort arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(int arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(uint arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(qlonglong arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(qulonglong arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(double arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(const QString &arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(const QDBusObjectPath &arg)': "
        "leans on 'qdbus_resolve_me(char const*)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'void QDBusMarshaller::append(const QDBusSignature "
        "&arg)': leans on 'qdbus_resolve_me(char const*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's 'void QDBusMarshaller::append(const "
        "QDBusUnixFileDescriptor &arg)': leans on 'qdbus_resolve_me(char "
        "const*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's 'void "
        "QDBusMarshaller::append(const QStringList &arg)': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'void QDBusMarshaller::append(const QByteArray &arg)': leans "
        "on 'qdbus_resolve_me(char const*)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'bool QDBusMarshaller::append(const QDBusVariant "
        "&arg)': leans on 'qdbus_resolve_me(char const*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def appendCrossMarshalling(*__, **_) -> Never:
    """
    Qt's 'bool QDBusMarshaller::appendCrossMarshalling(QDBusDemarshaller
    *arg)': leans on 'qdbus_resolve_me(char const*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.appendCrossMarshalling' has no cute function yet. "
        "Qt's 'bool "
        "QDBusMarshaller::appendCrossMarshalling(QDBusDemarshaller *arg)': "
        "leans on 'qdbus_resolve_me(char const*)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def appendVariantInternal(*__, **_) -> Never:
    """
    Qt's 'bool QDBusMarshaller::appendVariantInternal(const QVariant &arg)':
    leans on 'qdbus_resolve_me(char const*)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.appendVariantInternal' has no cute function yet. "
        "Qt's 'bool QDBusMarshaller::appendVariantInternal(const QVariant "
        "&arg)': leans on 'qdbus_resolve_me(char const*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def beginArray(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::beginArray(QMetaType id)': leans
    on 'qdbus_resolve_me(char const*)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.beginArray' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::beginArray(QMetaType id)': "
        "leans on 'qdbus_resolve_me(char const*)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def beginCommon(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::beginCommon(int code, const char
    *signature)': leans on 'qdbus_resolve_me(char const*)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.beginCommon' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::beginCommon(int code, const "
        "char *signature)': leans on 'qdbus_resolve_me(char const*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def beginMap(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::beginMap(QMetaType kid, QMetaType
    vid)': leans on 'qdbus_resolve_me(char const*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.beginMap' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::beginMap(QMetaType kid, "
        "QMetaType vid)': leans on 'qdbus_resolve_me(char const*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def beginMapEntry(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::beginMapEntry()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.beginMapEntry' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::beginMapEntry()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def beginStructure(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::beginStructure()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.beginStructure' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::beginStructure()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def close(*__, **_) -> Never:
    """
    Qt's 'void QDBusMarshaller::close()': leans on 'qdbus_resolve_me(char
    const*)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.close' has no cute function yet. Qt's 'void "
        "QDBusMarshaller::close()': leans on 'qdbus_resolve_me(char "
        "const*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def currentSignature(*__, **_) -> Never:
    """
    Qt's 'QString QDBusMarshaller::currentSignature()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.currentSignature' has no cute function yet. Qt's "
        "'QString QDBusMarshaller::currentSignature()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def endArray(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::endArray()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.endArray' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::endArray()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def endCommon(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::endCommon()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.endCommon' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::endCommon()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def endMap(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::endMap()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.endMap' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::endMap()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def endMapEntry(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::endMapEntry()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.endMapEntry' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::endMapEntry()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def endStructure(*__, **_) -> Never:
    """
    Qt's 'QDBusMarshaller *QDBusMarshaller::endStructure()': leans on
    'qdbus_resolve_me(char const*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.endStructure' has no cute function yet. Qt's "
        "'QDBusMarshaller *QDBusMarshaller::endStructure()': leans on "
        "'qdbus_resolve_me(char const*)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def open(*__, **_) -> Never:
    """
    Qt's 'void QDBusMarshaller::open(QDBusMarshaller &sub, int code, const
    char *signature)': leans on 'qdbus_resolve_me(char const*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QDBusMarshaller.open' has no cute function yet. Qt's 'void "
        "QDBusMarshaller::open(QDBusMarshaller &sub, int code, const char "
        "*signature)': leans on 'qdbus_resolve_me(char const*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
