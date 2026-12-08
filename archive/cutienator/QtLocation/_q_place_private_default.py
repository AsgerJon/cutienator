"""
QPlacePrivateDefault binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplace_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QPlacePrivateDefault to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap
from . import QLocation, QPlacePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtPositioning import QGeoLocation
  from . import QPlaceAttribute, QPlaceCategory, QPlaceIcon, QPlaceRatings
  from . import QPlaceSupplier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoLocation = WAIT['QGeoLocation']
  QPlaceCategory = WAIT['QPlaceCategory']
  QPlaceIcon = WAIT['QPlaceIcon']
  QPlaceRatings = WAIT['QPlaceRatings']
  QPlaceSupplier = WAIT['QPlaceSupplier']


class QPlacePrivateDefault(QPlacePrivate):
  """
  The cute side of Qt's QPlacePrivateDefault: a plain Python object standing
  in front of one C++ QPlacePrivateDefault.

  It is built on the cute 'QPlacePrivate', as Qt's QPlacePrivateDefault is
  built on Qt's QPlacePrivate, and has everything that class has.

  C++ hands a QPlacePrivateDefault around as a copy, so every C++
  QPlacePrivateDefault behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlacePrivateDefault that has a ritual and that
  Python can call so far, 22 names in all: 'clone', 'categories',
  'setCategories', 'location', 'setLocation', 'ratings', 'setRatings',
  'supplier', 'setSupplier', 'name', 'setName', 'placeId', 'setPlaceId',
  'attribution', 'setAttribution', 'visibility', 'setVisibility', 'icon',
  'setIcon', 'detailsFetched', 'setDetailsFetched', 'extendedAttributes'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QPlacePrivateDefault that Python can read are attributes, 11 in all:
  'm_categories', 'm_location', 'm_ratings', 'm_supplier', 'm_name',
  'm_placeId', 'm_attribution', 'm_extendedAttributes', 'm_visibility',
  'm_icon', 'm_detailsFetched'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlacePrivateDefault::~QPlacePrivateDefault()': the destructor:
    Python removes its C++ QPlacePrivateDefault by it, and has no other use
    for it.
  - Qt's 'QMap<QString, QPlaceAttribute>
    &QPlacePrivateDefault::extendedAttributes()': gives 'QMap<QString,
    QPlaceAttribute>', which has no cute class yet.
  - Qt's 'QMap<QString, QList<QPlaceContactDetail>>
    QPlacePrivateDefault::contacts() const': gives a type Python has no way
    to take yet.
  - Qt's 'QMap<QString, QList<QPlaceContactDetail>>
    &QPlacePrivateDefault::contacts()': gives 'QMap<QString,
    QList<QPlaceContactDetail>>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QPlacePrivateDefault is created at the first use, not by
    'QPlacePrivateDefault(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlacePrivateDefault back gives a copy the ritual
    made for Python, in a new cute QPlacePrivateDefault.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlacePrivateDefault'

  #  A C++ QPlacePrivateDefault Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlacePrivateDefault'

  #  Qt's '~QPlacePrivateDefault()'. Naming it makes this a value class:
  #  Python owns every C++ QPlacePrivateDefault behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QPlacePrivateDefaultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlacePrivateDefault, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_categories = Field()
  m_location = Field()
  m_ratings = Field()
  m_supplier = Field()
  m_name = Field()
  m_placeId = Field()
  m_attribution = Field()
  m_extendedAttributes = Field()
  m_visibility = Field()
  m_icon = Field()
  m_detailsFetched = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.GET
  def _getM_categories(self) -> QList[QPlaceCategory]:
    """
    Reads Qt's data member 'QList<QPlaceCategory>
    QPlacePrivateDefault::m_categories' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QPlacePrivateDefault. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QPlaceCategory>
    #      QPlacePrivateDefault::m_categories
    address = self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault12m_categories',
    )
    from . import QPlaceCategory
    return QList[QPlaceCategory]._cuteInside(address, self)

  @m_location.GET
  def _getM_location(self) -> QGeoLocation:
    """
    Reads Qt's data member 'QGeoLocation QPlacePrivateDefault::m_location' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlacePrivateDefault. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoLocation QPlacePrivateDefault::m_location
    address = self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault10m_location',
    )
    from ..QtPositioning import QGeoLocation
    return QGeoLocation._cuteInside(address, self)

  @m_ratings.GET
  def _getM_ratings(self) -> QPlaceRatings:
    """
    Reads Qt's data member 'QPlaceRatings QPlacePrivateDefault::m_ratings' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlacePrivateDefault. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPlaceRatings QPlacePrivateDefault::m_ratings
    address = self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault9m_ratings',
    )
    from . import QPlaceRatings
    return QPlaceRatings._cuteInside(address, self)

  @m_supplier.GET
  def _getM_supplier(self) -> QPlaceSupplier:
    """
    Reads Qt's data member 'QPlaceSupplier QPlacePrivateDefault::m_supplier'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QPlacePrivateDefault. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPlaceSupplier QPlacePrivateDefault::m_supplier
    address = self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault10m_supplier',
    )
    from . import QPlaceSupplier
    return QPlaceSupplier._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QPlacePrivateDefault::m_name'.
    """
    #  reads the data member QString QPlacePrivateDefault::m_name
    return self.uglySide.call('ritual_get_20QPlacePrivateDefault6m_name')

  @m_placeId.GET
  def _getM_placeId(self) -> str:
    """
    Reads Qt's data member 'QString QPlacePrivateDefault::m_placeId'.
    """
    #  reads the data member QString QPlacePrivateDefault::m_placeId
    return self.uglySide.call('ritual_get_20QPlacePrivateDefault9m_placeId')

  @m_attribution.GET
  def _getM_attribution(self) -> str:
    """
    Reads Qt's data member 'QString QPlacePrivateDefault::m_attribution'.
    """
    #  reads the data member QString QPlacePrivateDefault::m_attribution
    return self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault13m_attribution',
    )

  @m_extendedAttributes.GET
  def _getM_extendedAttributes(self) -> QMap[str, QPlaceAttribute]:
    """
    Reads Qt's data member 'QMap<QString, QPlaceAttribute>
    QPlacePrivateDefault::m_extendedAttributes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QPlacePrivateDefault. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QPlaceAttribute>
    #      QPlacePrivateDefault::m_extendedAttributes
    address = self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault20m_extendedAttributes',
    )
    from . import QPlaceAttribute
    return QMap[str, QPlaceAttribute]._cuteInside(address, self)

  @m_visibility.GET
  def _getM_visibility(self) -> QLocation.Visibility:
    """
    Reads Qt's data member 'QLocation::Visibility
    QPlacePrivateDefault::m_visibility'.
    """
    #  reads the data member QLocation::Visibility
    #      QPlacePrivateDefault::m_visibility
    return QLocation.Visibility(self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault12m_visibility',
    ))

  @m_icon.GET
  def _getM_icon(self) -> QPlaceIcon:
    """
    Reads Qt's data member 'QPlaceIcon QPlacePrivateDefault::m_icon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlacePrivateDefault. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPlaceIcon QPlacePrivateDefault::m_icon
    address = self.uglySide.call('ritual_get_20QPlacePrivateDefault6m_icon')
    from . import QPlaceIcon
    return QPlaceIcon._cuteInside(address, self)

  @m_detailsFetched.GET
  def _getM_detailsFetched(self) -> bool:
    """
    Reads Qt's data member 'bool QPlacePrivateDefault::m_detailsFetched'.
    """
    #  reads the data member bool QPlacePrivateDefault::m_detailsFetched
    return self.uglySide.call(
        'ritual_get_20QPlacePrivateDefault16m_detailsFetched',
    )

  def categories(self) -> QList[QPlaceCategory]:
    """
    Calls Qt's 'QList<QPlaceCategory> QPlacePrivateDefault::categories()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#categories

    Returns
    -------

    QList[QPlaceCategory]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPlaceCategory> QPlacePrivateDefault::categories() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault10categoriesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault10categoriesEv'
    address = self.uglySide.call(ritual)
    from . import QPlaceCategory
    return QList[QPlaceCategory]._cuteOwning(address)

  def location(self) -> QGeoLocation:
    """
    Calls Qt's 'QGeoLocation QPlacePrivateDefault::location() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#location

    Returns
    -------

    QGeoLocation
      A new cute QGeoLocation around the copy Qt gave back. Python owns it.
    """
    #  QGeoLocation QPlacePrivateDefault::location() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault8locationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault8locationEv'
    address = self.uglySide.call(ritual)
    from ..QtPositioning import QGeoLocation
    return QGeoLocation._cuteOwning(address)

  def ratings(self) -> QPlaceRatings:
    """
    Calls Qt's 'QPlaceRatings QPlacePrivateDefault::ratings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#ratings

    Returns
    -------

    QPlaceRatings
      A new cute QPlaceRatings around the copy Qt gave back. Python owns it.
    """
    #  QPlaceRatings QPlacePrivateDefault::ratings() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault7ratingsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault7ratingsEv'
    address = self.uglySide.call(ritual)
    from . import QPlaceRatings
    return QPlaceRatings._cuteOwning(address)

  def supplier(self) -> QPlaceSupplier:
    """
    Calls Qt's 'QPlaceSupplier QPlacePrivateDefault::supplier() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#supplier

    Returns
    -------

    QPlaceSupplier
      A new cute QPlaceSupplier around the copy Qt gave back. Python owns it.
    """
    #  QPlaceSupplier QPlacePrivateDefault::supplier() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault8supplierEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault8supplierEv'
    address = self.uglySide.call(ritual)
    from . import QPlaceSupplier
    return QPlaceSupplier._cuteOwning(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QPlacePrivateDefault::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPlacePrivateDefault::name() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault4nameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault4nameEv'
    return self.uglySide.call(ritual)

  def placeId(self) -> str:
    """
    Calls Qt's 'QString QPlacePrivateDefault::placeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#placeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPlacePrivateDefault::placeId() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault7placeIdEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault7placeIdEv'
    return self.uglySide.call(ritual)

  def attribution(self) -> str:
    """
    Calls Qt's 'QString QPlacePrivateDefault::attribution() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#attribution

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPlacePrivateDefault::attribution() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault11attributionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault11attributionEv'
    return self.uglySide.call(ritual)

  def visibility(self) -> QLocation.Visibility:
    """
    Calls Qt's 'QLocation::Visibility QPlacePrivateDefault::visibility()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#visibility

    Returns
    -------

    QLocation.Visibility
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QLocation.Visibility(number)' gives.
    """
    #  QLocation::Visibility QPlacePrivateDefault::visibility() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault10visibilityEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault10visibilityEv'
    return QLocation.Visibility(self.uglySide.call(ritual))

  def icon(self) -> QPlaceIcon:
    """
    Calls Qt's 'QPlaceIcon QPlacePrivateDefault::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#icon

    Returns
    -------

    QPlaceIcon
      A new cute QPlaceIcon around the copy Qt gave back. Python owns it.
    """
    #  QPlaceIcon QPlacePrivateDefault::icon() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault4iconEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault4iconEv'
    address = self.uglySide.call(ritual)
    from . import QPlaceIcon
    return QPlaceIcon._cuteOwning(address)

  def detailsFetched(self) -> bool:
    """
    Calls Qt's 'bool QPlacePrivateDefault::detailsFetched() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#detailsFetched
    """
    #  bool QPlacePrivateDefault::detailsFetched() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault14detailsFetchedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault14detailsFetchedEv'
    return self.uglySide.call(ritual)

  def extendedAttributes(self) -> QMap[str, QPlaceAttribute]:
    """
    Calls Qt's 'QMap<QString, QPlaceAttribute>
    QPlacePrivateDefault::extendedAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#extendedAttributes

    Returns
    -------

    QMap[str, QPlaceAttribute]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMap<QString, QPlaceAttribute>
    #      QPlacePrivateDefault::extendedAttributes() const
    ritual = 'ritual_ZNK20QPlacePrivateDefault18extendedAttributesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QPlacePrivateDefault18extendedAttributesEv'
    address = self.uglySide.call(ritual)
    from . import QPlaceAttribute
    return QMap[str, QPlaceAttribute]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.SET
  def _setM_categories(self, value: QList[QPlaceCategory]) -> None:
    """
    Writes Qt's data member 'QList<QPlaceCategory>
    QPlacePrivateDefault::m_categories'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QPlaceCategory
    if isinstance(value, (list, tuple)):
      value = QList[QPlaceCategory](value)
    if not isinstance(value, QList[QPlaceCategory]):
      raise TypeException('m_categories', value, QList[QPlaceCategory])
    #  writes the data member QList<QPlaceCategory>
    #      QPlacePrivateDefault::m_categories
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault12m_categories',
        self._valueOf(value),
    )

  @m_location.SET
  def _setM_location(self, value: QGeoLocation) -> None:
    """
    Writes Qt's data member 'QGeoLocation QPlacePrivateDefault::m_location'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoLocation
    if not isinstance(value, QGeoLocation):
      raise TypeException('m_location', value, QGeoLocation)
    #  writes the data member QGeoLocation QPlacePrivateDefault::m_location
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault10m_location',
        self._valueOf(value),
    )

  @m_ratings.SET
  def _setM_ratings(self, value: QPlaceRatings) -> None:
    """
    Writes Qt's data member 'QPlaceRatings QPlacePrivateDefault::m_ratings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlaceRatings
    if not isinstance(value, QPlaceRatings):
      raise TypeException('m_ratings', value, QPlaceRatings)
    #  writes the data member QPlaceRatings QPlacePrivateDefault::m_ratings
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault9m_ratings', self._valueOf(value),
    )

  @m_supplier.SET
  def _setM_supplier(self, value: QPlaceSupplier) -> None:
    """
    Writes Qt's data member 'QPlaceSupplier
    QPlacePrivateDefault::m_supplier'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPlaceSupplier
    if not isinstance(value, QPlaceSupplier):
      raise TypeException('m_supplier', value, QPlaceSupplier)
    #  writes the data member QPlaceSupplier QPlacePrivateDefault::m_supplier
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault10m_supplier',
        self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlacePrivateDefault::m_name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QPlacePrivateDefault::m_name
    self.uglySide.call('ritual_set_20QPlacePrivateDefault6m_name', value)

  @m_placeId.SET
  def _setM_placeId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlacePrivateDefault::m_placeId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_placeId', value, str)
    #  writes the data member QString QPlacePrivateDefault::m_placeId
    self.uglySide.call('ritual_set_20QPlacePrivateDefault9m_placeId', value)

  @m_attribution.SET
  def _setM_attribution(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlacePrivateDefault::m_attribution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attribution', value, str)
    #  writes the data member QString QPlacePrivateDefault::m_attribution
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault13m_attribution', value,
    )

  @m_extendedAttributes.SET
  def _setM_extendedAttributes(
      self,
      value: QMap[str, QPlaceAttribute],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QString, QPlaceAttribute>
    QPlacePrivateDefault::m_extendedAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QPlaceAttribute
    if isinstance(value, (list, tuple)):
      value = QMap[str, QPlaceAttribute](value)
    if not isinstance(value, QMap[str, QPlaceAttribute]):
      raise TypeException(
          'm_extendedAttributes', value, QMap[str, QPlaceAttribute])
    #  writes the data member QMap<QString, QPlaceAttribute>
    #      QPlacePrivateDefault::m_extendedAttributes
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault20m_extendedAttributes',
        self._valueOf(value),
    )

  @m_visibility.SET
  def _setM_visibility(self, value: QLocation.Visibility) -> None:
    """
    Writes Qt's data member 'QLocation::Visibility
    QPlacePrivateDefault::m_visibility'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QLocation.Visibility):
      raise TypeException('m_visibility', value, QLocation.Visibility)
    #  writes the data member QLocation::Visibility
    #      QPlacePrivateDefault::m_visibility
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault12m_visibility', value.value,
    )

  @m_icon.SET
  def _setM_icon(self, value: QPlaceIcon) -> None:
    """
    Writes Qt's data member 'QPlaceIcon QPlacePrivateDefault::m_icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlaceIcon
    if not isinstance(value, QPlaceIcon):
      raise TypeException('m_icon', value, QPlaceIcon)
    #  writes the data member QPlaceIcon QPlacePrivateDefault::m_icon
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault6m_icon', self._valueOf(value),
    )

  @m_detailsFetched.SET
  def _setM_detailsFetched(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlacePrivateDefault::m_detailsFetched'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_detailsFetched', value, bool)
    #  writes the data member bool QPlacePrivateDefault::m_detailsFetched
    self.uglySide.call(
        'ritual_set_20QPlacePrivateDefault16m_detailsFetched', value,
    )

  @overload(QList[QPlaceCategory])
  def setCategories(self, categories: QList[QPlaceCategory]) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setCategories(const
    QList<QPlaceCategory> &categories)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setCategories

    Parameters
    ----------

    categories : QList[QPlaceCategory]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QPlacePrivateDefault::setCategories(const QList<QPlaceCategory>
    #      &categories)
    ritual = (
        'ritual_ZN20QPlacePrivateDefault13setCategoriesERK5QListI14QPlaceCa'
        'tegoryE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlacePrivateDefault13setCategoriesERK5QListI14QP'
          'laceCategoryE')
    self.uglySide.call(ritual, self._valueOf(categories))

  @overload(QGeoLocation)
  def setLocation(self, location: QGeoLocation) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setLocation(const QGeoLocation
    &location)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setLocation

    Parameters
    ----------

    location : QGeoLocation
      Passed on as a value: Qt reads the C++ QGeoLocation, which stays
      Python's own.
    """
    #  void QPlacePrivateDefault::setLocation(const QGeoLocation &location)
    ritual = 'ritual_ZN20QPlacePrivateDefault11setLocationERK12QGeoLocation'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlacePrivateDefault11setLocationERK12QGeoLocatio'
          'n')
    self.uglySide.call(ritual, self._valueOf(location))

  @overload(QPlaceRatings)
  def setRatings(self, ratings: QPlaceRatings) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setRatings(const QPlaceRatings
    &ratings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setRatings

    Parameters
    ----------

    ratings : QPlaceRatings
      Passed on as a value: Qt reads the C++ QPlaceRatings, which stays
      Python's own.
    """
    #  void QPlacePrivateDefault::setRatings(const QPlaceRatings &ratings)
    ritual = 'ritual_ZN20QPlacePrivateDefault10setRatingsERK13QPlaceRatings'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlacePrivateDefault10setRatingsERK13QPlaceRating'
          's')
    self.uglySide.call(ritual, self._valueOf(ratings))

  @overload(QPlaceSupplier)
  def setSupplier(self, supplier: QPlaceSupplier) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setSupplier(const QPlaceSupplier
    &supplier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setSupplier

    Parameters
    ----------

    supplier : QPlaceSupplier
      Passed on as a value: Qt reads the C++ QPlaceSupplier, which stays
      Python's own.
    """
    #  void QPlacePrivateDefault::setSupplier(const QPlaceSupplier &supplier)
    ritual = (
        'ritual_ZN20QPlacePrivateDefault11setSupplierERK14QPlaceSupplier')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlacePrivateDefault11setSupplierERK14QPlaceSuppl'
          'ier')
    self.uglySide.call(ritual, self._valueOf(supplier))

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlacePrivateDefault::setName(const QString &name)
    ritual = 'ritual_ZN20QPlacePrivateDefault7setNameERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlacePrivateDefault7setNameERK7QString'
    self.uglySide.call(ritual, name)

  @overload(str)
  def setPlaceId(self, placeIdentifier: str) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setPlaceId(const QString
    &placeIdentifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setPlaceId

    Parameters
    ----------

    placeIdentifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlacePrivateDefault::setPlaceId(const QString &placeIdentifier)
    ritual = 'ritual_ZN20QPlacePrivateDefault10setPlaceIdERK7QString'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlacePrivateDefault10setPlaceIdERK7QString'
    self.uglySide.call(ritual, placeIdentifier)

  @overload(str)
  def setAttribution(self, attribution: str) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setAttribution(const QString
    &attribution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setAttribution

    Parameters
    ----------

    attribution : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPlacePrivateDefault::setAttribution(const QString &attribution)
    ritual = 'ritual_ZN20QPlacePrivateDefault14setAttributionERK7QString'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlacePrivateDefault14setAttributionERK7QString')
    self.uglySide.call(ritual, attribution)

  @overload(QLocation.Visibility)
  def setVisibility(self, visibility: QLocation.Visibility) -> None:
    """
    Calls Qt's 'void
    QPlacePrivateDefault::setVisibility(QLocation::Visibility visibility)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setVisibility

    Parameters
    ----------

    visibility : QLocation.Visibility
      Passed on as its number.
    """
    #  void QPlacePrivateDefault::setVisibility(QLocation::Visibility
    #      visibility)
    ritual = (
        'ritual_ZN20QPlacePrivateDefault13setVisibilityEN9QLocation10Visibi'
        'lityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QPlacePrivateDefault13setVisibilityEN9QLocation10'
          'VisibilityE')
    self.uglySide.call(ritual, visibility.value)

  @overload(QPlaceIcon)
  def setIcon(self, icon: QPlaceIcon) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setIcon(const QPlaceIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#setIcon

    Parameters
    ----------

    icon : QPlaceIcon
      Passed on as a value: Qt reads the C++ QPlaceIcon, which stays Python's
      own.
    """
    #  void QPlacePrivateDefault::setIcon(const QPlaceIcon &icon)
    ritual = 'ritual_ZN20QPlacePrivateDefault7setIconERK10QPlaceIcon'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlacePrivateDefault7setIconERK10QPlaceIcon'
    self.uglySide.call(ritual, self._valueOf(icon))

  @overload(bool)
  def setDetailsFetched(self, fetched: bool) -> None:
    """
    Calls Qt's 'void QPlacePrivateDefault::setDetailsFetched(bool fetched)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#setDetailsFetched

    Parameters
    ----------

    fetched : bool
      Passed on as it is.
    """
    #  void QPlacePrivateDefault::setDetailsFetched(bool fetched)
    ritual = 'ritual_ZN20QPlacePrivateDefault17setDetailsFetchedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlacePrivateDefault17setDetailsFetchedEb'
    self.uglySide.call(ritual, fetched)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlacePrivateDefault:
    """
    Gives a new QPlacePrivateDefault made by Qt's copy constructor: a C++
    QPlacePrivateDefault of its own, which Python owns, holding what this one
    holds.
    """
    return QPlacePrivateDefault(self)

  def __deepcopy__(self, memo: dict) -> QPlacePrivateDefault:
    """As '__copy__': C++ copies a QPlacePrivateDefault whole."""
    return QPlacePrivateDefault(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlacePrivateDefault::QPlacePrivateDefault()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#QPlacePrivateDefault
    """
    #  QPlacePrivateDefault::QPlacePrivateDefault()
    self._noteCreation(QPlacePrivateDefault, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QPlacePrivateDefaultC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlacePrivateDefault) -> None:
    """
    Notes what was given, for Qt's
    'QPlacePrivateDefault::QPlacePrivateDefault(const QPlacePrivateDefault
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceprivatedefault.html#QPlacePrivateDefault

    Parameters
    ----------

    other : QPlacePrivateDefault
      Passed on as a value: Qt reads the C++ QPlacePrivateDefault, which
      stays Python's own.
    """
    #  QPlacePrivateDefault::QPlacePrivateDefault(const QPlacePrivateDefault
    #      &other)
    self._noteCreation(QPlacePrivateDefault, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN20QPlacePrivateDefaultC1ERKS_',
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

  def clone(self) -> Optional[QPlacePrivate]:
    """
    Calls Qt's 'QPlacePrivate *QPlacePrivateDefault::clone()'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceprivatedefault.html#clone

    Returns
    -------

    Optional[QPlacePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlacePrivate *QPlacePrivateDefault::clone()
    ritual = 'ritual_ZN20QPlacePrivateDefault5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QPlacePrivateDefault5cloneEv'
    address = self.uglySide.call(ritual)
    return QPlacePrivate._cuteAt(address)
