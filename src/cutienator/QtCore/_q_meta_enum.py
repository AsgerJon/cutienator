"""
QMetaEnum binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost, save
#  'fromType', written by hand on 2026-12-06, and 'fromType', written by hand
#  on 2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QByteArray, QMetaObject, QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaEnum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaEnum: a plain Python object standing in front of
  one C++ QMetaEnum.

  C++ hands a QMetaEnum around as a copy, so every C++ QMetaEnum behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaEnum that has a ritual and that Python can call
  so far, 19 names in all: 'name', 'enumName', 'metaType', 'isFlag',
  'isScoped', 'is64Bit', 'keyCount', 'key', 'value', 'value64', 'scope',
  'keyToValue', 'keysToValue', 'keyToValue64', 'keysToValue64', 'valueToKey',
  'valueToKeys', 'enclosingMetaObject', 'isValid'. It can be made from
  Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaEnum::~QMetaEnum()': the destructor: Python removes its C++
    QMetaEnum by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QMetaEnum is created at the first use, not by 'QMetaEnum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaEnum back gives a copy the ritual made for
    Python, in a new cute QMetaEnum.
  - Qt's templates choosing a type at the call, 'fromType', are written by
    hand: the type is an argument, as 'fromType<Qt::AlignmentFlag>()' is
    'fromType(Qt.AlignmentFlag)'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaEnum'

  #  Qt's '~QMetaEnum()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaEnum behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QMetaEnumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::name() const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def enumName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::enumName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#enumName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::enumName() const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum8enumNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaEnum::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaEnum::metaType() const
    address = self.uglySide.call('ritual_ZNK9QMetaEnum8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def isFlag(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::isFlag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#isFlag
    """
    #  bool QMetaEnum::isFlag() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum6isFlagEv')

  def isScoped(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::isScoped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#isScoped
    """
    #  bool QMetaEnum::isScoped() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum8isScopedEv')

  def is64Bit(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::is64Bit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#is64Bit
    """
    #  bool QMetaEnum::is64Bit() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum7is64BitEv')

  def keyCount(self) -> int:
    """
    Calls Qt's 'int QMetaEnum::keyCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keyCount
    """
    #  int QMetaEnum::keyCount() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum8keyCountEv')

  @overload(int)
  def key(self, index: int) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::key(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#key

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::key(int index) const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum3keyEi', index)
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(int)
  def value(self, index: int) -> int:
    """
    Calls Qt's 'int QMetaEnum::value(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QMetaEnum::value(int index) const
    return self.uglySide.call('ritual_ZNK9QMetaEnum5valueEi', index)

  @overload(int)
  def value64(self, index: int) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64> QMetaEnum::value64(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#value64

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QMetaEnum::value64(int index) const
    address = self.uglySide.call('ritual_ZNK9QMetaEnum7value64Ei', index)
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  def scope(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::scope() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#scope

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::scope() const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum5scopeEv')
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(str)
  @overload(NoneType)
  def keyToValue(self, key: Optional[str]) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QMetaEnum::keyToValue(const char *key, bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keyToValue

    Parameters
    ----------

    key : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QMetaEnum::keyToValue(const char *key, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK9QMetaEnum10keyToValueEPKcPb',
        self._bytesOf(key), ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(str)
  @overload(NoneType)
  def keysToValue(self, keys: Optional[str]) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QMetaEnum::keysToValue(const char *keys, bool *ok)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keysToValue

    Parameters
    ----------

    keys : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QMetaEnum::keysToValue(const char *keys, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK9QMetaEnum11keysToValueEPKcPb',
        self._bytesOf(keys), ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(str)
  @overload(NoneType)
  def keyToValue64(self, key: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64> QMetaEnum::keyToValue64(const char
    *key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keyToValue64

    Parameters
    ----------

    key : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QMetaEnum::keyToValue64(const char *key) const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum12keyToValue64EPKc', self._bytesOf(key),
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @overload(str)
  @overload(NoneType)
  def keysToValue64(self, keys: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64> QMetaEnum::keysToValue64(const char
    *keys) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keysToValue64

    Parameters
    ----------

    keys : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QMetaEnum::keysToValue64(const char *keys)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum13keysToValue64EPKc', self._bytesOf(keys),
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @overload(int)
  def valueToKey(self, value: int) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::valueToKey(quint64 value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#valueToKey

    Parameters
    ----------

    value : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::valueToKey(quint64 value) const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum10valueToKeyEy', value)
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(int)
  def valueToKeys(self, value: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaEnum::valueToKeys(quint64 value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#valueToKeys

    Parameters
    ----------

    value : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaEnum::valueToKeys(quint64 value) const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum11valueToKeysEy', value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def enclosingMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaEnum::enclosingMetaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#enclosingMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaEnum::enclosingMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum19enclosingMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#isValid
    """
    #  bool QMetaEnum::isValid() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaEnum:
    """
    Gives a new QMetaEnum made by Qt's copy constructor: a C++ QMetaEnum of
    its own, which Python owns, holding what this one holds.
    """
    return QMetaEnum(self)

  def __deepcopy__(self, memo: dict) -> QMetaEnum:
    """As '__copy__': C++ copies a QMetaEnum whole."""
    return QMetaEnum(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaEnum::QMetaEnum()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#QMetaEnum
    """
    #  QMetaEnum::QMetaEnum()
    self._noteCreation(QMetaEnum, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaEnumC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaEnum) -> None:
    """
    Calls Qt's 'QMetaEnum::QMetaEnum(const QMetaEnum &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#QMetaEnum

    Parameters
    ----------

    other : QMetaEnum
      Passed on as a value: Qt reads the C++ QMetaEnum, which stays Python's
      own.
    """
    #  QMetaEnum::QMetaEnum(const QMetaEnum &other)
    self._noteCreation(QMetaEnum, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaEnumC1ERKS_', self._valueOf(other),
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

  @staticmethod
  @overload(type)
  def fromType(cls: type) -> QMetaEnum:
    """
    Gives what Qt's meta-object system knows of an enum or flags of Qt,
    as Qt's template 'QMetaEnum QMetaEnum::fromType<T>()':
    'fromType<Qt::AlignmentFlag>()' is 'fromType(Qt.AlignmentFlag)'.
    Written by hand: a template is no single function the generator can
    call.

    As in C++, it is found in the meta-object of the class or namespace
    Qt writes the enum in ('QMetaObject.staticMetaObject'), by its name:
    the name of the enum, or for flags also that of their combinations,
    as 'Alignment'. One written in a class of a program built on QObject
    is found in the method list made for that class (the ledger's P210).

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#fromType

    Parameters
    ----------

    cls : type
      The cute enum or flags, as 'Qt.AlignmentFlag' or
      'QLocale.Language', or one of a class of a program, as 'Item.Kind'.

    Returns
    -------

    QMetaEnum
      A new cute QMetaEnum. Python owns it.

    Raises
    ------

    TypeError
      The class is no enum of Qt, or Qt declares it without 'Q_ENUM' or
      'Q_FLAG', so its meta-object does not know it: C++ refuses
      'fromType' of it when compiling. Or it is one of the program that no
      method list holds.
    """
    import sys
    from ..cute import CuteFlags, CuteNum, Signal
    from . import QMetaObject
    if not issubclass(cls, (CuteNum, CuteFlags)):
      raise TypeException('cls', cls, CuteNum, CuteFlags)
    held = Signal.findEnumeratingList(cls)
    if held is not None:
      return QMetaObject._cuteAt(held).enumerator(
          QMetaObject._cuteAt(held).indexOfEnumerator(cls.__name__))
    if CuteMixin._findPartOf(cls) is None:
      infoSpec = """No method list holds '%s': it is written in no class
      of the program built on QObject, or has a member that is no whole
      number of 64 bits."""
      raise TypeError(' '.join((infoSpec % cls.__qualname__).split()))
    owner = sys.modules[cls.__module__]
    if cls.getSpaceName():
      #  An enum of a namespace has a file of its own in the package of
      #  that namespace, which stands for the namespace.
      owner = sys.modules[cls.__module__.rpartition('.')[0]]
    for name in cls.__qualname__.split('.')[:-1]:
      owner = getattr(owner, name)
    metaObject = QMetaObject.staticMetaObject(owner)
    index = metaObject.indexOfEnumerator(cls.__name__)
    if index < 0:
      infoSpec = """The meta-object of '%s' knows no enum '%s': Qt
      declares it without Q_ENUM or Q_FLAG, and C++ refuses 'fromType' of
      it too."""
      info = infoSpec % (metaObject.className(), cls.__name__)
      raise TypeError(' '.join(info.split()))
    return metaObject.enumerator(index)
