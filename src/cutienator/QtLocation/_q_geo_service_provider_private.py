"""
QGeoServiceProviderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeoserviceprovider_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoServiceProviderPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QMap
from . import QGeoServiceProvider

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoServiceProviderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoServiceProviderPrivate: a plain Python object
  standing in front of one C++ QGeoServiceProviderPrivate.

  What exists
  -----------

  Every function of Qt's QGeoServiceProviderPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'unload'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoServiceProviderPrivate that Python can read are attributes, 21 in all:
  'factory', 'metaData', 'parameterMap', 'cleanedParameterMap',
  'experimental', 'qmlEngine', 'geocodeError', 'routingError',
  'mappingError', 'placeError', 'navigationError', 'geocodeErrorString',
  'routingErrorString', 'mappingErrorString', 'placeErrorString',
  'navigationErrorString', 'error', 'errorString', 'providerName', 'locale',
  'localeSet'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoServiceProviderPrivate::~QGeoServiceProviderPrivate()': the
    destructor: Python never removes a C++ QGeoServiceProviderPrivate.

  What has no ritual
  ------------------

  7 of the 10 functions Qt declares: 3 leans on 'QGeoServiceProviderPrivate;
  2 a template; 2 Qt's library has no name for it, and its code in Qt's
  source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QGeoServiceProviderPrivate is created at the first use, not by
    'QGeoServiceProviderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoServiceProviderPrivate.
  - Each name of Qt's QGeoServiceProviderPrivate that has no cute function
    yet, 'features', 'filterParameterMap', 'loadMeta', 'loadPlugin',
    'loadPluginMetadata', 'manager', 'plugins', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoServiceProviderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoServiceProviderPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  factory = Field()
  metaData = Field()
  parameterMap = Field()
  cleanedParameterMap = Field()
  experimental = Field()
  qmlEngine = Field()
  geocodeError = Field()
  routingError = Field()
  mappingError = Field()
  placeError = Field()
  navigationError = Field()
  geocodeErrorString = Field()
  routingErrorString = Field()
  mappingErrorString = Field()
  placeErrorString = Field()
  navigationErrorString = Field()
  error = Field()
  errorString = Field()
  providerName = Field()
  locale = Field()
  localeSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @factory.GET
  def _getFactory(self) -> Optional[QGeoServiceProviderFactory]:
    """
    Reads Qt's data member 'QGeoServiceProviderFactory *
    QGeoServiceProviderPrivate::factory'.
    """
    #  reads the data member QGeoServiceProviderFactory *
    #      QGeoServiceProviderPrivate::factory
    address = self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate7factory',
    )
    from . import QGeoServiceProviderFactory
    return QGeoServiceProviderFactory._cuteAt(address)

  @metaData.GET
  def _getMetaData(self) -> QCborMap:
    """
    Reads Qt's data member 'QCborMap QGeoServiceProviderPrivate::metaData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoServiceProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QCborMap QGeoServiceProviderPrivate::metaData
    address = self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate8metaData',
    )
    from ..QtCore import QCborMap
    return QCborMap._cuteInside(address, self)

  @parameterMap.GET
  def _getParameterMap(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QGeoServiceProviderPrivate::parameterMap' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoServiceProviderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QGeoServiceProviderPrivate::parameterMap
    address = self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate12parameterMap',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @cleanedParameterMap.GET
  def _getCleanedParameterMap(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QGeoServiceProviderPrivate::cleanedParameterMap' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoServiceProviderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QGeoServiceProviderPrivate::cleanedParameterMap
    address = self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate19cleanedParameterMap',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @experimental.GET
  def _getExperimental(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoServiceProviderPrivate::experimental'.
    """
    #  reads the data member bool QGeoServiceProviderPrivate::experimental
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate12experimental',
    )

  @qmlEngine.GET
  def _getQmlEngine(self) -> Optional[QQmlEngine]:
    """
    Reads Qt's data member 'QQmlEngine *
    QGeoServiceProviderPrivate::qmlEngine'.
    """
    #  reads the data member QQmlEngine *
    #      QGeoServiceProviderPrivate::qmlEngine
    address = self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate9qmlEngine',
    )
    from ..QtQml import QQmlEngine
    return QQmlEngine._cuteAt(address)

  @geocodeError.GET
  def _getGeocodeError(self) -> QGeoServiceProvider.Error:
    """
    Reads Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::geocodeError'.
    """
    #  reads the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::geocodeError
    return QGeoServiceProvider.Error(self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate12geocodeError',
    ))

  @routingError.GET
  def _getRoutingError(self) -> QGeoServiceProvider.Error:
    """
    Reads Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::routingError'.
    """
    #  reads the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::routingError
    return QGeoServiceProvider.Error(self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate12routingError',
    ))

  @mappingError.GET
  def _getMappingError(self) -> QGeoServiceProvider.Error:
    """
    Reads Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::mappingError'.
    """
    #  reads the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::mappingError
    return QGeoServiceProvider.Error(self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate12mappingError',
    ))

  @placeError.GET
  def _getPlaceError(self) -> QGeoServiceProvider.Error:
    """
    Reads Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::placeError'.
    """
    #  reads the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::placeError
    return QGeoServiceProvider.Error(self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate10placeError',
    ))

  @navigationError.GET
  def _getNavigationError(self) -> QGeoServiceProvider.Error:
    """
    Reads Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::navigationError'.
    """
    #  reads the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::navigationError
    return QGeoServiceProvider.Error(self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate15navigationError',
    ))

  @geocodeErrorString.GET
  def _getGeocodeErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoServiceProviderPrivate::geocodeErrorString'.
    """
    #  reads the data member QString
    #      QGeoServiceProviderPrivate::geocodeErrorString
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate18geocodeErrorString',
    )

  @routingErrorString.GET
  def _getRoutingErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoServiceProviderPrivate::routingErrorString'.
    """
    #  reads the data member QString
    #      QGeoServiceProviderPrivate::routingErrorString
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate18routingErrorString',
    )

  @mappingErrorString.GET
  def _getMappingErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoServiceProviderPrivate::mappingErrorString'.
    """
    #  reads the data member QString
    #      QGeoServiceProviderPrivate::mappingErrorString
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate18mappingErrorString',
    )

  @placeErrorString.GET
  def _getPlaceErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoServiceProviderPrivate::placeErrorString'.
    """
    #  reads the data member QString
    #      QGeoServiceProviderPrivate::placeErrorString
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate16placeErrorString',
    )

  @navigationErrorString.GET
  def _getNavigationErrorString(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoServiceProviderPrivate::navigationErrorString'.
    """
    #  reads the data member QString
    #      QGeoServiceProviderPrivate::navigationErrorString
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate21navigationErrorString',
    )

  @error.GET
  def _getError(self) -> QGeoServiceProvider.Error:
    """
    Reads Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::error'.
    """
    #  reads the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::error
    return QGeoServiceProvider.Error(self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QGeoServiceProviderPrivate::errorString'.
    """
    #  reads the data member QString QGeoServiceProviderPrivate::errorString
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate11errorString',
    )

  @providerName.GET
  def _getProviderName(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoServiceProviderPrivate::providerName'.
    """
    #  reads the data member QString QGeoServiceProviderPrivate::providerName
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate12providerName',
    )

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QGeoServiceProviderPrivate::locale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoServiceProviderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QLocale QGeoServiceProviderPrivate::locale
    address = self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate6locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @localeSet.GET
  def _getLocaleSet(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoServiceProviderPrivate::localeSet'.
    """
    #  reads the data member bool QGeoServiceProviderPrivate::localeSet
    return self.uglySide.call(
        'ritual_get_26QGeoServiceProviderPrivate9localeSet',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @factory.SET
  def _setFactory(self, value: QGeoServiceProviderFactory) -> None:
    """
    Writes Qt's data member 'QGeoServiceProviderFactory *
    QGeoServiceProviderPrivate::factory'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGeoServiceProviderFactory
    if not isinstance(value, (QGeoServiceProviderFactory, NoneType)):
      raise TypeException(
          'factory', value, QGeoServiceProviderFactory, NoneType)
    #  writes the data member QGeoServiceProviderFactory *
    #      QGeoServiceProviderPrivate::factory
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate7factory',
        self._addressOf(value),
    )

  @metaData.SET
  def _setMetaData(self, value: QCborMap) -> None:
    """
    Writes Qt's data member 'QCborMap QGeoServiceProviderPrivate::metaData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QCborMap
    if not isinstance(value, QCborMap):
      raise TypeException('metaData', value, QCborMap)
    #  writes the data member QCborMap QGeoServiceProviderPrivate::metaData
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate8metaData',
        self._valueOf(value),
    )

  @parameterMap.SET
  def _setParameterMap(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QGeoServiceProviderPrivate::parameterMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('parameterMap', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QGeoServiceProviderPrivate::parameterMap
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate12parameterMap',
        self._valueOf(value),
    )

  @cleanedParameterMap.SET
  def _setCleanedParameterMap(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QGeoServiceProviderPrivate::cleanedParameterMap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('cleanedParameterMap', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QGeoServiceProviderPrivate::cleanedParameterMap
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate19cleanedParameterMap',
        self._valueOf(value),
    )

  @experimental.SET
  def _setExperimental(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoServiceProviderPrivate::experimental'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('experimental', value, bool)
    #  writes the data member bool QGeoServiceProviderPrivate::experimental
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate12experimental', value,
    )

  @qmlEngine.SET
  def _setQmlEngine(self, value: QQmlEngine) -> None:
    """
    Writes Qt's data member 'QQmlEngine *
    QGeoServiceProviderPrivate::qmlEngine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlEngine
    if not isinstance(value, (QQmlEngine, NoneType)):
      raise TypeException('qmlEngine', value, QQmlEngine, NoneType)
    #  writes the data member QQmlEngine *
    #      QGeoServiceProviderPrivate::qmlEngine
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate9qmlEngine',
        self._addressOf(value),
    )

  @geocodeError.SET
  def _setGeocodeError(self, value: QGeoServiceProvider.Error) -> None:
    """
    Writes Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::geocodeError'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoServiceProvider.Error):
      raise TypeException('geocodeError', value, QGeoServiceProvider.Error)
    #  writes the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::geocodeError
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate12geocodeError', value.value,
    )

  @routingError.SET
  def _setRoutingError(self, value: QGeoServiceProvider.Error) -> None:
    """
    Writes Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::routingError'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoServiceProvider.Error):
      raise TypeException('routingError', value, QGeoServiceProvider.Error)
    #  writes the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::routingError
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate12routingError', value.value,
    )

  @mappingError.SET
  def _setMappingError(self, value: QGeoServiceProvider.Error) -> None:
    """
    Writes Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::mappingError'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoServiceProvider.Error):
      raise TypeException('mappingError', value, QGeoServiceProvider.Error)
    #  writes the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::mappingError
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate12mappingError', value.value,
    )

  @placeError.SET
  def _setPlaceError(self, value: QGeoServiceProvider.Error) -> None:
    """
    Writes Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::placeError'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoServiceProvider.Error):
      raise TypeException('placeError', value, QGeoServiceProvider.Error)
    #  writes the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::placeError
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate10placeError', value.value,
    )

  @navigationError.SET
  def _setNavigationError(self, value: QGeoServiceProvider.Error) -> None:
    """
    Writes Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::navigationError'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoServiceProvider.Error):
      raise TypeException(
          'navigationError', value, QGeoServiceProvider.Error)
    #  writes the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::navigationError
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate15navigationError',
        value.value,
    )

  @geocodeErrorString.SET
  def _setGeocodeErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::geocodeErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('geocodeErrorString', value, str)
    #  writes the data member QString
    #      QGeoServiceProviderPrivate::geocodeErrorString
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate18geocodeErrorString', value,
    )

  @routingErrorString.SET
  def _setRoutingErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::routingErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('routingErrorString', value, str)
    #  writes the data member QString
    #      QGeoServiceProviderPrivate::routingErrorString
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate18routingErrorString', value,
    )

  @mappingErrorString.SET
  def _setMappingErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::mappingErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('mappingErrorString', value, str)
    #  writes the data member QString
    #      QGeoServiceProviderPrivate::mappingErrorString
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate18mappingErrorString', value,
    )

  @placeErrorString.SET
  def _setPlaceErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::placeErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeErrorString', value, str)
    #  writes the data member QString
    #      QGeoServiceProviderPrivate::placeErrorString
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate16placeErrorString', value,
    )

  @navigationErrorString.SET
  def _setNavigationErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::navigationErrorString'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('navigationErrorString', value, str)
    #  writes the data member QString
    #      QGeoServiceProviderPrivate::navigationErrorString
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate21navigationErrorString',
        value,
    )

  @error.SET
  def _setError(self, value: QGeoServiceProvider.Error) -> None:
    """
    Writes Qt's data member 'QGeoServiceProvider::Error
    QGeoServiceProviderPrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoServiceProvider.Error):
      raise TypeException('error', value, QGeoServiceProvider.Error)
    #  writes the data member QGeoServiceProvider::Error
    #      QGeoServiceProviderPrivate::error
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::errorString'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QGeoServiceProviderPrivate::errorString
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate11errorString', value,
    )

  @providerName.SET
  def _setProviderName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoServiceProviderPrivate::providerName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('providerName', value, str)
    #  writes the data member QString
    #      QGeoServiceProviderPrivate::providerName
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate12providerName', value,
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QGeoServiceProviderPrivate::locale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QGeoServiceProviderPrivate::locale
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate6locale',
        self._valueOf(value),
    )

  @localeSet.SET
  def _setLocaleSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoServiceProviderPrivate::localeSet'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('localeSet', value, bool)
    #  writes the data member bool QGeoServiceProviderPrivate::localeSet
    self.uglySide.call(
        'ritual_set_26QGeoServiceProviderPrivate9localeSet', value,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoServiceProviderPrivate::QGeoServiceProviderPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderprivate.html
    """
    #  QGeoServiceProviderPrivate::QGeoServiceProviderPrivate()
    self._noteCreation(QGeoServiceProviderPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QGeoServiceProviderPrivateC1Ev',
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

  def unload(self) -> None:
    """
    Calls Qt's 'void QGeoServiceProviderPrivate::unload()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoserviceproviderprivate.html#unload
    """
    #  void QGeoServiceProviderPrivate::unload()
    self.uglySide.call('ritual_ZN26QGeoServiceProviderPrivate6unloadEv')

  @staticmethod
  def features(*__, **_) -> Never:
    """
    Qt's 'QGeoServiceProviderPrivate::features': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.features' has no cute function yet. "
        "Qt's 'QGeoServiceProviderPrivate::features': a template: a pattern "
        "and no single function.")

  @staticmethod
  def filterParameterMap(*__, **_) -> Never:
    """
    Qt's 'void QGeoServiceProviderPrivate::filterParameterMap()': leans on
    'QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,
    QCborMap>&)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.filterParameterMap' has no cute "
        "function yet. Qt's 'void "
        "QGeoServiceProviderPrivate::filterParameterMap()': leans on "
        "'QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,"
        " QCborMap>&)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def loadMeta(*__, **_) -> Never:
    """
    Qt's 'void QGeoServiceProviderPrivate::loadMeta()': leans on
    'QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,
    QCborMap>&)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.loadMeta' has no cute function yet. "
        "Qt's 'void QGeoServiceProviderPrivate::loadMeta()': leans on "
        "'QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,"
        " QCborMap>&)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def loadPlugin(*__, **_) -> Never:
    """
    Qt's 'void QGeoServiceProviderPrivate::loadPlugin(const QVariantMap
    &parameters)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'loader'.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.loadPlugin' has no cute function yet. "
        "Qt's 'void QGeoServiceProviderPrivate::loadPlugin(const "
        "QVariantMap &parameters)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'loader'.")

  @staticmethod
  def loadPluginMetadata(*__, **_) -> Never:
    """
    Qt's 'void
    QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,
    QCborMap> &list)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'loader'.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.loadPluginMetadata' has no cute "
        "function yet. Qt's 'void "
        "QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString, "
        "QCborMap> &list)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'loader'.")

  @staticmethod
  def manager(*__, **_) -> Never:
    """
    Qt's 'QGeoServiceProviderPrivate::manager': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.manager' has no cute function yet. "
        "Qt's 'QGeoServiceProviderPrivate::manager': a template: a pattern "
        "and no single function.")

  @staticmethod
  def plugins(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, QCborMap>
    QGeoServiceProviderPrivate::plugins(bool reload)': leans on
    'QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,
    QCborMap>&)', which Qt's source does not mark for use from outside Qt and
    has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGeoServiceProviderPrivate.plugins' has no cute function yet. "
        "Qt's 'QMultiHash<QString, QCborMap> "
        "QGeoServiceProviderPrivate::plugins(bool reload)': leans on "
        "'QGeoServiceProviderPrivate::loadPluginMetadata(QMultiHash<QString,"
        " QCborMap>&)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
