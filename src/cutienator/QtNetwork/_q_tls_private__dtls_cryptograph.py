"""
QTlsPrivate::DtlsCryptograph binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qtlsbackend_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTlsPrivate::DtlsCryptograph to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import WAIT
from ..QtCore import QList
from . import QSsl, QDtls, QSslSocket, QTlsPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from . import QHostAddress, QSslCipher, QSslError, QUdpSocket
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QHostAddress = WAIT['QHostAddress']
  QSslError = WAIT['QSslError']
  QUdpSocket = WAIT['QUdpSocket']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DtlsCryptograph(QTlsPrivate.DtlsBase):
  """
  The cute side of Qt's QTlsPrivate::DtlsCryptograph: a plain Python object
  standing in front of one C++ QTlsPrivate::DtlsCryptograph.

  It is built on the cute 'QTlsPrivate::DtlsBase', as Qt's
  QTlsPrivate::DtlsCryptograph is built on Qt's QTlsPrivate::DtlsBase, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QTlsPrivate::DtlsCryptograph that has a ritual and
  that Python can call so far, 22 names in all: 'cryptographMode', 'setPeer',
  'peerAddress', 'peerPort', 'setPeerVerificationName',
  'peerVerificationName', 'setDtlsMtuHint', 'dtlsMtuHint', 'state',
  'isConnectionEncrypted', 'startHandshake', 'handleTimeout',
  'continueHandshake', 'resumeHandshake', 'abortHandshake',
  'sendShutdownAlert', 'peerVerificationErrors', 'ignoreVerificationErrors',
  'dtlsSessionCipher', 'dtlsSessionProtocol', 'writeDatagramEncrypted',
  'decryptDatagram'. None can be made from Python: one comes out of a
  function of another class that gives one back.

  What has no ritual
  ------------------

  1 of the 23 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

  What to expect
  --------------

  - The C++ QTlsPrivate::DtlsCryptograph is created at the first use, not by
    'QTlsPrivate::DtlsCryptograph(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTlsPrivate::DtlsCryptograph.
  - Each name of Qt's QTlsPrivate::DtlsCryptograph that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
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
  __qt_class__ = 'QTlsPrivate::DtlsCryptograph'

  #  A C++ QTlsPrivate::DtlsCryptograph Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTlsPrivate_DtlsCryptograph'

  #  The functions Qt calls itself that QTlsPrivate::DtlsCryptograph is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'peerVerificationErrors': (
          'QList<QSslError> '
          'QTlsPrivate::DtlsCryptograph::peerVerificationErrors() const',
      ),
      'ignoreVerificationErrors': (
          'void '
          'QTlsPrivate::DtlsCryptograph::ignoreVerificationErrors(const '
          'QList<QSslError> &)',
      ),
  }

  #  The functions Qt calls itself that QTlsPrivate::DtlsCryptograph is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'cryptographMode': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph15cryptographModeEv',
           ('int', 'enum', 'QtNetwork:QSslSocket.SslMode'),
           ()),
      ),
      'setPeer': (
          ('_ZN11QTlsPrivate15DtlsCryptograph7setPeerERK12QHostAddresstRK7Q'
           'String',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtNetwork:QHostAddress'),
               ('unsigned short', 'number', ''),
               ('address', 'text', ''),
           )),
      ),
      'peerAddress': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph11peerAddressEv',
           ('address', 'value', 'QtNetwork:QHostAddress'),
           ()),
      ),
      'peerPort': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph8peerPortEv',
           ('unsigned short', 'number', ''),
           ()),
      ),
      'setPeerVerificationName': (
          ('_ZN11QTlsPrivate15DtlsCryptograph23setPeerVerificationNameERK7Q'
           'String',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'peerVerificationName': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph20peerVerificationNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'setDtlsMtuHint': (
          ('_ZN11QTlsPrivate15DtlsCryptograph14setDtlsMtuHintEt',
           ('nothing', 'nothing', ''),
           (
               ('unsigned short', 'number', ''),
           )),
      ),
      'dtlsMtuHint': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph11dtlsMtuHintEv',
           ('unsigned short', 'number', ''),
           ()),
      ),
      'state': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph5stateEv',
           ('int', 'enum', 'QtNetwork:QDtls.HandshakeState'),
           ()),
      ),
      'isConnectionEncrypted': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph21isConnectionEncryptedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'startHandshake': (
          ('_ZN11QTlsPrivate15DtlsCryptograph14startHandshakeEP10QUdpSocket'
           'RK10QByteArray',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'handleTimeout': (
          ('_ZN11QTlsPrivate15DtlsCryptograph13handleTimeoutEP10QUdpSocket',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
           )),
      ),
      'continueHandshake': (
          ('_ZN11QTlsPrivate15DtlsCryptograph17continueHandshakeEP10QUdpSoc'
           'ketRK10QByteArray',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'resumeHandshake': (
          ('_ZN11QTlsPrivate15DtlsCryptograph15resumeHandshakeEP10QUdpSocke'
           't',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
           )),
      ),
      'abortHandshake': (
          ('_ZN11QTlsPrivate15DtlsCryptograph14abortHandshakeEP10QUdpSocket',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
           )),
      ),
      'sendShutdownAlert': (
          ('_ZN11QTlsPrivate15DtlsCryptograph17sendShutdownAlertEP10QUdpSoc'
           'ket',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
           )),
      ),
      'dtlsSessionCipher': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph17dtlsSessionCipherEv',
           ('address', 'value', 'QtNetwork:QSslCipher'),
           ()),
      ),
      'dtlsSessionProtocol': (
          ('_ZNK11QTlsPrivate15DtlsCryptograph19dtlsSessionProtocolEv',
           ('int', 'enum', 'QtNetwork:QSsl.SslProtocol'),
           ()),
      ),
      'writeDatagramEncrypted': (
          ('_ZN11QTlsPrivate15DtlsCryptograph22writeDatagramEncryptedEP10QU'
           'dpSocketRK10QByteArray',
           ('long long', 'number', ''),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'decryptDatagram': (
          ('_ZN11QTlsPrivate15DtlsCryptograph15decryptDatagramEP10QUdpSocke'
           'tRK10QByteArray',
           ('address', 'value', 'QtCore:QByteArray'),
           (
               ('address', 'address', 'QtNetwork:QUdpSocket'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @abstract
  def cryptographMode(self) -> QSslSocket.SslMode:
    """
    Qt's 'QSslSocket::SslMode QTlsPrivate::DtlsCryptograph::cryptographMode()
    const', an abstract method: a class built on DtlsCryptograph writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#cryptographMode

    Returns
    -------

    QSslSocket.SslMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSslSocket.SslMode(number)' gives.
    """

  @abstract
  def peerAddress(self) -> QHostAddress:
    """
    Qt's 'QHostAddress QTlsPrivate::DtlsCryptograph::peerAddress() const', an
    abstract method: a class built on DtlsCryptograph writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#peerAddress

    Returns
    -------

    QHostAddress
      A new cute QHostAddress around the copy Qt gave back. Python owns it.
    """

  @abstract
  def peerPort(self) -> int:
    """
    Qt's 'quint16 QTlsPrivate::DtlsCryptograph::peerPort() const', an
    abstract method: a class built on DtlsCryptograph writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#peerPort
    """

  @abstract
  def peerVerificationName(self) -> str:
    """
    Qt's 'QString QTlsPrivate::DtlsCryptograph::peerVerificationName()
    const', an abstract method: a class built on DtlsCryptograph writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def dtlsMtuHint(self) -> int:
    """
    Qt's 'quint16 QTlsPrivate::DtlsCryptograph::dtlsMtuHint() const', an
    abstract method: a class built on DtlsCryptograph writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#dtlsMtuHint
    """

  @abstract
  def state(self) -> QDtls.HandshakeState:
    """
    Qt's 'QDtls::HandshakeState QTlsPrivate::DtlsCryptograph::state() const',
    an abstract method: a class built on DtlsCryptograph writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#state

    Returns
    -------

    QDtls.HandshakeState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QDtls.HandshakeState(number)' gives.
    """

  @abstract
  def isConnectionEncrypted(self) -> bool:
    """
    Qt's 'bool QTlsPrivate::DtlsCryptograph::isConnectionEncrypted() const',
    an abstract method: a class built on DtlsCryptograph writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html
    """

  def peerVerificationErrors(self) -> QList[QSslError]:
    """
    Calls Qt's 'QList<QSslError>
    QTlsPrivate::DtlsCryptograph::peerVerificationErrors() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html

    Returns
    -------

    QList[QSslError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslError>
    #      QTlsPrivate::DtlsCryptograph::peerVerificationErrors() const
    address = self.uglySide.call(
        'ritual_ZNK11QTlsPrivate15DtlsCryptograph22peerVerificationErrorsEv',
    )
    from . import QSslError
    return QList[QSslError]._cuteOwning(address)

  @abstract
  def dtlsSessionCipher(self) -> QSslCipher:
    """
    Qt's 'QSslCipher QTlsPrivate::DtlsCryptograph::dtlsSessionCipher()
    const', an abstract method: a class built on DtlsCryptograph writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#dtlsSessionCipher

    Returns
    -------

    QSslCipher
      A new cute QSslCipher around the copy Qt gave back. Python owns it.
    """

  @abstract
  def dtlsSessionProtocol(self) -> QSsl.SslProtocol:
    """
    Qt's 'QSsl::SslProtocol
    QTlsPrivate::DtlsCryptograph::dtlsSessionProtocol() const', an abstract
    method: a class built on DtlsCryptograph writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html

    Returns
    -------

    QSsl.SslProtocol
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSsl.SslProtocol(number)'
      gives.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHostAddress, int, str)
  @abstract
  def setPeer(self, addr: QHostAddress, port: int, name: str) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsCryptograph::setPeer(const QHostAddress
    &addr, quint16 port, const QString &name)', an abstract method: a class
    built on DtlsCryptograph writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#setPeer

    Parameters
    ----------

    addr : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def setPeerVerificationName(self, name: str) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsCryptograph::setPeerVerificationName(const
    QString &name)', an abstract method: a class built on DtlsCryptograph
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(int)
  @abstract
  def setDtlsMtuHint(self, mtu: int) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsCryptograph::setDtlsMtuHint(quint16 mtu)', an
    abstract method: a class built on DtlsCryptograph writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#setDtlsMtuHint

    Parameters
    ----------

    mtu : int
      Passed on as it is.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QTlsPrivate::DtlsCryptograph::DtlsCryptograph()': the class is
    abstract, so C++ cannot make one, and the C++ class of ours does not fill
    in every function it leaves open.
    """
    raise NotImplementedError(
        "'QTlsPrivate.DtlsCryptograph.__init__' has no cute function yet. "
        "Qt's 'QTlsPrivate::DtlsCryptograph::DtlsCryptograph()': the class "
        "is abstract, so C++ cannot make one, and the C++ class of ours "
        "does not fill in every function it leaves open.")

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

  @overload(QUdpSocket, QByteArray)
  @overload(NoneType, QByteArray)
  @abstract
  def startHandshake(
      self,
      socket: Optional[QUdpSocket],
      dgram: QByteArray,
  ) -> bool:
    """
    Qt's 'bool QTlsPrivate::DtlsCryptograph::startHandshake(QUdpSocket
    *socket, const QByteArray &dgram)', an abstract method: a class built on
    DtlsCryptograph writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#startHandshake

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dgram : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """

  @overload(QUdpSocket)
  @overload(NoneType)
  @abstract
  def handleTimeout(self, socket: Optional[QUdpSocket]) -> bool:
    """
    Qt's 'bool QTlsPrivate::DtlsCryptograph::handleTimeout(QUdpSocket
    *socket)', an abstract method: a class built on DtlsCryptograph writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#handleTimeout

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QUdpSocket, QByteArray)
  @overload(NoneType, QByteArray)
  @abstract
  def continueHandshake(
      self,
      socket: Optional[QUdpSocket],
      dgram: QByteArray,
  ) -> bool:
    """
    Qt's 'bool QTlsPrivate::DtlsCryptograph::continueHandshake(QUdpSocket
    *socket, const QByteArray &dgram)', an abstract method: a class built on
    DtlsCryptograph writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#continueHandshake

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dgram : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """

  @overload(QUdpSocket)
  @overload(NoneType)
  @abstract
  def resumeHandshake(self, socket: Optional[QUdpSocket]) -> bool:
    """
    Qt's 'bool QTlsPrivate::DtlsCryptograph::resumeHandshake(QUdpSocket
    *socket)', an abstract method: a class built on DtlsCryptograph writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#resumeHandshake

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QUdpSocket)
  @overload(NoneType)
  @abstract
  def abortHandshake(self, socket: Optional[QUdpSocket]) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsCryptograph::abortHandshake(QUdpSocket
    *socket)', an abstract method: a class built on DtlsCryptograph writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#abortHandshake

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QUdpSocket)
  @overload(NoneType)
  @abstract
  def sendShutdownAlert(self, socket: Optional[QUdpSocket]) -> None:
    """
    Qt's 'void QTlsPrivate::DtlsCryptograph::sendShutdownAlert(QUdpSocket
    *socket)', an abstract method: a class built on DtlsCryptograph writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#sendShutdownAlert

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QList[QSslError])
  def ignoreVerificationErrors(
      self,
      errorsToIgnore: QList[QSslError],
  ) -> None:
    """
    Calls Qt's 'void
    QTlsPrivate::DtlsCryptograph::ignoreVerificationErrors(const
    QList<QSslError> &errorsToIgnore)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html

    Parameters
    ----------

    errorsToIgnore : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTlsPrivate::DtlsCryptograph::ignoreVerificationErrors(const
    #      QList<QSslError> &errorsToIgnore)
    self.uglySide.call(
        'ritual_ZN11QTlsPrivate15DtlsCryptograph24ignoreVerificationErrorsE'
        'RK5QListI9QSslErrorE',
        self._valueOf(errorsToIgnore),
    )

  @overload(QUdpSocket, QByteArray)
  @overload(NoneType, QByteArray)
  @abstract
  def writeDatagramEncrypted(
      self,
      socket: Optional[QUdpSocket],
      dgram: QByteArray,
  ) -> int:
    """
    Qt's 'qint64
    QTlsPrivate::DtlsCryptograph::writeDatagramEncrypted(QUdpSocket *socket,
    const QByteArray &dgram)', an abstract method: a class built on
    DtlsCryptograph writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dgram : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """

  @overload(QUdpSocket, QByteArray)
  @overload(NoneType, QByteArray)
  @abstract
  def decryptDatagram(
      self,
      socket: Optional[QUdpSocket],
      dgram: QByteArray,
  ) -> QByteArray:
    """
    Qt's 'QByteArray QTlsPrivate::DtlsCryptograph::decryptDatagram(QUdpSocket
    *socket, const QByteArray &dgram)', an abstract method: a class built on
    DtlsCryptograph writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-dtlscryptograph.html#decryptDatagram

    Parameters
    ----------

    socket : Optional[QUdpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dgram : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
