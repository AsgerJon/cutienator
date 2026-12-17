"""
QGeoMapType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QGeoMapType in
#  'QtLocation/private/qgeomaptype_p.h', a header ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QByteArray, QList, QMap
from . import QGeoCameraCapabilities

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QVariant = WAIT['QVariant']


class QGeoMapType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoMapType: one type of map a plugin offers, as a
  map of streets or of pictures taken by satellites. 'QGeoMappingManager.
  supportedMapTypes()' gives all a plugin has, and 'QGeoMap.setActiveMapType'
  takes the one to show:

    manager = provider.mappingManager()
    for mapType in manager.supportedMapTypes():
      if mapType.style() is QGeoMapType.MapStyle.TerrainMap:
        geoMap.setActiveMapType(mapType)

  A 'Map' of QML hands them out as well, as 'item.activeMapType' and
  'item.supportedMapTypes', and takes one by 'item.activeMapType = mapType'.

  A program makes one, as in C++; see '__init__'. C++ hands one around as a
  copy, so every C++ object behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoMapType, 9 names in all, with '==' and '!=', and
  the enumerating class 'MapStyle'. 'QList[QGeoMapType]' is the list of them,
  which 'supportedMapTypes' gives.

  What to expect
  --------------

  - A type says what a map shows and shows none: the plugin alone has the
    map. So one a program makes is of use where Qt compares types.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.

  What is left out, and why
  -------------------------

  - Qt's 'swap': Python has it, as 'a, b = b, a'.
  """

  #  The enum Qt writes inside QGeoMapType, a class in here as in C++.


  class MapStyle(CuteNum):
    """
    The enum 'QGeoMapType::MapStyle' of Qt, with the 12 names Qt gives in it:
    what a map shows.
    """

    NoMap = Kee[int](0)
    StreetMap = Kee[int](1)
    SatelliteMapDay = Kee[int](2)
    SatelliteMapNight = Kee[int](3)
    TerrainMap = Kee[int](4)
    HybridMap = Kee[int](5)
    TransitMap = Kee[int](6)
    GrayStreetMap = Kee[int](7)
    PedestrianMap = Kee[int](8)
    CarNavigationMap = Kee[int](9)
    CycleMap = Kee[int](10)
    CustomMap = Kee[int](100)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapType'
  #  Qt's destructor of the class. Naming it makes this a value class:
  #  Python owns every C++ object behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_cute_geo_map_type_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def style(self) -> MapStyle:
    """
    Calls Qt's 'QGeoMapType::MapStyle QGeoMapType::style() const': what the
    map shows, as streets or pictures of satellites.
    """
    #  QGeoMapType::MapStyle QGeoMapType::style() const
    return QGeoMapType.MapStyle(self.uglySide.call(
        'ritual_cute_geo_map_type_style'))

  def name(self) -> str:
    """
    Calls Qt's 'QString QGeoMapType::name() const': what the plugin calls the
    type, for the user to read.
    """
    #  QString QGeoMapType::name() const
    return self.uglySide.call('ritual_cute_geo_map_type_name')

  def description(self) -> str:
    """
    Calls Qt's 'QString QGeoMapType::description() const': more words on the
    type, for the user to read.
    """
    #  QString QGeoMapType::description() const
    return self.uglySide.call('ritual_cute_geo_map_type_description')

  def mobile(self) -> bool:
    """
    Calls Qt's 'bool QGeoMapType::mobile() const': whether the map is made
    for the screen of a mobile device.
    """
    #  bool QGeoMapType::mobile() const
    return self.uglySide.call('ritual_cute_geo_map_type_mobile')

  def night(self) -> bool:
    """
    Calls Qt's 'bool QGeoMapType::night() const': whether the map is made for
    use at night.
    """
    #  bool QGeoMapType::night() const
    return self.uglySide.call('ritual_cute_geo_map_type_night')

  def mapId(self) -> int:
    """
    Calls Qt's 'int QGeoMapType::mapId() const': the number the plugin knows
    the type by, counted from 1; 0 in a 'QGeoMapType()'.
    """
    #  int QGeoMapType::mapId() const
    return self.uglySide.call('ritual_cute_geo_map_type_map_id')

  def pluginName(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QGeoMapType::pluginName() const': the name of the
    plugin the type is of.
    """
    #  QByteArray QGeoMapType::pluginName() const
    address = self.uglySide.call('ritual_cute_geo_map_type_plugin_name')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def cameraCapabilities(self) -> QGeoCameraCapabilities:
    """
    Calls Qt's 'QGeoCameraCapabilities QGeoMapType::cameraCapabilities()
    const': how near, how far and at which angles the map can be looked at, a
    copy.
    """
    #  QGeoCameraCapabilities QGeoMapType::cameraCapabilities() const
    address = self.uglySide.call(
        'ritual_cute_geo_map_type_camera_capabilities')
    from . import QGeoCameraCapabilities
    return QGeoCameraCapabilities._cuteOwning(address)

  def metadata(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QGeoMapType::metadata() const': what else the
    plugin says of the type; its names and values are each plugin's own.
    """
    #  QVariantMap QGeoMapType::metadata() const
    address = self.uglySide.call('ritual_cute_geo_map_type_metadata')
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoMapType:
    """
    Gives a new QGeoMapType made by C++'s copy constructor: a C++ object of
    its own, which Python owns, holding what this one holds.
    """
    return QGeoMapType(self)

  def __deepcopy__(self, memo: dict) -> QGeoMapType:
    """As '__copy__': C++ copies a QGeoMapType whole."""
    return QGeoMapType(self)

  @overload(THIS)
  def __eq__(self, rhs: QGeoMapType) -> bool:
    """
    Calls Qt's 'bool operator==(const QGeoMapType &a, const QGeoMapType &b)':
    whether everything the two say is the same.
    """
    #  bool operator==(const QGeoMapType &a, const QGeoMapType &b)
    return Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_map_type_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QGeoMapType) -> bool:
    """
    Calls Qt's 'bool operator!=(const QGeoMapType &a, const QGeoMapType &b)',
    which is Qt's '==' turned round.
    """
    #  bool operator!=(const QGeoMapType &a, const QGeoMapType &b)
    return not Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_map_type_equal',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QGeoMapType::QGeoMapType()', which is
    called at the first use: no map, with no name, of number 0.
    """
    #  QGeoMapType::QGeoMapType()
    self._noteCreation(QGeoMapType, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_map_type_new',
    ))

  @overload(MapStyle, str, str, bool, bool, int, QByteArray,
            QGeoCameraCapabilities)
  @overload(MapStyle, str, str, bool, bool, int, QByteArray,
            QGeoCameraCapabilities, QMap[str, QVariant])
  def __init__(
      self,
      style: MapStyle,
      name: str,
      description: str,
      mobile: bool,
      night: bool,
      mapId: int,
      pluginName: QByteArray,
      cameraCapabilities: QGeoCameraCapabilities,
      metadata: Optional[QMap[str, QVariant]] = None,
  ) -> None:
    """
    Calls Qt's 'QGeoMapType::QGeoMapType(QGeoMapType::MapStyle style, const
    QString &name, const QString &description, bool mobile, bool night, int
    mapId, const QByteArray &pluginName, const QGeoCameraCapabilities
    &cameraCapabilities, const QVariantMap &metadata)' at once, as C++ does:
    Qt reads what it is handed as it is now. Nothing changes a type after.

    Parameters
    ----------

    style : MapStyle
      Passed on as its number.

    name : str
      Passed on as it is: a QString is made of it for the call.

    description : str
      Passed on as 'name' is.

    mobile : bool
      Passed on as it is.

    night : bool
      Passed on as it is.

    mapId : int
      Passed on as it is: 0 or more. See 'QGeoMap.setActiveMapType' for what
      Qt does with it.

    pluginName : QByteArray
      Passed on as a value. The bytes of Python are taken as well.

    cameraCapabilities : QGeoCameraCapabilities
      Passed on as a value: the type keeps a copy of the C++ object, which
      stays Python's own.

    metadata : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt, which Qt copies. A dict of Python whose
      values are each a QVariant is made into one first. May be left out, as
      in Qt: an empty one is then passed on.

    Raises
    ------

    ValueError
      'mapId' is below 0. Qt looks a type up by it without a look at the
      number, and a map given such a type ended the program, one of QML too.
    """
    #  QGeoMapType::QGeoMapType(QGeoMapType::MapStyle style, const QString
    #      &name, const QString &description, bool mobile, bool night, int
    #      mapId, const QByteArray &pluginName, const
    #      QGeoCameraCapabilities &cameraCapabilities, const QVariantMap
    #      &metadata)
    if mapId < 0:
      infoSpec = """The type of map '%s' is to have the number %d, and those
      of a plugin count from 1: Qt would read outside of its list of types as
      a map is given this one."""
      raise ValueError(' '.join((infoSpec % (name, mapId)).split()))
    if metadata is None:
      from ..QtCore import QVariant
      metadata = QMap[str, QVariant]()
    self._noteCreation(QGeoMapType, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_map_type_new_of',
        style.value, name, description, mobile, night, mapId,
        self._valueOf(pluginName), self._valueOf(cameraCapabilities),
        self._valueOf(metadata),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QGeoMapType) -> None:
    """
    Calls C++'s copy constructor of QGeoMapType at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QGeoMapType
      Passed on as a value: C++ reads the object, which stays Python's
      own.
    """
    #  QGeoMapType::QGeoMapType(const QGeoMapType &other)
    self._noteCreation(QGeoMapType, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_cute_geo_map_type_copy',
        self._valueOf(other),
    ))
    self._getUglySide()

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


#  Qt's 'QList<QGeoMapType>': the list of QGeoMapType, which
#  'QList[QGeoMapType]' gives, and which
#  'QGeoMappingManager.supportedMapTypes' hands out. It is made here, so that
#  there is one as soon as there can be a QGeoMapType.
QList.createSpecialization(
    QGeoMapType, 'value',
    make='ritual_cute_geo_map_type_list_make',
    add='ritual_cute_geo_map_type_list_add',
    size='ritual_cute_geo_map_type_list_size',
    at='ritual_cute_geo_map_type_list_at',
    drop='ritual_cute_geo_map_type_list_drop',
)
