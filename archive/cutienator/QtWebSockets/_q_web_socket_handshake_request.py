"""
QWebSocketHandshakeRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsockethandshakerequest_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebSocketHandshakeRequest to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray, QByteArrayView, QUrl
  from ..QtNetwork import QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']


class QWebSocketHandshakeRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebSocketHandshakeRequest: a plain Python object
  standing in front of one C++ QWebSocketHandshakeRequest.

  What exists
  -----------

  Every function of Qt's QWebSocketHandshakeRequest that has a ritual and
  that Python can call so far, 14 names in all: 'clear', 'port', 'isSecure',
  'isValid', 'headers', 'hasHeader', 'key', 'origin', 'protocols',
  'extensions', 'requestUrl', 'resourceName', 'host', 'readHandshake'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QWebSocketHandshakeRequest that Python can read are attributes, 9 in all:
  'm_port', 'm_isSecure', 'm_isValid', 'm_parser', 'm_key', 'm_origin',
  'm_protocols', 'm_extensions', 'm_requestUrl'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebSocketHandshakeRequest::~QWebSocketHandshakeRequest()': the
    destructor: Python never removes a C++ QWebSocketHandshakeRequest.
  - Qt's 'QList<QWebSocketProtocol::Version>
    QWebSocketHandshakeRequest::versions() const': gives a list of the enum
    'QWebSocketProtocol::Version', which no class declares, so no class has
    the rituals of its list.
  - Qt's 'reads the data member QList<QWebSocketProtocol::Version>
    QWebSocketHandshakeRequest::m_versions': a list of the enum
    'QWebSocketProtocol::Version', which no class declares, so no class has
    the rituals of its list.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWebSocketHandshakeRequest is created at the first use, not by
    'QWebSocketHandshakeRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebSocketHandshakeRequest.
  - Each name of Qt's QWebSocketHandshakeRequest that has no cute function
    yet, 'versions', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketHandshakeRequest'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketHandshakeRequest, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_port = Field()
  m_isSecure = Field()
  m_isValid = Field()
  m_parser = Field()
  m_key = Field()
  m_origin = Field()
  m_protocols = Field()
  m_extensions = Field()
  m_requestUrl = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_port.GET
  def _getM_port(self) -> int:
    """
    Reads Qt's data member 'int QWebSocketHandshakeRequest::m_port'.
    """
    #  reads the data member int QWebSocketHandshakeRequest::m_port
    return self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest6m_port',
    )

  @m_isSecure.GET
  def _getM_isSecure(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketHandshakeRequest::m_isSecure'.
    """
    #  reads the data member bool QWebSocketHandshakeRequest::m_isSecure
    return self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest10m_isSecure',
    )

  @m_isValid.GET
  def _getM_isValid(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketHandshakeRequest::m_isValid'.
    """
    #  reads the data member bool QWebSocketHandshakeRequest::m_isValid
    return self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest9m_isValid',
    )

  @m_parser.GET
  def _getM_parser(self) -> QHttpHeaderParser:
    """
    Reads Qt's data member 'QHttpHeaderParser
    QWebSocketHandshakeRequest::m_parser' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QWebSocketHandshakeRequest. It keeps this object alive while it is held.
    """
    #  reads the data member QHttpHeaderParser
    #      QWebSocketHandshakeRequest::m_parser
    address = self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest8m_parser',
    )
    from ..QtNetwork import QHttpHeaderParser
    return QHttpHeaderParser._cuteInside(address, self)

  @m_key.GET
  def _getM_key(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketHandshakeRequest::m_key'.
    """
    #  reads the data member QString QWebSocketHandshakeRequest::m_key
    return self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest5m_key',
    )

  @m_origin.GET
  def _getM_origin(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketHandshakeRequest::m_origin'.
    """
    #  reads the data member QString QWebSocketHandshakeRequest::m_origin
    return self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest8m_origin',
    )

  @m_protocols.GET
  def _getM_protocols(self) -> QStringList:
    """
    Reads Qt's data member 'QList<QString>
    QWebSocketHandshakeRequest::m_protocols' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWebSocketHandshakeRequest. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QString>
    #      QWebSocketHandshakeRequest::m_protocols
    address = self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest11m_protocols',
    )
    return QStringList._cuteInside(address, self)

  @m_extensions.GET
  def _getM_extensions(self) -> QStringList:
    """
    Reads Qt's data member 'QList<QString>
    QWebSocketHandshakeRequest::m_extensions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QWebSocketHandshakeRequest. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QString>
    #      QWebSocketHandshakeRequest::m_extensions
    address = self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest12m_extensions',
    )
    return QStringList._cuteInside(address, self)

  @m_requestUrl.GET
  def _getM_requestUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QWebSocketHandshakeRequest::m_requestUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWebSocketHandshakeRequest. It keeps this object
    alive while it is held.
    """
    #  reads the data member QUrl QWebSocketHandshakeRequest::m_requestUrl
    address = self.uglySide.call(
        'ritual_get_26QWebSocketHandshakeRequest12m_requestUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  def port(self) -> int:
    """
    Calls Qt's 'int QWebSocketHandshakeRequest::port() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#port
    """
    #  int QWebSocketHandshakeRequest::port() const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest4portEv',
    )

  def isSecure(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketHandshakeRequest::isSecure() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#isSecure
    """
    #  bool QWebSocketHandshakeRequest::isSecure() const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest8isSecureEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketHandshakeRequest::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#isValid
    """
    #  bool QWebSocketHandshakeRequest::isValid() const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest7isValidEv',
    )

  def headers(self) -> QHttpHeaders:
    """
    Calls Qt's 'QHttpHeaders QWebSocketHandshakeRequest::headers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#headers

    Returns
    -------

    QHttpHeaders
      A new cute QHttpHeaders around the copy Qt gave back. Python owns it.
    """
    #  QHttpHeaders QWebSocketHandshakeRequest::headers() const
    address = self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest7headersEv',
    )
    from ..QtNetwork import QHttpHeaders
    return QHttpHeaders._cuteOwning(address)

  @overload(QByteArray)
  def hasHeader(self, name: QByteArray) -> bool:
    """
    Calls Qt's 'bool QWebSocketHandshakeRequest::hasHeader(const QByteArray
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#hasHeader

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QWebSocketHandshakeRequest::hasHeader(const QByteArray &name)
    #      const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest9hasHeaderERK10QByteArray',
        self._valueOf(name),
    )

  def key(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeRequest::key() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeRequest::key() const
    return self.uglySide.call('ritual_ZNK26QWebSocketHandshakeRequest3keyEv')

  def origin(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeRequest::origin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#origin

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeRequest::origin() const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest6originEv',
    )

  def protocols(self) -> QStringList:
    """
    Calls Qt's 'QList<QString> QWebSocketHandshakeRequest::protocols()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#protocols

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QString> QWebSocketHandshakeRequest::protocols() const
    address = self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest9protocolsEv',
    )
    return QStringList._cuteOwning(address)

  def extensions(self) -> QStringList:
    """
    Calls Qt's 'QList<QString> QWebSocketHandshakeRequest::extensions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#extensions

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QString> QWebSocketHandshakeRequest::extensions() const
    address = self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest10extensionsEv',
    )
    return QStringList._cuteOwning(address)

  def requestUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QWebSocketHandshakeRequest::requestUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#requestUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QWebSocketHandshakeRequest::requestUrl() const
    address = self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest10requestUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def resourceName(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeRequest::resourceName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#resourceName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeRequest::resourceName() const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest12resourceNameEv',
    )

  def host(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeRequest::host() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#host

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeRequest::host() const
    return self.uglySide.call(
        'ritual_ZNK26QWebSocketHandshakeRequest4hostEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_port.SET
  def _setM_port(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWebSocketHandshakeRequest::m_port'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_port', value, int)
    #  writes the data member int QWebSocketHandshakeRequest::m_port
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest6m_port', value,
    )

  @m_isSecure.SET
  def _setM_isSecure(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketHandshakeRequest::m_isSecure'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSecure', value, bool)
    #  writes the data member bool QWebSocketHandshakeRequest::m_isSecure
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest10m_isSecure', value,
    )

  @m_isValid.SET
  def _setM_isValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketHandshakeRequest::m_isValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isValid', value, bool)
    #  writes the data member bool QWebSocketHandshakeRequest::m_isValid
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest9m_isValid', value,
    )

  @m_parser.SET
  def _setM_parser(self, value: QHttpHeaderParser) -> None:
    """
    Writes Qt's data member 'QHttpHeaderParser
    QWebSocketHandshakeRequest::m_parser'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QHttpHeaderParser
    if not isinstance(value, QHttpHeaderParser):
      raise TypeException('m_parser', value, QHttpHeaderParser)
    #  writes the data member QHttpHeaderParser
    #      QWebSocketHandshakeRequest::m_parser
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest8m_parser',
        self._valueOf(value),
    )

  @m_key.SET
  def _setM_key(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketHandshakeRequest::m_key'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_key', value, str)
    #  writes the data member QString QWebSocketHandshakeRequest::m_key
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest5m_key', value,
    )

  @m_origin.SET
  def _setM_origin(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWebSocketHandshakeRequest::m_origin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_origin', value, str)
    #  writes the data member QString QWebSocketHandshakeRequest::m_origin
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest8m_origin', value,
    )

  @m_protocols.SET
  def _setM_protocols(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QList<QString>
    QWebSocketHandshakeRequest::m_protocols'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_protocols', value, QStringList)
    #  writes the data member QList<QString>
    #      QWebSocketHandshakeRequest::m_protocols
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest11m_protocols',
        self._valueOf(value),
    )

  @m_extensions.SET
  def _setM_extensions(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QList<QString>
    QWebSocketHandshakeRequest::m_extensions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_extensions', value, QStringList)
    #  writes the data member QList<QString>
    #      QWebSocketHandshakeRequest::m_extensions
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest12m_extensions',
        self._valueOf(value),
    )

  @m_requestUrl.SET
  def _setM_requestUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QWebSocketHandshakeRequest::m_requestUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_requestUrl', value, QUrl)
    #  writes the data member QUrl QWebSocketHandshakeRequest::m_requestUrl
    self.uglySide.call(
        'ritual_set_26QWebSocketHandshakeRequest12m_requestUrl',
        self._valueOf(value),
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

  @overload(int, bool)
  def __init__(self, port: int, isSecure: bool) -> None:
    """
    Notes what was given, for Qt's
    'QWebSocketHandshakeRequest::QWebSocketHandshakeRequest(int port, bool
    isSecure)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html

    Parameters
    ----------

    port : int
      Passed on as it is.

    isSecure : bool
      Passed on as it is.
    """
    #  QWebSocketHandshakeRequest::QWebSocketHandshakeRequest(int port, bool
    #      isSecure)
    self._noteCreation(QWebSocketHandshakeRequest, lambda: Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN26QWebSocketHandshakeRequestC1Eib',
        port, isSecure,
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QWebSocketHandshakeRequest::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#clear
    """
    #  void QWebSocketHandshakeRequest::clear()
    self.uglySide.call('ritual_ZN26QWebSocketHandshakeRequest5clearEv')

  @overload(QByteArrayView, int)
  def readHandshake(
      self,
      header: QByteArrayView,
      maxHeaderLineLength: int,
  ) -> None:
    """
    Calls Qt's 'void QWebSocketHandshakeRequest::readHandshake(QByteArrayView
    header, int maxHeaderLineLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakerequest.html#readHandshake

    Parameters
    ----------

    header : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    maxHeaderLineLength : int
      Passed on as it is.
    """
    #  void QWebSocketHandshakeRequest::readHandshake(QByteArrayView header,
    #      int maxHeaderLineLength)
    self.uglySide.call(
        'ritual_ZN26QWebSocketHandshakeRequest13readHandshakeE14QByteArrayV'
        'iewi',
        self._valueOf(header), maxHeaderLineLength,
    )

  @staticmethod
  def versions(*__, **_) -> Never:
    """
    Qt's 'QList<QWebSocketProtocol::Version>
    QWebSocketHandshakeRequest::versions() const': gives a list of the enum
    'QWebSocketProtocol::Version', which no class declares, so no class has
    the rituals of its list.
    """
    raise NotImplementedError(
        "'QWebSocketHandshakeRequest.versions' has no cute function yet. "
        "Qt's 'QList<QWebSocketProtocol::Version> "
        "QWebSocketHandshakeRequest::versions() const': gives a list of the "
        "enum 'QWebSocketProtocol::Version', which no class declares, so no "
        "class has the rituals of its list.")
