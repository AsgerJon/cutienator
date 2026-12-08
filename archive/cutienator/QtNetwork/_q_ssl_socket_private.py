"""
QSslSocketPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsslsocket_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSslSocketPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QIODeviceBase, QIODevicePrivate, QList
from . import QSsl, QAbstractSocket, QSslSocket, QTcpSocketPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from . import QHostAddress, QNetworkInterface, QSslCertificate, QSslCipher
  from . import QSslEllipticCurve, QTcpSocket, QTlsBackend
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']
  QNetworkInterface = WAIT['QNetworkInterface']
  QSslCertificate = WAIT['QSslCertificate']
  QSslCipher = WAIT['QSslCipher']
  QSslEllipticCurve = WAIT['QSslEllipticCurve']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSslSocketPrivate(QTcpSocketPrivate):
  """
  The cute side of Qt's QSslSocketPrivate: a plain Python object standing in
  front of one C++ QSslSocketPrivate.

  It is built on the cute 'QTcpSocketPrivate', as Qt's QSslSocketPrivate is
  built on Qt's QTcpSocketPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSslSocketPrivate that has a ritual and that Python
  can call so far, 68 names in all: 'q_func', 'init',
  'verifyProtocolSupported', 'supportsSsl', 'ensureInitialized',
  'defaultCiphers', 'defaultDtlsCiphers', 'supportedCiphers',
  'setDefaultCiphers', 'setDefaultDtlsCiphers', 'setDefaultSupportedCiphers',
  'supportedEllipticCurves', 'setDefaultSupportedEllipticCurves',
  'resetDefaultEllipticCurves', 'defaultCaCertificates',
  'systemCaCertificates', 'setDefaultCaCertificates',
  'addDefaultCaCertificate', 'addDefaultCaCertificates',
  'isMatchingHostname', 'createPlainSocket', 'pauseSocketNotifiers',
  'resumeSocketNotifiers', 'isPaused', 'setPaused', 'bind',
  '_q_connectedSlot', '_q_hostFoundSlot', '_q_disconnectedSlot',
  '_q_stateChangedSlot', '_q_errorSlot', '_q_readyReadSlot',
  '_q_channelReadyReadSlot', '_q_bytesWrittenSlot',
  '_q_channelBytesWrittenSlot', '_q_readChannelFinishedSlot',
  '_q_flushWriteBuffer', '_q_flushReadBuffer', '_q_resumeImplementation',
  'unixRootCertDirectories', 'peek', 'flush', 'startClientEncryption',
  'startServerEncryption', 'transmit', 'disconnectFromHost', 'disconnected',
  'sessionCipher', 'sessionProtocol', 'continueHandshake',
  'rootCertOnDemandLoadingSupported', 'setRootCertOnDemandLoadingSupported',
  'tlsBackendInUse', 'tlsMode', 'isRootsOnDemandAllowed', 'verificationName',
  'tlsHostName', 'plainTcpSocket', 'verifyErrorsHaveBeenIgnored',
  'isAutoStartingHandshake', 'isPendingClose', 'setPendingClose',
  'maxReadBufferSize', 'setMaxReadBufferSize', 'setEncrypted',
  'tlsWriteBuffer', 'tlsBuffer', 'hasUndecryptedData'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSslSocketPrivate that Python can read are attributes, 12 in all:
  'initialized', 'mode', 'autoStartHandshake', 'connectionEncrypted',
  'ignoreAllSslErrors', 'ignoreErrorsList', 'configuration',
  'verificationPeerName', 'allowRootCertOnDemandLoading', 'plainSocket',
  'paused', 'flushTriggered'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSslSocket *QSslSocketPrivate::q_func() const': takes in
    Python what 'QSslSocket *QSslSocketPrivate::q_func()' takes.
  - Qt's 'QSslSocketPrivate::~QSslSocketPrivate()': the destructor: Python
    never removes a C++ QSslSocketPrivate.
  - Qt's 'void QSslSocketPrivate::checkSettingSslContext(QSslSocket *a0,
    std::shared_ptr<QSslContext> a1)': takes a type Python has no way to hand
    over yet.
  - Qt's 'std::shared_ptr<QSslContext>
    QSslSocketPrivate::sslContext(QSslSocket *socket)': gives a type Python
    has no way to take yet.

  What has no ritual
  ------------------

  2 of the 77 functions Qt declares: 2 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QSslSocketPrivate is created at the first use, not by
    'QSslSocketPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSslSocketPrivate.
  - Each name of Qt's QSslSocketPrivate that has no cute function yet,
    'checkSettingSslContext', 'readyReadPointer', 'sslContext',
    'tlsEmittedBytesWritten', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def supportsSsl() -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::supportsSsl()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#supportsSsl
    """
    #  bool QSslSocketPrivate::supportsSsl()
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate11supportsSslEv',
    )

  @staticmethod
  def ensureInitialized() -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::ensureInitialized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#ensureInitialized
    """
    #  void QSslSocketPrivate::ensureInitialized()
    Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate17ensureInitializedEv',
    )

  @staticmethod
  def defaultCiphers() -> QList[QSslCipher]:
    """
    Calls Qt's 'QList<QSslCipher> QSslSocketPrivate::defaultCiphers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#defaultCiphers

    Returns
    -------

    QList[QSslCipher]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCipher> QSslSocketPrivate::defaultCiphers()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate14defaultCiphersEv',
    )
    from . import QSslCipher
    return QList[QSslCipher]._cuteOwning(address)

  @staticmethod
  def defaultDtlsCiphers() -> QList[QSslCipher]:
    """
    Calls Qt's 'QList<QSslCipher> QSslSocketPrivate::defaultDtlsCiphers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#defaultDtlsCiphers

    Returns
    -------

    QList[QSslCipher]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCipher> QSslSocketPrivate::defaultDtlsCiphers()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate18defaultDtlsCiphersEv',
    )
    from . import QSslCipher
    return QList[QSslCipher]._cuteOwning(address)

  @staticmethod
  def supportedCiphers() -> QList[QSslCipher]:
    """
    Calls Qt's 'QList<QSslCipher> QSslSocketPrivate::supportedCiphers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#supportedCiphers

    Returns
    -------

    QList[QSslCipher]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCipher> QSslSocketPrivate::supportedCiphers()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate16supportedCiphersEv',
    )
    from . import QSslCipher
    return QList[QSslCipher]._cuteOwning(address)

  @staticmethod
  @overload(QList[QSslCipher])
  def setDefaultCiphers(ciphers: QList[QSslCipher]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setDefaultCiphers(const
    QList<QSslCipher> &ciphers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setDefaultCiphers

    Parameters
    ----------

    ciphers : QList[QSslCipher]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSslSocketPrivate::setDefaultCiphers(const QList<QSslCipher>
    #      &ciphers)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate17setDefaultCiphersERK5QListI10QSslCip'
        'herE',
        CuteMixin._valueOf(ciphers),
    )

  @staticmethod
  @overload(QList[QSslCipher])
  def setDefaultDtlsCiphers(ciphers: QList[QSslCipher]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setDefaultDtlsCiphers(const
    QList<QSslCipher> &ciphers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setDefaultDtlsCiphers

    Parameters
    ----------

    ciphers : QList[QSslCipher]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSslSocketPrivate::setDefaultDtlsCiphers(const QList<QSslCipher>
    #      &ciphers)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate21setDefaultDtlsCiphersERK5QListI10QSs'
        'lCipherE',
        CuteMixin._valueOf(ciphers),
    )

  @staticmethod
  @overload(QList[QSslCipher])
  def setDefaultSupportedCiphers(ciphers: QList[QSslCipher]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setDefaultSupportedCiphers(const
    QList<QSslCipher> &ciphers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setDefaultSupportedCiphers

    Parameters
    ----------

    ciphers : QList[QSslCipher]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSslSocketPrivate::setDefaultSupportedCiphers(const
    #      QList<QSslCipher> &ciphers)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate26setDefaultSupportedCiphersERK5QListI'
        '10QSslCipherE',
        CuteMixin._valueOf(ciphers),
    )

  @staticmethod
  def supportedEllipticCurves() -> QList[QSslEllipticCurve]:
    """
    Calls Qt's 'QList<QSslEllipticCurve>
    QSslSocketPrivate::supportedEllipticCurves()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#supportedEllipticCurves

    Returns
    -------

    QList[QSslEllipticCurve]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslEllipticCurve> QSslSocketPrivate::supportedEllipticCurves()
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate23supportedEllipticCurvesEv',
    )
    from . import QSslEllipticCurve
    return QList[QSslEllipticCurve]._cuteOwning(address)

  @staticmethod
  @overload(QList[QSslEllipticCurve])
  def setDefaultSupportedEllipticCurves(
      curves: QList[QSslEllipticCurve],
  ) -> None:
    """
    Calls Qt's 'void
    QSslSocketPrivate::setDefaultSupportedEllipticCurves(const
    QList<QSslEllipticCurve> &curves)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html

    Parameters
    ----------

    curves : QList[QSslEllipticCurve]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSslSocketPrivate::setDefaultSupportedEllipticCurves(const
    #      QList<QSslEllipticCurve> &curves)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate33setDefaultSupportedEllipticCurvesERK'
        '5QListI17QSslEllipticCurveE',
        CuteMixin._valueOf(curves),
    )

  @staticmethod
  def resetDefaultEllipticCurves() -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::resetDefaultEllipticCurves()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#resetDefaultEllipticCurves
    """
    #  void QSslSocketPrivate::resetDefaultEllipticCurves()
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate26resetDefaultEllipticCurvesEv',
    )

  @staticmethod
  def defaultCaCertificates() -> QList[QSslCertificate]:
    """
    Calls Qt's 'QList<QSslCertificate>
    QSslSocketPrivate::defaultCaCertificates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#defaultCaCertificates

    Returns
    -------

    QList[QSslCertificate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCertificate> QSslSocketPrivate::defaultCaCertificates()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate21defaultCaCertificatesEv',
    )
    from . import QSslCertificate
    return QList[QSslCertificate]._cuteOwning(address)

  @staticmethod
  def systemCaCertificates() -> QList[QSslCertificate]:
    """
    Calls Qt's 'QList<QSslCertificate>
    QSslSocketPrivate::systemCaCertificates()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#systemCaCertificates

    Returns
    -------

    QList[QSslCertificate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCertificate> QSslSocketPrivate::systemCaCertificates()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate20systemCaCertificatesEv',
    )
    from . import QSslCertificate
    return QList[QSslCertificate]._cuteOwning(address)

  @staticmethod
  @overload(QList[QSslCertificate])
  def setDefaultCaCertificates(certs: QList[QSslCertificate]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setDefaultCaCertificates(const
    QList<QSslCertificate> &certs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setDefaultCaCertificates

    Parameters
    ----------

    certs : QList[QSslCertificate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSslSocketPrivate::setDefaultCaCertificates(const
    #      QList<QSslCertificate> &certs)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate24setDefaultCaCertificatesERK5QListI15'
        'QSslCertificateE',
        CuteMixin._valueOf(certs),
    )

  @staticmethod
  @overload(QSslCertificate)
  def addDefaultCaCertificate(cert: QSslCertificate) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::addDefaultCaCertificate(const
    QSslCertificate &cert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#addDefaultCaCertificate

    Parameters
    ----------

    cert : QSslCertificate
      Passed on as a value: Qt reads the C++ QSslCertificate, which stays
      Python's own.
    """
    #  void QSslSocketPrivate::addDefaultCaCertificate(const QSslCertificate
    #      &cert)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate23addDefaultCaCertificateERK15QSslCert'
        'ificate',
        CuteMixin._valueOf(cert),
    )

  @staticmethod
  @overload(QList[QSslCertificate])
  def addDefaultCaCertificates(certs: QList[QSslCertificate]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::addDefaultCaCertificates(const
    QList<QSslCertificate> &certs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#addDefaultCaCertificates

    Parameters
    ----------

    certs : QList[QSslCertificate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSslSocketPrivate::addDefaultCaCertificates(const
    #      QList<QSslCertificate> &certs)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate24addDefaultCaCertificatesERK5QListI15'
        'QSslCertificateE',
        CuteMixin._valueOf(certs),
    )

  @staticmethod
  @overload(QSslCertificate, str)
  def isMatchingHostname(cert: QSslCertificate, peerName: str) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::isMatchingHostname(const
    QSslCertificate &cert, const QString &peerName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#isMatchingHostname

    Parameters
    ----------

    cert : QSslCertificate
      Passed on as a value: Qt reads the C++ QSslCertificate, which stays
      Python's own.

    peerName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSslSocketPrivate::isMatchingHostname(const QSslCertificate
    #      &cert, const QString &peerName)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate18isMatchingHostnameERK15QSslCertifica'
        'teRK7QString',
        CuteMixin._valueOf(cert), peerName,
    )

  @staticmethod
  @overload(str, str)
  def isMatchingHostname(cn: str, hostname: str) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::isMatchingHostname(const QString &cn,
    const QString &hostname)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#isMatchingHostname

    Parameters
    ----------

    cn : str
      Passed on as it is: a QString is made of it for the call.

    hostname : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QSslSocketPrivate::isMatchingHostname(const QString &cn, const
    #      QString &hostname)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate18isMatchingHostnameERK7QStringS2_',
        cn, hostname,
    )

  @staticmethod
  @overload(QSslSocket)
  @overload(NoneType)
  def pauseSocketNotifiers(socket: Optional[QSslSocket]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::pauseSocketNotifiers(QSslSocket
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#pauseSocketNotifiers

    Parameters
    ----------

    socket : Optional[QSslSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSslSocketPrivate::pauseSocketNotifiers(QSslSocket *a0)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate20pauseSocketNotifiersEP10QSslSocket',
        CuteMixin._addressOf(socket),
    )

  @staticmethod
  @overload(QSslSocket)
  @overload(NoneType)
  def resumeSocketNotifiers(socket: Optional[QSslSocket]) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::resumeSocketNotifiers(QSslSocket
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#resumeSocketNotifiers

    Parameters
    ----------

    socket : Optional[QSslSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSslSocketPrivate::resumeSocketNotifiers(QSslSocket *a0)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate21resumeSocketNotifiersEP10QSslSocket',
        CuteMixin._addressOf(socket),
    )

  @staticmethod
  def unixRootCertDirectories() -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray>
    QSslSocketPrivate::unixRootCertDirectories()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#unixRootCertDirectories

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QSslSocketPrivate::unixRootCertDirectories()
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate23unixRootCertDirectoriesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @staticmethod
  def rootCertOnDemandLoadingSupported() -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::rootCertOnDemandLoadingSupported()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html
    """
    #  bool QSslSocketPrivate::rootCertOnDemandLoadingSupported()
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate32rootCertOnDemandLoadingSupportedEv',
    )

  @staticmethod
  @overload(bool)
  def setRootCertOnDemandLoadingSupported(supported: bool) -> None:
    """
    Calls Qt's 'void
    QSslSocketPrivate::setRootCertOnDemandLoadingSupported(bool supported)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html

    Parameters
    ----------

    supported : bool
      Passed on as it is.
    """
    #  void QSslSocketPrivate::setRootCertOnDemandLoadingSupported(bool
    #      supported)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN17QSslSocketPrivate35setRootCertOnDemandLoadingSupportedE'
        'b',
        supported,
    )

  @staticmethod
  def tlsBackendInUse() -> Optional[QTlsBackend]:
    """
    Calls Qt's 'QTlsBackend *QSslSocketPrivate::tlsBackendInUse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#tlsBackendInUse

    Returns
    -------

    Optional[QTlsBackend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTlsBackend *QSslSocketPrivate::tlsBackendInUse()
    address = Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivate15tlsBackendInUseEv',
    )
    from . import QTlsBackend
    return QTlsBackend._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslSocketPrivate'

  #  A C++ QSslSocketPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSslSocketPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslSocketPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  initialized = Field()
  mode = Field()
  autoStartHandshake = Field()
  connectionEncrypted = Field()
  ignoreAllSslErrors = Field()
  ignoreErrorsList = Field()
  configuration = Field()
  verificationPeerName = Field()
  allowRootCertOnDemandLoading = Field()
  plainSocket = Field()
  paused = Field()
  flushTriggered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initialized.GET
  def _getInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool QSslSocketPrivate::initialized'.
    """
    #  reads the data member bool QSslSocketPrivate::initialized
    return self.uglySide.call('ritual_get_17QSslSocketPrivate11initialized')

  @mode.GET
  def _getMode(self) -> QSslSocket.SslMode:
    """
    Reads Qt's data member 'QSslSocket::SslMode QSslSocketPrivate::mode'.
    """
    #  reads the data member QSslSocket::SslMode QSslSocketPrivate::mode
    return QSslSocket.SslMode(self.uglySide.call(
        'ritual_get_17QSslSocketPrivate4mode',
    ))

  @autoStartHandshake.GET
  def _getAutoStartHandshake(self) -> bool:
    """
    Reads Qt's data member 'bool QSslSocketPrivate::autoStartHandshake'.
    """
    #  reads the data member bool QSslSocketPrivate::autoStartHandshake
    return self.uglySide.call(
        'ritual_get_17QSslSocketPrivate18autoStartHandshake',
    )

  @connectionEncrypted.GET
  def _getConnectionEncrypted(self) -> bool:
    """
    Reads Qt's data member 'bool QSslSocketPrivate::connectionEncrypted'.
    """
    #  reads the data member bool QSslSocketPrivate::connectionEncrypted
    return self.uglySide.call(
        'ritual_get_17QSslSocketPrivate19connectionEncrypted',
    )

  @ignoreAllSslErrors.GET
  def _getIgnoreAllSslErrors(self) -> bool:
    """
    Reads Qt's data member 'bool QSslSocketPrivate::ignoreAllSslErrors'.
    """
    #  reads the data member bool QSslSocketPrivate::ignoreAllSslErrors
    return self.uglySide.call(
        'ritual_get_17QSslSocketPrivate18ignoreAllSslErrors',
    )

  @ignoreErrorsList.GET
  def _getIgnoreErrorsList(self) -> QList[QSslError]:
    """
    Reads Qt's data member 'QList<QSslError>
    QSslSocketPrivate::ignoreErrorsList' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSslSocketPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QSslError>
    #      QSslSocketPrivate::ignoreErrorsList
    address = self.uglySide.call(
        'ritual_get_17QSslSocketPrivate16ignoreErrorsList',
    )
    from . import QSslError
    return QList[QSslError]._cuteInside(address, self)

  @configuration.GET
  def _getConfiguration(self) -> QSslConfigurationPrivate:
    """
    Reads Qt's data member 'QSslConfigurationPrivate
    QSslSocketPrivate::configuration' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSslSocketPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSslConfigurationPrivate
    #      QSslSocketPrivate::configuration
    address = self.uglySide.call(
        'ritual_get_17QSslSocketPrivate13configuration',
    )
    from . import QSslConfigurationPrivate
    return QSslConfigurationPrivate._cuteInside(address, self)

  @verificationPeerName.GET
  def _getVerificationPeerName(self) -> str:
    """
    Reads Qt's data member 'QString QSslSocketPrivate::verificationPeerName'.
    """
    #  reads the data member QString QSslSocketPrivate::verificationPeerName
    return self.uglySide.call(
        'ritual_get_17QSslSocketPrivate20verificationPeerName',
    )

  @allowRootCertOnDemandLoading.GET
  def _getAllowRootCertOnDemandLoading(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSslSocketPrivate::allowRootCertOnDemandLoading'.
    """
    #  reads the data member bool
    #      QSslSocketPrivate::allowRootCertOnDemandLoading
    return self.uglySide.call(
        'ritual_get_17QSslSocketPrivate28allowRootCertOnDemandLoading',
    )

  @plainSocket.GET
  def _getPlainSocket(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket * QSslSocketPrivate::plainSocket'.
    """
    #  reads the data member QTcpSocket * QSslSocketPrivate::plainSocket
    address = self.uglySide.call(
        'ritual_get_17QSslSocketPrivate11plainSocket',
    )
    from . import QTcpSocket
    return QTcpSocket._cuteAt(address)

  @paused.GET
  def _getPaused(self) -> bool:
    """
    Reads Qt's data member 'bool QSslSocketPrivate::paused'.
    """
    #  reads the data member bool QSslSocketPrivate::paused
    return self.uglySide.call('ritual_get_17QSslSocketPrivate6paused')

  @flushTriggered.GET
  def _getFlushTriggered(self) -> bool:
    """
    Reads Qt's data member 'bool QSslSocketPrivate::flushTriggered'.
    """
    #  reads the data member bool QSslSocketPrivate::flushTriggered
    return self.uglySide.call(
        'ritual_get_17QSslSocketPrivate14flushTriggered',
    )

  def isPaused(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::isPaused() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#isPaused
    """
    #  bool QSslSocketPrivate::isPaused() const
    return self.uglySide.call('ritual_ZNK17QSslSocketPrivate8isPausedEv')

  def sessionCipher(self) -> QSslCipher:
    """
    Calls Qt's 'QSslCipher QSslSocketPrivate::sessionCipher() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#sessionCipher

    Returns
    -------

    QSslCipher
      A new cute QSslCipher around the copy Qt gave back. Python owns it.
    """
    #  QSslCipher QSslSocketPrivate::sessionCipher() const
    address = self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate13sessionCipherEv',
    )
    from . import QSslCipher
    return QSslCipher._cuteOwning(address)

  def sessionProtocol(self) -> QSsl.SslProtocol:
    """
    Calls Qt's 'QSsl::SslProtocol QSslSocketPrivate::sessionProtocol()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#sessionProtocol

    Returns
    -------

    QSsl.SslProtocol
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSsl.SslProtocol(number)'
      gives.
    """
    #  QSsl::SslProtocol QSslSocketPrivate::sessionProtocol() const
    return QSsl.SslProtocol(self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate15sessionProtocolEv',
    ))

  def tlsMode(self) -> QSslSocket.SslMode:
    """
    Calls Qt's 'QSslSocket::SslMode QSslSocketPrivate::tlsMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#tlsMode

    Returns
    -------

    QSslSocket.SslMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSslSocket.SslMode(number)' gives.
    """
    #  QSslSocket::SslMode QSslSocketPrivate::tlsMode() const
    return QSslSocket.SslMode(self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate7tlsModeEv',
    ))

  def isRootsOnDemandAllowed(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::isRootsOnDemandAllowed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#isRootsOnDemandAllowed
    """
    #  bool QSslSocketPrivate::isRootsOnDemandAllowed() const
    return self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate22isRootsOnDemandAllowedEv',
    )

  def verificationName(self) -> str:
    """
    Calls Qt's 'QString QSslSocketPrivate::verificationName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#verificationName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSslSocketPrivate::verificationName() const
    return self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate16verificationNameEv',
    )

  def tlsHostName(self) -> str:
    """
    Calls Qt's 'QString QSslSocketPrivate::tlsHostName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#tlsHostName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSslSocketPrivate::tlsHostName() const
    return self.uglySide.call('ritual_ZNK17QSslSocketPrivate11tlsHostNameEv')

  def plainTcpSocket(self) -> Optional[QTcpSocket]:
    """
    Calls Qt's 'QTcpSocket *QSslSocketPrivate::plainTcpSocket() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#plainTcpSocket

    Returns
    -------

    Optional[QTcpSocket]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTcpSocket *QSslSocketPrivate::plainTcpSocket() const
    address = self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate14plainTcpSocketEv',
    )
    from . import QTcpSocket
    return QTcpSocket._cuteAt(address)

  def isAutoStartingHandshake(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::isAutoStartingHandshake() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#isAutoStartingHandshake
    """
    #  bool QSslSocketPrivate::isAutoStartingHandshake() const
    return self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate23isAutoStartingHandshakeEv',
    )

  def isPendingClose(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::isPendingClose() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#isPendingClose
    """
    #  bool QSslSocketPrivate::isPendingClose() const
    return self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate14isPendingCloseEv',
    )

  def maxReadBufferSize(self) -> int:
    """
    Calls Qt's 'qint64 QSslSocketPrivate::maxReadBufferSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#maxReadBufferSize
    """
    #  qint64 QSslSocketPrivate::maxReadBufferSize() const
    return self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate17maxReadBufferSizeEv',
    )

  def hasUndecryptedData(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::hasUndecryptedData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#hasUndecryptedData
    """
    #  bool QSslSocketPrivate::hasUndecryptedData() const
    return self.uglySide.call(
        'ritual_ZNK17QSslSocketPrivate18hasUndecryptedDataEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initialized.SET
  def _setInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslSocketPrivate::initialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('initialized', value, bool)
    #  writes the data member bool QSslSocketPrivate::initialized
    self.uglySide.call('ritual_set_17QSslSocketPrivate11initialized', value)

  @mode.SET
  def _setMode(self, value: QSslSocket.SslMode) -> None:
    """
    Writes Qt's data member 'QSslSocket::SslMode QSslSocketPrivate::mode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSslSocket.SslMode):
      raise TypeException('mode', value, QSslSocket.SslMode)
    #  writes the data member QSslSocket::SslMode QSslSocketPrivate::mode
    self.uglySide.call('ritual_set_17QSslSocketPrivate4mode', value.value)

  @autoStartHandshake.SET
  def _setAutoStartHandshake(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslSocketPrivate::autoStartHandshake'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoStartHandshake', value, bool)
    #  writes the data member bool QSslSocketPrivate::autoStartHandshake
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate18autoStartHandshake', value,
    )

  @connectionEncrypted.SET
  def _setConnectionEncrypted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslSocketPrivate::connectionEncrypted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('connectionEncrypted', value, bool)
    #  writes the data member bool QSslSocketPrivate::connectionEncrypted
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate19connectionEncrypted', value,
    )

  @ignoreAllSslErrors.SET
  def _setIgnoreAllSslErrors(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslSocketPrivate::ignoreAllSslErrors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreAllSslErrors', value, bool)
    #  writes the data member bool QSslSocketPrivate::ignoreAllSslErrors
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate18ignoreAllSslErrors', value,
    )

  @ignoreErrorsList.SET
  def _setIgnoreErrorsList(self, value: QList[QSslError]) -> None:
    """
    Writes Qt's data member 'QList<QSslError>
    QSslSocketPrivate::ignoreErrorsList'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSslError
    if isinstance(value, (list, tuple)):
      value = QList[QSslError](value)
    if not isinstance(value, QList[QSslError]):
      raise TypeException('ignoreErrorsList', value, QList[QSslError])
    #  writes the data member QList<QSslError>
    #      QSslSocketPrivate::ignoreErrorsList
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate16ignoreErrorsList',
        self._valueOf(value),
    )

  @verificationPeerName.SET
  def _setVerificationPeerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QSslSocketPrivate::verificationPeerName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('verificationPeerName', value, str)
    #  writes the data member QString QSslSocketPrivate::verificationPeerName
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate20verificationPeerName', value,
    )

  @allowRootCertOnDemandLoading.SET
  def _setAllowRootCertOnDemandLoading(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSslSocketPrivate::allowRootCertOnDemandLoading'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowRootCertOnDemandLoading', value, bool)
    #  writes the data member bool
    #      QSslSocketPrivate::allowRootCertOnDemandLoading
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate28allowRootCertOnDemandLoading',
        value,
    )

  @plainSocket.SET
  def _setPlainSocket(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket * QSslSocketPrivate::plainSocket'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('plainSocket', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket * QSslSocketPrivate::plainSocket
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate11plainSocket',
        self._addressOf(value),
    )

  @paused.SET
  def _setPaused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslSocketPrivate::paused'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('paused', value, bool)
    #  writes the data member bool QSslSocketPrivate::paused
    self.uglySide.call('ritual_set_17QSslSocketPrivate6paused', value)

  @flushTriggered.SET
  def _setFlushTriggered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSslSocketPrivate::flushTriggered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flushTriggered', value, bool)
    #  writes the data member bool QSslSocketPrivate::flushTriggered
    self.uglySide.call(
        'ritual_set_17QSslSocketPrivate14flushTriggered', value,
    )

  @overload(bool)
  def setPaused(self, p: bool) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setPaused(bool p)'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#setPaused

    Parameters
    ----------

    p : bool
      Passed on as it is.
    """
    #  void QSslSocketPrivate::setPaused(bool p)
    self.uglySide.call('ritual_ZN17QSslSocketPrivate9setPausedEb', p)

  @overload(bool)
  def setPendingClose(self, pc: bool) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setPendingClose(bool pc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setPendingClose

    Parameters
    ----------

    pc : bool
      Passed on as it is.
    """
    #  void QSslSocketPrivate::setPendingClose(bool pc)
    self.uglySide.call('ritual_ZN17QSslSocketPrivate15setPendingCloseEb', pc)

  @overload(int)
  def setMaxReadBufferSize(self, maxSize: int) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setMaxReadBufferSize(qint64
    maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setMaxReadBufferSize

    Parameters
    ----------

    maxSize : int
      Passed on as it is.
    """
    #  void QSslSocketPrivate::setMaxReadBufferSize(qint64 maxSize)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate20setMaxReadBufferSizeEx', maxSize,
    )

  @overload(bool)
  def setEncrypted(self, enc: bool) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::setEncrypted(bool enc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#setEncrypted

    Parameters
    ----------

    enc : bool
      Passed on as it is.
    """
    #  void QSslSocketPrivate::setEncrypted(bool enc)
    self.uglySide.call('ritual_ZN17QSslSocketPrivate12setEncryptedEb', enc)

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
    Notes what was given, for Qt's 'QSslSocketPrivate::QSslSocketPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#QSslSocketPrivate
    """
    #  QSslSocketPrivate::QSslSocketPrivate()
    self._noteCreation(QSslSocketPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QSslSocketPrivateC1Ev',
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

  def q_func(self) -> Optional[QSslSocket]:
    """
    Calls Qt's 'QSslSocket *QSslSocketPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#q_func

    Returns
    -------

    Optional[QSslSocket]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSslSocket *QSslSocketPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QSslSocketPrivate6q_funcEv')
    return QSslSocket._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#init
    """
    #  void QSslSocketPrivate::init()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate4initEv')

  @overload(str)
  @overload(NoneType)
  def verifyProtocolSupported(self, where: Optional[str]) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::verifyProtocolSupported(const char
    *where)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#verifyProtocolSupported

    Parameters
    ----------

    where : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  bool QSslSocketPrivate::verifyProtocolSupported(const char *where)
    return self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate23verifyProtocolSupportedEPKc',
        self._bytesOf(where),
    )

  @overload(QIODeviceBase.OpenMode)
  def createPlainSocket(self, openMode: QIODeviceBase.OpenMode) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::createPlainSocket(QIODevice::OpenMode
    openMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#createPlainSocket

    Parameters
    ----------

    openMode : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  void QSslSocketPrivate::createPlainSocket(QIODevice::OpenMode
    #      openMode)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate17createPlainSocketE6QFlagsIN13QIODevi'
        'ceBase12OpenModeFlagEE',
        openMode.value,
    )

  @overload(QHostAddress, int, QAbstractSocket.BindMode)
  @overload(QHostAddress, int, QAbstractSocket.BindMode, QNetworkInterface)
  @overload(QHostAddress, int, QAbstractSocket.BindMode, NoneType)
  def bind(
      self,
      address: QHostAddress,
      port: int,
      mode: QAbstractSocket.BindMode,
      iface: Optional[QNetworkInterface] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::bind(const QHostAddress &address,
    quint16 a1, QAbstractSocket::BindMode a2, const QNetworkInterface
    *iface)'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#bind

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.

    mode : QAbstractSocket.BindMode
      Passed on as its number.

    iface : Optional[QNetworkInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QSslSocketPrivate::bind(const QHostAddress &address, quint16 a1,
    #      QAbstractSocket::BindMode a2, const QNetworkInterface *iface)
    ritual = (
        'ritual_ZN17QSslSocketPrivate4bindERK12QHostAddresst6QFlagsIN15QAbs'
        'tractSocket8BindFlagEEPK17QNetworkInterface')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSslSocketPrivate4bindERK12QHostAddresst6QFlagsIN'
          '15QAbstractSocket8BindFlagEEPK17QNetworkInterface')
    return self.uglySide.call(
        ritual,
        self._valueOf(address), port, mode.value, self._addressOf(iface),
    )

  def _q_connectedSlot(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_connectedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_connectedSlot
    """
    #  void QSslSocketPrivate::_q_connectedSlot()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate16_q_connectedSlotEv')

  def _q_hostFoundSlot(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_hostFoundSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_hostFoundSlot
    """
    #  void QSslSocketPrivate::_q_hostFoundSlot()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate16_q_hostFoundSlotEv')

  def _q_disconnectedSlot(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_disconnectedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_disconnectedSlot
    """
    #  void QSslSocketPrivate::_q_disconnectedSlot()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate19_q_disconnectedSlotEv')

  @overload(QAbstractSocket.SocketState)
  def _q_stateChangedSlot(self, state: QAbstractSocket.SocketState) -> None:
    """
    Calls Qt's 'void
    QSslSocketPrivate::_q_stateChangedSlot(QAbstractSocket::SocketState a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_stateChangedSlot

    Parameters
    ----------

    state : QAbstractSocket.SocketState
      Passed on as its number.
    """
    #  void QSslSocketPrivate::_q_stateChangedSlot(QAbstractSocket::
    #      SocketState a0)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate19_q_stateChangedSlotEN15QAbstractSock'
        'et11SocketStateE',
        state.value,
    )

  @overload(QAbstractSocket.SocketError)
  def _q_errorSlot(self, error: QAbstractSocket.SocketError) -> None:
    """
    Calls Qt's 'void
    QSslSocketPrivate::_q_errorSlot(QAbstractSocket::SocketError a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_errorSlot

    Parameters
    ----------

    error : QAbstractSocket.SocketError
      Passed on as its number.
    """
    #  void QSslSocketPrivate::_q_errorSlot(QAbstractSocket::SocketError a0)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate12_q_errorSlotEN15QAbstractSocket11Soc'
        'ketErrorE',
        error.value,
    )

  def _q_readyReadSlot(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_readyReadSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_readyReadSlot
    """
    #  void QSslSocketPrivate::_q_readyReadSlot()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate16_q_readyReadSlotEv')

  @overload(int)
  def _q_channelReadyReadSlot(self, channel: int) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_channelReadyReadSlot(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_channelReadyReadSlot

    Parameters
    ----------

    channel : int
      Passed on as it is.
    """
    #  void QSslSocketPrivate::_q_channelReadyReadSlot(int a0)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate23_q_channelReadyReadSlotEi', channel,
    )

  @overload(int)
  def _q_bytesWrittenSlot(self, written: int) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_bytesWrittenSlot(qint64 a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_bytesWrittenSlot

    Parameters
    ----------

    written : int
      Passed on as it is.
    """
    #  void QSslSocketPrivate::_q_bytesWrittenSlot(qint64 a0)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate19_q_bytesWrittenSlotEx', written,
    )

  @overload(int, int)
  def _q_channelBytesWrittenSlot(self, channel: int, written: int) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_channelBytesWrittenSlot(int a0,
    qint64 a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_channelBytesWrittenSlot

    Parameters
    ----------

    channel : int
      Passed on as it is.

    written : int
      Passed on as it is.
    """
    #  void QSslSocketPrivate::_q_channelBytesWrittenSlot(int a0, qint64 a1)
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate26_q_channelBytesWrittenSlotEix',
        channel, written,
    )

  def _q_readChannelFinishedSlot(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_readChannelFinishedSlot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_readChannelFinishedSlot
    """
    #  void QSslSocketPrivate::_q_readChannelFinishedSlot()
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate26_q_readChannelFinishedSlotEv',
    )

  def _q_flushWriteBuffer(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_flushWriteBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_flushWriteBuffer
    """
    #  void QSslSocketPrivate::_q_flushWriteBuffer()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate19_q_flushWriteBufferEv')

  def _q_flushReadBuffer(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_flushReadBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_flushReadBuffer
    """
    #  void QSslSocketPrivate::_q_flushReadBuffer()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate18_q_flushReadBufferEv')

  def _q_resumeImplementation(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::_q_resumeImplementation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#_q_resumeImplementation
    """
    #  void QSslSocketPrivate::_q_resumeImplementation()
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate23_q_resumeImplementationEv',
    )

  @overload(int)
  def peek(self, maxSize: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSslSocketPrivate::peek(qint64 maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#peek

    Parameters
    ----------

    maxSize : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSslSocketPrivate::peek(qint64 maxSize)
    ritual = 'ritual_ZN17QSslSocketPrivate4peekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSslSocketPrivate4peekEx'
    address = self.uglySide.call(ritual, maxSize)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def peek(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QSslSocketPrivate::peek(char *data, qint64 maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#peek

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qint64 QSslSocketPrivate::peek(char *data, qint64 maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN17QSslSocketPrivate4peekEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSslSocketPrivate4peekEPcx'
    return self.uglySide.call(ritual, data[0], maxSize)

  def flush(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::flush()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#flush
    """
    #  bool QSslSocketPrivate::flush()
    ritual = 'ritual_ZN17QSslSocketPrivate5flushEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QSslSocketPrivate5flushEv'
    return self.uglySide.call(ritual)

  def startClientEncryption(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::startClientEncryption()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#startClientEncryption
    """
    #  void QSslSocketPrivate::startClientEncryption()
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate21startClientEncryptionEv',
    )

  def startServerEncryption(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::startServerEncryption()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#startServerEncryption
    """
    #  void QSslSocketPrivate::startServerEncryption()
    self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate21startServerEncryptionEv',
    )

  def transmit(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::transmit()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#transmit
    """
    #  void QSslSocketPrivate::transmit()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate8transmitEv')

  def disconnectFromHost(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::disconnectFromHost()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#disconnectFromHost
    """
    #  void QSslSocketPrivate::disconnectFromHost()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate18disconnectFromHostEv')

  def disconnected(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::disconnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#disconnected
    """
    #  void QSslSocketPrivate::disconnected()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate12disconnectedEv')

  def continueHandshake(self) -> None:
    """
    Calls Qt's 'void QSslSocketPrivate::continueHandshake()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#continueHandshake
    """
    #  void QSslSocketPrivate::continueHandshake()
    self.uglySide.call('ritual_ZN17QSslSocketPrivate17continueHandshakeEv')

  def verifyErrorsHaveBeenIgnored(self) -> bool:
    """
    Calls Qt's 'bool QSslSocketPrivate::verifyErrorsHaveBeenIgnored()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#verifyErrorsHaveBeenIgnored
    """
    #  bool QSslSocketPrivate::verifyErrorsHaveBeenIgnored()
    return self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate27verifyErrorsHaveBeenIgnoredEv',
    )

  def tlsWriteBuffer(self) -> Optional[QIODevicePrivate.QRingBufferRef]:
    """
    Calls Qt's 'QRingBufferRef &QSslSocketPrivate::tlsWriteBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslsocketprivate.html#tlsWriteBuffer

    Returns
    -------

    Optional[QIODevicePrivate.QRingBufferRef]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QRingBufferRef &QSslSocketPrivate::tlsWriteBuffer()
    address = self.uglySide.call(
        'ritual_ZN17QSslSocketPrivate14tlsWriteBufferEv',
    )
    return QIODevicePrivate.QRingBufferRef._cuteAt(address)

  def tlsBuffer(self) -> Optional[QIODevicePrivate.QRingBufferRef]:
    """
    Calls Qt's 'QRingBufferRef &QSslSocketPrivate::tlsBuffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qsslsocketprivate.html#tlsBuffer

    Returns
    -------

    Optional[QIODevicePrivate.QRingBufferRef]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QRingBufferRef &QSslSocketPrivate::tlsBuffer()
    address = self.uglySide.call('ritual_ZN17QSslSocketPrivate9tlsBufferEv')
    return QIODevicePrivate.QRingBufferRef._cuteAt(address)

  @staticmethod
  def checkSettingSslContext(*__, **_) -> Never:
    """
    Qt's 'void QSslSocketPrivate::checkSettingSslContext(QSslSocket *a0,
    std::shared_ptr<QSslContext> a1)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QSslSocketPrivate.checkSettingSslContext' has no cute function "
        "yet. Qt's 'void "
        "QSslSocketPrivate::checkSettingSslContext(QSslSocket *a0, "
        "std::shared_ptr<QSslContext> a1)': takes a type Python has no way "
        "to hand over yet.")

  @staticmethod
  def readyReadPointer(*__, **_) -> Never:
    """
    Qt's 'bool *QSslSocketPrivate::readyReadPointer()': takes or gives a type
    that cannot be passed yet: bool *.
    """
    raise NotImplementedError(
        "'QSslSocketPrivate.readyReadPointer' has no cute function yet. "
        "Qt's 'bool *QSslSocketPrivate::readyReadPointer()': takes or gives "
        "a type that cannot be passed yet: bool *.")

  @staticmethod
  def sslContext(*__, **_) -> Never:
    """
    Qt's 'std::shared_ptr<QSslContext>
    QSslSocketPrivate::sslContext(QSslSocket *socket)': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QSslSocketPrivate.sslContext' has no cute function yet. Qt's "
        "'std::shared_ptr<QSslContext> "
        "QSslSocketPrivate::sslContext(QSslSocket *socket)': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def tlsEmittedBytesWritten(*__, **_) -> Never:
    """
    Qt's 'bool &QSslSocketPrivate::tlsEmittedBytesWritten()': takes or gives
    a type that cannot be passed yet: bool &.
    """
    raise NotImplementedError(
        "'QSslSocketPrivate.tlsEmittedBytesWritten' has no cute function "
        "yet. Qt's 'bool &QSslSocketPrivate::tlsEmittedBytesWritten()': "
        "takes or gives a type that cannot be passed yet: bool &.")
