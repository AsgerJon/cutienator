"""
QSystemSemaphore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsystemsemaphore.h, Qt 6.12.0. Changes made here are lost, save
#  'legacyNativeKey', written by hand on 2026-12-17, and 'setNativeKey',
#  written by hand on 2026-12-26 (the ledger's P373), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QNativeIpcKey

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSystemSemaphore(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSystemSemaphore: a plain Python object standing in
  front of one C++ QSystemSemaphore.

  Nothing of Qt takes a QSystemSemaphore over once a program made it, so the
  C++ QSystemSemaphore behind a cute one a program made is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes, and its destructor runs then, as it does in C++ at the end of
  a block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QSystemSemaphore that has a ritual and that Python
  can call so far, 12 names in all: 'tr', 'setNativeKey', 'nativeIpcKey',
  'setKey', 'key', 'acquire', 'release', 'error', 'errorString',
  'isKeyTypeSupported', 'platformSafeKey', 'legacyNativeKey'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSystemSemaphore::~QSystemSemaphore()': the destructor: Python
    removes its C++ QSystemSemaphore by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 21 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSystemSemaphore is created by 'QSystemSemaphore(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QSystemSemaphore a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
  """

  #  The enums Qt writes inside QSystemSemaphore, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AccessMode(CuteNum):
    """
    The enum 'QSystemSemaphore::AccessMode' of Qt, with the 2 names Qt gives
    in it.
    """

    Open = Kee[int](0)
    Create = Kee[int](1)

  class SystemSemaphoreError(CuteNum):
    """
    The enum 'QSystemSemaphore::SystemSemaphoreError' of Qt, with the 7 names
    Qt gives in it.
    """

    NoError = Kee[int](0)
    PermissionDenied = Kee[int](1)
    KeyError = Kee[int](2)
    AlreadyExists = Kee[int](3)
    NotFound = Kee[int](4)
    OutOfResources = Kee[int](5)
    UnknownError = Kee[int](6)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QSystemSemaphore::tr(const char *sourceText, const
    char *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSystemSemaphore::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN16QSystemSemaphore2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  @staticmethod
  @overload(QNativeIpcKey.Type)
  def isKeyTypeSupported(type: QNativeIpcKey.Type) -> bool:
    """
    Calls Qt's 'bool QSystemSemaphore::isKeyTypeSupported(QNativeIpcKey::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphore.html#isKeyTypeSupported

    Parameters
    ----------

    type : QNativeIpcKey.Type
      Passed on as its number.
    """
    #  bool QSystemSemaphore::isKeyTypeSupported(QNativeIpcKey::Type type)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSystemSemaphore18isKeyTypeSupportedEN13QNativeIpcKey4T'
        'ypeE',
        type.value,
    )

  @staticmethod
  @overload(str)
  @overload(str, QNativeIpcKey.Type)
  def platformSafeKey(
      key: str,
      type: QNativeIpcKey.Type = QNativeIpcKey.Type(256),
  ) -> QNativeIpcKey:
    """
    Calls Qt's 'QNativeIpcKey QSystemSemaphore::platformSafeKey(const QString
    &key, QNativeIpcKey::Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphore.html#platformSafeKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    type : QNativeIpcKey.Type
      Passed on as its number. May be left out, as in Qt: it is then
      QNativeIpcKey.Type(256).

    Returns
    -------

    QNativeIpcKey
      A new cute QNativeIpcKey around the copy Qt gave back. Python owns it.
    """
    #  QNativeIpcKey QSystemSemaphore::platformSafeKey(const QString &key,
    #      QNativeIpcKey::Type type)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSystemSemaphore15platformSafeKeyERK7QStringN13QNativeI'
        'pcKey4TypeE',
        key, type.value,
    )
    return QNativeIpcKey._cuteOwning(address)

  @staticmethod
  @overload(str)
  @overload(str, QNativeIpcKey.Type)
  def legacyNativeKey(
      key: str,
      type: Optional[QNativeIpcKey.Type] = None,
  ) -> QNativeIpcKey:
    """
    Calls Qt's 'QNativeIpcKey QSystemSemaphore::legacyNativeKey(const QString
    &key, QNativeIpcKey::Type type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphore.html#legacyNativeKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    type : Optional[QNativeIpcKey.Type]
      Passed on as its number. May be left out, as in Qt: it is then the one
      'QNativeIpcKey.legacyDefaultTypeForOs' gives.

    Returns
    -------

    QNativeIpcKey
      A new cute QNativeIpcKey around the copy Qt gave back. Python owns it.
    """
    #  QNativeIpcKey QSystemSemaphore::legacyNativeKey(const QString &key,
    #      QNativeIpcKey::Type type)
    if type is None:
      type = QNativeIpcKey.legacyDefaultTypeForOs()
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSystemSemaphore15legacyNativeKeyERK7QStringN13QNativeI'
        'pcKey4TypeE',
        key, type.value,
    )
    return QNativeIpcKey._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSystemSemaphore'

  #  What C++ makes a QSystemSemaphore of, unasked, where a QSystemSemaphore
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSystemSemaphore is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QNativeIpcKey', 'str',)

  #  Qt's '~QSystemSemaphore()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QSystemSemaphore behind a cute
  #  one a program made, and removes it by this ritual when the cute object
  #  goes.
  __delete_ritual__ = 'ritual_ZN16QSystemSemaphoreD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nativeIpcKey(self) -> QNativeIpcKey:
    """
    Calls Qt's 'QNativeIpcKey QSystemSemaphore::nativeIpcKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#nativeIpcKey

    Returns
    -------

    QNativeIpcKey
      A new cute QNativeIpcKey around the copy Qt gave back. Python owns it.
    """
    #  QNativeIpcKey QSystemSemaphore::nativeIpcKey() const
    address = self.uglySide.call(
        'ritual_ZNK16QSystemSemaphore12nativeIpcKeyEv',
    )
    return QNativeIpcKey._cuteOwning(address)

  def key(self) -> str:
    """
    Calls Qt's 'QString QSystemSemaphore::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSystemSemaphore::key() const
    return self.uglySide.call('ritual_ZNK16QSystemSemaphore3keyEv')

  def error(self) -> SystemSemaphoreError:
    """
    Calls Qt's 'SystemSemaphoreError QSystemSemaphore::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#error

    Returns
    -------

    SystemSemaphoreError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'SystemSemaphoreError(number)' gives.
    """
    #  SystemSemaphoreError QSystemSemaphore::error() const
    return QSystemSemaphore.SystemSemaphoreError(self.uglySide.call(
        'ritual_ZNK16QSystemSemaphore5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QSystemSemaphore::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSystemSemaphore::errorString() const
    return self.uglySide.call('ritual_ZNK16QSystemSemaphore11errorStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QNativeIpcKey)
  @overload(QNativeIpcKey, int)
  @overload(QNativeIpcKey, int, AccessMode)
  def setNativeKey(
      self,
      key: QNativeIpcKey,
      initialValue: int = 0,
      mode: AccessMode = AccessMode.Open,
  ) -> None:
    """
    Calls Qt's 'void QSystemSemaphore::setNativeKey(const QNativeIpcKey &key,
    int initialValue, AccessMode a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#setNativeKey

    Parameters
    ----------

    key : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.

    initialValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    mode : AccessMode
      Passed on as its number. May be left out, as in Qt: it is then
      AccessMode.Open.
    """
    #  void QSystemSemaphore::setNativeKey(const QNativeIpcKey &key, int
    #      initialValue, AccessMode a2)
    self.uglySide.call(
        'ritual_ZN16QSystemSemaphore12setNativeKeyERK13QNativeIpcKeyiNS_10A'
        'ccessModeE',
        self._valueOf(key), initialValue, mode.value,
    )

  @overload(str)
  @overload(str, int)
  @overload(str, int, AccessMode)
  @overload(str, int, AccessMode, QNativeIpcKey.Type)
  def setNativeKey(
      self,
      key: str,
      initialValue: int = 0,
      mode: AccessMode = AccessMode.Open,
      type: Optional[QNativeIpcKey.Type] = None,
  ) -> None:
    """
    Calls Qt's 'void QSystemSemaphore::setNativeKey(const QString &key, int
    initialValue, AccessMode mode, QNativeIpcKey::Type type)'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#setNativeKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    initialValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    mode : AccessMode
      Passed on as its number. May be left out, as in Qt: it is then
      AccessMode.Open.

    type : Optional[QNativeIpcKey.Type]
      Passed on as its number. May be left out, as in Qt: it is then the one
      'QNativeIpcKey.legacyDefaultTypeForOs' gives.
    """
    #  void QSystemSemaphore::setNativeKey(const QString &key, int
    #      initialValue, AccessMode mode, QNativeIpcKey::Type type)
    if type is None:
      type = QNativeIpcKey.legacyDefaultTypeForOs()
    self.uglySide.call(
        'ritual_ZN16QSystemSemaphore12setNativeKeyERK7QStringiNS_10AccessMo'
        'deEN13QNativeIpcKey4TypeE',
        key, initialValue, mode.value, type.value,
    )

  @overload(str)
  @overload(str, int)
  @overload(str, int, AccessMode)
  def setKey(
      self,
      key: str,
      initialValue: int = 0,
      mode: AccessMode = AccessMode.Open,
  ) -> None:
    """
    Calls Qt's 'void QSystemSemaphore::setKey(const QString &key, int
    initialValue, AccessMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#setKey

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    initialValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    mode : AccessMode
      Passed on as its number. May be left out, as in Qt: it is then
      AccessMode.Open.
    """
    #  void QSystemSemaphore::setKey(const QString &key, int initialValue,
    #      AccessMode mode)
    self.uglySide.call(
        'ritual_ZN16QSystemSemaphore6setKeyERK7QStringiNS_10AccessModeE',
        key, initialValue, mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QNativeIpcKey)
  @overload(QNativeIpcKey, int)
  @overload(QNativeIpcKey, int, AccessMode)
  def __init__(
      self,
      key: QNativeIpcKey,
      initialValue: int = 0,
      mode: AccessMode = AccessMode.Open,
  ) -> None:
    """
    Calls Qt's 'QSystemSemaphore::QSystemSemaphore(const QNativeIpcKey &key,
    int initialValue, AccessMode a2)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphore.html#QSystemSemaphore

    Parameters
    ----------

    key : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.

    initialValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    mode : AccessMode
      Passed on as its number. May be left out, as in Qt: it is then
      AccessMode.Open.
    """
    #  QSystemSemaphore::QSystemSemaphore(const QNativeIpcKey &key, int
    #      initialValue, AccessMode a2)
    self._noteCreation(QSystemSemaphore, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSystemSemaphoreC1ERK13QNativeIpcKeyiNS_10AccessModeE',
        self._valueOf(key), initialValue, mode.value,
    ))
    self._getUglySide()

  @overload(str)
  @overload(str, int)
  @overload(str, int, AccessMode)
  def __init__(
      self,
      key: str,
      initialValue: int = 0,
      mode: AccessMode = AccessMode.Open,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSystemSemaphore::QSystemSemaphore(const
    QString &key, int initialValue, AccessMode mode)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsystemsemaphore.html#QSystemSemaphore

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    initialValue : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    mode : AccessMode
      Passed on as its number. May be left out, as in Qt: it is then
      AccessMode.Open.
    """
    #  QSystemSemaphore::QSystemSemaphore(const QString &key, int
    #      initialValue, AccessMode mode)
    self._noteCreation(QSystemSemaphore, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN16QSystemSemaphoreC1ERK7QStringiNS_10AccessModeE',
        key, initialValue, mode.value,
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

  def acquire(self) -> bool:
    """
    Calls Qt's 'bool QSystemSemaphore::acquire()'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#acquire
    """
    #  bool QSystemSemaphore::acquire()
    return self.uglySide.call('ritual_ZN16QSystemSemaphore7acquireEv')

  @overload()
  @overload(int)
  def release(self, n: int = 1) -> bool:
    """
    Calls Qt's 'bool QSystemSemaphore::release(int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsystemsemaphore.html#release

    Parameters
    ----------

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  bool QSystemSemaphore::release(int n)
    return self.uglySide.call('ritual_ZN16QSystemSemaphore7releaseEi', n)
