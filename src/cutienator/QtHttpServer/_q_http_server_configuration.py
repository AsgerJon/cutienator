"""
QHttpServerConfiguration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/qhttpserverconfiguration.h, Qt 6.12.0. Changes made here are
#  lost, save '_handSubnetList', '_readSubnetList', 'blacklist',
#  'setBlacklist', 'setWhitelist', 'whitelist', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterable, List, Never, Tuple


class QHttpServerConfiguration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerConfiguration: a plain Python object
  standing in front of one C++ QHttpServerConfiguration.

  C++ hands a QHttpServerConfiguration around as a copy, so every C++
  QHttpServerConfiguration behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttpServerConfiguration that has a ritual and that
  Python can call so far, 25 names in all: 'swap', 'setRateLimitPerSecond',
  'rateLimitPerSecond', 'setMaximumConnectionsPerHost',
  'maximumConnectionsPerHost', 'setMaximumConnections', 'maximumConnections',
  'setKeepAliveTimeout', 'keepAliveTimeout', 'setMaximumUrlSize',
  'maximumUrlSize', 'setMaximumTotalHeaderSize', 'maximumTotalHeaderSize',
  'setMaximumHeaderFieldSize', 'maximumHeaderFieldSize',
  'setMaximumHeaderFieldCount', 'maximumHeaderFieldCount',
  'setMaximumBodySize', 'maximumBodySize', '__eq__', '__ne__',
  'setWhitelist', 'whitelist', 'setBlacklist', 'blacklist'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerConfiguration::QHttpServerConfiguration(
    QHttpServerConfiguration &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QHttpServerConfiguration &QHttpServerConfiguration::operator=(const
    QHttpServerConfiguration &other)': assignment: Python binds a name and
    has no operator for it.
  - Qt's 'QHttpServerConfiguration
    &QHttpServerConfiguration::operator=(QHttpServerConfiguration &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QHttpServerConfiguration::~QHttpServerConfiguration()': the
    destructor: Python removes its C++ QHttpServerConfiguration by it, and
    has no other use for it.
  - Qt's 'void QHttpServerConfiguration::setWhitelist(QSpan<const
    std::pair<QHostAddress, int>> subnetList)', 'QSpan<const
    std::pair<QHostAddress, int>> QHttpServerConfiguration::whitelist()
    const', 'void QHttpServerConfiguration::setBlacklist(QSpan<const
    std::pair<QHostAddress, int>> subnetList)' and 'QSpan<const
    std::pair<QHostAddress, int>> QHttpServerConfiguration::blacklist()
    const': their rituals are not called: they take and give a QSpan, which
    Python has no way to lay out or to read, and the four cute functions
    are written by hand on rituals written by hand.

  What to expect
  --------------

  - The C++ QHttpServerConfiguration is created at the first use, not by
    'QHttpServerConfiguration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerConfiguration back gives a copy the ritual
    made for Python, in a new cute QHttpServerConfiguration.
  - Qt's functions taking and giving the subnets as a QSpan,
    'setWhitelist', 'whitelist', 'setBlacklist' and 'blacklist', are
    written by hand, on rituals written by hand: a subnet is a tuple of a
    QHostAddress and its netmask, as 'config.setWhitelist([(address,
    16)])'. Taken, the subnets are any iterable of sequences of two, each
    copied by Qt; given, a list of Python of tuples, each address a copy
    Python owns. What C++ refuses is refused with 'TypeException' or
    'TypeError', a netmask no 'int' of C++ holds with 'OverflowError', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerConfiguration'

  #  Qt's '~QHttpServerConfiguration()'. Naming it makes this a value class:
  #  Python owns every C++ QHttpServerConfiguration behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QHttpServerConfigurationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def rateLimitPerSecond(self) -> int:
    """
    Calls Qt's 'quint32 QHttpServerConfiguration::rateLimitPerSecond()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#rateLimitPerSecond
    """
    #  quint32 QHttpServerConfiguration::rateLimitPerSecond() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration18rateLimitPerSecondEv',
    )

  def maximumConnectionsPerHost(self) -> int:
    """
    Calls Qt's 'quint32 QHttpServerConfiguration::maximumConnectionsPerHost()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html
    """
    #  quint32 QHttpServerConfiguration::maximumConnectionsPerHost() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration25maximumConnectionsPerHostEv',
    )

  def maximumConnections(self) -> int:
    """
    Calls Qt's 'quint32 QHttpServerConfiguration::maximumConnections()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#maximumConnections
    """
    #  quint32 QHttpServerConfiguration::maximumConnections() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration18maximumConnectionsEv',
    )

  def keepAliveTimeout(self) -> int:
    """
    Calls Qt's 'std::chrono::seconds
    QHttpServerConfiguration::keepAliveTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#keepAliveTimeout

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::seconds' says.
    """
    #  std::chrono::seconds QHttpServerConfiguration::keepAliveTimeout()
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration16keepAliveTimeoutEv',
    )

  def maximumUrlSize(self) -> int:
    """
    Calls Qt's 'qint64 QHttpServerConfiguration::maximumUrlSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#maximumUrlSize
    """
    #  qint64 QHttpServerConfiguration::maximumUrlSize() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration14maximumUrlSizeEv',
    )

  def maximumTotalHeaderSize(self) -> int:
    """
    Calls Qt's 'qint64 QHttpServerConfiguration::maximumTotalHeaderSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html
    """
    #  qint64 QHttpServerConfiguration::maximumTotalHeaderSize() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration22maximumTotalHeaderSizeEv',
    )

  def maximumHeaderFieldSize(self) -> int:
    """
    Calls Qt's 'qint64 QHttpServerConfiguration::maximumHeaderFieldSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html
    """
    #  qint64 QHttpServerConfiguration::maximumHeaderFieldSize() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration22maximumHeaderFieldSizeEv',
    )

  def maximumHeaderFieldCount(self) -> int:
    """
    Calls Qt's 'qint64 QHttpServerConfiguration::maximumHeaderFieldCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html
    """
    #  qint64 QHttpServerConfiguration::maximumHeaderFieldCount() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration23maximumHeaderFieldCountEv',
    )

  def maximumBodySize(self) -> int:
    """
    Calls Qt's 'qint64 QHttpServerConfiguration::maximumBodySize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#maximumBodySize
    """
    #  qint64 QHttpServerConfiguration::maximumBodySize() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerConfiguration15maximumBodySizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setRateLimitPerSecond(self, maxRequests: int) -> None:
    """
    Calls Qt's 'void QHttpServerConfiguration::setRateLimitPerSecond(quint32
    maxRequests)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    maxRequests : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setRateLimitPerSecond(quint32
    #      maxRequests)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration21setRateLimitPerSecondEj',
        maxRequests,
    )

  @overload(int)
  def setMaximumConnectionsPerHost(self, maxPerHost: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerConfiguration::setMaximumConnectionsPerHost(quint32
    maxPerHost)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    maxPerHost : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumConnectionsPerHost(quint32
    #      maxPerHost)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration28setMaximumConnectionsPerHostE'
        'j',
        maxPerHost,
    )

  @overload(int)
  def setMaximumConnections(self, maxConnections: int) -> None:
    """
    Calls Qt's 'void QHttpServerConfiguration::setMaximumConnections(quint32
    maxConnections)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    maxConnections : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumConnections(quint32
    #      maxConnections)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration21setMaximumConnectionsEj',
        maxConnections,
    )

  @overload(int)
  def setKeepAliveTimeout(self, timeout: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerConfiguration::setKeepAliveTimeout(std::chrono::seconds
    timeout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#setKeepAliveTimeout

    Parameters
    ----------

    timeout : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::seconds' says. Passed on as it is.
    """
    #  void
    #      QHttpServerConfiguration::setKeepAliveTimeout(std::chrono::seconds
    #      timeout)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration19setKeepAliveTimeoutENSt6chron'
        'o8durationIlSt5ratioILl1ELl1EEEE',
        timeout,
    )

  @overload(int)
  def setMaximumUrlSize(self, maxUrlSize: int) -> None:
    """
    Calls Qt's 'void QHttpServerConfiguration::setMaximumUrlSize(qint64
    maxUrlSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#setMaximumUrlSize

    Parameters
    ----------

    maxUrlSize : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumUrlSize(qint64 maxUrlSize)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration17setMaximumUrlSizeEx',
        maxUrlSize,
    )

  @overload(int)
  def setMaximumTotalHeaderSize(self, maxTotalHeadersSize: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerConfiguration::setMaximumTotalHeaderSize(qint64
    maxTotalHeadersSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    maxTotalHeadersSize : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumTotalHeaderSize(qint64
    #      maxTotalHeadersSize)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration25setMaximumTotalHeaderSizeEx',
        maxTotalHeadersSize,
    )

  @overload(int)
  def setMaximumHeaderFieldSize(self, maxSingleHeaderSize: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerConfiguration::setMaximumHeaderFieldSize(qint64
    maxSingleHeaderSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    maxSingleHeaderSize : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumHeaderFieldSize(qint64
    #      maxSingleHeaderSize)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration25setMaximumHeaderFieldSizeEx',
        maxSingleHeaderSize,
    )

  @overload(int)
  def setMaximumHeaderFieldCount(self, maxNumberOfHeaders: int) -> None:
    """
    Calls Qt's 'void
    QHttpServerConfiguration::setMaximumHeaderFieldCount(qint64
    maxNumberOfHeaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    maxNumberOfHeaders : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumHeaderFieldCount(qint64
    #      maxNumberOfHeaders)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration26setMaximumHeaderFieldCountEx',
        maxNumberOfHeaders,
    )

  @overload(int)
  def setMaximumBodySize(self, maxBodySize: int) -> None:
    """
    Calls Qt's 'void QHttpServerConfiguration::setMaximumBodySize(qint64
    maxBodySize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#setMaximumBodySize

    Parameters
    ----------

    maxBodySize : int
      Passed on as it is.
    """
    #  void QHttpServerConfiguration::setMaximumBodySize(qint64 maxBodySize)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration18setMaximumBodySizeEx',
        maxBodySize,
    )

  def _readSubnetList(self, ritualName: str) -> List[Tuple[Any, int]]:
    """
    Copies out the subnets of the span Qt's 'whitelist' or 'blacklist'
    gives, by the ritual of that name written by hand, for 'whitelist' and
    'blacklist'. Written by hand. The ritual is handed room for the
    subnets, an array of addresses and one of int: where the room is too
    small it copies nothing and gives the count, and is asked again with
    room for that many; else it writes a new QHostAddress, which Python
    owns, and the netmask of each, and gives the count.
    """
    import ctypes
    from ..QtNetwork import QHostAddress
    room = 0
    while True:
      addresses = (ctypes.c_void_p * room)()
      netmasks = (ctypes.c_int * room)()
      count = self.uglySide.call(
          ritualName, ctypes.addressof(addresses),
          ctypes.addressof(netmasks), room,
      )
      if count <= room:
        break
      room = count
    return [
        (QHostAddress._cuteOwning(addresses[index]), netmasks[index])
        for index in range(count)
    ]

  def _handSubnetList(self, ritualName: str, subnetList: Any) -> None:
    """
    Checks the subnets of an iterable and hands them to the ritual of that
    name written by hand, for 'setWhitelist' and 'setBlacklist'. Written
    by hand. Each subnet is a sequence of two, a QHostAddress and a whole
    number C++'s 'int' holds; all are checked before anything reaches
    C++. The ritual takes the addresses of the QHostAddress objects as an
    array, the netmasks as an array of int, and their count; the subnets
    taken hold the objects until it has run.
    """
    import ctypes
    from collections.abc import Iterable, Sequence
    from worktoy.waitaminute import TypeException
    from ..QtNetwork import QHostAddress
    try:
      iterator = iter(subnetList)
    except TypeError as typeError:
      raise TypeException('subnetList', subnetList, Iterable) from typeError
    #  Read apart from 'iter': what the iterable raises itself is its own.
    subnets = [*iterator]
    addresses, netmasks = [], []
    for index, subnet in enumerate(subnets):
      name = 'subnetList[%d]' % index
      if isinstance(subnet, (str, bytes)) or not isinstance(
          subnet, Sequence):
        raise TypeException(name, subnet, tuple)
      if len(subnet) != 2:
        infoSpec = """Qt takes each subnet as a std::pair of a
        QHostAddress and its netmask, and '%s' holds %d values."""
        info = infoSpec % (name, len(subnet))
        raise TypeError(' '.join(info.split()))
      address, netmask = subnet[0], subnet[1]
      if not isinstance(address, QHostAddress):
        raise TypeException('%s[0]' % name, address, QHostAddress)
      if isinstance(netmask, bool) or not isinstance(netmask, int):
        raise TypeException('%s[1]' % name, netmask, int)
      if not -2 ** 31 <= netmask < 2 ** 31:
        infoSpec = """The netmask of '%s' is %d, and Qt takes it as an
        'int' of C++, which holds -2147483648 to 2147483647."""
        info = infoSpec % (name, netmask)
        raise OverflowError(' '.join(info.split()))
      addresses.append(self._valueOf(address, 'QHostAddress'))
      netmasks.append(int(netmask))
    count = len(subnets)
    addressArray = (ctypes.c_void_p * count)(*addresses)
    netmaskArray = (ctypes.c_int * count)(*netmasks)
    self.uglySide.call(
        ritualName, ctypes.addressof(addressArray),
        ctypes.addressof(netmaskArray), count,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerConfiguration:
    """
    Gives a new QHttpServerConfiguration made by Qt's copy constructor: a C++
    QHttpServerConfiguration of its own, which Python owns, holding what this
    one holds.
    """
    return QHttpServerConfiguration(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerConfiguration:
    """As '__copy__': C++ copies a QHttpServerConfiguration whole."""
    return QHttpServerConfiguration(self)

  @overload(THIS)
  def __eq__(self, rhs: QHttpServerConfiguration) -> bool:
    """
    Calls Qt's 'bool operator==(const QHttpServerConfiguration &lhs, const
    QHttpServerConfiguration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#operator==

    Parameters
    ----------

    rhs : QHttpServerConfiguration
      Passed on as a value: Qt reads the C++ QHttpServerConfiguration, which
      stays Python's own.
    """
    #  bool operator==(const QHttpServerConfiguration &lhs, const
    #      QHttpServerConfiguration &rhs)
    return Rituals.callFrom(
        'QtHttpServer', 'ritual_ZeqRK24QHttpServerConfigurationS1_',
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
  def __ne__(self, rhs: QHttpServerConfiguration) -> bool:
    """
    Calls Qt's 'bool operator!=(const QHttpServerConfiguration &lhs, const
    QHttpServerConfiguration &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#operator!=

    Parameters
    ----------

    rhs : QHttpServerConfiguration
      Passed on as a value: Qt reads the C++ QHttpServerConfiguration, which
      stays Python's own.
    """
    #  bool operator!=(const QHttpServerConfiguration &lhs, const
    #      QHttpServerConfiguration &rhs)
    return Rituals.callFrom(
        'QtHttpServer', 'ritual_ZneRK24QHttpServerConfigurationS1_',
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
    'QHttpServerConfiguration::QHttpServerConfiguration()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html
    """
    #  QHttpServerConfiguration::QHttpServerConfiguration()
    self._noteCreation(QHttpServerConfiguration, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN24QHttpServerConfigurationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerConfiguration) -> None:
    """
    Calls Qt's 'QHttpServerConfiguration::QHttpServerConfiguration(const
    QHttpServerConfiguration &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html

    Parameters
    ----------

    other : QHttpServerConfiguration
      Passed on as a value: Qt reads the C++ QHttpServerConfiguration, which
      stays Python's own.
    """
    #  QHttpServerConfiguration::QHttpServerConfiguration(const
    #      QHttpServerConfiguration &other)
    self._noteCreation(QHttpServerConfiguration, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN24QHttpServerConfigurationC1ERKS_',
        self._valueOf(other),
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
  def swap(self, other: QHttpServerConfiguration) -> None:
    """
    Calls Qt's 'void QHttpServerConfiguration::swap(QHttpServerConfiguration
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpserverconfiguration.html#swap

    Parameters
    ----------

    other : QHttpServerConfiguration
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QHttpServerConfiguration::swap(QHttpServerConfiguration &other)
    self.uglySide.call(
        'ritual_ZN24QHttpServerConfiguration4swapERS_', self._valueOf(other),
    )

  def blacklist(self) -> List[Tuple[QHostAddress, int]]:
    """
    Gives the subnets the server refuses, as Qt's
    'QSpan<const std::pair<QHostAddress, int>>
    QHttpServerConfiguration::blacklist() const'. Written by hand: Qt's
    span is a view of the pairs the configuration holds, which Python has
    no way to read; a ritual written by hand copies each out while the
    configuration lives, see '_readSubnetList'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#blacklist

    Returns
    -------

    List[Tuple[QHostAddress, int]]
      A list of Python, a tuple for each subnet: a new cute QHostAddress
      around a copy of the address of the subnet, which Python owns, and
      its netmask. Empty where Qt holds none. Changing it changes nothing
      in the configuration.
    """
    return self._readSubnetList('ritual_cute_http_config_blacklist')

  @overload(object)
  def setBlacklist(self, subnetList: Iterable[Tuple[Any, int]]) -> None:
    """
    Sets the subnets the server refuses, as Qt's 'void
    QHttpServerConfiguration::setBlacklist(QSpan<const
    std::pair<QHostAddress, int>> subnetList)'. Written by hand: Qt's span
    is a view of pairs lying one after the other in memory, which Python
    has no way to lay out; a ritual written by hand lays them out and
    hands Qt the span, see '_handSubnetList':

      config.setBlacklist([(QHostAddress('10.0.0.0'), 8)])

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#setBlacklist

    Parameters
    ----------

    subnetList : Iterable[Tuple[QHostAddress, int]]
      Any iterable of Python, holding for each subnet a sequence of two:
      a QHostAddress and the netmask, a whole number C++'s 'int' holds, as
      'QHostAddress.parseSubnet' gives them in Qt. Qt keeps a copy of
      each; Python keeps its own. An empty one leaves no subnet refused.

    Raises
    ------

    TypeException
      'subnetList' is no iterable, or a subnet holds something else than
      a QHostAddress and a whole number (a bool or a float among them).

    TypeError
      A subnet is no sequence of two.

    OverflowError
      A netmask no 'int' of C++ holds.

    Nothing reaches C++ when one of these is raised, and the configuration
    keeps what it had.
    """
    self._handSubnetList(
        'ritual_cute_http_config_set_blacklist', subnetList)

  @overload(object)
  def setWhitelist(self, subnetList: Iterable[Tuple[Any, int]]) -> None:
    """
    Sets the subnets the server takes requests from alone, as Qt's 'void
    QHttpServerConfiguration::setWhitelist(QSpan<const
    std::pair<QHostAddress, int>> subnetList)'. Written by hand: Qt's span
    is a view of pairs lying one after the other in memory, which Python
    has no way to lay out; a ritual written by hand lays them out and
    hands Qt the span, see '_handSubnetList':

      config.setWhitelist([(QHostAddress('192.168.0.0'), 16)])

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#setWhitelist

    Parameters
    ----------

    subnetList : Iterable[Tuple[QHostAddress, int]]
      Any iterable of Python, holding for each subnet a sequence of two:
      a QHostAddress and the netmask, a whole number C++'s 'int' holds, as
      'QHostAddress.parseSubnet' gives them in Qt. Qt keeps a copy of
      each; Python keeps its own. An empty one lets every address in that
      the blacklist does not refuse.

    Raises
    ------

    TypeException
      'subnetList' is no iterable, or a subnet holds something else than
      a QHostAddress and a whole number (a bool or a float among them).

    TypeError
      A subnet is no sequence of two.

    OverflowError
      A netmask no 'int' of C++ holds.

    Nothing reaches C++ when one of these is raised, and the configuration
    keeps what it had.
    """
    self._handSubnetList(
        'ritual_cute_http_config_set_whitelist', subnetList)

  def whitelist(self) -> List[Tuple[QHostAddress, int]]:
    """
    Gives the subnets the server takes requests from alone, as Qt's
    'QSpan<const std::pair<QHostAddress, int>>
    QHttpServerConfiguration::whitelist() const'. Written by hand: Qt's
    span is a view of the pairs the configuration holds, which Python has
    no way to read; a ritual written by hand copies each out while the
    configuration lives, see '_readSubnetList'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverconfiguration.html#whitelist

    Returns
    -------

    List[Tuple[QHostAddress, int]]
      A list of Python, a tuple for each subnet: a new cute QHostAddress
      around a copy of the address of the subnet, which Python owns, and
      its netmask. Empty where Qt holds none. Changing it changes nothing
      in the configuration.
    """
    return self._readSubnetList('ritual_cute_http_config_whitelist')
