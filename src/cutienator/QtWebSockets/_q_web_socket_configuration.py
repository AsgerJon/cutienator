"""
QWebSocketConfiguration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocket_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QWebSocketConfiguration to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebSocketConfiguration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebSocketConfiguration: a plain Python object
  standing in front of one C++ QWebSocketConfiguration.

  What exists
  -----------

  No function of Qt's QWebSocketConfiguration yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QWebSocketConfiguration that Python can read are attributes, 5 in all:
  'm_sslConfiguration', 'm_ignoredSslErrors', 'm_ignoreSslErrors', 'm_proxy',
  'm_pSocket'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 3 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWebSocketConfiguration is created at the first use, not by
    'QWebSocketConfiguration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebSocketConfiguration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketConfiguration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketConfiguration, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sslConfiguration = Field()
  m_ignoredSslErrors = Field()
  m_ignoreSslErrors = Field()
  m_proxy = Field()
  m_pSocket = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sslConfiguration.GET
  def _getM_sslConfiguration(self) -> QSslConfiguration:
    """
    Reads Qt's data member 'QSslConfiguration
    QWebSocketConfiguration::m_sslConfiguration' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebSocketConfiguration. It keeps this object alive while it is held.
    """
    #  reads the data member QSslConfiguration
    #      QWebSocketConfiguration::m_sslConfiguration
    address = self.uglySide.call(
        'ritual_get_23QWebSocketConfiguration18m_sslConfiguration',
    )
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteInside(address, self)

  @m_ignoredSslErrors.GET
  def _getM_ignoredSslErrors(self) -> QList[QSslError]:
    """
    Reads Qt's data member 'QList<QSslError>
    QWebSocketConfiguration::m_ignoredSslErrors' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebSocketConfiguration. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslError>
    #      QWebSocketConfiguration::m_ignoredSslErrors
    address = self.uglySide.call(
        'ritual_get_23QWebSocketConfiguration18m_ignoredSslErrors',
    )
    from ..QtNetwork import QSslError
    return QList[QSslError]._cuteInside(address, self)

  @m_ignoreSslErrors.GET
  def _getM_ignoreSslErrors(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketConfiguration::m_ignoreSslErrors'.
    """
    #  reads the data member bool QWebSocketConfiguration::m_ignoreSslErrors
    return self.uglySide.call(
        'ritual_get_23QWebSocketConfiguration17m_ignoreSslErrors',
    )

  @m_proxy.GET
  def _getM_proxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy QWebSocketConfiguration::m_proxy'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWebSocketConfiguration. It keeps this object
    alive while it is held.
    """
    #  reads the data member QNetworkProxy QWebSocketConfiguration::m_proxy
    address = self.uglySide.call(
        'ritual_get_23QWebSocketConfiguration7m_proxy',
    )
    from ..QtNetwork import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @m_pSocket.GET
  def _getM_pSocket(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket * QWebSocketConfiguration::m_pSocket'.
    """
    #  reads the data member QTcpSocket * QWebSocketConfiguration::m_pSocket
    address = self.uglySide.call(
        'ritual_get_23QWebSocketConfiguration9m_pSocket',
    )
    from ..QtNetwork import QTcpSocket
    return QTcpSocket._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sslConfiguration.SET
  def _setM_sslConfiguration(self, value: QSslConfiguration) -> None:
    """
    Writes Qt's data member 'QSslConfiguration
    QWebSocketConfiguration::m_sslConfiguration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QSslConfiguration
    if not isinstance(value, QSslConfiguration):
      raise TypeException('m_sslConfiguration', value, QSslConfiguration)
    #  writes the data member QSslConfiguration
    #      QWebSocketConfiguration::m_sslConfiguration
    self.uglySide.call(
        'ritual_set_23QWebSocketConfiguration18m_sslConfiguration',
        self._valueOf(value),
    )

  @m_ignoredSslErrors.SET
  def _setM_ignoredSslErrors(self, value: QList[QSslError]) -> None:
    """
    Writes Qt's data member 'QList<QSslError>
    QWebSocketConfiguration::m_ignoredSslErrors'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QSslError
    if isinstance(value, (list, tuple)):
      value = QList[QSslError](value)
    if not isinstance(value, QList[QSslError]):
      raise TypeException('m_ignoredSslErrors', value, QList[QSslError])
    #  writes the data member QList<QSslError>
    #      QWebSocketConfiguration::m_ignoredSslErrors
    self.uglySide.call(
        'ritual_set_23QWebSocketConfiguration18m_ignoredSslErrors',
        self._valueOf(value),
    )

  @m_ignoreSslErrors.SET
  def _setM_ignoreSslErrors(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebSocketConfiguration::m_ignoreSslErrors'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_ignoreSslErrors', value, bool)
    #  writes the data member bool QWebSocketConfiguration::m_ignoreSslErrors
    self.uglySide.call(
        'ritual_set_23QWebSocketConfiguration17m_ignoreSslErrors', value,
    )

  @m_proxy.SET
  def _setM_proxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy QWebSocketConfiguration::m_proxy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('m_proxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy QWebSocketConfiguration::m_proxy
    self.uglySide.call(
        'ritual_set_23QWebSocketConfiguration7m_proxy', self._valueOf(value),
    )

  @m_pSocket.SET
  def _setM_pSocket(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket *
    QWebSocketConfiguration::m_pSocket'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('m_pSocket', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket * QWebSocketConfiguration::m_pSocket
    self.uglySide.call(
        'ritual_set_23QWebSocketConfiguration9m_pSocket',
        self._addressOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebSocketConfiguration::QWebSocketConfiguration()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketconfiguration.html
    """
    #  QWebSocketConfiguration::QWebSocketConfiguration()
    self._noteCreation(QWebSocketConfiguration, lambda: Rituals.callFrom(
        'QtWebSockets', 'ritual_ZN23QWebSocketConfigurationC1Ev',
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
