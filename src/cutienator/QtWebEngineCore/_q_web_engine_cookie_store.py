"""
QWebEngineCookieStore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebenginecookiestore.h, Qt 6.12.0. Changes made here are
#  lost, save 'setCookieFilter', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Never, Optional

  from ..QtCore import QMetaObject, QUrl
  from ..QtNetwork import QNetworkCookie
  from . import QWebEngineCookieStorePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNetworkCookie = WAIT['QNetworkCookie']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineCookieStore(QObject):
  """
  The cute side of Qt's QWebEngineCookieStore: a plain Python object standing
  in front of one C++ QWebEngineCookieStore.

  It is built on the cute 'QObject', as Qt's QWebEngineCookieStore is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebEngineCookieStore that has a ritual and that
  Python can call so far, 11 names in all: 'metaObject', 'tr', 'setCookie',
  'deleteCookie', 'deleteSessionCookies', 'deleteAllCookies',
  'loadAllCookies', 'cookieAdded', 'cookieRemoved', 'd_func',
  'setCookieFilter'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebEngineCookieStore::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QWebEngineCookieStore::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QWebEngineCookieStore::~QWebEngineCookieStore()': the destructor:
    Python never removes a C++ QWebEngineCookieStore.
  - Qt's 'const QWebEngineCookieStorePrivate *QWebEngineCookieStore::d_func()
    const': takes in Python what 'QWebEngineCookieStorePrivate
    *QWebEngineCookieStore::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 21 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWebEngineCookieStore is created at the first use, not by
    'QWebEngineCookieStore(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebEngineCookieStore.
  - Qt tells when it has removed the C++ QWebEngineCookieStore. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's 'setCookieFilter', which takes a function of C++
    (std::function), both forms, is written by hand, on a ritual written
    by hand: any function of Python is taken, as
    'store.setCookieFilter(lambda request: not request.thirdParty)', and
    one Qt could not call with the request is refused with 'TypeError'
    before C++. Python holds it exactly as long as Qt keeps it, and what
    it raises is raised where Python was, by 'Rituals.keepException'. None
    is the empty function, which C++ writes as nullptr: no filter.
  """

  #  The classes Qt writes inside QWebEngineCookieStore, each a class in here
  #  as in C++.

  class FilterRequest(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWebEngineCookieStore::FilterRequest: a plain
    Python object standing in front of one C++
    QWebEngineCookieStore::FilterRequest.

    C++ hands a QWebEngineCookieStore::FilterRequest around as a copy, so
    every C++ QWebEngineCookieStore::FilterRequest behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QWebEngineCookieStore::FilterRequest yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWebEngineCookieStore::FilterRequest that Python can read are attributes,
    5 in all: 'firstPartyUrl', 'origin', 'thirdParty', '_reservedFlag',
    '_reservedType'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWebEngineCookieStore::FilterRequest::~FilterRequest()': the
      destructor: Python removes its C++ QWebEngineCookieStore::FilterRequest
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QWebEngineCookieStore::FilterRequest is created at the first
      use, not by 'QWebEngineCookieStore::FilterRequest(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWebEngineCookieStore::FilterRequest back gives a
      copy the ritual made for Python, in a new cute
      QWebEngineCookieStore::FilterRequest.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWebEngineCookieStore::FilterRequest'

    #  Qt's '~QWebEngineCookieStore::FilterRequest()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QWebEngineCookieStore::FilterRequest behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN21QWebEngineCookieStore13FilterRequestD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWebEngineCookieStore::FilterRequest, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    firstPartyUrl = Field()
    origin = Field()
    thirdParty = Field()
    _reservedFlag = Field()
    _reservedType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @firstPartyUrl.GET
    def _getFirstPartyUrl(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QWebEngineCookieStore::FilterRequest::firstPartyUrl' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWebEngineCookieStore::FilterRequest. It keeps this object
      alive while it is held.
      """
      #  reads the data member QUrl
      #      QWebEngineCookieStore::FilterRequest::firstPartyUrl
      address = self.uglySide.call(
          'ritual_get_21QWebEngineCookieStore13FilterRequest13firstPartyUrl',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    @origin.GET
    def _getOrigin(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QWebEngineCookieStore::FilterRequest::origin' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QWebEngineCookieStore::FilterRequest. It keeps this object alive while
      it is held.
      """
      #  reads the data member QUrl
      #      QWebEngineCookieStore::FilterRequest::origin
      address = self.uglySide.call(
          'ritual_get_21QWebEngineCookieStore13FilterRequest6origin',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    @thirdParty.GET
    def _getThirdParty(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWebEngineCookieStore::FilterRequest::thirdParty'.
      """
      #  reads the data member bool
      #      QWebEngineCookieStore::FilterRequest::thirdParty
      return self.uglySide.call(
          'ritual_get_21QWebEngineCookieStore13FilterRequest10thirdParty',
      )

    @_reservedFlag.GET
    def _getReservedFlag(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWebEngineCookieStore::FilterRequest::_reservedFlag'.
      """
      #  reads the data member bool
      #      QWebEngineCookieStore::FilterRequest::_reservedFlag
      return self.uglySide.call(
          'ritual_get_21QWebEngineCookieStore13FilterRequest13_reservedFlag',
      )

    @_reservedType.GET
    def _getReservedType(self) -> int:
      """
      Reads Qt's data member 'ushort
      QWebEngineCookieStore::FilterRequest::_reservedType'.
      """
      #  reads the data member ushort
      #      QWebEngineCookieStore::FilterRequest::_reservedType
      return self.uglySide.call(
          'ritual_get_21QWebEngineCookieStore13FilterRequest13_reservedType',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @firstPartyUrl.SET
    def _setFirstPartyUrl(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QWebEngineCookieStore::FilterRequest::firstPartyUrl'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('firstPartyUrl', value, QUrl)
      #  writes the data member QUrl
      #      QWebEngineCookieStore::FilterRequest::firstPartyUrl
      self.uglySide.call(
          'ritual_set_21QWebEngineCookieStore13FilterRequest13firstPartyUrl',
          self._valueOf(value),
      )

    @origin.SET
    def _setOrigin(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QWebEngineCookieStore::FilterRequest::origin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('origin', value, QUrl)
      #  writes the data member QUrl
      #      QWebEngineCookieStore::FilterRequest::origin
      self.uglySide.call(
          'ritual_set_21QWebEngineCookieStore13FilterRequest6origin',
          self._valueOf(value),
      )

    @thirdParty.SET
    def _setThirdParty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWebEngineCookieStore::FilterRequest::thirdParty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('thirdParty', value, bool)
      #  writes the data member bool
      #      QWebEngineCookieStore::FilterRequest::thirdParty
      self.uglySide.call(
          'ritual_set_21QWebEngineCookieStore13FilterRequest10thirdParty',
          value,
      )

    @_reservedFlag.SET
    def _setReservedFlag(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWebEngineCookieStore::FilterRequest::_reservedFlag'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('_reservedFlag', value, bool)
      #  writes the data member bool
      #      QWebEngineCookieStore::FilterRequest::_reservedFlag
      self.uglySide.call(
          'ritual_set_21QWebEngineCookieStore13FilterRequest13_reservedFlag',
          value,
      )

    @_reservedType.SET
    def _setReservedType(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QWebEngineCookieStore::FilterRequest::_reservedType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('_reservedType', value, int)
      #  writes the data member ushort
      #      QWebEngineCookieStore::FilterRequest::_reservedType
      self.uglySide.call(
          'ritual_set_21QWebEngineCookieStore13FilterRequest13_reservedType',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FilterRequest:
      """
      Gives a new QWebEngineCookieStore::FilterRequest made by Qt's copy
      constructor: a C++ QWebEngineCookieStore::FilterRequest of its own,
      which Python owns, holding what this one holds.
      """
      return QWebEngineCookieStore.FilterRequest(self)

    def __deepcopy__(self, memo: dict) -> FilterRequest:
      """As '__copy__': C++ copies a QWebEngineCookieStore::FilterRequest whole."""
      return QWebEngineCookieStore.FilterRequest(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWebEngineCookieStore::FilterRequest::FilterRequest()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwebenginecookiestore-filterrequest.html
      """
      #  QWebEngineCookieStore::FilterRequest::FilterRequest()
      self._noteCreation(
          QWebEngineCookieStore.FilterRequest, lambda: Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN21QWebEngineCookieStore13FilterRequestC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QWebEngineCookieStore.FilterRequest) -> None:
      """
      Notes what was given, for Qt's
      'QWebEngineCookieStore::FilterRequest::FilterRequest(const
      QWebEngineCookieStore::FilterRequest &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwebenginecookiestore-filterrequest.html

      Parameters
      ----------

      other : QWebEngineCookieStore.FilterRequest
        Passed on as a value: Qt reads the C++
        QWebEngineCookieStore::FilterRequest, which stays Python's own.
      """
      #  QWebEngineCookieStore::FilterRequest::FilterRequest(const
      #      QWebEngineCookieStore::FilterRequest &other)
      self._noteCreation(
          QWebEngineCookieStore.FilterRequest, lambda: Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN21QWebEngineCookieStore13FilterRequestC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QWebEngineCookieStore::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginecookiestore.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineCookieStore::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN21QWebEngineCookieStore2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineCookieStore'
  #  The signals Qt declares in QWebEngineCookieStore, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('cookieAdded', 'cookieRemoved')

  #  A C++ QWebEngineCookieStore Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebEngineCookieStore'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWebEngineCookieStore::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebEngineCookieStore::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QWebEngineCookieStore10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QNetworkCookie)
  @overload(QNetworkCookie, QUrl)
  def setCookie(
      self,
      cookie: QNetworkCookie,
      origin: Optional[QUrl] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::setCookie(const QNetworkCookie
    &cookie, const QUrl &origin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#setCookie

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.

    origin : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  void QWebEngineCookieStore::setCookie(const QNetworkCookie &cookie,
    #      const QUrl &origin)
    if origin is None:
      from ..QtCore import QUrl
      origin = QUrl()
    self.uglySide.call(
        'ritual_ZN21QWebEngineCookieStore9setCookieERK14QNetworkCookieRK4QU'
        'rl',
        self._valueOf(cookie), self._valueOf(origin),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineCookieStore::QWebEngineCookieStore(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#QWebEngineCookieStore

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineCookieStore::QWebEngineCookieStore(QObject *parent)
    self._noteCreation(QWebEngineCookieStore, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN21QWebEngineCookieStoreC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(QNetworkCookie)
  @overload(QNetworkCookie, QUrl)
  def deleteCookie(
      self,
      cookie: QNetworkCookie,
      origin: Optional[QUrl] = None,
  ) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::deleteCookie(const QNetworkCookie
    &cookie, const QUrl &origin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#deleteCookie

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.

    origin : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  void QWebEngineCookieStore::deleteCookie(const QNetworkCookie &cookie,
    #      const QUrl &origin)
    if origin is None:
      from ..QtCore import QUrl
      origin = QUrl()
    self.uglySide.call(
        'ritual_ZN21QWebEngineCookieStore12deleteCookieERK14QNetworkCookieR'
        'K4QUrl',
        self._valueOf(cookie), self._valueOf(origin),
    )

  def deleteSessionCookies(self) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::deleteSessionCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#deleteSessionCookies
    """
    #  void QWebEngineCookieStore::deleteSessionCookies()
    self.uglySide.call(
        'ritual_ZN21QWebEngineCookieStore20deleteSessionCookiesEv',
    )

  def deleteAllCookies(self) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::deleteAllCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#deleteAllCookies
    """
    #  void QWebEngineCookieStore::deleteAllCookies()
    self.uglySide.call(
        'ritual_ZN21QWebEngineCookieStore16deleteAllCookiesEv',
    )

  def loadAllCookies(self) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::loadAllCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#loadAllCookies
    """
    #  void QWebEngineCookieStore::loadAllCookies()
    self.uglySide.call('ritual_ZN21QWebEngineCookieStore14loadAllCookiesEv')

  @overload(QNetworkCookie)
  def cookieAdded(self, cookie: QNetworkCookie) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::cookieAdded(const QNetworkCookie
    &cookie)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#cookieAdded

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.
    """
    #  void QWebEngineCookieStore::cookieAdded(const QNetworkCookie &cookie)
    self.uglySide.call(
        'ritual_ZN21QWebEngineCookieStore11cookieAddedERK14QNetworkCookie',
        self._valueOf(cookie),
    )

  @overload(QNetworkCookie)
  def cookieRemoved(self, cookie: QNetworkCookie) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::cookieRemoved(const
    QNetworkCookie &cookie)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#cookieRemoved

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.
    """
    #  void QWebEngineCookieStore::cookieRemoved(const QNetworkCookie
    #      &cookie)
    self.uglySide.call(
        'ritual_ZN21QWebEngineCookieStore13cookieRemovedERK14QNetworkCookie',
        self._valueOf(cookie),
    )

  def d_func(self) -> Optional[QWebEngineCookieStorePrivate]:
    """
    Calls Qt's 'QWebEngineCookieStorePrivate
    *QWebEngineCookieStore::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebenginecookiestore.html#d_func

    Returns
    -------

    Optional[QWebEngineCookieStorePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineCookieStorePrivate *QWebEngineCookieStore::d_func()
    address = self.uglySide.call('ritual_ZN21QWebEngineCookieStore6d_funcEv')
    from . import QWebEngineCookieStorePrivate
    return QWebEngineCookieStorePrivate._cuteAt(address)

  @overload(NoneType)
  @overload(object)
  def setCookieFilter(self, filterCallback: Optional[Callable]) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStore::setCookieFilter(const
    std::function<bool (const FilterRequest &)> &filterCallback)' and
    'void QWebEngineCookieStore::setCookieFilter(std::function<bool (const
    FilterRequest &)> &&filterCallback)', one in Python, with a function
    of Python for the filter: 'store.setCookieFilter(lambda request: not
    request.thirdParty)'. Written by hand, on the hand ritual
    'ritual_cute_cookie_store_set_cookie_filter'.

    Qt calls the filter for each use of cookies a page asks for, with a
    copy of the request, a QWebEngineCookieStore.FilterRequest that Python
    owns, and lets the page use them where it gives True. Anything but
    True or False given is kept as 'TypeError' by
    'Rituals.keepException', as is what the filter raises, and raised
    where Python was; Qt is then told False, and the page does not use
    them. Python holds the filter as long as Qt keeps it: until another is
    set, or None, or the cookie store goes. None is C++'s nullptr, the
    empty function: no filter.

    Where C++ moves the function in ('&&') and leaves its own empty, the
    function stays Python's own and as it was: Qt keeps a functor of C++
    that calls it, as the form taking 'const &' copies one.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestore.html#setCookieFilter

    Parameters
    ----------

    filterCallback : Optional[Callable]
      Called with a QWebEngineCookieStore.FilterRequest; gives True or
      False. None for no filter.

    Raises
    ------

    TypeException
      'filterCallback' cannot be called.

    TypeError
      'filterCallback' cannot be called with one argument, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QWebEngineProfile
    ritual = 'ritual_cute_cookie_store_set_cookie_filter'
    address = self._valueOf(self)
    if filterCallback is None:
      Rituals.callFrom('QtWebEngineCore', ritual, address, None, None, None)
      return
    QWebEngineProfile._checkCallback(
        filterCallback, 'filterCallback', 1,
        'QWebEngineCookieStore::setCookieFilter')

    def handed(request: int) -> bool:
      """Hands the filter a copy of the request Qt hands the functor, and
      gives what it answers, which must be True or False."""
      given = filterCallback(QWebEngineCookieStore.FilterRequest._cuteOwning(
          Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN21QWebEngineCookieStore13FilterRequestC1ERKS0_',
              request)))
      if not isinstance(given, bool):
        infoSpec = """The filter of 'setCookieFilter' gives True or False,
        C++'s bool, not %r."""
        raise TypeError(' '.join((infoSpec % (given,)).split()))
      return given

    QWebEngineProfile._keepForQt(
        handed, False, (ctypes.c_bool, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', ritual, address, call, drop, key))
