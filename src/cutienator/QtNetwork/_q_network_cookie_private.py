"""
QNetworkCookiePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkcookie_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QNetworkCookiePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QNetworkCookie

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArrayView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']


class QNetworkCookiePrivate(QSharedData):
  """
  The cute side of Qt's QNetworkCookiePrivate: a plain Python object standing
  in front of one C++ QNetworkCookiePrivate.

  It is built on the cute 'QSharedData', as Qt's QNetworkCookiePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QNetworkCookiePrivate around as a copy, so every C++
  QNetworkCookiePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNetworkCookiePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'parseSetCookieHeaderLine'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QNetworkCookiePrivate that Python can read are attributes, 9 in all:
  'expirationDate', 'domain', 'path', 'comment', 'name', 'value', 'sameSite',
  'secure', 'httpOnly'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkCookiePrivate::~QNetworkCookiePrivate()': the destructor:
    Python removes its C++ QNetworkCookiePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QNetworkCookiePrivate is created at the first use, not by
    'QNetworkCookiePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkCookiePrivate back gives a copy the ritual
    made for Python, in a new cute QNetworkCookiePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArrayView)
  def parseSetCookieHeaderLine(
      cookieString: QByteArrayView,
  ) -> QList[QNetworkCookie]:
    """
    Calls Qt's 'QList<QNetworkCookie>
    QNetworkCookiePrivate::parseSetCookieHeaderLine(QByteArrayView
    cookieString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcookieprivate.html

    Parameters
    ----------

    cookieString : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QList[QNetworkCookie]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNetworkCookie>
    #      QNetworkCookiePrivate::parseSetCookieHeaderLine(QByteArrayView
    #      cookieString)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN21QNetworkCookiePrivate24parseSetCookieHeaderLineE14QByte'
        'ArrayView',
        CuteMixin._valueOf(cookieString),
    )
    return QList[QNetworkCookie]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkCookiePrivate'

  #  Qt's '~QNetworkCookiePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QNetworkCookiePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QNetworkCookiePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkCookiePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  expirationDate = Field()
  domain = Field()
  path = Field()
  comment = Field()
  name = Field()
  value = Field()
  sameSite = Field()
  secure = Field()
  httpOnly = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expirationDate.GET
  def _getExpirationDate(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QNetworkCookiePrivate::expirationDate'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QNetworkCookiePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QDateTime QNetworkCookiePrivate::expirationDate
    address = self.uglySide.call(
        'ritual_get_21QNetworkCookiePrivate14expirationDate',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @domain.GET
  def _getDomain(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkCookiePrivate::domain'.
    """
    #  reads the data member QString QNetworkCookiePrivate::domain
    return self.uglySide.call('ritual_get_21QNetworkCookiePrivate6domain')

  @path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkCookiePrivate::path'.
    """
    #  reads the data member QString QNetworkCookiePrivate::path
    return self.uglySide.call('ritual_get_21QNetworkCookiePrivate4path')

  @comment.GET
  def _getComment(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkCookiePrivate::comment'.
    """
    #  reads the data member QString QNetworkCookiePrivate::comment
    return self.uglySide.call('ritual_get_21QNetworkCookiePrivate7comment')

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNetworkCookiePrivate::name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QNetworkCookiePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray QNetworkCookiePrivate::name
    address = self.uglySide.call('ritual_get_21QNetworkCookiePrivate4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @value.GET
  def _getValue(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QNetworkCookiePrivate::value' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNetworkCookiePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QNetworkCookiePrivate::value
    address = self.uglySide.call('ritual_get_21QNetworkCookiePrivate5value')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @sameSite.GET
  def _getSameSite(self) -> QNetworkCookie.SameSite:
    """
    Reads Qt's data member 'QNetworkCookie::SameSite
    QNetworkCookiePrivate::sameSite'.
    """
    #  reads the data member QNetworkCookie::SameSite
    #      QNetworkCookiePrivate::sameSite
    return QNetworkCookie.SameSite(self.uglySide.call(
        'ritual_get_21QNetworkCookiePrivate8sameSite',
    ))

  @secure.GET
  def _getSecure(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkCookiePrivate::secure'.
    """
    #  reads the data member bool QNetworkCookiePrivate::secure
    return self.uglySide.call('ritual_get_21QNetworkCookiePrivate6secure')

  @httpOnly.GET
  def _getHttpOnly(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkCookiePrivate::httpOnly'.
    """
    #  reads the data member bool QNetworkCookiePrivate::httpOnly
    return self.uglySide.call('ritual_get_21QNetworkCookiePrivate8httpOnly')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @expirationDate.SET
  def _setExpirationDate(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime
    QNetworkCookiePrivate::expirationDate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('expirationDate', value, QDateTime)
    #  writes the data member QDateTime QNetworkCookiePrivate::expirationDate
    self.uglySide.call(
        'ritual_set_21QNetworkCookiePrivate14expirationDate',
        self._valueOf(value),
    )

  @domain.SET
  def _setDomain(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNetworkCookiePrivate::domain'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('domain', value, str)
    #  writes the data member QString QNetworkCookiePrivate::domain
    self.uglySide.call('ritual_set_21QNetworkCookiePrivate6domain', value)

  @path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNetworkCookiePrivate::path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('path', value, str)
    #  writes the data member QString QNetworkCookiePrivate::path
    self.uglySide.call('ritual_set_21QNetworkCookiePrivate4path', value)

  @comment.SET
  def _setComment(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNetworkCookiePrivate::comment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('comment', value, str)
    #  writes the data member QString QNetworkCookiePrivate::comment
    self.uglySide.call('ritual_set_21QNetworkCookiePrivate7comment', value)

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNetworkCookiePrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QNetworkCookiePrivate::name
    self.uglySide.call(
        'ritual_set_21QNetworkCookiePrivate4name', self._valueOf(value),
    )

  @value.SET
  def _setValue(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QNetworkCookiePrivate::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('value', value, QByteArray)
    #  writes the data member QByteArray QNetworkCookiePrivate::value
    self.uglySide.call(
        'ritual_set_21QNetworkCookiePrivate5value', self._valueOf(value),
    )

  @sameSite.SET
  def _setSameSite(self, value: QNetworkCookie.SameSite) -> None:
    """
    Writes Qt's data member 'QNetworkCookie::SameSite
    QNetworkCookiePrivate::sameSite'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkCookie.SameSite):
      raise TypeException('sameSite', value, QNetworkCookie.SameSite)
    #  writes the data member QNetworkCookie::SameSite
    #      QNetworkCookiePrivate::sameSite
    self.uglySide.call(
        'ritual_set_21QNetworkCookiePrivate8sameSite', value.value,
    )

  @secure.SET
  def _setSecure(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNetworkCookiePrivate::secure'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('secure', value, bool)
    #  writes the data member bool QNetworkCookiePrivate::secure
    self.uglySide.call('ritual_set_21QNetworkCookiePrivate6secure', value)

  @httpOnly.SET
  def _setHttpOnly(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNetworkCookiePrivate::httpOnly'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('httpOnly', value, bool)
    #  writes the data member bool QNetworkCookiePrivate::httpOnly
    self.uglySide.call('ritual_set_21QNetworkCookiePrivate8httpOnly', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNetworkCookiePrivate:
    """
    Gives a new QNetworkCookiePrivate made by Qt's copy constructor: a C++
    QNetworkCookiePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QNetworkCookiePrivate(self)

  def __deepcopy__(self, memo: dict) -> QNetworkCookiePrivate:
    """As '__copy__': C++ copies a QNetworkCookiePrivate whole."""
    return QNetworkCookiePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkCookiePrivate::QNetworkCookiePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcookieprivate.html#QNetworkCookiePrivate
    """
    #  QNetworkCookiePrivate::QNetworkCookiePrivate()
    self._noteCreation(QNetworkCookiePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QNetworkCookiePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNetworkCookiePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkCookiePrivate::QNetworkCookiePrivate(const QNetworkCookiePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcookieprivate.html#QNetworkCookiePrivate

    Parameters
    ----------

    other : QNetworkCookiePrivate
      Passed on as a value: Qt reads the C++ QNetworkCookiePrivate, which
      stays Python's own.
    """
    #  QNetworkCookiePrivate::QNetworkCookiePrivate(const
    #      QNetworkCookiePrivate &other)
    self._noteCreation(QNetworkCookiePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QNetworkCookiePrivateC1ERKS_',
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
