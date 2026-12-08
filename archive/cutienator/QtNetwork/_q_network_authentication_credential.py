"""
QNetworkAuthenticationCredential binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessauthenticationmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QNetworkAuthenticationCredential to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QNetworkAuthenticationCredential(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNetworkAuthenticationCredential: a plain Python
  object standing in front of one C++ QNetworkAuthenticationCredential.

  C++ hands a QNetworkAuthenticationCredential around as a copy, so every C++
  QNetworkAuthenticationCredential behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QNetworkAuthenticationCredential that has a ritual
  and that Python can call so far, 1 name in all: 'isNull'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QNetworkAuthenticationCredential that Python can read are attributes, 3 in
  all: 'domain', 'user', 'password'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QNetworkAuthenticationCredential::~QNetworkAuthenticationCredential()':
    the destructor: Python removes its C++ QNetworkAuthenticationCredential
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QNetworkAuthenticationCredential is created at the first use, not
    by 'QNetworkAuthenticationCredential(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkAuthenticationCredential back gives a copy
    the ritual made for Python, in a new cute
    QNetworkAuthenticationCredential.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkAuthenticationCredential'

  #  Qt's '~QNetworkAuthenticationCredential()'. Naming it makes this a value
  #  class: Python owns every C++ QNetworkAuthenticationCredential behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QNetworkAuthenticationCredentialD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkAuthenticationCredential, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  domain = Field()
  user = Field()
  password = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @domain.GET
  def _getDomain(self) -> str:
    """
    Reads Qt's data member 'QString
    QNetworkAuthenticationCredential::domain'.
    """
    #  reads the data member QString QNetworkAuthenticationCredential::domain
    return self.uglySide.call(
        'ritual_get_32QNetworkAuthenticationCredential6domain',
    )

  @user.GET
  def _getUser(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkAuthenticationCredential::user'.
    """
    #  reads the data member QString QNetworkAuthenticationCredential::user
    return self.uglySide.call(
        'ritual_get_32QNetworkAuthenticationCredential4user',
    )

  @password.GET
  def _getPassword(self) -> str:
    """
    Reads Qt's data member 'QString
    QNetworkAuthenticationCredential::password'.
    """
    #  reads the data member QString
    #      QNetworkAuthenticationCredential::password
    return self.uglySide.call(
        'ritual_get_32QNetworkAuthenticationCredential8password',
    )

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QNetworkAuthenticationCredential::isNull() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkauthenticationcredential.html#isNull
    """
    #  bool QNetworkAuthenticationCredential::isNull() const
    return self.uglySide.call(
        'ritual_ZNK32QNetworkAuthenticationCredential6isNullEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @domain.SET
  def _setDomain(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkAuthenticationCredential::domain'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('domain', value, str)
    #  writes the data member QString
    #      QNetworkAuthenticationCredential::domain
    self.uglySide.call(
        'ritual_set_32QNetworkAuthenticationCredential6domain', value,
    )

  @user.SET
  def _setUser(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNetworkAuthenticationCredential::user'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('user', value, str)
    #  writes the data member QString QNetworkAuthenticationCredential::user
    self.uglySide.call(
        'ritual_set_32QNetworkAuthenticationCredential4user', value,
    )

  @password.SET
  def _setPassword(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkAuthenticationCredential::password'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('password', value, str)
    #  writes the data member QString
    #      QNetworkAuthenticationCredential::password
    self.uglySide.call(
        'ritual_set_32QNetworkAuthenticationCredential8password', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNetworkAuthenticationCredential:
    """
    Gives a new QNetworkAuthenticationCredential made by Qt's copy
    constructor: a C++ QNetworkAuthenticationCredential of its own, which
    Python owns, holding what this one holds.
    """
    return QNetworkAuthenticationCredential(self)

  def __deepcopy__(self, memo: dict) -> QNetworkAuthenticationCredential:
    """As '__copy__': C++ copies a QNetworkAuthenticationCredential whole."""
    return QNetworkAuthenticationCredential(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkAuthenticationCredential::QNetworkAuthenticationCredential()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkauthenticationcredential.html
    """
    #  QNetworkAuthenticationCredential::QNetworkAuthenticationCredential()
    self._noteCreation(
        QNetworkAuthenticationCredential, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN32QNetworkAuthenticationCredentialC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QNetworkAuthenticationCredential) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkAuthenticationCredential::QNetworkAuthenticationCredential(const
    QNetworkAuthenticationCredential &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkauthenticationcredential.html

    Parameters
    ----------

    other : QNetworkAuthenticationCredential
      Passed on as a value: Qt reads the C++
      QNetworkAuthenticationCredential, which stays Python's own.
    """
    #  QNetworkAuthenticationCredential::
    #      QNetworkAuthenticationCredential(const
    #      QNetworkAuthenticationCredential &other)
    self._noteCreation(
        QNetworkAuthenticationCredential, lambda: Rituals.callFrom(
            'QtNetwork',
            'ritual_ZN32QNetworkAuthenticationCredentialC1ERKS_',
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
