"""
QWebEngineUrlRequestInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebengineurlrequestinfo_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineUrlRequestInfoPrivate to be private: it declares the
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
from . import QWebEngineUrlRequestInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineUrlRequestInfoPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineUrlRequestInfoPrivate: a plain Python
  object standing in front of one C++ QWebEngineUrlRequestInfoPrivate.

  C++ hands a QWebEngineUrlRequestInfoPrivate around as a copy, so every C++
  QWebEngineUrlRequestInfoPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QWebEngineUrlRequestInfoPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QWebEngineUrlRequestInfoPrivate that Python can read are attributes, 12 in
  all: 'resourceType', 'navigationType', 'shouldBlockRequest',
  'shouldRedirectRequest', 'url', 'firstPartyUrl', 'initiator', 'method',
  'changed', 'resourceRequestBody', 'isDownload', 'q_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWebEngineUrlRequestInfo
    *QWebEngineUrlRequestInfoPrivate::q_func() const': takes in Python what
    'QWebEngineUrlRequestInfo *QWebEngineUrlRequestInfoPrivate::q_func()'
    takes.
  - Qt's 'QWebEngineUrlRequestInfoPrivate::QWebEngineUrlRequestInfoPrivate(
    QWebEngineUrlRequestInfo::ResourceType resource,
    QWebEngineUrlRequestInfo::NavigationType navigation, const QUrl &u, const
    QUrl &fpu, const QUrl &i, const QByteArray &m,
    QtWebEngineCore::ResourceRequestBody *const rb, const QHash<QByteArray,
    QByteArray> &h, bool isDownload)': names 'QHash<QByteArray, QByteArray>',
    which has no cute class yet.
  - Qt's
    'QWebEngineUrlRequestInfoPrivate::~QWebEngineUrlRequestInfoPrivate()':
    the destructor: Python removes its C++ QWebEngineUrlRequestInfoPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebEngineUrlRequestInfoPrivate is created at the first use, not
    by 'QWebEngineUrlRequestInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineUrlRequestInfoPrivate back gives a copy the
    ritual made for Python, in a new cute QWebEngineUrlRequestInfoPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineUrlRequestInfoPrivate'

  #  Qt's '~QWebEngineUrlRequestInfoPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineUrlRequestInfoPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QWebEngineUrlRequestInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineUrlRequestInfoPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  resourceType = Field()
  navigationType = Field()
  shouldBlockRequest = Field()
  shouldRedirectRequest = Field()
  url = Field()
  firstPartyUrl = Field()
  initiator = Field()
  method = Field()
  changed = Field()
  resourceRequestBody = Field()
  isDownload = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resourceType.GET
  def _getResourceType(self) -> QWebEngineUrlRequestInfo.ResourceType:
    """
    Reads Qt's data member 'QWebEngineUrlRequestInfo::ResourceType
    QWebEngineUrlRequestInfoPrivate::resourceType'.
    """
    #  reads the data member QWebEngineUrlRequestInfo::ResourceType
    #      QWebEngineUrlRequestInfoPrivate::resourceType
    return QWebEngineUrlRequestInfo.ResourceType(self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate12resourceType',
    ))

  @navigationType.GET
  def _getNavigationType(self) -> QWebEngineUrlRequestInfo.NavigationType:
    """
    Reads Qt's data member 'QWebEngineUrlRequestInfo::NavigationType
    QWebEngineUrlRequestInfoPrivate::navigationType'.
    """
    #  reads the data member QWebEngineUrlRequestInfo::NavigationType
    #      QWebEngineUrlRequestInfoPrivate::navigationType
    return QWebEngineUrlRequestInfo.NavigationType(self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate14navigationType',
    ))

  @shouldBlockRequest.GET
  def _getShouldBlockRequest(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineUrlRequestInfoPrivate::shouldBlockRequest'.
    """
    #  reads the data member bool
    #      QWebEngineUrlRequestInfoPrivate::shouldBlockRequest
    return self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate18shouldBlockRequest',
    )

  @shouldRedirectRequest.GET
  def _getShouldRedirectRequest(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineUrlRequestInfoPrivate::shouldRedirectRequest'.
    """
    #  reads the data member bool
    #      QWebEngineUrlRequestInfoPrivate::shouldRedirectRequest
    return self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate21shouldRedirectReques'
        't',
    )

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QWebEngineUrlRequestInfoPrivate::url' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWebEngineUrlRequestInfoPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl QWebEngineUrlRequestInfoPrivate::url
    address = self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate3url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @firstPartyUrl.GET
  def _getFirstPartyUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QWebEngineUrlRequestInfoPrivate::firstPartyUrl' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebEngineUrlRequestInfoPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrl
    #      QWebEngineUrlRequestInfoPrivate::firstPartyUrl
    address = self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate13firstPartyUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @initiator.GET
  def _getInitiator(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QWebEngineUrlRequestInfoPrivate::initiator'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWebEngineUrlRequestInfoPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl QWebEngineUrlRequestInfoPrivate::initiator
    address = self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate9initiator',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QWebEngineUrlRequestInfoPrivate::method'.
    """
    #  reads the data member const QByteArray
    #      QWebEngineUrlRequestInfoPrivate::method
    address = self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate6method',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @changed.GET
  def _getChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QWebEngineUrlRequestInfoPrivate::changed'.
    """
    #  reads the data member bool QWebEngineUrlRequestInfoPrivate::changed
    return self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate7changed',
    )

  @resourceRequestBody.GET
  def _getResourceRequestBody(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtWebEngineCore::ResourceRequestBody *
    QWebEngineUrlRequestInfoPrivate::resourceRequestBody'.
    """
    #  reads the data member QtWebEngineCore::ResourceRequestBody *const
    #      QWebEngineUrlRequestInfoPrivate::resourceRequestBody
    return self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate19resourceRequestBody',
    )

  @isDownload.GET
  def _getIsDownload(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebEngineUrlRequestInfoPrivate::isDownload'.
    """
    #  reads the data member bool QWebEngineUrlRequestInfoPrivate::isDownload
    return self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate10isDownload',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QWebEngineUrlRequestInfo]:
    """
    Reads Qt's data member 'QWebEngineUrlRequestInfo *
    QWebEngineUrlRequestInfoPrivate::q_ptr'.
    """
    #  reads the data member QWebEngineUrlRequestInfo *
    #      QWebEngineUrlRequestInfoPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_31QWebEngineUrlRequestInfoPrivate5q_ptr',
    )
    return QWebEngineUrlRequestInfo._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @resourceType.SET
  def _setResourceType(
      self,
      value: QWebEngineUrlRequestInfo.ResourceType,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineUrlRequestInfo::ResourceType
    QWebEngineUrlRequestInfoPrivate::resourceType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineUrlRequestInfo.ResourceType):
      raise TypeException(
          'resourceType', value, QWebEngineUrlRequestInfo.ResourceType)
    #  writes the data member QWebEngineUrlRequestInfo::ResourceType
    #      QWebEngineUrlRequestInfoPrivate::resourceType
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate12resourceType',
        value.value,
    )

  @navigationType.SET
  def _setNavigationType(
      self,
      value: QWebEngineUrlRequestInfo.NavigationType,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineUrlRequestInfo::NavigationType
    QWebEngineUrlRequestInfoPrivate::navigationType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineUrlRequestInfo.NavigationType):
      raise TypeException(
          'navigationType', value, QWebEngineUrlRequestInfo.NavigationType)
    #  writes the data member QWebEngineUrlRequestInfo::NavigationType
    #      QWebEngineUrlRequestInfoPrivate::navigationType
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate14navigationType',
        value.value,
    )

  @shouldBlockRequest.SET
  def _setShouldBlockRequest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineUrlRequestInfoPrivate::shouldBlockRequest'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shouldBlockRequest', value, bool)
    #  writes the data member bool
    #      QWebEngineUrlRequestInfoPrivate::shouldBlockRequest
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate18shouldBlockRequest',
        value,
    )

  @shouldRedirectRequest.SET
  def _setShouldRedirectRequest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineUrlRequestInfoPrivate::shouldRedirectRequest'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shouldRedirectRequest', value, bool)
    #  writes the data member bool
    #      QWebEngineUrlRequestInfoPrivate::shouldRedirectRequest
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate21shouldRedirectReques'
        't',
        value,
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QWebEngineUrlRequestInfoPrivate::url'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QWebEngineUrlRequestInfoPrivate::url
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate3url',
        self._valueOf(value),
    )

  @firstPartyUrl.SET
  def _setFirstPartyUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineUrlRequestInfoPrivate::firstPartyUrl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('firstPartyUrl', value, QUrl)
    #  writes the data member QUrl
    #      QWebEngineUrlRequestInfoPrivate::firstPartyUrl
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate13firstPartyUrl',
        self._valueOf(value),
    )

  @initiator.SET
  def _setInitiator(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QWebEngineUrlRequestInfoPrivate::initiator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('initiator', value, QUrl)
    #  writes the data member QUrl QWebEngineUrlRequestInfoPrivate::initiator
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate9initiator',
        self._valueOf(value),
    )

  @changed.SET
  def _setChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWebEngineUrlRequestInfoPrivate::changed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('changed', value, bool)
    #  writes the data member bool QWebEngineUrlRequestInfoPrivate::changed
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate7changed', value,
    )

  @isDownload.SET
  def _setIsDownload(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebEngineUrlRequestInfoPrivate::isDownload'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isDownload', value, bool)
    #  writes the data member bool
    #      QWebEngineUrlRequestInfoPrivate::isDownload
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate10isDownload', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QWebEngineUrlRequestInfo) -> None:
    """
    Writes Qt's data member 'QWebEngineUrlRequestInfo *
    QWebEngineUrlRequestInfoPrivate::q_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QWebEngineUrlRequestInfo, NoneType)):
      raise TypeException('q_ptr', value, QWebEngineUrlRequestInfo, NoneType)
    #  writes the data member QWebEngineUrlRequestInfo *
    #      QWebEngineUrlRequestInfoPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_31QWebEngineUrlRequestInfoPrivate5q_ptr',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineUrlRequestInfoPrivate:
    """
    Gives a new QWebEngineUrlRequestInfoPrivate made by Qt's copy
    constructor: a C++ QWebEngineUrlRequestInfoPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineUrlRequestInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineUrlRequestInfoPrivate:
    """As '__copy__': C++ copies a QWebEngineUrlRequestInfoPrivate whole."""
    return QWebEngineUrlRequestInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QWebEngineUrlRequestInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineUrlRequestInfoPrivate::QWebEngineUrlRequestInfoPrivate(const
    QWebEngineUrlRequestInfoPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineurlrequestinfoprivate.html

    Parameters
    ----------

    other : QWebEngineUrlRequestInfoPrivate
      Passed on as a value: Qt reads the C++ QWebEngineUrlRequestInfoPrivate,
      which stays Python's own.
    """
    #  QWebEngineUrlRequestInfoPrivate::QWebEngineUrlRequestInfoPrivate(const
    #      QWebEngineUrlRequestInfoPrivate &other)
    self._noteCreation(
        QWebEngineUrlRequestInfoPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN31QWebEngineUrlRequestInfoPrivateC1ERKS_',
            self._valueOf(other)))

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

  def q_func(self) -> Optional[QWebEngineUrlRequestInfo]:
    """
    Calls Qt's 'QWebEngineUrlRequestInfo
    *QWebEngineUrlRequestInfoPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineurlrequestinfoprivate.html#q_func

    Returns
    -------

    Optional[QWebEngineUrlRequestInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineUrlRequestInfo *QWebEngineUrlRequestInfoPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN31QWebEngineUrlRequestInfoPrivate6q_funcEv',
    )
    return QWebEngineUrlRequestInfo._cuteAt(address)
