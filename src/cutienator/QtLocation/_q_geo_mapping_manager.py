"""
QGeoMappingManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGeoMappingManager in
#  'QtLocation/private/qgeomappingmanager_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QList, QLocale
  from . import QGeoMap, QGeoMapType
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QLocale = WAIT['QLocale']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoMappingManager(QObject):
  """
  The cute side of Qt's QGeoMappingManager: the maps a map service offers.
  'QGeoServiceProvider.mappingManager()' gives it. It lists the types of map
  the plugin of the service has, and makes a map:

    provider = QGeoServiceProvider('itemsoverlay')
    manager = provider.mappingManager()
    for mapType in manager.supportedMapTypes():
      print(mapType.name())
    geoMap = manager.createMap(None)

  It is built on the cute 'QObject', as Qt's QGeoMappingManager is built on
  Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by its
  public 'QGeoServiceProvider.mappingManager()'.

  What exists
  -----------

  Every function Qt's QGeoMappingManager offers a program, 9 names in all:
  'managerName', 'managerVersion', 'createMap', 'supportedMapTypes',
  'isInitialized', 'setLocale', 'locale' and the signals 'initialized' and
  'supportedMapTypesChanged'.

  What to expect
  --------------

  - Qt removes it together with its QGeoServiceProvider, and also as
    'setParameters' or 'setAllowExperimental' of that is called: hold the
    QGeoServiceProvider, and ask it again after those. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++. A program does not remove it: 'deleteLater'
    raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMappingManager'
  #  The signals Qt declares in QGeoMappingManager, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('initialized', 'supportedMapTypesChanged')

  #  A program may use a QGeoMappingManager and may not make one: a
  #  QGeoServiceProvider alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'its QGeoServiceProvider'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def managerName(self) -> str:
    """
    Calls Qt's 'QString QGeoMappingManager::managerName() const': the name of
    the plugin, as 'itemsoverlay'.
    """
    #  QString QGeoMappingManager::managerName() const
    return self.uglySide.call('ritual_cute_geo_mapping_manager_manager_name')

  def managerVersion(self) -> int:
    """
    Calls Qt's 'int QGeoMappingManager::managerVersion() const': the version
    of the plugin.
    """
    #  int QGeoMappingManager::managerVersion() const
    return self.uglySide.call(
        'ritual_cute_geo_mapping_manager_manager_version')

  def supportedMapTypes(self) -> QList[QGeoMapType]:
    """
    Calls Qt's 'QList<QGeoMapType> QGeoMappingManager::supportedMapTypes()
    const': the types of map the plugin offers.

    Returns
    -------

    QList[QGeoMapType]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoMapType> QGeoMappingManager::supportedMapTypes() const
    address = self.uglySide.call(
        'ritual_cute_geo_mapping_manager_supported_map_types')
    from ..QtCore import QList
    from . import QGeoMapType
    return QList[QGeoMapType]._cuteOwning(address)

  def isInitialized(self) -> bool:
    """
    Calls Qt's 'bool QGeoMappingManager::isInitialized() const': whether the
    plugin knows its types of map yet. One that asks a server for them does
    not at once, and the signal 'initialized' tells when it does.
    """
    #  bool QGeoMappingManager::isInitialized() const
    return self.uglySide.call(
        'ritual_cute_geo_mapping_manager_is_initialized')

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QGeoMappingManager::locale() const': the language of
    the words on the map, a copy.
    """
    #  QLocale QGeoMappingManager::locale() const
    address = self.uglySide.call('ritual_cute_geo_mapping_manager_locale')
    from ..QtCore import QLocale
    return QLocale._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QLocale)
  def setLocale(self, locale: QLocale) -> None:
    """
    Calls Qt's 'void QGeoMappingManager::setLocale(const QLocale &locale)':
    the language of the words on the map, where the plugin has them in more
    than one.

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt keeps a copy of the C++ object, which stays
      Python's own.
    """
    #  void QGeoMappingManager::setLocale(const QLocale &locale)
    self.uglySide.call(
        'ritual_cute_geo_mapping_manager_set_locale',
        self._valueOf(locale),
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

  @overload(QObject)
  @overload(NoneType)
  def createMap(self, parent: Optional[QObject]) -> Optional[QGeoMap]:
    """
    Calls Qt's 'QGeoMap *QGeoMappingManager::createMap(QObject *parent)': a
    new map of this plugin.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. Qt 6.12.0 takes no notice
      of it: the plugin alone says what the parent of the map is.

    Returns
    -------

    Optional[QGeoMap]
      The cute object standing for the new map. It goes with the plugin where
      that is its parent, as with 'itemsoverlay'; a map that came without a
      parent is Python's own, and is removed when the program lets go of it.
    """
    #  QGeoMap *QGeoMappingManager::createMap(QObject *parent)
    address = self.uglySide.call(
        'ritual_cute_geo_mapping_manager_create_map',
        self._lentAddressOf(parent),
    )
    from . import QGeoMap
    return QGeoMap._cuteOf(address, self)

  def initialized(self) -> None:
    """
    Calls Qt's 'void QGeoMappingManager::initialized()': the signal sent once
    the plugin knows its types of map. A plugin that knows them from the
    start, as 'itemsoverlay', sends none: ask 'isInitialized' first.
    """
    #  void QGeoMappingManager::initialized()
    self.uglySide.call('ritual_cute_geo_mapping_manager_initialized')

  def supportedMapTypesChanged(self) -> None:
    """
    Calls Qt's 'void QGeoMappingManager::supportedMapTypesChanged()': the
    signal sent as the plugin offers other types of map.
    """
    #  void QGeoMappingManager::supportedMapTypesChanged()
    self.uglySide.call(
        'ritual_cute_geo_mapping_manager_supported_map_types_changed')
