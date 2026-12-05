"""
QHostInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qhostinfo.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QHostAddress, QHostInfoPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHostInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHostInfo: a plain Python object standing in front of
  one C++ QHostInfo.

  C++ hands a QHostInfo around as a copy, so every C++ QHostInfo behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHostInfo that has a ritual and that Python can call
  so far, 19 names in all: 'swap', 'hostName', 'setHostName', 'addresses',
  'setAddresses', 'error', 'setError', 'errorString', 'setErrorString',
  'setLookupId', 'lookupId', 'lookupHost', 'abortHostLookup', 'fromName',
  'localHostName', 'localDomainName', 'clearCache', 'd_func',
  'lookupHostImpl'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QHostInfo that Python can read are attributes, 1
  in all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHostInfo::QHostInfo(QHostInfo &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QHostInfo &QHostInfo::operator=(const QHostInfo &d)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QHostInfo &QHostInfo::operator=(QHostInfo &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QHostInfo::~QHostInfo()': the destructor: Python removes its C++
    QHostInfo by it, and has no other use for it.
  - Qt's 'const QHostInfoPrivate *QHostInfo::d_func() const': takes in Python
    what 'QHostInfoPrivate *QHostInfo::d_func()' takes.

  What has no ritual
  ------------------

  5 of the 31 functions Qt declares: 3 not a gap; 2 a template.

  What to expect
  --------------

  - The C++ QHostInfo is created at the first use, not by 'QHostInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHostInfo back gives a copy the ritual made for
    Python, in a new cute QHostInfo.
  """

  #  The enums Qt writes inside QHostInfo, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class HostInfoError(CuteNum):
    """
    The enum 'QHostInfo::HostInfoError' of Qt, with the 3 names Qt gives in
    it.
    """

    NoError = Kee[int](0)
    HostNotFound = Kee[int](1)
    UnknownError = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str, QObject, str)
  @overload(str, QObject, NoneType)
  @overload(str, NoneType, str)
  @overload(str, NoneType, NoneType)
  def lookupHost(
      name: str,
      receiver: Optional[QObject],
      member: Optional[str],
  ) -> int:
    """
    Calls Qt's 'int QHostInfo::lookupHost(const QString &name, const QObject
    *receiver, const char *member)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#lookupHost

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QHostInfo::lookupHost(const QString &name, const QObject
    #      *receiver, const char *member)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN9QHostInfo10lookupHostERK7QStringPK7QObjectPKc',
        name, CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._bytesOf(member),
    )

  @staticmethod
  @overload(int)
  def abortHostLookup(lookupId: int) -> None:
    """
    Calls Qt's 'void QHostInfo::abortHostLookup(int lookupId)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#abortHostLookup

    Parameters
    ----------

    lookupId : int
      Passed on as it is.
    """
    #  void QHostInfo::abortHostLookup(int lookupId)
    Rituals.callFrom(
        'QtNetwork', 'ritual_ZN9QHostInfo15abortHostLookupEi', lookupId,
    )

  @staticmethod
  @overload(str)
  def fromName(name: str) -> QHostInfo:
    """
    Calls Qt's 'QHostInfo QHostInfo::fromName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#fromName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QHostInfo
      A new cute QHostInfo around the copy Qt gave back. Python owns it.
    """
    #  QHostInfo QHostInfo::fromName(const QString &name)
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN9QHostInfo8fromNameERK7QString', name,
    )
    return QHostInfo._cuteOwning(address)

  @staticmethod
  def localHostName() -> str:
    """
    Calls Qt's 'QString QHostInfo::localHostName()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#localHostName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHostInfo::localHostName()
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZN9QHostInfo13localHostNameEv',
    )

  @staticmethod
  def localDomainName() -> str:
    """
    Calls Qt's 'QString QHostInfo::localDomainName()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#localDomainName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHostInfo::localDomainName()
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZN9QHostInfo15localDomainNameEv',
    )

  @staticmethod
  def clearCache() -> None:
    """
    Calls Qt's 'void QHostInfo::clearCache()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#clearCache
    """
    #  void QHostInfo::clearCache()
    Rituals.callFrom('QtNetwork', 'ritual_ZN9QHostInfo10clearCacheEv')

  @staticmethod
  @overload(str, QObject, WAIT['QtPrivate.QSlotObjectBase'], str)
  @overload(str, QObject, WAIT['QtPrivate.QSlotObjectBase'], NoneType)
  @overload(str, QObject, NoneType, str)
  @overload(str, QObject, NoneType, NoneType)
  @overload(str, NoneType, WAIT['QtPrivate.QSlotObjectBase'], str)
  @overload(str, NoneType, WAIT['QtPrivate.QSlotObjectBase'], NoneType)
  @overload(str, NoneType, NoneType, str)
  @overload(str, NoneType, NoneType, NoneType)
  def lookupHostImpl(
      name: str,
      receiver: Optional[QObject],
      slotObj: Optional[QtPrivate.QSlotObjectBase],
      member: Optional[str],
  ) -> int:
    """
    Calls Qt's 'int QHostInfo::lookupHostImpl(const QString &name, const
    QObject *receiver, QtPrivate::QSlotObjectBase *slotObj, const char
    *member)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#lookupHostImpl

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    member : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QHostInfo::lookupHostImpl(const QString &name, const QObject
    #      *receiver, QtPrivate::QSlotObjectBase *slotObj, const char
    #      *member)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN9QHostInfo14lookupHostImplERK7QStringPK7QObjectPN9QtPriva'
        'te15QSlotObjectBaseEPKc',
        name, CuteMixin._addressOf(receiver, 'QObject'),
        CuteMixin._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
        CuteMixin._bytesOf(member),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHostInfo'

  #  Qt's '~QHostInfo()'. Naming it makes this a value class: Python owns
  #  every C++ QHostInfo behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QHostInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHostInfo, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QHostInfoPrivate]:
    """
    Reads Qt's data member 'QHostInfoPrivate * QHostInfo::d_ptr'.
    """
    #  reads the data member QHostInfoPrivate * QHostInfo::d_ptr
    address = self.uglySide.call('ritual_get_9QHostInfo5d_ptr')
    from . import QHostInfoPrivate
    return QHostInfoPrivate._cuteAt(address)

  def hostName(self) -> str:
    """
    Calls Qt's 'QString QHostInfo::hostName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#hostName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHostInfo::hostName() const
    return self.uglySide.call('ritual_ZNK9QHostInfo8hostNameEv')

  def addresses(self) -> QList[QHostAddress]:
    """
    Calls Qt's 'QList<QHostAddress> QHostInfo::addresses() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#addresses

    Returns
    -------

    QList[QHostAddress]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QHostAddress> QHostInfo::addresses() const
    address = self.uglySide.call('ritual_ZNK9QHostInfo9addressesEv')
    from . import QHostAddress
    return QList[QHostAddress]._cuteOwning(address)

  def error(self) -> HostInfoError:
    """
    Calls Qt's 'HostInfoError QHostInfo::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#error

    Returns
    -------

    HostInfoError
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'HostInfoError(number)'
      gives.
    """
    #  HostInfoError QHostInfo::error() const
    return QHostInfo.HostInfoError(self.uglySide.call(
        'ritual_ZNK9QHostInfo5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QHostInfo::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHostInfo::errorString() const
    return self.uglySide.call('ritual_ZNK9QHostInfo11errorStringEv')

  def lookupId(self) -> int:
    """
    Calls Qt's 'int QHostInfo::lookupId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#lookupId
    """
    #  int QHostInfo::lookupId() const
    return self.uglySide.call('ritual_ZNK9QHostInfo8lookupIdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QHostInfoPrivate) -> None:
    """
    Writes Qt's data member 'QHostInfoPrivate * QHostInfo::d_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QHostInfoPrivate
    if not isinstance(value, (QHostInfoPrivate, NoneType)):
      raise TypeException('d_ptr', value, QHostInfoPrivate, NoneType)
    #  writes the data member QHostInfoPrivate * QHostInfo::d_ptr
    self.uglySide.call('ritual_set_9QHostInfo5d_ptr', self._addressOf(value))

  @overload(str)
  def setHostName(self, name: str) -> None:
    """
    Calls Qt's 'void QHostInfo::setHostName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#setHostName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHostInfo::setHostName(const QString &name)
    self.uglySide.call('ritual_ZN9QHostInfo11setHostNameERK7QString', name)

  @overload(QList[QHostAddress])
  def setAddresses(self, addresses: QList[QHostAddress]) -> None:
    """
    Calls Qt's 'void QHostInfo::setAddresses(const QList<QHostAddress>
    &addresses)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#setAddresses

    Parameters
    ----------

    addresses : QList[QHostAddress]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QHostInfo::setAddresses(const QList<QHostAddress> &addresses)
    self.uglySide.call(
        'ritual_ZN9QHostInfo12setAddressesERK5QListI12QHostAddressE',
        self._valueOf(addresses),
    )

  @overload(HostInfoError)
  def setError(self, error: HostInfoError) -> None:
    """
    Calls Qt's 'void QHostInfo::setError(HostInfoError error)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#setError

    Parameters
    ----------

    error : HostInfoError
      Passed on as its number.
    """
    #  void QHostInfo::setError(HostInfoError error)
    self.uglySide.call(
        'ritual_ZN9QHostInfo8setErrorENS_13HostInfoErrorE', error.value,
    )

  @overload(str)
  def setErrorString(self, errorString: str) -> None:
    """
    Calls Qt's 'void QHostInfo::setErrorString(const QString &errorString)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#setErrorString

    Parameters
    ----------

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QHostInfo::setErrorString(const QString &errorString)
    self.uglySide.call(
        'ritual_ZN9QHostInfo14setErrorStringERK7QString', errorString,
    )

  @overload(int)
  def setLookupId(self, id: int) -> None:
    """
    Calls Qt's 'void QHostInfo::setLookupId(int id)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#setLookupId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QHostInfo::setLookupId(int id)
    self.uglySide.call('ritual_ZN9QHostInfo11setLookupIdEi', id)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHostInfo:
    """
    Gives a new QHostInfo made by Qt's copy constructor: a C++ QHostInfo of
    its own, which Python owns, holding what this one holds.
    """
    return QHostInfo(self)

  def __deepcopy__(self, memo: dict) -> QHostInfo:
    """As '__copy__': C++ copies a QHostInfo whole."""
    return QHostInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  def __init__(self, lookupId: int = -1) -> None:
    """
    Notes what was given, for Qt's 'QHostInfo::QHostInfo(int lookupId)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#QHostInfo

    Parameters
    ----------

    lookupId : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  QHostInfo::QHostInfo(int lookupId)
    self._noteCreation(QHostInfo, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN9QHostInfoC1Ei', lookupId,
    ))

  @overload(THIS)
  def __init__(self, d: QHostInfo) -> None:
    """
    Notes what was given, for Qt's 'QHostInfo::QHostInfo(const QHostInfo
    &d)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#QHostInfo

    Parameters
    ----------

    d : QHostInfo
      Passed on as a value: Qt reads the C++ QHostInfo, which stays Python's
      own.
    """
    #  QHostInfo::QHostInfo(const QHostInfo &d)
    self._noteCreation(QHostInfo, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN9QHostInfoC1ERKS_', self._valueOf(d),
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
  def swap(self, other: QHostInfo) -> None:
    """
    Calls Qt's 'void QHostInfo::swap(QHostInfo &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#swap

    Parameters
    ----------

    other : QHostInfo
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QHostInfo::swap(QHostInfo &other)
    self.uglySide.call(
        'ritual_ZN9QHostInfo4swapERS_', self._addressOf(other),
    )

  def d_func(self) -> Optional[QHostInfoPrivate]:
    """
    Calls Qt's 'QHostInfoPrivate *QHostInfo::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfo.html#d_func

    Returns
    -------

    Optional[QHostInfoPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHostInfoPrivate *QHostInfo::d_func()
    address = self.uglySide.call('ritual_ZN9QHostInfo6d_funcEv')
    from . import QHostInfoPrivate
    return QHostInfoPrivate._cuteAt(address)
