"""
QSslPreSharedKeyAuthenticatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsslpresharedkeyauthenticator_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSslPreSharedKeyAuthenticatorPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QSslPreSharedKeyAuthenticatorPrivate(QSharedData):
  """
  The cute side of Qt's QSslPreSharedKeyAuthenticatorPrivate: a plain Python
  object standing in front of one C++ QSslPreSharedKeyAuthenticatorPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QSslPreSharedKeyAuthenticatorPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QSslPreSharedKeyAuthenticatorPrivate around as a copy, so every
  C++ QSslPreSharedKeyAuthenticatorPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QSslPreSharedKeyAuthenticatorPrivate yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSslPreSharedKeyAuthenticatorPrivate that Python can read are attributes, 5
  in all: 'identityHint', 'identity', 'maximumIdentityLength',
  'preSharedKey', 'maximumPreSharedKeyLength'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSslPreSharedKeyAuthenticatorPrivate::
    ~QSslPreSharedKeyAuthenticatorPrivate()': the destructor: Python removes
    its C++ QSslPreSharedKeyAuthenticatorPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSslPreSharedKeyAuthenticatorPrivate is created at the first use,
    not by 'QSslPreSharedKeyAuthenticatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSslPreSharedKeyAuthenticatorPrivate back gives a
    copy the ritual made for Python, in a new cute
    QSslPreSharedKeyAuthenticatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSslPreSharedKeyAuthenticatorPrivate'

  #  Qt's '~QSslPreSharedKeyAuthenticatorPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QSslPreSharedKeyAuthenticatorPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN36QSslPreSharedKeyAuthenticatorPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSslPreSharedKeyAuthenticatorPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  identityHint = Field()
  identity = Field()
  maximumIdentityLength = Field()
  preSharedKey = Field()
  maximumPreSharedKeyLength = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identityHint.GET
  def _getIdentityHint(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSslPreSharedKeyAuthenticatorPrivate::identityHint' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSslPreSharedKeyAuthenticatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QSslPreSharedKeyAuthenticatorPrivate::identityHint
    address = self.uglySide.call(
        'ritual_get_36QSslPreSharedKeyAuthenticatorPrivate12identityHint',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @identity.GET
  def _getIdentity(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSslPreSharedKeyAuthenticatorPrivate::identity' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSslPreSharedKeyAuthenticatorPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray
    #      QSslPreSharedKeyAuthenticatorPrivate::identity
    address = self.uglySide.call(
        'ritual_get_36QSslPreSharedKeyAuthenticatorPrivate8identity',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @maximumIdentityLength.GET
  def _getMaximumIdentityLength(self) -> int:
    """
    Reads Qt's data member 'int
    QSslPreSharedKeyAuthenticatorPrivate::maximumIdentityLength'.
    """
    #  reads the data member int
    #      QSslPreSharedKeyAuthenticatorPrivate::maximumIdentityLength
    return self.uglySide.call(
        'ritual_get_36QSslPreSharedKeyAuthenticatorPrivate21maximumIdentity'
        'Length',
    )

  @preSharedKey.GET
  def _getPreSharedKey(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSslPreSharedKeyAuthenticatorPrivate::preSharedKey' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSslPreSharedKeyAuthenticatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QSslPreSharedKeyAuthenticatorPrivate::preSharedKey
    address = self.uglySide.call(
        'ritual_get_36QSslPreSharedKeyAuthenticatorPrivate12preSharedKey',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @maximumPreSharedKeyLength.GET
  def _getMaximumPreSharedKeyLength(self) -> int:
    """
    Reads Qt's data member 'int
    QSslPreSharedKeyAuthenticatorPrivate::maximumPreSharedKeyLength'.
    """
    #  reads the data member int
    #      QSslPreSharedKeyAuthenticatorPrivate::maximumPreSharedKeyLength
    return self.uglySide.call(
        'ritual_get_36QSslPreSharedKeyAuthenticatorPrivate25maximumPreShare'
        'dKeyLength',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @identityHint.SET
  def _setIdentityHint(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslPreSharedKeyAuthenticatorPrivate::identityHint'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('identityHint', value, QByteArray)
    #  writes the data member QByteArray
    #      QSslPreSharedKeyAuthenticatorPrivate::identityHint
    self.uglySide.call(
        'ritual_set_36QSslPreSharedKeyAuthenticatorPrivate12identityHint',
        self._valueOf(value),
    )

  @identity.SET
  def _setIdentity(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslPreSharedKeyAuthenticatorPrivate::identity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('identity', value, QByteArray)
    #  writes the data member QByteArray
    #      QSslPreSharedKeyAuthenticatorPrivate::identity
    self.uglySide.call(
        'ritual_set_36QSslPreSharedKeyAuthenticatorPrivate8identity',
        self._valueOf(value),
    )

  @maximumIdentityLength.SET
  def _setMaximumIdentityLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSslPreSharedKeyAuthenticatorPrivate::maximumIdentityLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumIdentityLength', value, int)
    #  writes the data member int
    #      QSslPreSharedKeyAuthenticatorPrivate::maximumIdentityLength
    self.uglySide.call(
        'ritual_set_36QSslPreSharedKeyAuthenticatorPrivate21maximumIdentity'
        'Length',
        value,
    )

  @preSharedKey.SET
  def _setPreSharedKey(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSslPreSharedKeyAuthenticatorPrivate::preSharedKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('preSharedKey', value, QByteArray)
    #  writes the data member QByteArray
    #      QSslPreSharedKeyAuthenticatorPrivate::preSharedKey
    self.uglySide.call(
        'ritual_set_36QSslPreSharedKeyAuthenticatorPrivate12preSharedKey',
        self._valueOf(value),
    )

  @maximumPreSharedKeyLength.SET
  def _setMaximumPreSharedKeyLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSslPreSharedKeyAuthenticatorPrivate::maximumPreSharedKeyLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumPreSharedKeyLength', value, int)
    #  writes the data member int
    #      QSslPreSharedKeyAuthenticatorPrivate::maximumPreSharedKeyLength
    self.uglySide.call(
        'ritual_set_36QSslPreSharedKeyAuthenticatorPrivate25maximumPreShare'
        'dKeyLength',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSslPreSharedKeyAuthenticatorPrivate:
    """
    Gives a new QSslPreSharedKeyAuthenticatorPrivate made by Qt's copy
    constructor: a C++ QSslPreSharedKeyAuthenticatorPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QSslPreSharedKeyAuthenticatorPrivate(self)

  def __deepcopy__(self, memo: dict) -> QSslPreSharedKeyAuthenticatorPrivate:
    """As '__copy__': C++ copies a QSslPreSharedKeyAuthenticatorPrivate whole."""
    return QSslPreSharedKeyAuthenticatorPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSslPreSharedKeyAuthenticatorPrivate::
    QSslPreSharedKeyAuthenticatorPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslpresharedkeyauthenticatorprivate.html
    """
    #  QSslPreSharedKeyAuthenticatorPrivate::
    #      QSslPreSharedKeyAuthenticatorPrivate()
    self._noteCreation(
        QSslPreSharedKeyAuthenticatorPrivate, lambda: Rituals.callFrom(
            'QtNetwork',
            'ritual_ZN36QSslPreSharedKeyAuthenticatorPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSslPreSharedKeyAuthenticatorPrivate) -> None:
    """
    Notes what was given, for Qt's 'QSslPreSharedKeyAuthenticatorPrivate::
    QSslPreSharedKeyAuthenticatorPrivate(const
    QSslPreSharedKeyAuthenticatorPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsslpresharedkeyauthenticatorprivate.html

    Parameters
    ----------

    other : QSslPreSharedKeyAuthenticatorPrivate
      Passed on as a value: Qt reads the C++
      QSslPreSharedKeyAuthenticatorPrivate, which stays Python's own.
    """
    #  QSslPreSharedKeyAuthenticatorPrivate::
    #      QSslPreSharedKeyAuthenticatorPrivate(const
    #      QSslPreSharedKeyAuthenticatorPrivate &other)
    self._noteCreation(
        QSslPreSharedKeyAuthenticatorPrivate, lambda: Rituals.callFrom(
            'QtNetwork',
            'ritual_ZN36QSslPreSharedKeyAuthenticatorPrivateC1ERKS_',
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
