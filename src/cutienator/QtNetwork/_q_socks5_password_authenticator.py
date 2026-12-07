"""
QSocks5PasswordAuthenticator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsocks5socketengine_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSocks5PasswordAuthenticator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSocks5Authenticator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QTcpSocket
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTcpSocket = WAIT['QTcpSocket']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSocks5PasswordAuthenticator(QSocks5Authenticator):
  """
  The cute side of Qt's QSocks5PasswordAuthenticator: a plain Python object
  standing in front of one C++ QSocks5PasswordAuthenticator.

  It is built on the cute 'QSocks5Authenticator', as Qt's
  QSocks5PasswordAuthenticator is built on Qt's QSocks5Authenticator, and has
  everything that class has.

  C++ hands a QSocks5PasswordAuthenticator around as a copy, so every C++
  QSocks5PasswordAuthenticator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSocks5PasswordAuthenticator that has a ritual and
  that Python can call so far, 4 names in all: 'methodId',
  'beginAuthenticate', 'continueAuthenticate', 'errorString'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSocks5PasswordAuthenticator that Python can read are attributes, 2 in all:
  'userName', 'password'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSocks5PasswordAuthenticator::~QSocks5PasswordAuthenticator()': the
    destructor: Python removes its C++ QSocks5PasswordAuthenticator by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QSocks5PasswordAuthenticator is created at the first use, not by
    'QSocks5PasswordAuthenticator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSocks5PasswordAuthenticator back gives a copy the
    ritual made for Python, in a new cute QSocks5PasswordAuthenticator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSocks5PasswordAuthenticator'

  #  Qt's '~QSocks5PasswordAuthenticator()'. Naming it makes this a value
  #  class: Python owns every C++ QSocks5PasswordAuthenticator behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QSocks5PasswordAuthenticatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSocks5PasswordAuthenticator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  userName = Field()
  password = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userName.GET
  def _getUserName(self) -> str:
    """
    Reads Qt's data member 'QString QSocks5PasswordAuthenticator::userName'.
    """
    #  reads the data member QString QSocks5PasswordAuthenticator::userName
    return self.uglySide.call(
        'ritual_get_28QSocks5PasswordAuthenticator8userName',
    )

  @password.GET
  def _getPassword(self) -> str:
    """
    Reads Qt's data member 'QString QSocks5PasswordAuthenticator::password'.
    """
    #  reads the data member QString QSocks5PasswordAuthenticator::password
    return self.uglySide.call(
        'ritual_get_28QSocks5PasswordAuthenticator8password',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userName.SET
  def _setUserName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSocks5PasswordAuthenticator::userName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('userName', value, str)
    #  writes the data member QString QSocks5PasswordAuthenticator::userName
    self.uglySide.call(
        'ritual_set_28QSocks5PasswordAuthenticator8userName', value,
    )

  @password.SET
  def _setPassword(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSocks5PasswordAuthenticator::password'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('password', value, str)
    #  writes the data member QString QSocks5PasswordAuthenticator::password
    self.uglySide.call(
        'ritual_set_28QSocks5PasswordAuthenticator8password', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSocks5PasswordAuthenticator:
    """
    Gives a new QSocks5PasswordAuthenticator made by Qt's copy constructor: a
    C++ QSocks5PasswordAuthenticator of its own, which Python owns, holding
    what this one holds.
    """
    return QSocks5PasswordAuthenticator(self)

  def __deepcopy__(self, memo: dict) -> QSocks5PasswordAuthenticator:
    """As '__copy__': C++ copies a QSocks5PasswordAuthenticator whole."""
    return QSocks5PasswordAuthenticator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str)
  def __init__(self, userName: str, password: str) -> None:
    """
    Notes what was given, for Qt's
    'QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const QString
    &userName, const QString &password)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5passwordauthenticator.html

    Parameters
    ----------

    userName : str
      Passed on as it is: a QString is made of it for the call.

    password : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const
    #      QString &userName, const QString &password)
    self._noteCreation(
        QSocks5PasswordAuthenticator, lambda: Rituals.callFrom(
            'QtNetwork',
            'ritual_ZN28QSocks5PasswordAuthenticatorC1ERK7QStringS2_',
            userName, password,
        ))

  @overload(THIS)
  def __init__(self, other: QSocks5PasswordAuthenticator) -> None:
    """
    Notes what was given, for Qt's
    'QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const
    QSocks5PasswordAuthenticator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5passwordauthenticator.html

    Parameters
    ----------

    other : QSocks5PasswordAuthenticator
      Passed on as a value: Qt reads the C++ QSocks5PasswordAuthenticator,
      which stays Python's own.
    """
    #  QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const
    #      QSocks5PasswordAuthenticator &other)
    self._noteCreation(
        QSocks5PasswordAuthenticator, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN28QSocks5PasswordAuthenticatorC1ERKS_',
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

  def methodId(self) -> str:
    """
    Calls Qt's 'char QSocks5PasswordAuthenticator::methodId()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5passwordauthenticator.html#methodId

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.
    """
    #  char QSocks5PasswordAuthenticator::methodId()
    ritual = 'ritual_ZN28QSocks5PasswordAuthenticator8methodIdEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QSocks5PasswordAuthenticator8methodIdEv'
    letter = self.uglySide.call(ritual)
    return letter.decode('latin-1')

  @overload(QTcpSocket)
  @overload(NoneType)
  def beginAuthenticate(
      self,
      socket: Optional[QTcpSocket],
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool
    QSocks5PasswordAuthenticator::beginAuthenticate(QTcpSocket *socket, bool
    *completed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5passwordauthenticator.html

    Parameters
    ----------

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'completed'.
    """
    #  bool QSocks5PasswordAuthenticator::beginAuthenticate(QTcpSocket
    #      *socket, bool *completed)
    completed = ctypes.c_bool()
    ritual = (
        'ritual_ZN28QSocks5PasswordAuthenticator17beginAuthenticateEP10QTcp'
        'SocketPb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSocks5PasswordAuthenticator17beginAuthenticateEP'
          '10QTcpSocketPb')
    given = self.uglySide.call(
        ritual, self._addressOf(socket), ctypes.addressof(completed),
    )
    return given, completed.value

  @overload(QTcpSocket)
  @overload(NoneType)
  def continueAuthenticate(
      self,
      socket: Optional[QTcpSocket],
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool
    QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket *socket,
    bool *completed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5passwordauthenticator.html

    Parameters
    ----------

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'completed'.
    """
    #  bool QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket
    #      *socket, bool *completed)
    completed = ctypes.c_bool()
    ritual = (
        'ritual_ZN28QSocks5PasswordAuthenticator20continueAuthenticateEP10Q'
        'TcpSocketPb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QSocks5PasswordAuthenticator20continueAuthenticat'
          'eEP10QTcpSocketPb')
    given = self.uglySide.call(
        ritual, self._addressOf(socket), ctypes.addressof(completed),
    )
    return given, completed.value

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QSocks5PasswordAuthenticator::errorString()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsocks5passwordauthenticator.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSocks5PasswordAuthenticator::errorString()
    ritual = 'ritual_ZN28QSocks5PasswordAuthenticator11errorStringEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QSocks5PasswordAuthenticator11errorStringEv'
    return self.uglySide.call(ritual)
