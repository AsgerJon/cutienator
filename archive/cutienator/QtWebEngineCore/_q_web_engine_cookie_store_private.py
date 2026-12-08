"""
QWebEngineCookieStorePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginecookiestore_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineCookieStorePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl
  from ..QtNetwork import QNetworkCookie
  from . import QWebEngineCookieStore
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNetworkCookie = WAIT['QNetworkCookie']
  QUrl = WAIT['QUrl']
  QWebEngineCookieStore = WAIT['QWebEngineCookieStore']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineCookieStorePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineCookieStorePrivate: a plain Python object
  standing in front of one C++ QWebEngineCookieStorePrivate.

  C++ hands a QWebEngineCookieStorePrivate around as a copy, so every C++
  QWebEngineCookieStorePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QWebEngineCookieStorePrivate that has a ritual and
  that Python can call so far, 10 names in all: 'q_func',
  'processPendingUserCookies', 'rejectPendingUserCookies', 'setCookie',
  'deleteCookie', 'deleteSessionCookies', 'deleteAllCookies',
  'getAllCookies', 'canAccessCookies', 'onCookieChanged'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineCookieStorePrivate that Python can read are attributes, 6 in all:
  'q_ptr', 'm_pendingUserCookies', 'm_deleteSessionCookiesPending',
  'm_deleteAllCookiesPending', 'm_getAllCookiesPending', 'delegate'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWebEngineCookieStore *QWebEngineCookieStorePrivate::q_func()
    const': takes in Python what 'QWebEngineCookieStore
    *QWebEngineCookieStorePrivate::q_func()' takes.
  - Qt's 'QWebEngineCookieStorePrivate::~QWebEngineCookieStorePrivate()': the
    destructor: Python removes its C++ QWebEngineCookieStorePrivate by it,
    and has no other use for it.
  - Qt's 'writes the data member QtWebEngineCore::CookieMonsterDelegateQt *
    QWebEngineCookieStorePrivate::delegate': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QWebEngineCookieStorePrivate is created at the first use, not by
    'QWebEngineCookieStorePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineCookieStorePrivate back gives a copy the
    ritual made for Python, in a new cute QWebEngineCookieStorePrivate.
  """

  #  The classes Qt writes inside QWebEngineCookieStorePrivate, each a class
  #  in here as in C++.

  class CookieData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWebEngineCookieStorePrivate::CookieData: a plain
    Python object standing in front of one C++
    QWebEngineCookieStorePrivate::CookieData.

    C++ hands a QWebEngineCookieStorePrivate::CookieData around as a copy, so
    every C++ QWebEngineCookieStorePrivate::CookieData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QWebEngineCookieStorePrivate::CookieData yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWebEngineCookieStorePrivate::CookieData that Python can read are
    attributes, 3 in all: 'wasDelete', 'cookie', 'origin'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWebEngineCookieStorePrivate::CookieData::~CookieData()': the
      destructor: Python removes its C++
      QWebEngineCookieStorePrivate::CookieData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWebEngineCookieStorePrivate::CookieData is created at the
      first use, not by 'QWebEngineCookieStorePrivate::CookieData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWebEngineCookieStorePrivate::CookieData back gives
      a copy the ritual made for Python, in a new cute
      QWebEngineCookieStorePrivate::CookieData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWebEngineCookieStorePrivate::CookieData'

    #  Qt's '~QWebEngineCookieStorePrivate::CookieData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWebEngineCookieStorePrivate::CookieData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QWebEngineCookieStorePrivate10CookieDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWebEngineCookieStorePrivate::CookieData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    wasDelete = Field()
    cookie = Field()
    origin = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @wasDelete.GET
    def _getWasDelete(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWebEngineCookieStorePrivate::CookieData::wasDelete'.
      """
      #  reads the data member bool
      #      QWebEngineCookieStorePrivate::CookieData::wasDelete
      return self.uglySide.call(
          'ritual_get_28QWebEngineCookieStorePrivate10CookieData9wasDelete',
      )

    @cookie.GET
    def _getCookie(self) -> QNetworkCookie:
      """
      Reads Qt's data member 'QNetworkCookie
      QWebEngineCookieStorePrivate::CookieData::cookie' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWebEngineCookieStorePrivate::CookieData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QNetworkCookie
      #      QWebEngineCookieStorePrivate::CookieData::cookie
      address = self.uglySide.call(
          'ritual_get_28QWebEngineCookieStorePrivate10CookieData6cookie',
      )
      from ..QtNetwork import QNetworkCookie
      return QNetworkCookie._cuteInside(address, self)

    @origin.GET
    def _getOrigin(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QWebEngineCookieStorePrivate::CookieData::origin' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWebEngineCookieStorePrivate::CookieData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QUrl
      #      QWebEngineCookieStorePrivate::CookieData::origin
      address = self.uglySide.call(
          'ritual_get_28QWebEngineCookieStorePrivate10CookieData6origin',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @wasDelete.SET
    def _setWasDelete(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWebEngineCookieStorePrivate::CookieData::wasDelete'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('wasDelete', value, bool)
      #  writes the data member bool
      #      QWebEngineCookieStorePrivate::CookieData::wasDelete
      self.uglySide.call(
          'ritual_set_28QWebEngineCookieStorePrivate10CookieData9wasDelete',
          value,
      )

    @cookie.SET
    def _setCookie(self, value: QNetworkCookie) -> None:
      """
      Writes Qt's data member 'QNetworkCookie
      QWebEngineCookieStorePrivate::CookieData::cookie'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtNetwork import QNetworkCookie
      if not isinstance(value, QNetworkCookie):
        raise TypeException('cookie', value, QNetworkCookie)
      #  writes the data member QNetworkCookie
      #      QWebEngineCookieStorePrivate::CookieData::cookie
      self.uglySide.call(
          'ritual_set_28QWebEngineCookieStorePrivate10CookieData6cookie',
          self._valueOf(value),
      )

    @origin.SET
    def _setOrigin(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QWebEngineCookieStorePrivate::CookieData::origin'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('origin', value, QUrl)
      #  writes the data member QUrl
      #      QWebEngineCookieStorePrivate::CookieData::origin
      self.uglySide.call(
          'ritual_set_28QWebEngineCookieStorePrivate10CookieData6origin',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CookieData:
      """
      Gives a new QWebEngineCookieStorePrivate::CookieData made by Qt's copy
      constructor: a C++ QWebEngineCookieStorePrivate::CookieData of its own,
      which Python owns, holding what this one holds.
      """
      return QWebEngineCookieStorePrivate.CookieData(self)

    def __deepcopy__(self, memo: dict) -> CookieData:
      """As '__copy__': C++ copies a QWebEngineCookieStorePrivate::CookieData whole."""
      return QWebEngineCookieStorePrivate.CookieData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWebEngineCookieStorePrivate::CookieData::CookieData()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwebenginecookiestoreprivate-cookiedata.html
      """
      #  QWebEngineCookieStorePrivate::CookieData::CookieData()
      self._noteCreation(
          QWebEngineCookieStorePrivate.CookieData, lambda: Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN28QWebEngineCookieStorePrivate10CookieDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWebEngineCookieStorePrivate.CookieData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWebEngineCookieStorePrivate::CookieData::CookieData(const
      QWebEngineCookieStorePrivate::CookieData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwebenginecookiestoreprivate-cookiedata.html

      Parameters
      ----------

      other : QWebEngineCookieStorePrivate.CookieData
        Passed on as a value: Qt reads the C++
        QWebEngineCookieStorePrivate::CookieData, which stays Python's own.
      """
      #  QWebEngineCookieStorePrivate::CookieData::CookieData(const
      #      QWebEngineCookieStorePrivate::CookieData &other)
      self._noteCreation(
          QWebEngineCookieStorePrivate.CookieData, lambda: Rituals.callFrom(
              'QtWebEngineCore',
              'ritual_ZN28QWebEngineCookieStorePrivate10CookieDataC1ERKS0_',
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

  #  Qt's 'QList<QWebEngineCookieStorePrivate::CookieData>': the list of
  #  QWebEngineCookieStorePrivate::CookieData, which 'QList[CookieData]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QWebEngineCookieStorePrivate::CookieData.
  QList.createSpecialization(
      CookieData, 'value',
      make='ritual_list_make_QWebEngineCookieStorePrivate__CookieData',
      add='ritual_list_add_QWebEngineCookieStorePrivate__CookieData',
      size='ritual_list_size_QWebEngineCookieStorePrivate__CookieData',
      at='ritual_list_at_QWebEngineCookieStorePrivate__CookieData',
      drop='ritual_list_drop_QWebEngineCookieStorePrivate__CookieData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineCookieStorePrivate'

  #  What C++ makes a QWebEngineCookieStorePrivate of, unasked, where a
  #  QWebEngineCookieStorePrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QWebEngineCookieStorePrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QWebEngineCookieStore',)

  #  Qt's '~QWebEngineCookieStorePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineCookieStorePrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QWebEngineCookieStorePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineCookieStorePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_pendingUserCookies = Field()
  m_deleteSessionCookiesPending = Field()
  m_deleteAllCookiesPending = Field()
  m_getAllCookiesPending = Field()
  delegate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QWebEngineCookieStore]:
    """
    Reads Qt's data member 'QWebEngineCookieStore *
    QWebEngineCookieStorePrivate::q_ptr'.
    """
    #  reads the data member QWebEngineCookieStore *
    #      QWebEngineCookieStorePrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_28QWebEngineCookieStorePrivate5q_ptr',
    )
    from . import QWebEngineCookieStore
    return QWebEngineCookieStore._cuteAt(address)

  @m_pendingUserCookies.GET
  def _getM_pendingUserCookies(self) -> QList[CookieData]:
    """
    Reads Qt's data member 'QList<QWebEngineCookieStorePrivate::CookieData>
    QWebEngineCookieStorePrivate::m_pendingUserCookies' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWebEngineCookieStorePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<CookieData>
    #      QWebEngineCookieStorePrivate::m_pendingUserCookies
    address = self.uglySide.call(
        'ritual_get_28QWebEngineCookieStorePrivate20m_pendingUserCookies',
    )
    return QList[QWebEngineCookieStorePrivate.CookieData]._cuteInside(address, self)

  @m_deleteSessionCookiesPending.GET
  def _getM_deleteSessionCookiesPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineCookieStorePrivate::m_deleteSessionCookiesPending'.
    """
    #  reads the data member bool
    #      QWebEngineCookieStorePrivate::m_deleteSessionCookiesPending
    return self.uglySide.call(
        'ritual_get_28QWebEngineCookieStorePrivate29m_deleteSessionCookiesP'
        'ending',
    )

  @m_deleteAllCookiesPending.GET
  def _getM_deleteAllCookiesPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineCookieStorePrivate::m_deleteAllCookiesPending'.
    """
    #  reads the data member bool
    #      QWebEngineCookieStorePrivate::m_deleteAllCookiesPending
    return self.uglySide.call(
        'ritual_get_28QWebEngineCookieStorePrivate25m_deleteAllCookiesPendi'
        'ng',
    )

  @m_getAllCookiesPending.GET
  def _getM_getAllCookiesPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineCookieStorePrivate::m_getAllCookiesPending'.
    """
    #  reads the data member bool
    #      QWebEngineCookieStorePrivate::m_getAllCookiesPending
    return self.uglySide.call(
        'ritual_get_28QWebEngineCookieStorePrivate22m_getAllCookiesPending',
    )

  @delegate.GET
  def _getDelegate(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtWebEngineCore::CookieMonsterDelegateQt *
    QWebEngineCookieStorePrivate::delegate'.
    """
    #  reads the data member QtWebEngineCore::CookieMonsterDelegateQt *
    #      QWebEngineCookieStorePrivate::delegate
    return self.uglySide.call(
        'ritual_get_28QWebEngineCookieStorePrivate8delegate',
    )

  @overload(QUrl, QUrl)
  def canAccessCookies(self, firstPartyUrl: QUrl, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QWebEngineCookieStorePrivate::canAccessCookies(const
    QUrl &firstPartyUrl, const QUrl &url) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#canAccessCookies

    Parameters
    ----------

    firstPartyUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QWebEngineCookieStorePrivate::canAccessCookies(const QUrl
    #      &firstPartyUrl, const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK28QWebEngineCookieStorePrivate16canAccessCookiesERK4QUrl'
        'S2_',
        self._valueOf(firstPartyUrl), self._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QWebEngineCookieStore) -> None:
    """
    Writes Qt's data member 'QWebEngineCookieStore *
    QWebEngineCookieStorePrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWebEngineCookieStore
    if not isinstance(value, (QWebEngineCookieStore, NoneType)):
      raise TypeException('q_ptr', value, QWebEngineCookieStore, NoneType)
    #  writes the data member QWebEngineCookieStore *
    #      QWebEngineCookieStorePrivate::q_ptr
    self.uglySide.call(
        'ritual_set_28QWebEngineCookieStorePrivate5q_ptr',
        self._addressOf(value),
    )

  @m_pendingUserCookies.SET
  def _setM_pendingUserCookies(self, value: QList[CookieData]) -> None:
    """
    Writes Qt's data member 'QList<QWebEngineCookieStorePrivate::CookieData>
    QWebEngineCookieStorePrivate::m_pendingUserCookies'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QWebEngineCookieStorePrivate.CookieData](value)
    if not isinstance(value, QList[QWebEngineCookieStorePrivate.CookieData]):
      raise TypeException(
          'm_pendingUserCookies', value, QList[QWebEngineCookieStorePrivate.CookieData])
    #  writes the data member QList<CookieData>
    #      QWebEngineCookieStorePrivate::m_pendingUserCookies
    self.uglySide.call(
        'ritual_set_28QWebEngineCookieStorePrivate20m_pendingUserCookies',
        self._valueOf(value),
    )

  @m_deleteSessionCookiesPending.SET
  def _setM_deleteSessionCookiesPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineCookieStorePrivate::m_deleteSessionCookiesPending'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_deleteSessionCookiesPending', value, bool)
    #  writes the data member bool
    #      QWebEngineCookieStorePrivate::m_deleteSessionCookiesPending
    self.uglySide.call(
        'ritual_set_28QWebEngineCookieStorePrivate29m_deleteSessionCookiesP'
        'ending',
        value,
    )

  @m_deleteAllCookiesPending.SET
  def _setM_deleteAllCookiesPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineCookieStorePrivate::m_deleteAllCookiesPending'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_deleteAllCookiesPending', value, bool)
    #  writes the data member bool
    #      QWebEngineCookieStorePrivate::m_deleteAllCookiesPending
    self.uglySide.call(
        'ritual_set_28QWebEngineCookieStorePrivate25m_deleteAllCookiesPendi'
        'ng',
        value,
    )

  @m_getAllCookiesPending.SET
  def _setM_getAllCookiesPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineCookieStorePrivate::m_getAllCookiesPending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_getAllCookiesPending', value, bool)
    #  writes the data member bool
    #      QWebEngineCookieStorePrivate::m_getAllCookiesPending
    self.uglySide.call(
        'ritual_set_28QWebEngineCookieStorePrivate22m_getAllCookiesPending',
        value,
    )

  @overload(QNetworkCookie, QUrl)
  def setCookie(self, cookie: QNetworkCookie, origin: QUrl) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStorePrivate::setCookie(const
    QNetworkCookie &cookie, const QUrl &origin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#setCookie

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.

    origin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEngineCookieStorePrivate::setCookie(const QNetworkCookie
    #      &cookie, const QUrl &origin)
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate9setCookieERK14QNetworkCook'
        'ieRK4QUrl',
        self._valueOf(cookie), self._valueOf(origin),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineCookieStorePrivate:
    """
    Gives a new QWebEngineCookieStorePrivate made by Qt's copy constructor: a
    C++ QWebEngineCookieStorePrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QWebEngineCookieStorePrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineCookieStorePrivate:
    """As '__copy__': C++ copies a QWebEngineCookieStorePrivate whole."""
    return QWebEngineCookieStorePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWebEngineCookieStore)
  @overload(NoneType)
  def __init__(self, q: Optional[QWebEngineCookieStore]) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineCookieStorePrivate::QWebEngineCookieStorePrivate(
    QWebEngineCookieStore *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html

    Parameters
    ----------

    q : Optional[QWebEngineCookieStore]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QWebEngineCookieStorePrivate::QWebEngineCookieStorePrivate(
    #      QWebEngineCookieStore *q)
    self._noteCreation(
        QWebEngineCookieStorePrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN28QWebEngineCookieStorePrivateC1EP21QWebEngineCookieS'
            'tore',
            self._addressOf(q),
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineCookieStorePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineCookieStorePrivate::QWebEngineCookieStorePrivate(const
    QWebEngineCookieStorePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html

    Parameters
    ----------

    other : QWebEngineCookieStorePrivate
      Passed on as a value: Qt reads the C++ QWebEngineCookieStorePrivate,
      which stays Python's own.
    """
    #  QWebEngineCookieStorePrivate::QWebEngineCookieStorePrivate(const
    #      QWebEngineCookieStorePrivate &other)
    self._noteCreation(
        QWebEngineCookieStorePrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN28QWebEngineCookieStorePrivateC1ERKS_',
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

  def q_func(self) -> Optional[QWebEngineCookieStore]:
    """
    Calls Qt's 'QWebEngineCookieStore
    *QWebEngineCookieStorePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#q_func

    Returns
    -------

    Optional[QWebEngineCookieStore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineCookieStore *QWebEngineCookieStorePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate6q_funcEv',
    )
    from . import QWebEngineCookieStore
    return QWebEngineCookieStore._cuteAt(address)

  def processPendingUserCookies(self) -> None:
    """
    Calls Qt's 'void
    QWebEngineCookieStorePrivate::processPendingUserCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html
    """
    #  void QWebEngineCookieStorePrivate::processPendingUserCookies()
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate25processPendingUserCookies'
        'Ev',
    )

  def rejectPendingUserCookies(self) -> None:
    """
    Calls Qt's 'void
    QWebEngineCookieStorePrivate::rejectPendingUserCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html
    """
    #  void QWebEngineCookieStorePrivate::rejectPendingUserCookies()
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate24rejectPendingUserCookiesE'
        'v',
    )

  @overload(QNetworkCookie, QUrl)
  def deleteCookie(self, cookie: QNetworkCookie, url: QUrl) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStorePrivate::deleteCookie(const
    QNetworkCookie &cookie, const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#deleteCookie

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QWebEngineCookieStorePrivate::deleteCookie(const QNetworkCookie
    #      &cookie, const QUrl &url)
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate12deleteCookieERK14QNetwork'
        'CookieRK4QUrl',
        self._valueOf(cookie), self._valueOf(url),
    )

  def deleteSessionCookies(self) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStorePrivate::deleteSessionCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html
    """
    #  void QWebEngineCookieStorePrivate::deleteSessionCookies()
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate20deleteSessionCookiesEv',
    )

  def deleteAllCookies(self) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStorePrivate::deleteAllCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#deleteAllCookies
    """
    #  void QWebEngineCookieStorePrivate::deleteAllCookies()
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate16deleteAllCookiesEv',
    )

  def getAllCookies(self) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStorePrivate::getAllCookies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#getAllCookies
    """
    #  void QWebEngineCookieStorePrivate::getAllCookies()
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate13getAllCookiesEv',
    )

  @overload(QNetworkCookie, bool)
  def onCookieChanged(self, cookie: QNetworkCookie, removed: bool) -> None:
    """
    Calls Qt's 'void QWebEngineCookieStorePrivate::onCookieChanged(const
    QNetworkCookie &cookie, bool removed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecookiestoreprivate.html#onCookieChanged

    Parameters
    ----------

    cookie : QNetworkCookie
      Passed on as a value: Qt reads the C++ QNetworkCookie, which stays
      Python's own.

    removed : bool
      Passed on as it is.
    """
    #  void QWebEngineCookieStorePrivate::onCookieChanged(const
    #      QNetworkCookie &cookie, bool removed)
    self.uglySide.call(
        'ritual_ZN28QWebEngineCookieStorePrivate15onCookieChangedERK14QNetw'
        'orkCookieb',
        self._valueOf(cookie), removed,
    )
