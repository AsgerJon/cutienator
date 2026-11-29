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

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSocks5Authenticator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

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
  that Python can call so far, 3 names in all: 'beginAuthenticate',
  'continueAuthenticate', 'errorString'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QSocks5PasswordAuthenticator that Python can read are
  attributes, 2 in all: 'userName', 'password'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'char QSocks5PasswordAuthenticator::methodId()': gives a single
    letter as C has it.
  - Qt's 'QSocks5PasswordAuthenticator::~QSocks5PasswordAuthenticator()': the
    destructor: Python removes its C++ QSocks5PasswordAuthenticator by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 leans on 'QSocks5PasswordAuthenticator.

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
  - Each name of Qt's QSocks5PasswordAuthenticator that has no cute function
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const
      QString &userName, const QString &password)': leans on
      'QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket*,
      bool*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    - Qt's 'QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const
      QSocks5PasswordAuthenticator &other)': leans on
      'QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket*,
      bool*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSocks5PasswordAuthenticator.__init__' has no cute function yet. "
        "Qt's "
        "'QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const "
        "QString &userName, const QString &password)': leans on "
        "'QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket*, "
        "bool*)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's "
        "'QSocks5PasswordAuthenticator::QSocks5PasswordAuthenticator(const "
        "QSocks5PasswordAuthenticator &other)': leans on "
        "'QSocks5PasswordAuthenticator::continueAuthenticate(QTcpSocket*, "
        "bool*)', which Qt's source does not mark for use from outside Qt "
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
    given = self.uglySide.call(
        'ritual_ZN28QSocks5PasswordAuthenticator17beginAuthenticateEP10QTcp'
        'SocketPb',
        self._addressOf(socket), ctypes.addressof(completed),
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
    given = self.uglySide.call(
        'ritual_ZN28QSocks5PasswordAuthenticator20continueAuthenticateEP10Q'
        'TcpSocketPb',
        self._addressOf(socket), ctypes.addressof(completed),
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
