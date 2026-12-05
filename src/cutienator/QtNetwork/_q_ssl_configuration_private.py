"""
QSslConfigurationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsslconfiguration_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSslConfigurationPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QMap, QSharedData
from . import QSsl, QSslConfiguration, QSslSocket

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSslConfigurationPrivate(QSharedData):
  """
  The cute side of Qt's QSslConfigurationPrivate: a plain Python object
  standing in front of one C++ QSslConfigurationPrivate.

  It is built on the cute 'QSharedData', as Qt's QSslConfigurationPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QSslConfigurationPrivate around as a copy, so every C++
  QSslConfigurationPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSslConfigurationPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'peerSessionWasShared'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSslConfigurationPrivate that Python can read are attributes, 29 in all:
  'peerCertificate', 'peerCertificateChain', 'localCertificateChain',
  'privateKey', 'sessionCipher', 'sessionProtocol', 'ciphers',
  'caCertificates', 'protocol', 'peerVerifyMode', 'peerVerifyDepth',
  'allowRootCertOnDemandLoading', 'peerSessionShared', 'sslOptions',
  'ellipticCurves', 'dhParams', 'backendConfig', 'sslSession',
  'sslSessionTicketLifeTimeHint', 'ephemeralServerKey',
  'preSharedKeyIdentityHint', 'nextAllowedProtocols',
  'nextNegotiatedProtocol', 'nextProtocolNegotiationStatus',
  'keyingMaterial', 'dtlsCookieEnabled', 'ocspStaplingEnabled',
  'reportFromCallback', 'missingCertIsFatal'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSslConfigurationPrivate::~QSslConfigurationPrivate()': the
    destructor: Python removes its C++ QSslConfigurationPrivate by it, and
    has no other use for it.

  What has no ritual
  ------------------

  6 of the 9 functions Qt declares: 5 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QSslConfigurationPrivate.

  What to expect
  --------------

  - The C++ QSslConfigurationPrivate is created at the first use, not by
    'QSslConfigurationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSslConfigurationPrivate back gives a copy the ritual
    made for Python, in a new cute QSslConfigurationPrivate.
  - Each name of Qt's QSslConfigurationPrivate that has no cute function yet,
    'deepCopyDefaultConfiguration', 'defaultConfiguration',
    'defaultDtlsConfiguration', 'setDefaultConfiguration',
    'setDefaultDtlsConfiguration', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSslConfiguration)
  def peerSessionWasShared(configuration: QSslConfiguration) -> bool:
    """
    Calls Qt's 'bool QSslConfigurationPrivate::peerSessionWasShared(const
    QSslConfiguration &configuration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslconfigurationprivate.html#peerSessionWasShared

    Parameters
    ----------

    configuration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  bool QSslConfigurationPrivate::peerSessionWasShared(const
    #      QSslConfiguration &configuration)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN24QSslConfigurationPrivate20peerSessionWasSharedERK17QSsl'
        'Configuration',
        CuteMixin._valueOf(configuration),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslConfigurationPrivate'

  #  Qt's '~QSslConfigurationPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QSslConfigurationPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSslConfigurationPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslConfigurationPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  peerCertificate = Field()
  peerCertificateChain = Field()
  localCertificateChain = Field()
  privateKey = Field()
  sessionCipher = Field()
  sessionProtocol = Field()
  ciphers = Field()
  caCertificates = Field()
  protocol = Field()
  peerVerifyMode = Field()
  peerVerifyDepth = Field()
  allowRootCertOnDemandLoading = Field()
  peerSessionShared = Field()
  sslOptions = Field()
  ellipticCurves = Field()
  dhParams = Field()
  backendConfig = Field()
  sslSession = Field()
  sslSessionTicketLifeTimeHint = Field()
  ephemeralServerKey = Field()
  preSharedKeyIdentityHint = Field()
  nextAllowedProtocols = Field()
  nextNegotiatedProtocol = Field()
  nextProtocolNegotiationStatus = Field()
  keyingMaterial = Field()
  dtlsCookieEnabled = Field()
  ocspStaplingEnabled = Field()
  reportFromCallback = Field()
  missingCertIsFatal = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @peerCertificate.GET
  def _getPeerCertificate(self) -> QSslCertificate:
    """
    Reads Qt's data member 'QSslCertificate
    QSslConfigurationPrivate::peerCertificate' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslCertificate
    #      QSslConfigurationPrivate::peerCertificate
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate15peerCertificate',
    )
    from . import QSslCertificate
    return QSslCertificate._cuteInside(address, self)

  @peerCertificateChain.GET
  def _getPeerCertificateChain(self) -> QList[QSslCertificate]:
    """
    Reads Qt's data member 'QList<QSslCertificate>
    QSslConfigurationPrivate::peerCertificateChain' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslCertificate>
    #      QSslConfigurationPrivate::peerCertificateChain
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate20peerCertificateChain',
    )
    from . import QSslCertificate
    return QList[QSslCertificate]._cuteInside(address, self)

  @localCertificateChain.GET
  def _getLocalCertificateChain(self) -> QList[QSslCertificate]:
    """
    Reads Qt's data member 'QList<QSslCertificate>
    QSslConfigurationPrivate::localCertificateChain' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslCertificate>
    #      QSslConfigurationPrivate::localCertificateChain
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate21localCertificateChain',
    )
    from . import QSslCertificate
    return QList[QSslCertificate]._cuteInside(address, self)

  @privateKey.GET
  def _getPrivateKey(self) -> QSslKey:
    """
    Reads Qt's data member 'QSslKey QSslConfigurationPrivate::privateKey' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSslConfigurationPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSslKey QSslConfigurationPrivate::privateKey
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate10privateKey',
    )
    from . import QSslKey
    return QSslKey._cuteInside(address, self)

  @sessionCipher.GET
  def _getSessionCipher(self) -> QSslCipher:
    """
    Reads Qt's data member 'QSslCipher
    QSslConfigurationPrivate::sessionCipher' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslCipher
    #      QSslConfigurationPrivate::sessionCipher
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate13sessionCipher',
    )
    from . import QSslCipher
    return QSslCipher._cuteInside(address, self)

  @sessionProtocol.GET
  def _getSessionProtocol(self) -> QSsl.SslProtocol:
    """
    Reads Qt's data member 'QSsl::SslProtocol
    QSslConfigurationPrivate::sessionProtocol'.
    """
    #  reads the data member QSsl::SslProtocol
    #      QSslConfigurationPrivate::sessionProtocol
    return QSsl.SslProtocol(self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate15sessionProtocol',
    ))

  @ciphers.GET
  def _getCiphers(self) -> QList[QSslCipher]:
    """
    Reads Qt's data member 'QList<QSslCipher>
    QSslConfigurationPrivate::ciphers' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslCipher>
    #      QSslConfigurationPrivate::ciphers
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate7ciphers',
    )
    from . import QSslCipher
    return QList[QSslCipher]._cuteInside(address, self)

  @caCertificates.GET
  def _getCaCertificates(self) -> QList[QSslCertificate]:
    """
    Reads Qt's data member 'QList<QSslCertificate>
    QSslConfigurationPrivate::caCertificates' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslCertificate>
    #      QSslConfigurationPrivate::caCertificates
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate14caCertificates',
    )
    from . import QSslCertificate
    return QList[QSslCertificate]._cuteInside(address, self)

  @protocol.GET
  def _getProtocol(self) -> QSsl.SslProtocol:
    """
    Reads Qt's data member 'QSsl::SslProtocol
    QSslConfigurationPrivate::protocol'.
    """
    #  reads the data member QSsl::SslProtocol
    #      QSslConfigurationPrivate::protocol
    return QSsl.SslProtocol(self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate8protocol',
    ))

  @peerVerifyMode.GET
  def _getPeerVerifyMode(self) -> QSslSocket.PeerVerifyMode:
    """
    Reads Qt's data member 'QSslSocket::PeerVerifyMode
    QSslConfigurationPrivate::peerVerifyMode'.
    """
    #  reads the data member QSslSocket::PeerVerifyMode
    #      QSslConfigurationPrivate::peerVerifyMode
    return QSslSocket.PeerVerifyMode(self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate14peerVerifyMode',
    ))

  @peerVerifyDepth.GET
  def _getPeerVerifyDepth(self) -> int:
    """
    Reads Qt's data member 'int QSslConfigurationPrivate::peerVerifyDepth'.
    """
    #  reads the data member int QSslConfigurationPrivate::peerVerifyDepth
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate15peerVerifyDepth',
    )

  @allowRootCertOnDemandLoading.GET
  def _getAllowRootCertOnDemandLoading(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslConfigurationPrivate::allowRootCertOnDemandLoading'.
    """
    #  reads the data member bool
    #      QSslConfigurationPrivate::allowRootCertOnDemandLoading
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate28allowRootCertOnDemandLoadin'
        'g',
    )

  @peerSessionShared.GET
  def _getPeerSessionShared(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslConfigurationPrivate::peerSessionShared'.
    """
    #  reads the data member bool QSslConfigurationPrivate::peerSessionShared
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate17peerSessionShared',
    )

  @sslOptions.GET
  def _getSslOptions(self) -> QSsl.SslOptions:
    """
    Reads Qt's data member 'QSsl::SslOptions
    QSslConfigurationPrivate::sslOptions'.
    """
    #  reads the data member QSsl::SslOptions
    #      QSslConfigurationPrivate::sslOptions
    return QSsl.SslOptions(self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate10sslOptions',
    ))

  @ellipticCurves.GET
  def _getEllipticCurves(self) -> QList[QSslEllipticCurve]:
    """
    Reads Qt's data member 'QList<QSslEllipticCurve>
    QSslConfigurationPrivate::ellipticCurves' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslEllipticCurve>
    #      QSslConfigurationPrivate::ellipticCurves
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate14ellipticCurves',
    )
    from . import QSslEllipticCurve
    return QList[QSslEllipticCurve]._cuteInside(address, self)

  @dhParams.GET
  def _getDhParams(self) -> QSslDiffieHellmanParameters:
    """
    Reads Qt's data member 'QSslDiffieHellmanParameters
    QSslConfigurationPrivate::dhParams' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslDiffieHellmanParameters
    #      QSslConfigurationPrivate::dhParams
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate8dhParams',
    )
    from . import QSslDiffieHellmanParameters
    return QSslDiffieHellmanParameters._cuteInside(address, self)

  @backendConfig.GET
  def _getBackendConfig(self) -> QMap[QByteArray, QVariant]:
    """
    Reads Qt's data member 'QMap<QByteArray, QVariant>
    QSslConfigurationPrivate::backendConfig' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QByteArray, QVariant>
    #      QSslConfigurationPrivate::backendConfig
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate13backendConfig',
    )
    from ..QtCore import QVariant
    return QMap[QByteArray, QVariant]._cuteInside(address, self)

  @sslSession.GET
  def _getSslSession(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSslConfigurationPrivate::sslSession'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSslConfigurationPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QSslConfigurationPrivate::sslSession
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate10sslSession',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sslSessionTicketLifeTimeHint.GET
  def _getSslSessionTicketLifeTimeHint(self) -> int:
    """
    Reads Qt's data member 'int
    QSslConfigurationPrivate::sslSessionTicketLifeTimeHint'.
    """
    #  reads the data member int
    #      QSslConfigurationPrivate::sslSessionTicketLifeTimeHint
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate28sslSessionTicketLifeTimeHin'
        't',
    )

  @ephemeralServerKey.GET
  def _getEphemeralServerKey(self) -> QSslKey:
    """
    Reads Qt's data member 'QSslKey
    QSslConfigurationPrivate::ephemeralServerKey' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslKey
    #      QSslConfigurationPrivate::ephemeralServerKey
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate18ephemeralServerKey',
    )
    from . import QSslKey
    return QSslKey._cuteInside(address, self)

  @preSharedKeyIdentityHint.GET
  def _getPreSharedKeyIdentityHint(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSslConfigurationPrivate::preSharedKeyIdentityHint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSslConfigurationPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSslConfigurationPrivate::preSharedKeyIdentityHint
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate24preSharedKeyIdentityHint',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @nextAllowedProtocols.GET
  def _getNextAllowedProtocols(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray>
    QSslConfigurationPrivate::nextAllowedProtocols' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QByteArray>
    #      QSslConfigurationPrivate::nextAllowedProtocols
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate20nextAllowedProtocols',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @nextNegotiatedProtocol.GET
  def _getNextNegotiatedProtocol(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSslConfigurationPrivate::nextNegotiatedProtocol' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QSslConfigurationPrivate::nextNegotiatedProtocol
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate22nextNegotiatedProtocol',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @nextProtocolNegotiationStatus.GET
  def _getNextProtocolNegotiationStatus(
      self,
  ) -> QSslConfiguration.NextProtocolNegotiationStatus:
    """
    Reads Qt's data member 'QSslConfiguration::NextProtocolNegotiationStatus
    QSslConfigurationPrivate::nextProtocolNegotiationStatus'.
    """
    #  reads the data member QSslConfiguration::NextProtocolNegotiationStatus
    #      QSslConfigurationPrivate::nextProtocolNegotiationStatus
    return QSslConfiguration.NextProtocolNegotiationStatus(
        self.uglySide.call(
            'ritual_get_24QSslConfigurationPrivate29nextProtocolNegotiation'
            'Status',
        ))

  @keyingMaterial.GET
  def _getKeyingMaterial(self) -> QList[QSslKeyingMaterial]:
    """
    Reads Qt's data member 'QList<QSslKeyingMaterial>
    QSslConfigurationPrivate::keyingMaterial' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSslConfigurationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslKeyingMaterial>
    #      QSslConfigurationPrivate::keyingMaterial
    address = self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate14keyingMaterial',
    )
    from . import QSslKeyingMaterial
    return QList[QSslKeyingMaterial]._cuteInside(address, self)

  @dtlsCookieEnabled.GET
  def _getDtlsCookieEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslConfigurationPrivate::dtlsCookieEnabled'.
    """
    #  reads the data member bool QSslConfigurationPrivate::dtlsCookieEnabled
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate17dtlsCookieEnabled',
    )

  @ocspStaplingEnabled.GET
  def _getOcspStaplingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslConfigurationPrivate::ocspStaplingEnabled'.
    """
    #  reads the data member bool
    #      QSslConfigurationPrivate::ocspStaplingEnabled
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate19ocspStaplingEnabled',
    )

  @reportFromCallback.GET
  def _getReportFromCallback(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslConfigurationPrivate::reportFromCallback'.
    """
    #  reads the data member bool
    #      QSslConfigurationPrivate::reportFromCallback
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate18reportFromCallback',
    )

  @missingCertIsFatal.GET
  def _getMissingCertIsFatal(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslConfigurationPrivate::missingCertIsFatal'.
    """
    #  reads the data member bool
    #      QSslConfigurationPrivate::missingCertIsFatal
    return self.uglySide.call(
        'ritual_get_24QSslConfigurationPrivate18missingCertIsFatal',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @peerCertificate.SET
  def _setPeerCertificate(self, value: QSslCertificate) -> None:
    """
    Writes Qt's data member 'QSslCertificate
    QSslConfigurationPrivate::peerCertificate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSslCertificate
    if not isinstance(value, QSslCertificate):
      raise TypeException('peerCertificate', value, QSslCertificate)
    #  writes the data member QSslCertificate
    #      QSslConfigurationPrivate::peerCertificate
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate15peerCertificate',
        self._valueOf(value),
    )

  @peerCertificateChain.SET
  def _setPeerCertificateChain(self, value: QList[QSslCertificate]) -> None:
    """
    Writes Qt's data member 'QList<QSslCertificate>
    QSslConfigurationPrivate::peerCertificateChain'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSslCertificate
    if isinstance(value, (list, tuple)):
      value = QList[QSslCertificate](value)
    if not isinstance(value, QList[QSslCertificate]):
      raise TypeException(
          'peerCertificateChain', value, QList[QSslCertificate])
    #  writes the data member QList<QSslCertificate>
    #      QSslConfigurationPrivate::peerCertificateChain
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate20peerCertificateChain',
        self._valueOf(value),
    )

  @localCertificateChain.SET
  def _setLocalCertificateChain(self, value: QList[QSslCertificate]) -> None:
    """
    Writes Qt's data member 'QList<QSslCertificate>
    QSslConfigurationPrivate::localCertificateChain'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSslCertificate
    if isinstance(value, (list, tuple)):
      value = QList[QSslCertificate](value)
    if not isinstance(value, QList[QSslCertificate]):
      raise TypeException(
          'localCertificateChain', value, QList[QSslCertificate])
    #  writes the data member QList<QSslCertificate>
    #      QSslConfigurationPrivate::localCertificateChain
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate21localCertificateChain',
        self._valueOf(value),
    )

  @privateKey.SET
  def _setPrivateKey(self, value: QSslKey) -> None:
    """
    Writes Qt's data member 'QSslKey QSslConfigurationPrivate::privateKey'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSslKey
    if not isinstance(value, QSslKey):
      raise TypeException('privateKey', value, QSslKey)
    #  writes the data member QSslKey QSslConfigurationPrivate::privateKey
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate10privateKey',
        self._valueOf(value),
    )

  @sessionCipher.SET
  def _setSessionCipher(self, value: QSslCipher) -> None:
    """
    Writes Qt's data member 'QSslCipher
    QSslConfigurationPrivate::sessionCipher'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSslCipher
    if not isinstance(value, QSslCipher):
      raise TypeException('sessionCipher', value, QSslCipher)
    #  writes the data member QSslCipher
    #      QSslConfigurationPrivate::sessionCipher
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate13sessionCipher',
        self._valueOf(value),
    )

  @sessionProtocol.SET
  def _setSessionProtocol(self, value: QSsl.SslProtocol) -> None:
    """
    Writes Qt's data member 'QSsl::SslProtocol
    QSslConfigurationPrivate::sessionProtocol'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSsl.SslProtocol):
      raise TypeException('sessionProtocol', value, QSsl.SslProtocol)
    #  writes the data member QSsl::SslProtocol
    #      QSslConfigurationPrivate::sessionProtocol
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate15sessionProtocol',
        value.value,
    )

  @ciphers.SET
  def _setCiphers(self, value: QList[QSslCipher]) -> None:
    """
    Writes Qt's data member 'QList<QSslCipher>
    QSslConfigurationPrivate::ciphers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSslCipher
    if isinstance(value, (list, tuple)):
      value = QList[QSslCipher](value)
    if not isinstance(value, QList[QSslCipher]):
      raise TypeException('ciphers', value, QList[QSslCipher])
    #  writes the data member QList<QSslCipher>
    #      QSslConfigurationPrivate::ciphers
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate7ciphers',
        self._valueOf(value),
    )

  @caCertificates.SET
  def _setCaCertificates(self, value: QList[QSslCertificate]) -> None:
    """
    Writes Qt's data member 'QList<QSslCertificate>
    QSslConfigurationPrivate::caCertificates'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSslCertificate
    if isinstance(value, (list, tuple)):
      value = QList[QSslCertificate](value)
    if not isinstance(value, QList[QSslCertificate]):
      raise TypeException('caCertificates', value, QList[QSslCertificate])
    #  writes the data member QList<QSslCertificate>
    #      QSslConfigurationPrivate::caCertificates
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate14caCertificates',
        self._valueOf(value),
    )

  @protocol.SET
  def _setProtocol(self, value: QSsl.SslProtocol) -> None:
    """
    Writes Qt's data member 'QSsl::SslProtocol
    QSslConfigurationPrivate::protocol'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSsl.SslProtocol):
      raise TypeException('protocol', value, QSsl.SslProtocol)
    #  writes the data member QSsl::SslProtocol
    #      QSslConfigurationPrivate::protocol
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate8protocol', value.value,
    )

  @peerVerifyMode.SET
  def _setPeerVerifyMode(self, value: QSslSocket.PeerVerifyMode) -> None:
    """
    Writes Qt's data member 'QSslSocket::PeerVerifyMode
    QSslConfigurationPrivate::peerVerifyMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSslSocket.PeerVerifyMode):
      raise TypeException('peerVerifyMode', value, QSslSocket.PeerVerifyMode)
    #  writes the data member QSslSocket::PeerVerifyMode
    #      QSslConfigurationPrivate::peerVerifyMode
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate14peerVerifyMode', value.value,
    )

  @peerVerifyDepth.SET
  def _setPeerVerifyDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSslConfigurationPrivate::peerVerifyDepth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('peerVerifyDepth', value, int)
    #  writes the data member int QSslConfigurationPrivate::peerVerifyDepth
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate15peerVerifyDepth', value,
    )

  @allowRootCertOnDemandLoading.SET
  def _setAllowRootCertOnDemandLoading(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslConfigurationPrivate::allowRootCertOnDemandLoading'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowRootCertOnDemandLoading', value, bool)
    #  writes the data member bool
    #      QSslConfigurationPrivate::allowRootCertOnDemandLoading
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate28allowRootCertOnDemandLoadin'
        'g',
        value,
    )

  @peerSessionShared.SET
  def _setPeerSessionShared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslConfigurationPrivate::peerSessionShared'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('peerSessionShared', value, bool)
    #  writes the data member bool
    #      QSslConfigurationPrivate::peerSessionShared
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate17peerSessionShared', value,
    )

  @sslOptions.SET
  def _setSslOptions(self, value: QSsl.SslOptions) -> None:
    """
    Writes Qt's data member 'QSsl::SslOptions
    QSslConfigurationPrivate::sslOptions'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSsl.SslOptions):
      raise TypeException('sslOptions', value, QSsl.SslOptions)
    #  writes the data member QSsl::SslOptions
    #      QSslConfigurationPrivate::sslOptions
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate10sslOptions', value.value,
    )

  @ellipticCurves.SET
  def _setEllipticCurves(self, value: QList[QSslEllipticCurve]) -> None:
    """
    Writes Qt's data member 'QList<QSslEllipticCurve>
    QSslConfigurationPrivate::ellipticCurves'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSslEllipticCurve
    if isinstance(value, (list, tuple)):
      value = QList[QSslEllipticCurve](value)
    if not isinstance(value, QList[QSslEllipticCurve]):
      raise TypeException('ellipticCurves', value, QList[QSslEllipticCurve])
    #  writes the data member QList<QSslEllipticCurve>
    #      QSslConfigurationPrivate::ellipticCurves
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate14ellipticCurves',
        self._valueOf(value),
    )

  @dhParams.SET
  def _setDhParams(self, value: QSslDiffieHellmanParameters) -> None:
    """
    Writes Qt's data member 'QSslDiffieHellmanParameters
    QSslConfigurationPrivate::dhParams'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSslDiffieHellmanParameters
    if not isinstance(value, QSslDiffieHellmanParameters):
      raise TypeException('dhParams', value, QSslDiffieHellmanParameters)
    #  writes the data member QSslDiffieHellmanParameters
    #      QSslConfigurationPrivate::dhParams
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate8dhParams',
        self._valueOf(value),
    )

  @backendConfig.SET
  def _setBackendConfig(self, value: QMap[QByteArray, QVariant]) -> None:
    """
    Writes Qt's data member 'QMap<QByteArray, QVariant>
    QSslConfigurationPrivate::backendConfig'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[QByteArray, QVariant](value)
    if not isinstance(value, QMap[QByteArray, QVariant]):
      raise TypeException('backendConfig', value, QMap[QByteArray, QVariant])
    #  writes the data member QMap<QByteArray, QVariant>
    #      QSslConfigurationPrivate::backendConfig
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate13backendConfig',
        self._valueOf(value),
    )

  @sslSession.SET
  def _setSslSession(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslConfigurationPrivate::sslSession'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('sslSession', value, QByteArray)
    #  writes the data member QByteArray QSslConfigurationPrivate::sslSession
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate10sslSession',
        self._valueOf(value),
    )

  @sslSessionTicketLifeTimeHint.SET
  def _setSslSessionTicketLifeTimeHint(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSslConfigurationPrivate::sslSessionTicketLifeTimeHint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sslSessionTicketLifeTimeHint', value, int)
    #  writes the data member int
    #      QSslConfigurationPrivate::sslSessionTicketLifeTimeHint
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate28sslSessionTicketLifeTimeHin'
        't',
        value,
    )

  @ephemeralServerKey.SET
  def _setEphemeralServerKey(self, value: QSslKey) -> None:
    """
    Writes Qt's data member 'QSslKey
    QSslConfigurationPrivate::ephemeralServerKey'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSslKey
    if not isinstance(value, QSslKey):
      raise TypeException('ephemeralServerKey', value, QSslKey)
    #  writes the data member QSslKey
    #      QSslConfigurationPrivate::ephemeralServerKey
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate18ephemeralServerKey',
        self._valueOf(value),
    )

  @preSharedKeyIdentityHint.SET
  def _setPreSharedKeyIdentityHint(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslConfigurationPrivate::preSharedKeyIdentityHint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('preSharedKeyIdentityHint', value, QByteArray)
    #  writes the data member QByteArray
    #      QSslConfigurationPrivate::preSharedKeyIdentityHint
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate24preSharedKeyIdentityHint',
        self._valueOf(value),
    )

  @nextAllowedProtocols.SET
  def _setNextAllowedProtocols(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QSslConfigurationPrivate::nextAllowedProtocols'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('nextAllowedProtocols', value, QList[QByteArray])
    #  writes the data member QList<QByteArray>
    #      QSslConfigurationPrivate::nextAllowedProtocols
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate20nextAllowedProtocols',
        self._valueOf(value),
    )

  @nextNegotiatedProtocol.SET
  def _setNextNegotiatedProtocol(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslConfigurationPrivate::nextNegotiatedProtocol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('nextNegotiatedProtocol', value, QByteArray)
    #  writes the data member QByteArray
    #      QSslConfigurationPrivate::nextNegotiatedProtocol
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate22nextNegotiatedProtocol',
        self._valueOf(value),
    )

  @nextProtocolNegotiationStatus.SET
  def _setNextProtocolNegotiationStatus(
      self,
      value: QSslConfiguration.NextProtocolNegotiationStatus,
  ) -> None:
    """
    Writes Qt's data member 'QSslConfiguration::NextProtocolNegotiationStatus
    QSslConfigurationPrivate::nextProtocolNegotiationStatus'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSslConfiguration.NextProtocolNegotiationStatus):
      raise TypeException(
          'nextProtocolNegotiationStatus', value, QSslConfiguration.NextProtocolNegotiationStatus)
    #  writes the data member
    #      QSslConfiguration::NextProtocolNegotiationStatus
    #      QSslConfigurationPrivate::nextProtocolNegotiationStatus
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate29nextProtocolNegotiationStat'
        'us',
        value.value,
    )

  @keyingMaterial.SET
  def _setKeyingMaterial(self, value: QList[QSslKeyingMaterial]) -> None:
    """
    Writes Qt's data member 'QList<QSslKeyingMaterial>
    QSslConfigurationPrivate::keyingMaterial'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSslKeyingMaterial
    if isinstance(value, (list, tuple)):
      value = QList[QSslKeyingMaterial](value)
    if not isinstance(value, QList[QSslKeyingMaterial]):
      raise TypeException('keyingMaterial', value, QList[QSslKeyingMaterial])
    #  writes the data member QList<QSslKeyingMaterial>
    #      QSslConfigurationPrivate::keyingMaterial
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate14keyingMaterial',
        self._valueOf(value),
    )

  @dtlsCookieEnabled.SET
  def _setDtlsCookieEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslConfigurationPrivate::dtlsCookieEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dtlsCookieEnabled', value, bool)
    #  writes the data member bool
    #      QSslConfigurationPrivate::dtlsCookieEnabled
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate17dtlsCookieEnabled', value,
    )

  @ocspStaplingEnabled.SET
  def _setOcspStaplingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslConfigurationPrivate::ocspStaplingEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ocspStaplingEnabled', value, bool)
    #  writes the data member bool
    #      QSslConfigurationPrivate::ocspStaplingEnabled
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate19ocspStaplingEnabled', value,
    )

  @reportFromCallback.SET
  def _setReportFromCallback(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslConfigurationPrivate::reportFromCallback'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reportFromCallback', value, bool)
    #  writes the data member bool
    #      QSslConfigurationPrivate::reportFromCallback
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate18reportFromCallback', value,
    )

  @missingCertIsFatal.SET
  def _setMissingCertIsFatal(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslConfigurationPrivate::missingCertIsFatal'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('missingCertIsFatal', value, bool)
    #  writes the data member bool
    #      QSslConfigurationPrivate::missingCertIsFatal
    self.uglySide.call(
        'ritual_set_24QSslConfigurationPrivate18missingCertIsFatal', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSslConfigurationPrivate:
    """
    Gives a new QSslConfigurationPrivate made by Qt's copy constructor: a C++
    QSslConfigurationPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QSslConfigurationPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSslConfigurationPrivate:
    """As '__copy__': C++ copies a QSslConfigurationPrivate whole."""
    return QSslConfigurationPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSslConfigurationPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSslConfigurationPrivate::QSslConfigurationPrivate(const
    QSslConfigurationPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslconfigurationprivate.html

    Parameters
    ----------

    other : QSslConfigurationPrivate
      Passed on as a value: Qt reads the C++ QSslConfigurationPrivate, which
      stays Python's own.
    """
    #  QSslConfigurationPrivate::QSslConfigurationPrivate(const
    #      QSslConfigurationPrivate &other)
    self._noteCreation(QSslConfigurationPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QSslConfigurationPrivateC1ERKS_',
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
  def deepCopyDefaultConfiguration(*__, **_) -> Never:
    """
    Qt's 'void QSslConfigurationPrivate::deepCopyDefaultConfiguration(
    QSslConfigurationPrivate *config)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'globalData'.
    """
    raise NotImplementedError(
        "'QSslConfigurationPrivate.deepCopyDefaultConfiguration' has no "
        "cute function yet. Qt's 'void "
        "QSslConfigurationPrivate::deepCopyDefaultConfiguration(QSslConfigur"
        "ationPrivate *config)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'globalData'.")

  @staticmethod
  def defaultConfiguration(*__, **_) -> Never:
    """
    Qt's 'QSslConfiguration
    QSslConfigurationPrivate::defaultConfiguration()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'globalData'.
    """
    raise NotImplementedError(
        "'QSslConfigurationPrivate.defaultConfiguration' has no cute "
        "function yet. Qt's 'QSslConfiguration "
        "QSslConfigurationPrivate::defaultConfiguration()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'globalData'.")

  @staticmethod
  def defaultDtlsConfiguration(*__, **_) -> Never:
    """
    Qt's 'QSslConfiguration
    QSslConfigurationPrivate::defaultDtlsConfiguration()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'globalData'.
    """
    raise NotImplementedError(
        "'QSslConfigurationPrivate.defaultDtlsConfiguration' has no cute "
        "function yet. Qt's 'QSslConfiguration "
        "QSslConfigurationPrivate::defaultDtlsConfiguration()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'globalData'.")

  @staticmethod
  def setDefaultConfiguration(*__, **_) -> Never:
    """
    Qt's 'void QSslConfigurationPrivate::setDefaultConfiguration(const
    QSslConfiguration &configuration)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'globalData'.
    """
    raise NotImplementedError(
        "'QSslConfigurationPrivate.setDefaultConfiguration' has no cute "
        "function yet. Qt's 'void "
        "QSslConfigurationPrivate::setDefaultConfiguration(const "
        "QSslConfiguration &configuration)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'globalData'.")

  @staticmethod
  def setDefaultDtlsConfiguration(*__, **_) -> Never:
    """
    Qt's 'void QSslConfigurationPrivate::setDefaultDtlsConfiguration(const
    QSslConfiguration &configuration)': Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'globalData'.
    """
    raise NotImplementedError(
        "'QSslConfigurationPrivate.setDefaultDtlsConfiguration' has no cute "
        "function yet. Qt's 'void "
        "QSslConfigurationPrivate::setDefaultDtlsConfiguration(const "
        "QSslConfiguration &configuration)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'globalData'.")
