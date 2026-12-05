"""
QPlaceSearchRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacesearchrequest_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlaceSearchRequestPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QList, QSharedData
from . import QLocation, QPlaceSearchRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPlaceSearchRequestPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceSearchRequestPrivate: a plain Python object
  standing in front of one C++ QPlaceSearchRequestPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceSearchRequestPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceSearchRequestPrivate around as a copy, so every C++
  QPlaceSearchRequestPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QPlaceSearchRequestPrivate that has a ritual and
  that Python can call so far, 3 names in all: '__eq__', 'clear', 'get'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QPlaceSearchRequestPrivate that Python can read are attributes, 11 in
  all: 'searchTerm', 'categories', 'searchArea', 'recommendationId',
  'visibilityScope', 'relevanceHint', 'routeSearchArea', 'limit',
  'searchContext', 'related', 'page'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceSearchRequestPrivate
    *QPlaceSearchRequestPrivate::get(QPlaceSearchRequest &request)': takes in
    Python what 'const QPlaceSearchRequestPrivate
    *QPlaceSearchRequestPrivate::get(const QPlaceSearchRequest &request)'
    takes.
  - Qt's 'QPlaceSearchRequestPrivate::~QPlaceSearchRequestPrivate()': the
    destructor: Python removes its C++ QPlaceSearchRequestPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceSearchRequestPrivate is created at the first use, not by
    'QPlaceSearchRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceSearchRequestPrivate back gives a copy the
    ritual made for Python, in a new cute QPlaceSearchRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPlaceSearchRequest)
  def get(
      request: QPlaceSearchRequest,
  ) -> Optional[QPlaceSearchRequestPrivate]:
    """
    Calls Qt's 'const QPlaceSearchRequestPrivate
    *QPlaceSearchRequestPrivate::get(const QPlaceSearchRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacesearchrequestprivate.html#get

    Parameters
    ----------

    request : QPlaceSearchRequest
      Passed on as a value: Qt reads the C++ QPlaceSearchRequest, which stays
      Python's own.

    Returns
    -------

    Optional[QPlaceSearchRequestPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QPlaceSearchRequestPrivate
    #      *QPlaceSearchRequestPrivate::get(const QPlaceSearchRequest
    #      &request)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN26QPlaceSearchRequestPrivate3getERK19QPlaceSearchRequest',
        CuteMixin._valueOf(request),
    )
    return QPlaceSearchRequestPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceSearchRequestPrivate'

  #  Qt's '~QPlaceSearchRequestPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QPlaceSearchRequestPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QPlaceSearchRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceSearchRequestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  searchTerm = Field()
  categories = Field()
  searchArea = Field()
  recommendationId = Field()
  visibilityScope = Field()
  relevanceHint = Field()
  routeSearchArea = Field()
  limit = Field()
  searchContext = Field()
  related = Field()
  page = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @searchTerm.GET
  def _getSearchTerm(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceSearchRequestPrivate::searchTerm'.
    """
    #  reads the data member QString QPlaceSearchRequestPrivate::searchTerm
    return self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate10searchTerm',
    )

  @categories.GET
  def _getCategories(self) -> QList[QPlaceCategory]:
    """
    Reads Qt's data member 'QList<QPlaceCategory>
    QPlaceSearchRequestPrivate::categories' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QPlaceSearchRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPlaceCategory>
    #      QPlaceSearchRequestPrivate::categories
    address = self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate10categories',
    )
    from . import QPlaceCategory
    return QList[QPlaceCategory]._cuteInside(address, self)

  @searchArea.GET
  def _getSearchArea(self) -> QGeoShape:
    """
    Reads Qt's data member 'QGeoShape QPlaceSearchRequestPrivate::searchArea'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPlaceSearchRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoShape QPlaceSearchRequestPrivate::searchArea
    address = self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate10searchArea',
    )
    from ..QtPositioning import QGeoShape
    return QGeoShape._cuteInside(address, self)

  @recommendationId.GET
  def _getRecommendationId(self) -> str:
    """
    Reads Qt's data member 'QString
    QPlaceSearchRequestPrivate::recommendationId'.
    """
    #  reads the data member QString
    #      QPlaceSearchRequestPrivate::recommendationId
    return self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate16recommendationId',
    )

  @visibilityScope.GET
  def _getVisibilityScope(self) -> QLocation.VisibilityScope:
    """
    Reads Qt's data member 'QLocation::VisibilityScope
    QPlaceSearchRequestPrivate::visibilityScope'.
    """
    #  reads the data member QLocation::VisibilityScope
    #      QPlaceSearchRequestPrivate::visibilityScope
    return QLocation.VisibilityScope(self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate15visibilityScope',
    ))

  @relevanceHint.GET
  def _getRelevanceHint(self) -> QPlaceSearchRequest.RelevanceHint:
    """
    Reads Qt's data member 'QPlaceSearchRequest::RelevanceHint
    QPlaceSearchRequestPrivate::relevanceHint'.
    """
    #  reads the data member QPlaceSearchRequest::RelevanceHint
    #      QPlaceSearchRequestPrivate::relevanceHint
    return QPlaceSearchRequest.RelevanceHint(self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate13relevanceHint',
    ))

  @routeSearchArea.GET
  def _getRouteSearchArea(self) -> QGeoRoute:
    """
    Reads Qt's data member 'QGeoRoute
    QPlaceSearchRequestPrivate::routeSearchArea' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPlaceSearchRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoRoute
    #      QPlaceSearchRequestPrivate::routeSearchArea
    address = self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate15routeSearchArea',
    )
    from . import QGeoRoute
    return QGeoRoute._cuteInside(address, self)

  @limit.GET
  def _getLimit(self) -> int:
    """
    Reads Qt's data member 'int QPlaceSearchRequestPrivate::limit'.
    """
    #  reads the data member int QPlaceSearchRequestPrivate::limit
    return self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate5limit',
    )

  @searchContext.GET
  def _getSearchContext(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QPlaceSearchRequestPrivate::searchContext' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QPlaceSearchRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant
    #      QPlaceSearchRequestPrivate::searchContext
    address = self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate13searchContext',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @related.GET
  def _getRelated(self) -> bool:
    """
    Reads Qt's data member 'bool QPlaceSearchRequestPrivate::related'.
    """
    #  reads the data member bool QPlaceSearchRequestPrivate::related
    return self.uglySide.call(
        'ritual_get_26QPlaceSearchRequestPrivate7related',
    )

  @page.GET
  def _getPage(self) -> int:
    """
    Reads Qt's data member 'int QPlaceSearchRequestPrivate::page'.
    """
    #  reads the data member int QPlaceSearchRequestPrivate::page
    return self.uglySide.call('ritual_get_26QPlaceSearchRequestPrivate4page')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @searchTerm.SET
  def _setSearchTerm(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceSearchRequestPrivate::searchTerm'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('searchTerm', value, str)
    #  writes the data member QString QPlaceSearchRequestPrivate::searchTerm
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate10searchTerm', value,
    )

  @categories.SET
  def _setCategories(self, value: QList[QPlaceCategory]) -> None:
    """
    Writes Qt's data member 'QList<QPlaceCategory>
    QPlaceSearchRequestPrivate::categories'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPlaceCategory
    if isinstance(value, (list, tuple)):
      value = QList[QPlaceCategory](value)
    if not isinstance(value, QList[QPlaceCategory]):
      raise TypeException('categories', value, QList[QPlaceCategory])
    #  writes the data member QList<QPlaceCategory>
    #      QPlaceSearchRequestPrivate::categories
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate10categories',
        self._valueOf(value),
    )

  @searchArea.SET
  def _setSearchArea(self, value: QGeoShape) -> None:
    """
    Writes Qt's data member 'QGeoShape
    QPlaceSearchRequestPrivate::searchArea'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoShape
    if not isinstance(value, QGeoShape):
      raise TypeException('searchArea', value, QGeoShape)
    #  writes the data member QGeoShape
    #      QPlaceSearchRequestPrivate::searchArea
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate10searchArea',
        self._valueOf(value),
    )

  @recommendationId.SET
  def _setRecommendationId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QPlaceSearchRequestPrivate::recommendationId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('recommendationId', value, str)
    #  writes the data member QString
    #      QPlaceSearchRequestPrivate::recommendationId
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate16recommendationId', value,
    )

  @visibilityScope.SET
  def _setVisibilityScope(self, value: QLocation.VisibilityScope) -> None:
    """
    Writes Qt's data member 'QLocation::VisibilityScope
    QPlaceSearchRequestPrivate::visibilityScope'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLocation.VisibilityScope):
      raise TypeException(
          'visibilityScope', value, QLocation.VisibilityScope)
    #  writes the data member QLocation::VisibilityScope
    #      QPlaceSearchRequestPrivate::visibilityScope
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate15visibilityScope',
        value.value,
    )

  @relevanceHint.SET
  def _setRelevanceHint(
      self,
      value: QPlaceSearchRequest.RelevanceHint,
  ) -> None:
    """
    Writes Qt's data member 'QPlaceSearchRequest::RelevanceHint
    QPlaceSearchRequestPrivate::relevanceHint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPlaceSearchRequest.RelevanceHint):
      raise TypeException(
          'relevanceHint', value, QPlaceSearchRequest.RelevanceHint)
    #  writes the data member QPlaceSearchRequest::RelevanceHint
    #      QPlaceSearchRequestPrivate::relevanceHint
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate13relevanceHint',
        value.value,
    )

  @routeSearchArea.SET
  def _setRouteSearchArea(self, value: QGeoRoute) -> None:
    """
    Writes Qt's data member 'QGeoRoute
    QPlaceSearchRequestPrivate::routeSearchArea'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGeoRoute
    if not isinstance(value, QGeoRoute):
      raise TypeException('routeSearchArea', value, QGeoRoute)
    #  writes the data member QGeoRoute
    #      QPlaceSearchRequestPrivate::routeSearchArea
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate15routeSearchArea',
        self._valueOf(value),
    )

  @limit.SET
  def _setLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlaceSearchRequestPrivate::limit'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('limit', value, int)
    #  writes the data member int QPlaceSearchRequestPrivate::limit
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate5limit', value,
    )

  @searchContext.SET
  def _setSearchContext(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QPlaceSearchRequestPrivate::searchContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('searchContext', value, QVariant)
    #  writes the data member QVariant
    #      QPlaceSearchRequestPrivate::searchContext
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate13searchContext',
        self._valueOf(value),
    )

  @related.SET
  def _setRelated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlaceSearchRequestPrivate::related'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('related', value, bool)
    #  writes the data member bool QPlaceSearchRequestPrivate::related
    self.uglySide.call(
        'ritual_set_26QPlaceSearchRequestPrivate7related', value,
    )

  @page.SET
  def _setPage(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlaceSearchRequestPrivate::page'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('page', value, int)
    #  writes the data member int QPlaceSearchRequestPrivate::page
    self.uglySide.call('ritual_set_26QPlaceSearchRequestPrivate4page', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceSearchRequestPrivate:
    """
    Gives a new QPlaceSearchRequestPrivate made by Qt's copy constructor: a
    C++ QPlaceSearchRequestPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QPlaceSearchRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceSearchRequestPrivate:
    """As '__copy__': C++ copies a QPlaceSearchRequestPrivate whole."""
    return QPlaceSearchRequestPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceSearchRequestPrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceSearchRequestPrivate::operator==(const
    QPlaceSearchRequestPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacesearchrequestprivate.html#operator==

    Parameters
    ----------

    other : QPlaceSearchRequestPrivate
      Passed on as a value: Qt reads the C++ QPlaceSearchRequestPrivate,
      which stays Python's own.
    """
    #  bool QPlaceSearchRequestPrivate::operator==(const
    #      QPlaceSearchRequestPrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK26QPlaceSearchRequestPrivateeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceSearchRequestPrivate::QPlaceSearchRequestPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacesearchrequestprivate.html
    """
    #  QPlaceSearchRequestPrivate::QPlaceSearchRequestPrivate()
    self._noteCreation(QPlaceSearchRequestPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QPlaceSearchRequestPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceSearchRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceSearchRequestPrivate::QPlaceSearchRequestPrivate(const
    QPlaceSearchRequestPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacesearchrequestprivate.html

    Parameters
    ----------

    other : QPlaceSearchRequestPrivate
      Passed on as a value: Qt reads the C++ QPlaceSearchRequestPrivate,
      which stays Python's own.
    """
    #  QPlaceSearchRequestPrivate::QPlaceSearchRequestPrivate(const
    #      QPlaceSearchRequestPrivate &other)
    self._noteCreation(QPlaceSearchRequestPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QPlaceSearchRequestPrivateC1ERKS_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QPlaceSearchRequestPrivate::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacesearchrequestprivate.html#clear
    """
    #  void QPlaceSearchRequestPrivate::clear()
    self.uglySide.call('ritual_ZN26QPlaceSearchRequestPrivate5clearEv')
