"""
QWebSocketHandshakeResponse binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsockethandshakeresponse_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebSocketHandshakeResponse to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import QWebSocketProtocol

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QTextStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextStream = WAIT['QTextStream']


class QWebSocketHandshakeResponse(QObject):
  """
  The cute side of Qt's QWebSocketHandshakeResponse: a plain Python object
  standing in front of one C++ QWebSocketHandshakeResponse.

  It is built on the cute 'QObject', as Qt's QWebSocketHandshakeResponse is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebSocketHandshakeResponse that has a ritual and
  that Python can call so far, 10 names in all: 'metaObject', 'isValid',
  'canUpgrade', 'acceptedProtocol', 'acceptedExtension', 'acceptedVersion',
  'error', 'errorString', 'calculateAcceptKey', 'writeToStream'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QWebSocketHandshakeResponse that Python
  can read are attributes, 8 in all: 'm_isValid', 'm_canUpgrade',
  'm_response', 'm_acceptedProtocol', 'm_acceptedExtension',
  'm_acceptedVersion', 'm_error', 'm_errorString'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebSocketHandshakeResponse::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QWebSocketHandshakeResponse::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QWebSocketHandshakeResponse::~QWebSocketHandshakeResponse()': the
    destructor: Python never removes a C++ QWebSocketHandshakeResponse.

  What has no ritual
  ------------------

  8 of the 21 functions Qt declares: 2 not a gap; 2 forbidden; 2 leans on
  'QWebSocketHandshakeResponse; 1 cannot be called and cannot be called
  through the meta-object and cannot be copied; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QWebSocketHandshakeResponse is created at the first use, not by
    'QWebSocketHandshakeResponse(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebSocketHandshakeResponse.
  - Qt tells when it has removed the C++ QWebSocketHandshakeResponse. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QWebSocketHandshakeResponse that has no cute function
    yet, '__init__', 'getHandshakeResponse', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketHandshakeResponse'

  #  A C++ QWebSocketHandshakeResponse Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebSocketHandshakeResponse'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketHandshakeResponse, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_isValid = Field()
  m_canUpgrade = Field()
  m_response = Field()
  m_acceptedProtocol = Field()
  m_acceptedExtension = Field()
  m_acceptedVersion = Field()
  m_error = Field()
  m_errorString = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_isValid.GET
  def _getM_isValid(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketHandshakeResponse::m_isValid'.
    """
    #  reads the data member bool QWebSocketHandshakeResponse::m_isValid
    return self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse9m_isValid',
    )

  @m_canUpgrade.GET
  def _getM_canUpgrade(self) -> bool:
    """
    Reads Qt's data member 'bool QWebSocketHandshakeResponse::m_canUpgrade'.
    """
    #  reads the data member bool QWebSocketHandshakeResponse::m_canUpgrade
    return self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse12m_canUpgrade',
    )

  @m_response.GET
  def _getM_response(self) -> str:
    """
    Reads Qt's data member 'QString QWebSocketHandshakeResponse::m_response'.
    """
    #  reads the data member QString QWebSocketHandshakeResponse::m_response
    return self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse10m_response',
    )

  @m_acceptedProtocol.GET
  def _getM_acceptedProtocol(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebSocketHandshakeResponse::m_acceptedProtocol'.
    """
    #  reads the data member QString
    #      QWebSocketHandshakeResponse::m_acceptedProtocol
    return self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse18m_acceptedProtocol',
    )

  @m_acceptedExtension.GET
  def _getM_acceptedExtension(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebSocketHandshakeResponse::m_acceptedExtension'.
    """
    #  reads the data member QString
    #      QWebSocketHandshakeResponse::m_acceptedExtension
    return self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse19m_acceptedExtension',
    )

  @m_acceptedVersion.GET
  def _getM_acceptedVersion(self) -> QWebSocketProtocol.Version:
    """
    Reads Qt's data member 'QWebSocketProtocol::Version
    QWebSocketHandshakeResponse::m_acceptedVersion'.
    """
    #  reads the data member QWebSocketProtocol::Version
    #      QWebSocketHandshakeResponse::m_acceptedVersion
    return QWebSocketProtocol.Version(self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse17m_acceptedVersion',
    ))

  @m_error.GET
  def _getM_error(self) -> QWebSocketProtocol.CloseCode:
    """
    Reads Qt's data member 'QWebSocketProtocol::CloseCode
    QWebSocketHandshakeResponse::m_error'.
    """
    #  reads the data member QWebSocketProtocol::CloseCode
    #      QWebSocketHandshakeResponse::m_error
    return QWebSocketProtocol.CloseCode(self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse7m_error',
    ))

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebSocketHandshakeResponse::m_errorString'.
    """
    #  reads the data member QString
    #      QWebSocketHandshakeResponse::m_errorString
    return self.uglySide.call(
        'ritual_get_27QWebSocketHandshakeResponse13m_errorString',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWebSocketHandshakeResponse::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebSocketHandshakeResponse::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketHandshakeResponse::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#isValid
    """
    #  bool QWebSocketHandshakeResponse::isValid() const
    return self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse7isValidEv',
    )

  def canUpgrade(self) -> bool:
    """
    Calls Qt's 'bool QWebSocketHandshakeResponse::canUpgrade() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#canUpgrade
    """
    #  bool QWebSocketHandshakeResponse::canUpgrade() const
    return self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse10canUpgradeEv',
    )

  def acceptedProtocol(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeResponse::acceptedProtocol()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#acceptedProtocol

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeResponse::acceptedProtocol() const
    return self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse16acceptedProtocolEv',
    )

  def acceptedExtension(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeResponse::acceptedExtension()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#acceptedExtension

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeResponse::acceptedExtension() const
    return self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse17acceptedExtensionEv',
    )

  def acceptedVersion(self) -> QWebSocketProtocol.Version:
    """
    Calls Qt's 'QWebSocketProtocol::Version
    QWebSocketHandshakeResponse::acceptedVersion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#acceptedVersion

    Returns
    -------

    QWebSocketProtocol.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QWebSocketProtocol.Version(number)' gives.
    """
    #  QWebSocketProtocol::Version
    #      QWebSocketHandshakeResponse::acceptedVersion() const
    return QWebSocketProtocol.Version(self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse15acceptedVersionEv',
    ))

  def error(self) -> QWebSocketProtocol.CloseCode:
    """
    Calls Qt's 'QWebSocketProtocol::CloseCode
    QWebSocketHandshakeResponse::error() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#error

    Returns
    -------

    QWebSocketProtocol.CloseCode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QWebSocketProtocol.CloseCode(number)' gives.
    """
    #  QWebSocketProtocol::CloseCode QWebSocketHandshakeResponse::error()
    #      const
    return QWebSocketProtocol.CloseCode(self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse5errorEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeResponse::errorString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeResponse::errorString() const
    return self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse11errorStringEv',
    )

  @overload(str)
  def calculateAcceptKey(self, key: str) -> str:
    """
    Calls Qt's 'QString QWebSocketHandshakeResponse::calculateAcceptKey(const
    QString &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebSocketHandshakeResponse::calculateAcceptKey(const QString
    #      &key) const
    return self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse18calculateAcceptKeyERK7QSt'
        'ring',
        key,
    )

  @overload(QTextStream)
  def writeToStream(self, textStream: QTextStream) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream
    &QWebSocketHandshakeResponse::writeToStream(QTextStream &textStream)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeresponse.html#writeToStream

    Parameters
    ----------

    textStream : QTextStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextStream &QWebSocketHandshakeResponse::writeToStream(QTextStream
    #      &textStream) const
    address = self.uglySide.call(
        'ritual_ZNK27QWebSocketHandshakeResponse13writeToStreamER11QTextStr'
        'eam',
        self._addressOf(textStream),
    )
    from ..QtCore import QTextStream
    return QTextStream._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_isValid.SET
  def _setM_isValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketHandshakeResponse::m_isValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isValid', value, bool)
    #  writes the data member bool QWebSocketHandshakeResponse::m_isValid
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse9m_isValid', value,
    )

  @m_canUpgrade.SET
  def _setM_canUpgrade(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebSocketHandshakeResponse::m_canUpgrade'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_canUpgrade', value, bool)
    #  writes the data member bool QWebSocketHandshakeResponse::m_canUpgrade
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse12m_canUpgrade', value,
    )

  @m_response.SET
  def _setM_response(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebSocketHandshakeResponse::m_response'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_response', value, str)
    #  writes the data member QString QWebSocketHandshakeResponse::m_response
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse10m_response', value,
    )

  @m_acceptedProtocol.SET
  def _setM_acceptedProtocol(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebSocketHandshakeResponse::m_acceptedProtocol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_acceptedProtocol', value, str)
    #  writes the data member QString
    #      QWebSocketHandshakeResponse::m_acceptedProtocol
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse18m_acceptedProtocol',
        value,
    )

  @m_acceptedExtension.SET
  def _setM_acceptedExtension(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebSocketHandshakeResponse::m_acceptedExtension'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_acceptedExtension', value, str)
    #  writes the data member QString
    #      QWebSocketHandshakeResponse::m_acceptedExtension
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse19m_acceptedExtension',
        value,
    )

  @m_acceptedVersion.SET
  def _setM_acceptedVersion(self, value: QWebSocketProtocol.Version) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::Version
    QWebSocketHandshakeResponse::m_acceptedVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.Version):
      raise TypeException(
          'm_acceptedVersion', value, QWebSocketProtocol.Version)
    #  writes the data member QWebSocketProtocol::Version
    #      QWebSocketHandshakeResponse::m_acceptedVersion
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse17m_acceptedVersion',
        value.value,
    )

  @m_error.SET
  def _setM_error(self, value: QWebSocketProtocol.CloseCode) -> None:
    """
    Writes Qt's data member 'QWebSocketProtocol::CloseCode
    QWebSocketHandshakeResponse::m_error'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QWebSocketProtocol.CloseCode):
      raise TypeException('m_error', value, QWebSocketProtocol.CloseCode)
    #  writes the data member QWebSocketProtocol::CloseCode
    #      QWebSocketHandshakeResponse::m_error
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse7m_error', value.value,
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebSocketHandshakeResponse::m_errorString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString
    #      QWebSocketHandshakeResponse::m_errorString
    self.uglySide.call(
        'ritual_set_27QWebSocketHandshakeResponse13m_errorString', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QWebSocketHandshakeResponse::QWebSocketHandshakeResponse(const
    QWebSocketHandshakeRequest &request, const QString &serverName, bool
    isOriginAllowed, const QList<QWebSocketProtocol::Version>
    &supportedVersions, const QList<QString> &supportedProtocols, const
    QList<QString> &supportedExtensions)': leans on
    'QWebSocketHandshakeResponse::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QWebSocketHandshakeResponse.__init__' has no cute function yet. "
        "Qt's "
        "'QWebSocketHandshakeResponse::QWebSocketHandshakeResponse(const "
        "QWebSocketHandshakeRequest &request, const QString &serverName, "
        "bool isOriginAllowed, const QList<QWebSocketProtocol::Version> "
        "&supportedVersions, const QList<QString> &supportedProtocols, "
        "const QList<QString> &supportedExtensions)': leans on "
        "'QWebSocketHandshakeResponse::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
  def getHandshakeResponse(*__, **_) -> Never:
    """
    Qt's 'QString QWebSocketHandshakeResponse::getHandshakeResponse(const
    QWebSocketHandshakeRequest &request, const QString &serverName, bool
    isOriginAllowed, const QList<QWebSocketProtocol::Version>
    &supportedVersions, const QList<QString> &supportedProtocols, const
    QList<QString> &supportedExtensions)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'listIntersection'.
    """
    raise NotImplementedError(
        "'QWebSocketHandshakeResponse.getHandshakeResponse' has no cute "
        "function yet. Qt's 'QString "
        "QWebSocketHandshakeResponse::getHandshakeResponse(const "
        "QWebSocketHandshakeRequest &request, const QString &serverName, "
        "bool isOriginAllowed, const QList<QWebSocketProtocol::Version> "
        "&supportedVersions, const QList<QString> &supportedProtocols, "
        "const QList<QString> &supportedExtensions)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'listIntersection'.")
