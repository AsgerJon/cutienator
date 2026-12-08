"""
QDeclarativePlace binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativeplace_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QDeclarativePlace to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QUrl, QVariant
  from ..QtQml import QQmlPropertyMap
  from ..QtPositioningQuick import QDeclarativeGeoLocation
  from . import QDeclarativeCategory, QDeclarativeContactDetails
  from . import QDeclarativeGeoServiceProvider
  from . import QDeclarativePlaceEditorialModel, QDeclarativePlaceImageModel
  from . import QDeclarativePlaceReviewModel, QPlace, QPlaceIcon
  from . import QPlaceManager, QPlaceRatings, QPlaceSupplier
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeclarativeCategory = WAIT['QDeclarativeCategory']
  QDeclarativeGeoLocation = WAIT['QDeclarativeGeoLocation']
  QDeclarativeGeoServiceProvider = WAIT['QDeclarativeGeoServiceProvider']
  QPlace = WAIT['QPlace']
  QPlaceIcon = WAIT['QPlaceIcon']
  QPlaceRatings = WAIT['QPlaceRatings']
  QPlaceSupplier = WAIT['QPlaceSupplier']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativePlace(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QDeclarativePlace: a plain Python object standing in
  front of one C++ QDeclarativePlace.

  It is built on the cute 'QObject', as Qt's QDeclarativePlace is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QDeclarativePlace is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDeclarativePlace that has a ritual and that Python
  can call so far, 80 names in all: 'metaObject', 'tr', 'classBegin',
  'componentComplete', 'setPlugin', 'plugin', 'reviewModel', 'imageModel',
  'editorialModel', 'place', 'setPlace', 'category_append', 'category_count',
  'category_at', 'category_clear', 'location', 'setLocation', 'ratings',
  'setRatings', 'supplier', 'setSupplier', 'icon', 'setIcon', 'name',
  'setName', 'placeId', 'setPlaceId', 'attribution', 'setAttribution',
  'detailsFetched', 'status', 'setStatus', 'getDetails', 'save', 'remove',
  'errorString', 'primaryPhone', 'primaryFax', 'primaryEmail',
  'primaryWebsite', 'extendedAttributes', 'contactDetails', 'visibility',
  'setVisibility', 'favorite', 'setFavorite', 'copyFrom',
  'initializeFavorite', 'pluginChanged', 'categoriesChanged',
  'locationChanged', 'ratingsChanged', 'supplierChanged', 'iconChanged',
  'nameChanged', 'placeIdChanged', 'attributionChanged',
  'detailsFetchedChanged', 'reviewModelChanged', 'imageModelChanged',
  'editorialModelChanged', 'primaryPhoneChanged', 'primaryFaxChanged',
  'primaryEmailChanged', 'primaryWebsiteChanged',
  'extendedAttributesChanged', 'contactDetailsChanged', 'statusChanged',
  'visibilityChanged', 'favoriteChanged', 'finished', 'contactsModified',
  'pluginReady', 'cleanupDeletedCategories', 'synchronizeCategories',
  'pullExtendedAttributes', 'synchronizeContacts', 'primarySignalsEmission',
  'primaryValue', 'manager'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QDeclarativePlace that Python can read
  are attributes, 19 in all: 'm_categories', 'm_location', 'm_reviewModel',
  'm_imageModel', 'm_editorialModel', 'm_extendedAttributes',
  'm_contactDetails', 'm_src', 'm_reply', 'm_plugin', 'm_complete',
  'm_prevPrimaryPhone', 'm_prevPrimaryEmail', 'm_prevPrimaryFax',
  'm_prevPrimaryWebsite', 'm_favorite', 'm_status', 'm_errorString',
  'm_categoriesToBeDeleted'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDeclarativePlace::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QDeclarativePlace::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QDeclarativePlace::~QDeclarativePlace()': the destructor: Python
    never removes a C++ QDeclarativePlace.
  - Qt's 'QQmlListProperty<QDeclarativeCategory>
    QDeclarativePlace::categories()': gives a type Python has no way to take
    yet.

  What has no ritual
  ------------------

  2 of the 88 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QDeclarativePlace is created at the first use, not by
    'QDeclarativePlace(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativePlace.
  - Qt tells when it has removed the C++ QDeclarativePlace. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDeclarativePlace that has no cute function yet,
    'categories', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QDeclarativePlace, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Status(CuteNum):
    """
    The enum 'QDeclarativePlace::Status' of Qt, with the 5 names Qt gives in
    it.
    """

    Ready = Kee[int](0)
    Saving = Kee[int](1)
    Fetching = Kee[int](2)
    Removing = Kee[int](3)
    Error = Kee[int](4)

  class Visibility(CuteNum):
    """
    The enum 'QDeclarativePlace::Visibility' of Qt, with the 4 names Qt gives
    in it.
    """

    UnspecifiedVisibility = Kee[int](0)
    DeviceVisibility = Kee[int](1)
    PrivateVisibility = Kee[int](2)
    PublicVisibility = Kee[int](4)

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
    Calls Qt's 'QString QDeclarativePlace::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#tr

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
    #  QString QDeclarativePlace::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtLocation', 'ritual_ZN17QDeclarativePlace2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int, QDeclarativeCategory)
  @overload(int, NoneType)
  @overload(NoneType, QDeclarativeCategory)
  @overload(NoneType, NoneType)
  def category_append(
      prop: Optional[int],
      value: Optional[QDeclarativeCategory],
  ) -> None:
    """
    Calls Qt's 'void
    QDeclarativePlace::category_append(QQmlListProperty<QDeclarativeCategory>
    *prop, QDeclarativeCategory *value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#category_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QDeclarativeCategory>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    value : Optional[QDeclarativeCategory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativePlace::category_append(
    #      QQmlListProperty<QDeclarativeCategory> *prop, QDeclarativeCategory
    #      *value)
    Rituals.callFrom(
        'QtLocation',
        'ritual_ZN17QDeclarativePlace15category_appendEP16QQmlListPropertyI'
        '20QDeclarativeCategoryEPS1_',
        prop, CuteMixin._addressOf(value),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def category_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QDeclarativePlace::category_count(QQmlListProperty<QDeclarativeCategory>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#category_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QDeclarativeCategory>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QDeclarativePlace::category_count(
    #      QQmlListProperty<QDeclarativeCategory> *prop)
    return Rituals.callFrom(
        'QtLocation',
        'ritual_ZN17QDeclarativePlace14category_countEP16QQmlListPropertyI2'
        '0QDeclarativeCategoryE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def category_at(
      prop: Optional[int],
      index: int,
  ) -> Optional[QDeclarativeCategory]:
    """
    Calls Qt's 'QDeclarativeCategory
    *QDeclarativePlace::category_at(QQmlListProperty<QDeclarativeCategory>
    *prop, qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#category_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QDeclarativeCategory>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QDeclarativeCategory]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativeCategory *QDeclarativePlace::category_at(
    #      QQmlListProperty<QDeclarativeCategory> *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN17QDeclarativePlace11category_atEP16QQmlListPropertyI20QD'
        'eclarativeCategoryEx',
        prop, index,
    )
    from . import QDeclarativeCategory
    return QDeclarativeCategory._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def category_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QDeclarativePlace::category_clear(QQmlListProperty<QDeclarativeCategory>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#category_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QDeclarativeCategory>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QDeclarativePlace::category_clear(
    #      QQmlListProperty<QDeclarativeCategory> *prop)
    Rituals.callFrom(
        'QtLocation',
        'ritual_ZN17QDeclarativePlace14category_clearEP16QQmlListPropertyI2'
        '0QDeclarativeCategoryE',
        prop,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativePlace'
  #  The signals Qt declares in QDeclarativePlace, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'pluginChanged', 'categoriesChanged', 'locationChanged',
      'ratingsChanged', 'supplierChanged', 'iconChanged', 'nameChanged',
      'placeIdChanged', 'attributionChanged', 'detailsFetchedChanged',
      'reviewModelChanged', 'imageModelChanged', 'editorialModelChanged',
      'primaryPhoneChanged', 'primaryFaxChanged', 'primaryEmailChanged',
      'primaryWebsiteChanged', 'extendedAttributesChanged',
      'contactDetailsChanged', 'statusChanged', 'visibilityChanged',
      'favoriteChanged',
  )

  #  Qt's QDeclarativePlace is built on more than one class. The part of a
  #  C++ QDeclarativePlace that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus': 'ritual_cast_QDeclarativePlace_QQmlParserStatus',
  }

  #  A C++ QDeclarativePlace Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDeclarativePlace'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativePlace, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_categories = Field()
  m_location = Field()
  m_reviewModel = Field()
  m_imageModel = Field()
  m_editorialModel = Field()
  m_extendedAttributes = Field()
  m_contactDetails = Field()
  m_src = Field()
  m_reply = Field()
  m_plugin = Field()
  m_complete = Field()
  m_prevPrimaryPhone = Field()
  m_prevPrimaryEmail = Field()
  m_prevPrimaryFax = Field()
  m_prevPrimaryWebsite = Field()
  m_favorite = Field()
  m_status = Field()
  m_errorString = Field()
  m_categoriesToBeDeleted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.GET
  def _getM_categories(self) -> QList[QDeclarativeCategory]:
    """
    Reads Qt's data member 'QList<QDeclarativeCategory *>
    QDeclarativePlace::m_categories' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QDeclarativePlace. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDeclarativeCategory *>
    #      QDeclarativePlace::m_categories
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace12m_categories',
    )
    from . import QDeclarativeCategory
    return QList[QDeclarativeCategory]._cuteInside(address, self)

  @m_location.GET
  def _getM_location(self) -> Optional[QDeclarativeGeoLocation]:
    """
    Reads Qt's data member 'QDeclarativeGeoLocation *
    QDeclarativePlace::m_location'.
    """
    #  reads the data member QDeclarativeGeoLocation *
    #      QDeclarativePlace::m_location
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace10m_location',
    )
    from ..QtPositioningQuick import QDeclarativeGeoLocation
    return QDeclarativeGeoLocation._cuteAt(address)

  @m_reviewModel.GET
  def _getM_reviewModel(self) -> Optional[QDeclarativePlaceReviewModel]:
    """
    Reads Qt's data member 'QDeclarativePlaceReviewModel *
    QDeclarativePlace::m_reviewModel'.
    """
    #  reads the data member QDeclarativePlaceReviewModel *
    #      QDeclarativePlace::m_reviewModel
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace13m_reviewModel',
    )
    from . import QDeclarativePlaceReviewModel
    return QDeclarativePlaceReviewModel._cuteAt(address)

  @m_imageModel.GET
  def _getM_imageModel(self) -> Optional[QDeclarativePlaceImageModel]:
    """
    Reads Qt's data member 'QDeclarativePlaceImageModel *
    QDeclarativePlace::m_imageModel'.
    """
    #  reads the data member QDeclarativePlaceImageModel *
    #      QDeclarativePlace::m_imageModel
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace12m_imageModel',
    )
    from . import QDeclarativePlaceImageModel
    return QDeclarativePlaceImageModel._cuteAt(address)

  @m_editorialModel.GET
  def _getM_editorialModel(
      self,
  ) -> Optional[QDeclarativePlaceEditorialModel]:
    """
    Reads Qt's data member 'QDeclarativePlaceEditorialModel *
    QDeclarativePlace::m_editorialModel'.
    """
    #  reads the data member QDeclarativePlaceEditorialModel *
    #      QDeclarativePlace::m_editorialModel
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace16m_editorialModel',
    )
    from . import QDeclarativePlaceEditorialModel
    return QDeclarativePlaceEditorialModel._cuteAt(address)

  @m_extendedAttributes.GET
  def _getM_extendedAttributes(self) -> Optional[QQmlPropertyMap]:
    """
    Reads Qt's data member 'QQmlPropertyMap *
    QDeclarativePlace::m_extendedAttributes'.
    """
    #  reads the data member QQmlPropertyMap *
    #      QDeclarativePlace::m_extendedAttributes
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace20m_extendedAttributes',
    )
    from ..QtQml import QQmlPropertyMap
    return QQmlPropertyMap._cuteAt(address)

  @m_contactDetails.GET
  def _getM_contactDetails(self) -> Optional[QDeclarativeContactDetails]:
    """
    Reads Qt's data member 'QDeclarativeContactDetails *
    QDeclarativePlace::m_contactDetails'.
    """
    #  reads the data member QDeclarativeContactDetails *
    #      QDeclarativePlace::m_contactDetails
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace16m_contactDetails',
    )
    from . import QDeclarativeContactDetails
    return QDeclarativeContactDetails._cuteAt(address)

  @m_src.GET
  def _getM_src(self) -> QPlace:
    """
    Reads Qt's data member 'QPlace QDeclarativePlace::m_src' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QDeclarativePlace. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPlace QDeclarativePlace::m_src
    address = self.uglySide.call('ritual_get_17QDeclarativePlace5m_src')
    from . import QPlace
    return QPlace._cuteInside(address, self)

  @m_reply.GET
  def _getM_reply(self) -> Optional[QPlaceReply]:
    """
    Reads Qt's data member 'QPlaceReply * QDeclarativePlace::m_reply'.
    """
    #  reads the data member QPlaceReply * QDeclarativePlace::m_reply
    address = self.uglySide.call('ritual_get_17QDeclarativePlace7m_reply')
    from . import QPlaceReply
    return QPlaceReply._cuteAt(address)

  @m_plugin.GET
  def _getM_plugin(self) -> Optional[QDeclarativeGeoServiceProvider]:
    """
    Reads Qt's data member 'QDeclarativeGeoServiceProvider *
    QDeclarativePlace::m_plugin'.
    """
    #  reads the data member QDeclarativeGeoServiceProvider *
    #      QDeclarativePlace::m_plugin
    address = self.uglySide.call('ritual_get_17QDeclarativePlace8m_plugin')
    from . import QDeclarativeGeoServiceProvider
    return QDeclarativeGeoServiceProvider._cuteAt(address)

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool QDeclarativePlace::m_complete'.
    """
    #  reads the data member bool QDeclarativePlace::m_complete
    return self.uglySide.call('ritual_get_17QDeclarativePlace10m_complete')

  @m_prevPrimaryPhone.GET
  def _getM_prevPrimaryPhone(self) -> str:
    """
    Reads Qt's data member 'QString QDeclarativePlace::m_prevPrimaryPhone'.
    """
    #  reads the data member QString QDeclarativePlace::m_prevPrimaryPhone
    return self.uglySide.call(
        'ritual_get_17QDeclarativePlace18m_prevPrimaryPhone',
    )

  @m_prevPrimaryEmail.GET
  def _getM_prevPrimaryEmail(self) -> str:
    """
    Reads Qt's data member 'QString QDeclarativePlace::m_prevPrimaryEmail'.
    """
    #  reads the data member QString QDeclarativePlace::m_prevPrimaryEmail
    return self.uglySide.call(
        'ritual_get_17QDeclarativePlace18m_prevPrimaryEmail',
    )

  @m_prevPrimaryFax.GET
  def _getM_prevPrimaryFax(self) -> str:
    """
    Reads Qt's data member 'QString QDeclarativePlace::m_prevPrimaryFax'.
    """
    #  reads the data member QString QDeclarativePlace::m_prevPrimaryFax
    return self.uglySide.call(
        'ritual_get_17QDeclarativePlace16m_prevPrimaryFax',
    )

  @m_prevPrimaryWebsite.GET
  def _getM_prevPrimaryWebsite(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QDeclarativePlace::m_prevPrimaryWebsite' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDeclarativePlace. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl QDeclarativePlace::m_prevPrimaryWebsite
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace20m_prevPrimaryWebsite',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_favorite.GET
  def _getM_favorite(self) -> Optional[QDeclarativePlace]:
    """
    Reads Qt's data member 'QDeclarativePlace *
    QDeclarativePlace::m_favorite'.
    """
    #  reads the data member QDeclarativePlace *
    #      QDeclarativePlace::m_favorite
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace10m_favorite',
    )
    return QDeclarativePlace._cuteAt(address)

  @m_status.GET
  def _getM_status(self) -> Status:
    """
    Reads Qt's data member 'QDeclarativePlace::Status
    QDeclarativePlace::m_status'.
    """
    #  reads the data member Status QDeclarativePlace::m_status
    return QDeclarativePlace.Status(self.uglySide.call(
        'ritual_get_17QDeclarativePlace8m_status',
    ))

  @m_errorString.GET
  def _getM_errorString(self) -> str:
    """
    Reads Qt's data member 'QString QDeclarativePlace::m_errorString'.
    """
    #  reads the data member QString QDeclarativePlace::m_errorString
    return self.uglySide.call(
        'ritual_get_17QDeclarativePlace13m_errorString',
    )

  @m_categoriesToBeDeleted.GET
  def _getM_categoriesToBeDeleted(self) -> QList[QDeclarativeCategory]:
    """
    Reads Qt's data member 'QList<QDeclarativeCategory *>
    QDeclarativePlace::m_categoriesToBeDeleted' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QDeclarativePlace. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDeclarativeCategory *>
    #      QDeclarativePlace::m_categoriesToBeDeleted
    address = self.uglySide.call(
        'ritual_get_17QDeclarativePlace23m_categoriesToBeDeleted',
    )
    from . import QDeclarativeCategory
    return QList[QDeclarativeCategory]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDeclarativePlace::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDeclarativePlace::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def plugin(self) -> Optional[QDeclarativeGeoServiceProvider]:
    """
    Calls Qt's 'QDeclarativeGeoServiceProvider *QDeclarativePlace::plugin()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#plugin

    Returns
    -------

    Optional[QDeclarativeGeoServiceProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativeGeoServiceProvider *QDeclarativePlace::plugin() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace6pluginEv')
    from . import QDeclarativeGeoServiceProvider
    return QDeclarativeGeoServiceProvider._cuteAt(address)

  def place(self) -> QPlace:
    """
    Calls Qt's 'QPlace QDeclarativePlace::place() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#place

    Returns
    -------

    QPlace
      A new cute QPlace around the copy Qt gave back. Python owns it.
    """
    #  QPlace QDeclarativePlace::place() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace5placeEv')
    from . import QPlace
    return QPlace._cuteOwning(address)

  def location(self) -> Optional[QDeclarativeGeoLocation]:
    """
    Calls Qt's 'QDeclarativeGeoLocation *QDeclarativePlace::location()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#location

    Returns
    -------

    Optional[QDeclarativeGeoLocation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativeGeoLocation *QDeclarativePlace::location() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace8locationEv')
    from ..QtPositioningQuick import QDeclarativeGeoLocation
    return QDeclarativeGeoLocation._cuteAt(address)

  def ratings(self) -> QPlaceRatings:
    """
    Calls Qt's 'QPlaceRatings QDeclarativePlace::ratings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#ratings

    Returns
    -------

    QPlaceRatings
      A new cute QPlaceRatings around the copy Qt gave back. Python owns it.
    """
    #  QPlaceRatings QDeclarativePlace::ratings() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace7ratingsEv')
    from . import QPlaceRatings
    return QPlaceRatings._cuteOwning(address)

  def supplier(self) -> QPlaceSupplier:
    """
    Calls Qt's 'QPlaceSupplier QDeclarativePlace::supplier() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#supplier

    Returns
    -------

    QPlaceSupplier
      A new cute QPlaceSupplier around the copy Qt gave back. Python owns it.
    """
    #  QPlaceSupplier QDeclarativePlace::supplier() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace8supplierEv')
    from . import QPlaceSupplier
    return QPlaceSupplier._cuteOwning(address)

  def icon(self) -> QPlaceIcon:
    """
    Calls Qt's 'QPlaceIcon QDeclarativePlace::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#icon

    Returns
    -------

    QPlaceIcon
      A new cute QPlaceIcon around the copy Qt gave back. Python owns it.
    """
    #  QPlaceIcon QDeclarativePlace::icon() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace4iconEv')
    from . import QPlaceIcon
    return QPlaceIcon._cuteOwning(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::name() const
    return self.uglySide.call('ritual_ZNK17QDeclarativePlace4nameEv')

  def placeId(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::placeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#placeId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::placeId() const
    return self.uglySide.call('ritual_ZNK17QDeclarativePlace7placeIdEv')

  def attribution(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::attribution() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#attribution

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::attribution() const
    return self.uglySide.call('ritual_ZNK17QDeclarativePlace11attributionEv')

  def detailsFetched(self) -> bool:
    """
    Calls Qt's 'bool QDeclarativePlace::detailsFetched() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#detailsFetched
    """
    #  bool QDeclarativePlace::detailsFetched() const
    return self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace14detailsFetchedEv',
    )

  def status(self) -> Status:
    """
    Calls Qt's 'Status QDeclarativePlace::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QDeclarativePlace::status() const
    return QDeclarativePlace.Status(self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace6statusEv',
    ))

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::errorString() const
    return self.uglySide.call('ritual_ZNK17QDeclarativePlace11errorStringEv')

  def primaryPhone(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::primaryPhone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryPhone

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::primaryPhone() const
    return self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace12primaryPhoneEv',
    )

  def primaryFax(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::primaryFax() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryFax

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::primaryFax() const
    return self.uglySide.call('ritual_ZNK17QDeclarativePlace10primaryFaxEv')

  def primaryEmail(self) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::primaryEmail() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryEmail

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::primaryEmail() const
    return self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace12primaryEmailEv',
    )

  def primaryWebsite(self) -> QUrl:
    """
    Calls Qt's 'QUrl QDeclarativePlace::primaryWebsite() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryWebsite

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QDeclarativePlace::primaryWebsite() const
    address = self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace14primaryWebsiteEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def extendedAttributes(self) -> Optional[QQmlPropertyMap]:
    """
    Calls Qt's 'QQmlPropertyMap *QDeclarativePlace::extendedAttributes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#extendedAttributes

    Returns
    -------

    Optional[QQmlPropertyMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlPropertyMap *QDeclarativePlace::extendedAttributes() const
    address = self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace18extendedAttributesEv',
    )
    from ..QtQml import QQmlPropertyMap
    return QQmlPropertyMap._cuteAt(address)

  def contactDetails(self) -> Optional[QDeclarativeContactDetails]:
    """
    Calls Qt's 'QDeclarativeContactDetails
    *QDeclarativePlace::contactDetails() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#contactDetails

    Returns
    -------

    Optional[QDeclarativeContactDetails]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativeContactDetails *QDeclarativePlace::contactDetails() const
    address = self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace14contactDetailsEv',
    )
    from . import QDeclarativeContactDetails
    return QDeclarativeContactDetails._cuteAt(address)

  def visibility(self) -> Visibility:
    """
    Calls Qt's 'Visibility QDeclarativePlace::visibility() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#visibility

    Returns
    -------

    Visibility
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Visibility(number)'
      gives.
    """
    #  Visibility QDeclarativePlace::visibility() const
    return QDeclarativePlace.Visibility(self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace10visibilityEv',
    ))

  def favorite(self) -> Optional[QDeclarativePlace]:
    """
    Calls Qt's 'QDeclarativePlace *QDeclarativePlace::favorite() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#favorite

    Returns
    -------

    Optional[QDeclarativePlace]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativePlace *QDeclarativePlace::favorite() const
    address = self.uglySide.call('ritual_ZNK17QDeclarativePlace8favoriteEv')
    return QDeclarativePlace._cuteAt(address)

  @overload(str)
  def primaryValue(self, contactType: str) -> str:
    """
    Calls Qt's 'QString QDeclarativePlace::primaryValue(const QString
    &contactType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryValue

    Parameters
    ----------

    contactType : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativePlace::primaryValue(const QString &contactType)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QDeclarativePlace12primaryValueERK7QString',
        contactType,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_categories.SET
  def _setM_categories(self, value: QList[QDeclarativeCategory]) -> None:
    """
    Writes Qt's data member 'QList<QDeclarativeCategory *>
    QDeclarativePlace::m_categories'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDeclarativeCategory
    if isinstance(value, (list, tuple)):
      value = QList[QDeclarativeCategory](value)
    if not isinstance(value, QList[QDeclarativeCategory]):
      raise TypeException('m_categories', value, QList[QDeclarativeCategory])
    #  writes the data member QList<QDeclarativeCategory *>
    #      QDeclarativePlace::m_categories
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace12m_categories', self._valueOf(value),
    )

  @m_location.SET
  def _setM_location(self, value: QDeclarativeGeoLocation) -> None:
    """
    Writes Qt's data member 'QDeclarativeGeoLocation *
    QDeclarativePlace::m_location'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioningQuick import QDeclarativeGeoLocation
    if not isinstance(value, (QDeclarativeGeoLocation, NoneType)):
      raise TypeException(
          'm_location', value, QDeclarativeGeoLocation, NoneType)
    #  writes the data member QDeclarativeGeoLocation *
    #      QDeclarativePlace::m_location
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace10m_location', self._addressOf(value),
    )

  @m_reviewModel.SET
  def _setM_reviewModel(self, value: QDeclarativePlaceReviewModel) -> None:
    """
    Writes Qt's data member 'QDeclarativePlaceReviewModel *
    QDeclarativePlace::m_reviewModel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDeclarativePlaceReviewModel
    if not isinstance(value, (QDeclarativePlaceReviewModel, NoneType)):
      raise TypeException(
          'm_reviewModel', value, QDeclarativePlaceReviewModel, NoneType)
    #  writes the data member QDeclarativePlaceReviewModel *
    #      QDeclarativePlace::m_reviewModel
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace13m_reviewModel',
        self._addressOf(value),
    )

  @m_imageModel.SET
  def _setM_imageModel(self, value: QDeclarativePlaceImageModel) -> None:
    """
    Writes Qt's data member 'QDeclarativePlaceImageModel *
    QDeclarativePlace::m_imageModel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDeclarativePlaceImageModel
    if not isinstance(value, (QDeclarativePlaceImageModel, NoneType)):
      raise TypeException(
          'm_imageModel', value, QDeclarativePlaceImageModel, NoneType)
    #  writes the data member QDeclarativePlaceImageModel *
    #      QDeclarativePlace::m_imageModel
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace12m_imageModel',
        self._addressOf(value),
    )

  @m_editorialModel.SET
  def _setM_editorialModel(
      self,
      value: QDeclarativePlaceEditorialModel,
  ) -> None:
    """
    Writes Qt's data member 'QDeclarativePlaceEditorialModel *
    QDeclarativePlace::m_editorialModel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDeclarativePlaceEditorialModel
    if not isinstance(value, (QDeclarativePlaceEditorialModel, NoneType)):
      raise TypeException(
          'm_editorialModel', value, QDeclarativePlaceEditorialModel, NoneType)
    #  writes the data member QDeclarativePlaceEditorialModel *
    #      QDeclarativePlace::m_editorialModel
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace16m_editorialModel',
        self._addressOf(value),
    )

  @m_extendedAttributes.SET
  def _setM_extendedAttributes(self, value: QQmlPropertyMap) -> None:
    """
    Writes Qt's data member 'QQmlPropertyMap *
    QDeclarativePlace::m_extendedAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlPropertyMap
    if not isinstance(value, (QQmlPropertyMap, NoneType)):
      raise TypeException(
          'm_extendedAttributes', value, QQmlPropertyMap, NoneType)
    #  writes the data member QQmlPropertyMap *
    #      QDeclarativePlace::m_extendedAttributes
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace20m_extendedAttributes',
        self._addressOf(value),
    )

  @m_contactDetails.SET
  def _setM_contactDetails(self, value: QDeclarativeContactDetails) -> None:
    """
    Writes Qt's data member 'QDeclarativeContactDetails *
    QDeclarativePlace::m_contactDetails'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QDeclarativeContactDetails
    if not isinstance(value, (QDeclarativeContactDetails, NoneType)):
      raise TypeException(
          'm_contactDetails', value, QDeclarativeContactDetails, NoneType)
    #  writes the data member QDeclarativeContactDetails *
    #      QDeclarativePlace::m_contactDetails
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace16m_contactDetails',
        self._addressOf(value),
    )

  @m_src.SET
  def _setM_src(self, value: QPlace) -> None:
    """
    Writes Qt's data member 'QPlace QDeclarativePlace::m_src'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QPlace
    if not isinstance(value, QPlace):
      raise TypeException('m_src', value, QPlace)
    #  writes the data member QPlace QDeclarativePlace::m_src
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace5m_src', self._valueOf(value),
    )

  @m_reply.SET
  def _setM_reply(self, value: QPlaceReply) -> None:
    """
    Writes Qt's data member 'QPlaceReply * QDeclarativePlace::m_reply'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlaceReply
    if not isinstance(value, (QPlaceReply, NoneType)):
      raise TypeException('m_reply', value, QPlaceReply, NoneType)
    #  writes the data member QPlaceReply * QDeclarativePlace::m_reply
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace7m_reply', self._addressOf(value),
    )

  @m_plugin.SET
  def _setM_plugin(self, value: QDeclarativeGeoServiceProvider) -> None:
    """
    Writes Qt's data member 'QDeclarativeGeoServiceProvider *
    QDeclarativePlace::m_plugin'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDeclarativeGeoServiceProvider
    if not isinstance(value, (QDeclarativeGeoServiceProvider, NoneType)):
      raise TypeException(
          'm_plugin', value, QDeclarativeGeoServiceProvider, NoneType)
    #  writes the data member QDeclarativeGeoServiceProvider *
    #      QDeclarativePlace::m_plugin
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace8m_plugin', self._addressOf(value),
    )

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDeclarativePlace::m_complete'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool QDeclarativePlace::m_complete
    self.uglySide.call('ritual_set_17QDeclarativePlace10m_complete', value)

  @m_prevPrimaryPhone.SET
  def _setM_prevPrimaryPhone(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDeclarativePlace::m_prevPrimaryPhone'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_prevPrimaryPhone', value, str)
    #  writes the data member QString QDeclarativePlace::m_prevPrimaryPhone
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace18m_prevPrimaryPhone', value,
    )

  @m_prevPrimaryEmail.SET
  def _setM_prevPrimaryEmail(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDeclarativePlace::m_prevPrimaryEmail'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_prevPrimaryEmail', value, str)
    #  writes the data member QString QDeclarativePlace::m_prevPrimaryEmail
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace18m_prevPrimaryEmail', value,
    )

  @m_prevPrimaryFax.SET
  def _setM_prevPrimaryFax(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDeclarativePlace::m_prevPrimaryFax'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_prevPrimaryFax', value, str)
    #  writes the data member QString QDeclarativePlace::m_prevPrimaryFax
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace16m_prevPrimaryFax', value,
    )

  @m_prevPrimaryWebsite.SET
  def _setM_prevPrimaryWebsite(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QDeclarativePlace::m_prevPrimaryWebsite'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_prevPrimaryWebsite', value, QUrl)
    #  writes the data member QUrl QDeclarativePlace::m_prevPrimaryWebsite
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace20m_prevPrimaryWebsite',
        self._valueOf(value),
    )

  @m_favorite.SET
  def _setM_favorite(self, value: QDeclarativePlace) -> None:
    """
    Writes Qt's data member 'QDeclarativePlace *
    QDeclarativePlace::m_favorite'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QDeclarativePlace, NoneType)):
      raise TypeException('m_favorite', value, QDeclarativePlace, NoneType)
    #  writes the data member QDeclarativePlace *
    #      QDeclarativePlace::m_favorite
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace10m_favorite', self._addressOf(value),
    )

  @m_status.SET
  def _setM_status(self, value: Status) -> None:
    """
    Writes Qt's data member 'QDeclarativePlace::Status
    QDeclarativePlace::m_status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QDeclarativePlace.Status):
      raise TypeException('m_status', value, QDeclarativePlace.Status)
    #  writes the data member Status QDeclarativePlace::m_status
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace8m_status', value.value,
    )

  @m_errorString.SET
  def _setM_errorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDeclarativePlace::m_errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_errorString', value, str)
    #  writes the data member QString QDeclarativePlace::m_errorString
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace13m_errorString', value,
    )

  @m_categoriesToBeDeleted.SET
  def _setM_categoriesToBeDeleted(
      self,
      value: QList[QDeclarativeCategory],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDeclarativeCategory *>
    QDeclarativePlace::m_categoriesToBeDeleted'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDeclarativeCategory
    if isinstance(value, (list, tuple)):
      value = QList[QDeclarativeCategory](value)
    if not isinstance(value, QList[QDeclarativeCategory]):
      raise TypeException(
          'm_categoriesToBeDeleted', value, QList[QDeclarativeCategory])
    #  writes the data member QList<QDeclarativeCategory *>
    #      QDeclarativePlace::m_categoriesToBeDeleted
    self.uglySide.call(
        'ritual_set_17QDeclarativePlace23m_categoriesToBeDeleted',
        self._valueOf(value),
    )

  @overload(QDeclarativeGeoServiceProvider)
  @overload(NoneType)
  def setPlugin(
      self,
      plugin: Optional[QDeclarativeGeoServiceProvider],
  ) -> None:
    """
    Calls Qt's 'void
    QDeclarativePlace::setPlugin(QDeclarativeGeoServiceProvider *plugin)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setPlugin

    Parameters
    ----------

    plugin : Optional[QDeclarativeGeoServiceProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativePlace::setPlugin(QDeclarativeGeoServiceProvider
    #      *plugin)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace9setPluginEP30QDeclarativeGeoServicePr'
        'ovider',
        self._addressOf(plugin),
    )

  @overload(QPlace)
  def setPlace(self, src: QPlace) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setPlace(const QPlace &src)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setPlace

    Parameters
    ----------

    src : QPlace
      Passed on as a value: Qt reads the C++ QPlace, which stays Python's
      own.
    """
    #  void QDeclarativePlace::setPlace(const QPlace &src)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace8setPlaceERK6QPlace',
        self._valueOf(src),
    )

  @overload(QDeclarativeGeoLocation)
  @overload(NoneType)
  def setLocation(self, location: Optional[QDeclarativeGeoLocation]) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setLocation(QDeclarativeGeoLocation
    *location)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setLocation

    Parameters
    ----------

    location : Optional[QDeclarativeGeoLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativePlace::setLocation(QDeclarativeGeoLocation *location)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace11setLocationEP23QDeclarativeGeoLocati'
        'on',
        self._addressOf(location),
    )

  @overload(QPlaceRatings)
  def setRatings(self, ratings: QPlaceRatings) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setRatings(const QPlaceRatings
    &ratings)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setRatings

    Parameters
    ----------

    ratings : QPlaceRatings
      Passed on as a value: Qt reads the C++ QPlaceRatings, which stays
      Python's own.
    """
    #  void QDeclarativePlace::setRatings(const QPlaceRatings &ratings)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace10setRatingsERK13QPlaceRatings',
        self._valueOf(ratings),
    )

  @overload(QPlaceSupplier)
  def setSupplier(self, supplier: QPlaceSupplier) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setSupplier(const QPlaceSupplier
    &supplier)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setSupplier

    Parameters
    ----------

    supplier : QPlaceSupplier
      Passed on as a value: Qt reads the C++ QPlaceSupplier, which stays
      Python's own.
    """
    #  void QDeclarativePlace::setSupplier(const QPlaceSupplier &supplier)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace11setSupplierERK14QPlaceSupplier',
        self._valueOf(supplier),
    )

  @overload(QPlaceIcon)
  def setIcon(self, icon: QPlaceIcon) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setIcon(const QPlaceIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setIcon

    Parameters
    ----------

    icon : QPlaceIcon
      Passed on as a value: Qt reads the C++ QPlaceIcon, which stays Python's
      own.
    """
    #  void QDeclarativePlace::setIcon(const QPlaceIcon &icon)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace7setIconERK10QPlaceIcon',
        self._valueOf(icon),
    )

  @overload(str)
  def setName(self, name: str) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setName(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativePlace::setName(const QString &name)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace7setNameERK7QString', name,
    )

  @overload(str)
  def setPlaceId(self, placeId: str) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setPlaceId(const QString &placeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setPlaceId

    Parameters
    ----------

    placeId : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativePlace::setPlaceId(const QString &placeId)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace10setPlaceIdERK7QString', placeId,
    )

  @overload(str)
  def setAttribution(self, attribution: str) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setAttribution(const QString
    &attribution)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#setAttribution

    Parameters
    ----------

    attribution : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDeclarativePlace::setAttribution(const QString &attribution)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace14setAttributionERK7QString',
        attribution,
    )

  @overload(Status)
  @overload(Status, str)
  def setStatus(self, status: Status, errorString: str = '') -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setStatus(Status status, const
    QString &errorString)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setStatus

    Parameters
    ----------

    status : Status
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QDeclarativePlace::setStatus(Status status, const QString
    #      &errorString)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace9setStatusENS_6StatusERK7QString',
        status.value, errorString,
    )

  @overload(Visibility)
  def setVisibility(self, visibility: Visibility) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setVisibility(Visibility
    visibility)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#setVisibility

    Parameters
    ----------

    visibility : Visibility
      Passed on as its number.
    """
    #  void QDeclarativePlace::setVisibility(Visibility visibility)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace13setVisibilityENS_10VisibilityE',
        visibility.value,
    )

  @overload(THIS)
  @overload(NoneType)
  def setFavorite(self, favorite: Optional[QDeclarativePlace]) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::setFavorite(QDeclarativePlace
    *favorite)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#setFavorite

    Parameters
    ----------

    favorite : Optional[QDeclarativePlace]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativePlace::setFavorite(QDeclarativePlace *favorite)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace11setFavoriteEPS_',
        self._addressOf(favorite),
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
    'QDeclarativePlace::QDeclarativePlace(QObject *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#QDeclarativePlace

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDeclarativePlace::QDeclarativePlace(QObject *parent)
    self._noteCreation(QDeclarativePlace, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN17QDeclarativePlaceC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QPlace, QDeclarativeGeoServiceProvider)
  @overload(QPlace, NoneType)
  @overload(QPlace, QDeclarativeGeoServiceProvider, QObject)
  @overload(QPlace, QDeclarativeGeoServiceProvider, NoneType)
  @overload(QPlace, NoneType, QObject)
  @overload(QPlace, NoneType, NoneType)
  def __init__(
      self,
      src: QPlace,
      plugin: Optional[QDeclarativeGeoServiceProvider],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDeclarativePlace::QDeclarativePlace(const QPlace &src,
    QDeclarativeGeoServiceProvider *plugin, QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#QDeclarativePlace

    Parameters
    ----------

    src : QPlace
      Passed on as a value: Qt reads the C++ QPlace, which stays Python's
      own.

    plugin : Optional[QDeclarativeGeoServiceProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDeclarativePlace::QDeclarativePlace(const QPlace &src,
    #      QDeclarativeGeoServiceProvider *plugin, QObject *parent)
    self._noteCreation(QDeclarativePlace, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN17QDeclarativePlaceC1ERK6QPlaceP30QDeclarativeGeoServiceP'
        'roviderP7QObject',
        self._valueOf(src), self._addressOf(plugin), self._addressOf(parent,
        'QObject'),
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

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::classBegin()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#classBegin
    """
    #  void QDeclarativePlace::classBegin()
    ritual = 'ritual_ZN17QDeclarativePlace10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QDeclarativePlace10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#componentComplete
    """
    #  void QDeclarativePlace::componentComplete()
    ritual = 'ritual_ZN17QDeclarativePlace17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QDeclarativePlace17componentCompleteEv'
    self.uglySide.call(ritual)

  def reviewModel(self) -> Optional[QDeclarativePlaceReviewModel]:
    """
    Calls Qt's 'QDeclarativePlaceReviewModel
    *QDeclarativePlace::reviewModel()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#reviewModel

    Returns
    -------

    Optional[QDeclarativePlaceReviewModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativePlaceReviewModel *QDeclarativePlace::reviewModel()
    address = self.uglySide.call(
        'ritual_ZN17QDeclarativePlace11reviewModelEv',
    )
    from . import QDeclarativePlaceReviewModel
    return QDeclarativePlaceReviewModel._cuteAt(address)

  def imageModel(self) -> Optional[QDeclarativePlaceImageModel]:
    """
    Calls Qt's 'QDeclarativePlaceImageModel
    *QDeclarativePlace::imageModel()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#imageModel

    Returns
    -------

    Optional[QDeclarativePlaceImageModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativePlaceImageModel *QDeclarativePlace::imageModel()
    address = self.uglySide.call(
        'ritual_ZN17QDeclarativePlace10imageModelEv',
    )
    from . import QDeclarativePlaceImageModel
    return QDeclarativePlaceImageModel._cuteAt(address)

  def editorialModel(self) -> Optional[QDeclarativePlaceEditorialModel]:
    """
    Calls Qt's 'QDeclarativePlaceEditorialModel
    *QDeclarativePlace::editorialModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#editorialModel

    Returns
    -------

    Optional[QDeclarativePlaceEditorialModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativePlaceEditorialModel *QDeclarativePlace::editorialModel()
    address = self.uglySide.call(
        'ritual_ZN17QDeclarativePlace14editorialModelEv',
    )
    from . import QDeclarativePlaceEditorialModel
    return QDeclarativePlaceEditorialModel._cuteAt(address)

  def getDetails(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::getDetails()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#getDetails
    """
    #  void QDeclarativePlace::getDetails()
    self.uglySide.call('ritual_ZN17QDeclarativePlace10getDetailsEv')

  def save(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::save()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#save
    """
    #  void QDeclarativePlace::save()
    self.uglySide.call('ritual_ZN17QDeclarativePlace4saveEv')

  def remove(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::remove()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#remove
    """
    #  void QDeclarativePlace::remove()
    self.uglySide.call('ritual_ZN17QDeclarativePlace6removeEv')

  @overload(THIS)
  @overload(NoneType)
  def copyFrom(self, original: Optional[QDeclarativePlace]) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::copyFrom(QDeclarativePlace
    *original)'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#copyFrom

    Parameters
    ----------

    original : Optional[QDeclarativePlace]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativePlace::copyFrom(QDeclarativePlace *original)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace8copyFromEPS_',
        self._addressOf(original),
    )

  @overload(QDeclarativeGeoServiceProvider)
  @overload(NoneType)
  def initializeFavorite(
      self,
      plugin: Optional[QDeclarativeGeoServiceProvider],
  ) -> None:
    """
    Calls Qt's 'void
    QDeclarativePlace::initializeFavorite(QDeclarativeGeoServiceProvider
    *plugin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#initializeFavorite

    Parameters
    ----------

    plugin : Optional[QDeclarativeGeoServiceProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativePlace::initializeFavorite(
    #      QDeclarativeGeoServiceProvider *plugin)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace18initializeFavoriteEP30QDeclarativeGe'
        'oServiceProvider',
        self._addressOf(plugin),
    )

  def pluginChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::pluginChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#pluginChanged
    """
    #  void QDeclarativePlace::pluginChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace13pluginChangedEv')

  def categoriesChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::categoriesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#categoriesChanged
    """
    #  void QDeclarativePlace::categoriesChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace17categoriesChangedEv')

  def locationChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::locationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#locationChanged
    """
    #  void QDeclarativePlace::locationChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace15locationChangedEv')

  def ratingsChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::ratingsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#ratingsChanged
    """
    #  void QDeclarativePlace::ratingsChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace14ratingsChangedEv')

  def supplierChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::supplierChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#supplierChanged
    """
    #  void QDeclarativePlace::supplierChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace15supplierChangedEv')

  def iconChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::iconChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#iconChanged
    """
    #  void QDeclarativePlace::iconChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace11iconChangedEv')

  def nameChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::nameChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#nameChanged
    """
    #  void QDeclarativePlace::nameChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace11nameChangedEv')

  def placeIdChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::placeIdChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#placeIdChanged
    """
    #  void QDeclarativePlace::placeIdChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace14placeIdChangedEv')

  def attributionChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::attributionChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#attributionChanged
    """
    #  void QDeclarativePlace::attributionChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace18attributionChangedEv')

  def detailsFetchedChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::detailsFetchedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#detailsFetchedChanged
    """
    #  void QDeclarativePlace::detailsFetchedChanged()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace21detailsFetchedChangedEv',
    )

  def reviewModelChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::reviewModelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#reviewModelChanged
    """
    #  void QDeclarativePlace::reviewModelChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace18reviewModelChangedEv')

  def imageModelChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::imageModelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#imageModelChanged
    """
    #  void QDeclarativePlace::imageModelChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace17imageModelChangedEv')

  def editorialModelChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::editorialModelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#editorialModelChanged
    """
    #  void QDeclarativePlace::editorialModelChanged()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace21editorialModelChangedEv',
    )

  def primaryPhoneChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::primaryPhoneChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryPhoneChanged
    """
    #  void QDeclarativePlace::primaryPhoneChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace19primaryPhoneChangedEv')

  def primaryFaxChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::primaryFaxChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryFaxChanged
    """
    #  void QDeclarativePlace::primaryFaxChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace17primaryFaxChangedEv')

  def primaryEmailChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::primaryEmailChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryEmailChanged
    """
    #  void QDeclarativePlace::primaryEmailChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace19primaryEmailChangedEv')

  def primaryWebsiteChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::primaryWebsiteChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primaryWebsiteChanged
    """
    #  void QDeclarativePlace::primaryWebsiteChanged()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace21primaryWebsiteChangedEv',
    )

  def extendedAttributesChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::extendedAttributesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#extendedAttributesChanged
    """
    #  void QDeclarativePlace::extendedAttributesChanged()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace25extendedAttributesChangedEv',
    )

  def contactDetailsChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::contactDetailsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#contactDetailsChanged
    """
    #  void QDeclarativePlace::contactDetailsChanged()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace21contactDetailsChangedEv',
    )

  def statusChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::statusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#statusChanged
    """
    #  void QDeclarativePlace::statusChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace13statusChangedEv')

  def visibilityChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::visibilityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#visibilityChanged
    """
    #  void QDeclarativePlace::visibilityChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace17visibilityChangedEv')

  def favoriteChanged(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::favoriteChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#favoriteChanged
    """
    #  void QDeclarativePlace::favoriteChanged()
    self.uglySide.call('ritual_ZN17QDeclarativePlace15favoriteChangedEv')

  def finished(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::finished()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#finished
    """
    #  void QDeclarativePlace::finished()
    self.uglySide.call('ritual_ZN17QDeclarativePlace8finishedEv')

  @overload(str, QVariant)
  def contactsModified(self, key: str, a1: QVariant) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::contactsModified(const QString &a0,
    const QVariant &a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#contactsModified

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    a1 : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDeclarativePlace::contactsModified(const QString &a0, const
    #      QVariant &a1)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace16contactsModifiedERK7QStringRK8QVaria'
        'nt',
        key, self._valueOf(a1),
    )

  def pluginReady(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::pluginReady()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#pluginReady
    """
    #  void QDeclarativePlace::pluginReady()
    self.uglySide.call('ritual_ZN17QDeclarativePlace11pluginReadyEv')

  def cleanupDeletedCategories(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::cleanupDeletedCategories()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#cleanupDeletedCategories
    """
    #  void QDeclarativePlace::cleanupDeletedCategories()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace24cleanupDeletedCategoriesEv',
    )

  def synchronizeCategories(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::synchronizeCategories()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#synchronizeCategories
    """
    #  void QDeclarativePlace::synchronizeCategories()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace21synchronizeCategoriesEv',
    )

  def pullExtendedAttributes(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::pullExtendedAttributes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#pullExtendedAttributes
    """
    #  void QDeclarativePlace::pullExtendedAttributes()
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace22pullExtendedAttributesEv',
    )

  def synchronizeContacts(self) -> None:
    """
    Calls Qt's 'void QDeclarativePlace::synchronizeContacts()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#synchronizeContacts
    """
    #  void QDeclarativePlace::synchronizeContacts()
    self.uglySide.call('ritual_ZN17QDeclarativePlace19synchronizeContactsEv')

  @overload()
  @overload(str)
  def primarySignalsEmission(self, type: str = '') -> None:
    """
    Calls Qt's 'void QDeclarativePlace::primarySignalsEmission(const QString
    &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativeplace.html#primarySignalsEmission

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QDeclarativePlace::primarySignalsEmission(const QString &type)
    self.uglySide.call(
        'ritual_ZN17QDeclarativePlace22primarySignalsEmissionERK7QString',
        type,
    )

  def manager(self) -> Optional[QPlaceManager]:
    """
    Calls Qt's 'QPlaceManager *QDeclarativePlace::manager()'.

    Qt's own words: https://doc.qt.io/qt-6/qdeclarativeplace.html#manager

    Returns
    -------

    Optional[QPlaceManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlaceManager *QDeclarativePlace::manager()
    address = self.uglySide.call('ritual_ZN17QDeclarativePlace7managerEv')
    from . import QPlaceManager
    return QPlaceManager._cuteAt(address)

  @staticmethod
  def categories(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QDeclarativeCategory>
    QDeclarativePlace::categories()': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QDeclarativePlace.categories' has no cute function yet. Qt's "
        "'QQmlListProperty<QDeclarativeCategory> "
        "QDeclarativePlace::categories()': gives a type Python has no way "
        "to take yet.")


#  Qt's 'QList<QDeclarativePlace *>': the list of QDeclarativePlace, which
#  'QList[QDeclarativePlace]' gives. It is made here, so that there is one as
#  soon as there can be a QDeclarativePlace.
QList.createSpecialization(
    QDeclarativePlace, 'address',
    make='ritual_list_make_QDeclarativePlace_ptr',
    add='ritual_list_add_QDeclarativePlace_ptr',
    size='ritual_list_size_QDeclarativePlace_ptr',
    at='ritual_list_at_QDeclarativePlace_ptr',
    drop='ritual_list_drop_QDeclarativePlace_ptr',
)
