"""
QHttpServerRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrequest_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerRequestPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QHttpServerRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtNetwork import QHostAddress, QSslConfiguration
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']
  QSslConfiguration = WAIT['QSslConfiguration']


class QHttpServerRequestPrivate(QSharedData):
  """
  The cute side of Qt's QHttpServerRequestPrivate: a plain Python object
  standing in front of one C++ QHttpServerRequestPrivate.

  It is built on the cute 'QSharedData', as Qt's QHttpServerRequestPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QHttpServerRequestPrivate around as a copy, so every C++
  QHttpServerRequestPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QHttpServerRequestPrivate yet. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's
  QHttpServerRequestPrivate that Python can read are attributes, 11 in all:
  'url', 'method', 'headers', 'remoteAddress', 'remotePort', 'localAddress',
  'localPort', 'majorVersion', 'minorVersion', 'sslConfiguration', 'body';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerRequestPrivate::~QHttpServerRequestPrivate()': the
    destructor: Python removes its C++ QHttpServerRequestPrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QHttpServerRequestPrivate is created at the first use, not by
    'QHttpServerRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerRequestPrivate back gives a copy the
    ritual made for Python, in a new cute QHttpServerRequestPrivate.
  - Each name of Qt's QHttpServerRequestPrivate that has no cute function
    yet, 'contentLength', holds a function that raises 'NotImplementedError',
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
  __qt_class__ = 'QHttpServerRequestPrivate'

  #  Qt's '~QHttpServerRequestPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QHttpServerRequestPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QHttpServerRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerRequestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  url = Field()
  method = Field()
  headers = Field()
  remoteAddress = Field()
  remotePort = Field()
  localAddress = Field()
  localPort = Field()
  majorVersion = Field()
  minorVersion = Field()
  sslConfiguration = Field()
  body = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QHttpServerRequestPrivate::url' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHttpServerRequestPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QHttpServerRequestPrivate::url
    address = self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate3url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> QHttpServerRequest.Method:
    """
    Reads Qt's data member 'QHttpServerRequest::Method
    QHttpServerRequestPrivate::method'.
    """
    #  reads the data member QHttpServerRequest::Method
    #      QHttpServerRequestPrivate::method
    return QHttpServerRequest.Method(self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate6method',
    ))

  @headers.GET
  def _getHeaders(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders QHttpServerRequestPrivate::headers'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHttpHeaders QHttpServerRequestPrivate::headers
    address = self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate7headers',
    )
    from ..QtNetwork import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  @remoteAddress.GET
  def _getRemoteAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QHttpServerRequestPrivate::remoteAddress' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpServerRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHostAddress
    #      QHttpServerRequestPrivate::remoteAddress
    address = self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate13remoteAddress',
    )
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @remotePort.GET
  def _getRemotePort(self) -> int:
    """
    Reads Qt's data member 'quint16 QHttpServerRequestPrivate::remotePort'.
    """
    #  reads the data member quint16 QHttpServerRequestPrivate::remotePort
    return self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate10remotePort',
    )

  @localAddress.GET
  def _getLocalAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QHttpServerRequestPrivate::localAddress' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpServerRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHostAddress
    #      QHttpServerRequestPrivate::localAddress
    address = self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate12localAddress',
    )
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @localPort.GET
  def _getLocalPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QHttpServerRequestPrivate::localPort'.
    """
    #  reads the data member quint16 QHttpServerRequestPrivate::localPort
    return self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate9localPort',
    )

  @majorVersion.GET
  def _getMajorVersion(self) -> int:
    """
    Reads Qt's data member 'int QHttpServerRequestPrivate::majorVersion'.
    """
    #  reads the data member int QHttpServerRequestPrivate::majorVersion
    return self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate12majorVersion',
    )

  @minorVersion.GET
  def _getMinorVersion(self) -> int:
    """
    Reads Qt's data member 'int QHttpServerRequestPrivate::minorVersion'.
    """
    #  reads the data member int QHttpServerRequestPrivate::minorVersion
    return self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate12minorVersion',
    )

  @sslConfiguration.GET
  def _getSslConfiguration(self) -> QSslConfiguration:
    """
    Reads Qt's data member 'QSslConfiguration
    QHttpServerRequestPrivate::sslConfiguration' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpServerRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslConfiguration
    #      QHttpServerRequestPrivate::sslConfiguration
    address = self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate16sslConfiguration',
    )
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteInside(address, self)

  @body.GET
  def _getBody(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpServerRequestPrivate::body' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QHttpServerRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QHttpServerRequestPrivate::body
    address = self.uglySide.call(
        'ritual_get_25QHttpServerRequestPrivate4body',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QHttpServerRequestPrivate::url'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QHttpServerRequestPrivate::url
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate3url', self._valueOf(value),
    )

  @method.SET
  def _setMethod(self, value: QHttpServerRequest.Method) -> None:
    """
    Writes Qt's data member 'QHttpServerRequest::Method
    QHttpServerRequestPrivate::method'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QHttpServerRequest.Method):
      raise TypeException('method', value, QHttpServerRequest.Method)
    #  writes the data member QHttpServerRequest::Method
    #      QHttpServerRequestPrivate::method
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate6method', value.value,
    )

  @headers.SET
  def _setHeaders(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders
    QHttpServerRequestPrivate::headers'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('headers', value, QHttpHeaders)
    #  writes the data member QHttpHeaders QHttpServerRequestPrivate::headers
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate7headers',
        self._valueOf(value),
    )

  @remoteAddress.SET
  def _setRemoteAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QHttpServerRequestPrivate::remoteAddress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('remoteAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QHttpServerRequestPrivate::remoteAddress
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate13remoteAddress',
        self._valueOf(value),
    )

  @remotePort.SET
  def _setRemotePort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QHttpServerRequestPrivate::remotePort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('remotePort', value, int)
    #  writes the data member quint16 QHttpServerRequestPrivate::remotePort
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate10remotePort', value,
    )

  @localAddress.SET
  def _setLocalAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QHttpServerRequestPrivate::localAddress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('localAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QHttpServerRequestPrivate::localAddress
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate12localAddress',
        self._valueOf(value),
    )

  @localPort.SET
  def _setLocalPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QHttpServerRequestPrivate::localPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('localPort', value, int)
    #  writes the data member quint16 QHttpServerRequestPrivate::localPort
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate9localPort', value,
    )

  @majorVersion.SET
  def _setMajorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpServerRequestPrivate::majorVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('majorVersion', value, int)
    #  writes the data member int QHttpServerRequestPrivate::majorVersion
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate12majorVersion', value,
    )

  @minorVersion.SET
  def _setMinorVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpServerRequestPrivate::minorVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minorVersion', value, int)
    #  writes the data member int QHttpServerRequestPrivate::minorVersion
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate12minorVersion', value,
    )

  @sslConfiguration.SET
  def _setSslConfiguration(self, value: QSslConfiguration) -> None:
    """
    Writes Qt's data member 'QSslConfiguration
    QHttpServerRequestPrivate::sslConfiguration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QSslConfiguration
    if not isinstance(value, QSslConfiguration):
      raise TypeException('sslConfiguration', value, QSslConfiguration)
    #  writes the data member QSslConfiguration
    #      QHttpServerRequestPrivate::sslConfiguration
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate16sslConfiguration',
        self._valueOf(value),
    )

  @body.SET
  def _setBody(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpServerRequestPrivate::body'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('body', value, QByteArray)
    #  writes the data member QByteArray QHttpServerRequestPrivate::body
    self.uglySide.call(
        'ritual_set_25QHttpServerRequestPrivate4body', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerRequestPrivate:
    """
    Gives a new QHttpServerRequestPrivate made by Qt's copy constructor: a
    C++ QHttpServerRequestPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QHttpServerRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerRequestPrivate:
    """As '__copy__': C++ copies a QHttpServerRequestPrivate whole."""
    return QHttpServerRequestPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHostAddress, int, QHostAddress, int)
  def __init__(
      self,
      remoteAddress: QHostAddress,
      remotePort: int,
      localAddress: QHostAddress,
      localPort: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRequestPrivate::QHttpServerRequestPrivate(const QHostAddress
    &remoteAddress, quint16 remotePort, const QHostAddress &localAddress,
    quint16 localPort)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestprivate.html

    Parameters
    ----------

    remoteAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    remotePort : int
      Passed on as it is.

    localAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    localPort : int
      Passed on as it is.
    """
    #  QHttpServerRequestPrivate::QHttpServerRequestPrivate(const
    #      QHostAddress &remoteAddress, quint16 remotePort, const
    #      QHostAddress &localAddress, quint16 localPort)
    self._noteCreation(QHttpServerRequestPrivate, lambda: Rituals.callFrom(
        'QtHttpServer',
        'ritual_ZN25QHttpServerRequestPrivateC1ERK12QHostAddresstS2_t',
        self._valueOf(remoteAddress), remotePort,
        self._valueOf(localAddress), localPort,
    ))

  @overload(QHostAddress, int, QHostAddress, int, QSslConfiguration)
  def __init__(
      self,
      remoteAddress: QHostAddress,
      remotePort: int,
      localAddress: QHostAddress,
      localPort: int,
      sslConfiguration: QSslConfiguration,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRequestPrivate::QHttpServerRequestPrivate(const QHostAddress
    &remoteAddress, quint16 remotePort, const QHostAddress &localAddress,
    quint16 localPort, const QSslConfiguration &sslConfiguration)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestprivate.html

    Parameters
    ----------

    remoteAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    remotePort : int
      Passed on as it is.

    localAddress : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    localPort : int
      Passed on as it is.

    sslConfiguration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  QHttpServerRequestPrivate::QHttpServerRequestPrivate(const
    #      QHostAddress &remoteAddress, quint16 remotePort, const
    #      QHostAddress &localAddress, quint16 localPort, const
    #      QSslConfiguration &sslConfiguration)
    self._noteCreation(QHttpServerRequestPrivate, lambda: Rituals.callFrom(
        'QtHttpServer',
        'ritual_ZN25QHttpServerRequestPrivateC1ERK12QHostAddresstS2_tRK17QS'
        'slConfiguration',
        self._valueOf(remoteAddress), remotePort,
        self._valueOf(localAddress), localPort,
        self._valueOf(sslConfiguration),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRequestPrivate::QHttpServerRequestPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestprivate.html
    """
    #  QHttpServerRequestPrivate::QHttpServerRequestPrivate()
    self._noteCreation(QHttpServerRequestPrivate, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN25QHttpServerRequestPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerRequestPrivate::QHttpServerRequestPrivate(const
    QHttpServerRequestPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverrequestprivate.html

    Parameters
    ----------

    other : QHttpServerRequestPrivate
      Passed on as a value: Qt reads the C++ QHttpServerRequestPrivate, which
      stays Python's own.
    """
    #  QHttpServerRequestPrivate::QHttpServerRequestPrivate(const
    #      QHttpServerRequestPrivate &other)
    self._noteCreation(QHttpServerRequestPrivate, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN25QHttpServerRequestPrivateC1ERKS_',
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

  @staticmethod
  def contentLength(*__, **_) -> Never:
    """
    Qt's 'qint64 QHttpServerRequestPrivate::contentLength() const': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QHttpServerRequestPrivate.contentLength' has no cute function "
        "yet. Qt's 'qint64 QHttpServerRequestPrivate::contentLength() "
        "const': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
