"""
QHstsCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QHstsCache to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDateTime, QUrl
  from . import QHstsPolicy, QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDateTime = WAIT['QDateTime']
  QHstsPolicy = WAIT['QHstsPolicy']
  QHttpHeaders = WAIT['QHttpHeaders']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHstsCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHstsCache: a plain Python object standing in front
  of one C++ QHstsCache.

  C++ hands a QHstsCache around as a copy, so every C++ QHstsCache behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHstsCache that has a ritual and that Python can
  call so far, 7 names in all: 'updateFromHeaders', 'updateFromPolicies',
  'updateKnownHost', 'isKnownHost', 'clear', 'policies', 'setStore'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QHstsCache that Python can read are attributes, 1 in all: 'hstsStore'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHstsCache::~QHstsCache()': the destructor: Python removes its C++
    QHstsCache by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QHstsCache is created at the first use, not by 'QHstsCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHstsCache back gives a copy the ritual made for
    Python, in a new cute QHstsCache.
  """

  #  The classes Qt writes inside QHstsCache, each a class in here as in C++.

  class HostName(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHstsCache::HostName: a plain Python object
    standing in front of one C++ QHstsCache::HostName.

    C++ hands a QHstsCache::HostName around as a copy, so every C++
    QHstsCache::HostName behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QHstsCache::HostName that has a ritual and that
    Python can call so far, 1 name in all: '__lt__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QHstsCache::HostName that Python can read are attributes, 2 in all:
    'name', 'fragment'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHstsCache::HostName::HostName(QStringView r)': takes in Python
      what 'QHstsCache::HostName::HostName(const QString &n)' takes.
    - Qt's 'QHstsCache::HostName::~HostName()': the destructor: Python
      removes its C++ QHstsCache::HostName by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QHstsCache::HostName is created at the first use, not by
      'QHstsCache::HostName(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHstsCache::HostName back gives a copy the ritual
      made for Python, in a new cute QHstsCache::HostName.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHstsCache::HostName'

    #  Qt's '~QHstsCache::HostName()'. Naming it makes this a value class:
    #  Python owns every C++ QHstsCache::HostName behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QHstsCache8HostNameD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QHstsCache::HostName, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    fragment = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QHstsCache::HostName::name'.
      """
      #  reads the data member QString QHstsCache::HostName::name
      return self.uglySide.call('ritual_get_10QHstsCache8HostName4name')

    @fragment.GET
    def _getFragment(self) -> str:
      """
      Reads Qt's data member 'QStringView QHstsCache::HostName::fragment'.
      """
      #  reads the data member QStringView QHstsCache::HostName::fragment
      return self.uglySide.call('ritual_get_10QHstsCache8HostName8fragment')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QHstsCache::HostName::name'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QHstsCache::HostName::name
      self.uglySide.call('ritual_set_10QHstsCache8HostName4name', value)

    @fragment.SET
    def _setFragment(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView QHstsCache::HostName::fragment'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('fragment', value, str)
      #  writes the data member QStringView QHstsCache::HostName::fragment
      self.uglySide.call('ritual_set_10QHstsCache8HostName8fragment', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> HostName:
      """
      Gives a new QHstsCache::HostName made by Qt's copy constructor: a C++
      QHstsCache::HostName of its own, which Python owns, holding what this
      one holds.
      """
      return QHstsCache.HostName(self)

    def __deepcopy__(self, memo: dict) -> HostName:
      """As '__copy__': C++ copies a QHstsCache::HostName whole."""
      return QHstsCache.HostName(self)

    @overload(THIS)
    def __lt__(self, rhs: QHstsCache.HostName) -> bool:
      """
      Calls Qt's 'bool QHstsCache::HostName::operator<(const HostName &rhs)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qhstscache-hostname.html#operator<

      Parameters
      ----------

      rhs : QHstsCache.HostName
        Passed on as a value: Qt reads the C++ QHstsCache::HostName, which
        stays Python's own.
      """
      #  bool QHstsCache::HostName::operator<(const HostName &rhs) const
      return self.uglySide.call(
          'ritual_ZNK10QHstsCache8HostNameltERKS0_', self._valueOf(rhs),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str)
    def __init__(self, n: str) -> None:
      """
      Notes what was given, for Qt's 'QHstsCache::HostName::HostName(const
      QString &n)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhstscache-hostname.html#HostName

      Parameters
      ----------

      n : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QHstsCache::HostName::HostName(const QString &n)
      self._noteCreation(QHstsCache.HostName, lambda: Rituals.callFrom(
          'QtNetwork', 'ritual_ZN10QHstsCache8HostNameC1ERK7QString', n,
      ))

    @overload(THIS)
    def __init__(self, other: QHstsCache.HostName) -> None:
      """
      Notes what was given, for Qt's 'QHstsCache::HostName::HostName(const
      QHstsCache::HostName &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhstscache-hostname.html#HostName

      Parameters
      ----------

      other : QHstsCache.HostName
        Passed on as a value: Qt reads the C++ QHstsCache::HostName, which
        stays Python's own.
      """
      #  QHstsCache::HostName::HostName(const QHstsCache::HostName &other)
      self._noteCreation(QHstsCache.HostName, lambda: Rituals.callFrom(
          'QtNetwork', 'ritual_ZN10QHstsCache8HostNameC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHstsCache'

  #  Qt's '~QHstsCache()'. Naming it makes this a value class: Python owns
  #  every C++ QHstsCache behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QHstsCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHstsCache, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  hstsStore = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hstsStore.GET
  def _getHstsStore(self) -> Optional[QHstsStore]:
    """
    Reads Qt's data member 'QHstsStore * QHstsCache::hstsStore'.
    """
    #  reads the data member QHstsStore * QHstsCache::hstsStore
    address = self.uglySide.call('ritual_get_10QHstsCache9hstsStore')
    from . import QHstsStore
    return QHstsStore._cuteAt(address)

  @overload(QUrl)
  def isKnownHost(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QHstsCache::isKnownHost(const QUrl &url) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#isKnownHost

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QHstsCache::isKnownHost(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK10QHstsCache11isKnownHostERK4QUrl', self._valueOf(url),
    )

  def policies(self) -> QList[QHstsPolicy]:
    """
    Calls Qt's 'QList<QHstsPolicy> QHstsCache::policies() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#policies

    Returns
    -------

    QList[QHstsPolicy]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QHstsPolicy> QHstsCache::policies() const
    address = self.uglySide.call('ritual_ZNK10QHstsCache8policiesEv')
    from . import QHstsPolicy
    return QList[QHstsPolicy]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @hstsStore.SET
  def _setHstsStore(self, value: QHstsStore) -> None:
    """
    Writes Qt's data member 'QHstsStore * QHstsCache::hstsStore'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QHstsStore
    if not isinstance(value, (QHstsStore, NoneType)):
      raise TypeException('hstsStore', value, QHstsStore, NoneType)
    #  writes the data member QHstsStore * QHstsCache::hstsStore
    self.uglySide.call(
        'ritual_set_10QHstsCache9hstsStore', self._addressOf(value),
    )

  @overload(int)
  @overload(NoneType)
  def setStore(self, store: Optional[int]) -> None:
    """
    Calls Qt's 'void QHstsCache::setStore(class QHstsStore *store)'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#setStore

    Parameters
    ----------

    store : Optional[int]
      The address of a 'class QHstsStore', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QHstsCache::setStore(class QHstsStore *store)
    self.uglySide.call('ritual_ZN10QHstsCache8setStoreEP10QHstsStore', store)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHstsCache:
    """
    Gives a new QHstsCache made by Qt's copy constructor: a C++ QHstsCache of
    its own, which Python owns, holding what this one holds.
    """
    return QHstsCache(self)

  def __deepcopy__(self, memo: dict) -> QHstsCache:
    """As '__copy__': C++ copies a QHstsCache whole."""
    return QHstsCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHstsCache::QHstsCache()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#QHstsCache
    """
    #  QHstsCache::QHstsCache()
    self._noteCreation(QHstsCache, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QHstsCacheC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHstsCache) -> None:
    """
    Notes what was given, for Qt's 'QHstsCache::QHstsCache(const QHstsCache
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#QHstsCache

    Parameters
    ----------

    other : QHstsCache
      Passed on as a value: Qt reads the C++ QHstsCache, which stays Python's
      own.
    """
    #  QHstsCache::QHstsCache(const QHstsCache &other)
    self._noteCreation(QHstsCache, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QHstsCacheC1ERKS_', self._valueOf(other),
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

  @overload(QHttpHeaders, QUrl)
  def updateFromHeaders(self, headers: QHttpHeaders, url: QUrl) -> None:
    """
    Calls Qt's 'void QHstsCache::updateFromHeaders(const QHttpHeaders
    &headers, const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#updateFromHeaders

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QHstsCache::updateFromHeaders(const QHttpHeaders &headers, const
    #      QUrl &url)
    self.uglySide.call(
        'ritual_ZN10QHstsCache17updateFromHeadersERK12QHttpHeadersRK4QUrl',
        self._valueOf(headers), self._valueOf(url),
    )

  @overload(QList[QHstsPolicy])
  def updateFromPolicies(self, hosts: QList[QHstsPolicy]) -> None:
    """
    Calls Qt's 'void QHstsCache::updateFromPolicies(const QList<QHstsPolicy>
    &hosts)'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#updateFromPolicies

    Parameters
    ----------

    hosts : QList[QHstsPolicy]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QHstsCache::updateFromPolicies(const QList<QHstsPolicy> &hosts)
    self.uglySide.call(
        'ritual_ZN10QHstsCache18updateFromPoliciesERK5QListI11QHstsPolicyE',
        self._valueOf(hosts),
    )

  @overload(QUrl, QDateTime, bool)
  def updateKnownHost(
      self,
      url: QUrl,
      expires: QDateTime,
      includeSubDomains: bool,
  ) -> None:
    """
    Calls Qt's 'void QHstsCache::updateKnownHost(const QUrl &url, const
    QDateTime &expires, bool includeSubDomains)'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#updateKnownHost

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    expires : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    includeSubDomains : bool
      Passed on as it is.
    """
    #  void QHstsCache::updateKnownHost(const QUrl &url, const QDateTime
    #      &expires, bool includeSubDomains)
    self.uglySide.call(
        'ritual_ZN10QHstsCache15updateKnownHostERK4QUrlRK9QDateTimeb',
        self._valueOf(url), self._valueOf(expires), includeSubDomains,
    )

  @overload(str, QDateTime, bool)
  def updateKnownHost(
      self,
      hostName: str,
      expires: QDateTime,
      includeSubDomains: bool,
  ) -> None:
    """
    Calls Qt's 'void QHstsCache::updateKnownHost(const QString &hostName,
    const QDateTime &expires, bool includeSubDomains)'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#updateKnownHost

    Parameters
    ----------

    hostName : str
      Passed on as it is: a QString is made of it for the call.

    expires : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    includeSubDomains : bool
      Passed on as it is.
    """
    #  void QHstsCache::updateKnownHost(const QString &hostName, const
    #      QDateTime &expires, bool includeSubDomains)
    self.uglySide.call(
        'ritual_ZN10QHstsCache15updateKnownHostERK7QStringRK9QDateTimeb',
        hostName, self._valueOf(expires), includeSubDomains,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QHstsCache::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qhstscache.html#clear
    """
    #  void QHstsCache::clear()
    self.uglySide.call('ritual_ZN10QHstsCache5clearEv')
