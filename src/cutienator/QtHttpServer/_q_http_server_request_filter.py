"""
QHttpServerRequestFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrequestfilter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerRequestFilter to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtNetwork import QHostAddress
  from . import QHttpServerConfiguration
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']
  QHttpServerConfiguration = WAIT['QHttpServerConfiguration']


class QHttpServerRequestFilter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerRequestFilter: a plain Python object
  standing in front of one C++ QHttpServerRequestFilter.

  C++ hands a QHttpServerRequestFilter around as a copy, so every C++
  QHttpServerRequestFilter behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttpServerRequestFilter that has a ritual and that
  Python can call so far, 9 names in all: 'setConfiguration',
  'isRequestAllowed', 'isRequestWithinRate', 'isUrlSizeAllowed',
  'isTotalHeaderSizeAllowed', 'isHeaderFieldSizeAllowed',
  'isNumberOfHeaderFieldsAllowed', 'isBodySizeAllowed',
  'maxRequestPerPeriod'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QHttpServerRequestFilter that Python
  can read are attributes, 1 in all: 'm_config'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QHttpServerRequestFilter::cleanIpInfoGarbage(QHash<QHostAddress,
    IpInfo>::iterator it, qint64 currTime)': takes a type Python has no way
    to hand over yet.
  - Qt's 'QHttpServerRequestFilter::~QHttpServerRequestFilter()': the
    destructor: Python removes its C++ QHttpServerRequestFilter by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QHttpServerRequestFilter is created at the first use, not by
    'QHttpServerRequestFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerRequestFilter back gives a copy the ritual
    made for Python, in a new cute QHttpServerRequestFilter.
  - Each name of Qt's QHttpServerRequestFilter that has no cute function yet,
    'cleanIpInfoGarbage', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerRequestFilter'

  #  Qt's '~QHttpServerRequestFilter()'. Naming it makes this a value class:
  #  Python owns every C++ QHttpServerRequestFilter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QHttpServerRequestFilterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerRequestFilter, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_config = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_config.GET
  def _getM_config(self) -> QHttpServerConfiguration:
    """
    Reads Qt's data member 'QHttpServerConfiguration
    QHttpServerRequestFilter::m_config' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpServerRequestFilter. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpServerConfiguration
    #      QHttpServerRequestFilter::m_config
    address = self.uglySide.call(
        'ritual_get_24QHttpServerRequestFilter8m_config',
    )
    from . import QHttpServerConfiguration
    return QHttpServerConfiguration._cuteInside(address, self)

  @overload(QHostAddress)
  def isRequestAllowed(self, peerAddress: QHostAddress) -> bool:
    """
    Calls Qt's 'bool QHttpServerRequestFilter::isRequestAllowed(const
    QHostAddress &peerAddress) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#isRequestAllowed

    Parameters
    ----------

    peerAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.
    """
    #  bool QHttpServerRequestFilter::isRequestAllowed(const QHostAddress
    #      &peerAddress) const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter16isRequestAllowedERK12QHostAd'
        'dress',
        self._valueOf(peerAddress),
    )

  @overload(int)
  def isUrlSizeAllowed(self, urlSize: int) -> bool:
    """
    Calls Qt's 'bool QHttpServerRequestFilter::isUrlSizeAllowed(qsizetype
    urlSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#isUrlSizeAllowed

    Parameters
    ----------

    urlSize : int
      Passed on as it is.
    """
    #  bool QHttpServerRequestFilter::isUrlSizeAllowed(qsizetype urlSize)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter16isUrlSizeAllowedEx', urlSize,
    )

  @overload(int)
  def isTotalHeaderSizeAllowed(self, headerSize: int) -> bool:
    """
    Calls Qt's 'bool
    QHttpServerRequestFilter::isTotalHeaderSizeAllowed(qsizetype headerSize)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html

    Parameters
    ----------

    headerSize : int
      Passed on as it is.
    """
    #  bool QHttpServerRequestFilter::isTotalHeaderSizeAllowed(qsizetype
    #      headerSize) const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter24isTotalHeaderSizeAllowedEx',
        headerSize,
    )

  @overload(int)
  def isHeaderFieldSizeAllowed(self, headerSize: int) -> bool:
    """
    Calls Qt's 'bool
    QHttpServerRequestFilter::isHeaderFieldSizeAllowed(qsizetype headerSize)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html

    Parameters
    ----------

    headerSize : int
      Passed on as it is.
    """
    #  bool QHttpServerRequestFilter::isHeaderFieldSizeAllowed(qsizetype
    #      headerSize) const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter24isHeaderFieldSizeAllowedEx',
        headerSize,
    )

  @overload(int)
  def isNumberOfHeaderFieldsAllowed(self, headerSize: int) -> bool:
    """
    Calls Qt's 'bool
    QHttpServerRequestFilter::isNumberOfHeaderFieldsAllowed(qsizetype
    headerSize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html

    Parameters
    ----------

    headerSize : int
      Passed on as it is.
    """
    #  bool QHttpServerRequestFilter::isNumberOfHeaderFieldsAllowed(qsizetype
    #      headerSize) const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter29isNumberOfHeaderFieldsAllowe'
        'dEx',
        headerSize,
    )

  @overload(int)
  def isBodySizeAllowed(self, bodySize: int) -> bool:
    """
    Calls Qt's 'bool QHttpServerRequestFilter::isBodySizeAllowed(qint64
    bodySize) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#isBodySizeAllowed

    Parameters
    ----------

    bodySize : int
      Passed on as it is.
    """
    #  bool QHttpServerRequestFilter::isBodySizeAllowed(qint64 bodySize)
    #      const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter17isBodySizeAllowedEx',
        bodySize,
    )

  def maxRequestPerPeriod(self) -> int:
    """
    Calls Qt's 'unsigned int QHttpServerRequestFilter::maxRequestPerPeriod()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#maxRequestPerPeriod
    """
    #  unsigned int QHttpServerRequestFilter::maxRequestPerPeriod() const
    return self.uglySide.call(
        'ritual_ZNK24QHttpServerRequestFilter19maxRequestPerPeriodEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_config.SET
  def _setM_config(self, value: QHttpServerConfiguration) -> None:
    """
    Writes Qt's data member 'QHttpServerConfiguration
    QHttpServerRequestFilter::m_config'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttpServerConfiguration
    if not isinstance(value, QHttpServerConfiguration):
      raise TypeException('m_config', value, QHttpServerConfiguration)
    #  writes the data member QHttpServerConfiguration
    #      QHttpServerRequestFilter::m_config
    self.uglySide.call(
        'ritual_set_24QHttpServerRequestFilter8m_config',
        self._valueOf(value),
    )

  @overload(QHttpServerConfiguration)
  def setConfiguration(self, config: QHttpServerConfiguration) -> None:
    """
    Calls Qt's 'void QHttpServerRequestFilter::setConfiguration(const
    QHttpServerConfiguration &config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#setConfiguration

    Parameters
    ----------

    config : QHttpServerConfiguration
      Passed on as a value: Qt reads the C++ QHttpServerConfiguration, which
      stays Python's own.
    """
    #  void QHttpServerRequestFilter::setConfiguration(const
    #      QHttpServerConfiguration &config)
    self.uglySide.call(
        'ritual_ZN24QHttpServerRequestFilter16setConfigurationERK24QHttpSer'
        'verConfiguration',
        self._valueOf(config),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerRequestFilter:
    """
    Gives a new QHttpServerRequestFilter made by Qt's copy constructor: a C++
    QHttpServerRequestFilter of its own, which Python owns, holding what this
    one holds.
    """
    return QHttpServerRequestFilter(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerRequestFilter:
    """As '__copy__': C++ copies a QHttpServerRequestFilter whole."""
    return QHttpServerRequestFilter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRequestFilter::QHttpServerRequestFilter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html
    """
    #  QHttpServerRequestFilter::QHttpServerRequestFilter()
    self._noteCreation(QHttpServerRequestFilter, lambda: Rituals.call(
        'ritual_ZN24QHttpServerRequestFilterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerRequestFilter) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRequestFilter::QHttpServerRequestFilter(const
    QHttpServerRequestFilter &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html

    Parameters
    ----------

    other : QHttpServerRequestFilter
      Passed on as a value: Qt reads the C++ QHttpServerRequestFilter, which
      stays Python's own.
    """
    #  QHttpServerRequestFilter::QHttpServerRequestFilter(const
    #      QHttpServerRequestFilter &other)
    self._noteCreation(QHttpServerRequestFilter, lambda: Rituals.call(
        'ritual_ZN24QHttpServerRequestFilterC1ERKS_', self._valueOf(other),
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

  @overload(QHostAddress)
  def isRequestWithinRate(self, peerAddress: QHostAddress) -> bool:
    """
    Calls Qt's 'bool QHttpServerRequestFilter::isRequestWithinRate(const
    QHostAddress &peerAddress)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#isRequestWithinRate

    Parameters
    ----------

    peerAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.
    """
    #  bool QHttpServerRequestFilter::isRequestWithinRate(const QHostAddress
    #      &peerAddress)
    return self.uglySide.call(
        'ritual_ZN24QHttpServerRequestFilter19isRequestWithinRateERK12QHost'
        'Address',
        self._valueOf(peerAddress),
    )

  @overload(QHostAddress, int)
  def isRequestWithinRate(
      self,
      peerAddress: QHostAddress,
      currTimeMSec: int,
  ) -> bool:
    """
    Calls Qt's 'bool QHttpServerRequestFilter::isRequestWithinRate(const
    QHostAddress &peerAddress, qint64 currTimeMSec)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestfilter.html#isRequestWithinRate

    Parameters
    ----------

    peerAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    currTimeMSec : int
      Passed on as it is.
    """
    #  bool QHttpServerRequestFilter::isRequestWithinRate(const QHostAddress
    #      &peerAddress, qint64 currTimeMSec)
    return self.uglySide.call(
        'ritual_ZN24QHttpServerRequestFilter19isRequestWithinRateERK12QHost'
        'Addressx',
        self._valueOf(peerAddress), currTimeMSec,
    )

  @staticmethod
  def cleanIpInfoGarbage(*__, **_) -> Never:
    """
    Qt's 'void
    QHttpServerRequestFilter::cleanIpInfoGarbage(QHash<QHostAddress,
    IpInfo>::iterator it, qint64 currTime)': takes a type Python has no way
    to hand over yet.
    """
    raise NotImplementedError(
        "'QHttpServerRequestFilter.cleanIpInfoGarbage' has no cute function "
        "yet. Qt's 'void "
        "QHttpServerRequestFilter::cleanIpInfoGarbage(QHash<QHostAddress, "
        "IpInfo>::iterator it, qint64 currTime)': takes a type Python has "
        "no way to hand over yet.")
