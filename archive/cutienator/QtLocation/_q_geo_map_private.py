"""
QGeoMapPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeomap_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGeoMapPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QGeoMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF, QSize
  from . import QDeclarativeGeoMapItemBase, QGeoCameraCapabilities
  from . import QGeoCameraData, QGeoMapType, QGeoMappingManagerEngine
  from . import QGeoProjection
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeclarativeGeoMapItemBase = WAIT['QDeclarativeGeoMapItemBase']
  QGeoCameraCapabilities = WAIT['QGeoCameraCapabilities']
  QGeoCameraData = WAIT['QGeoCameraData']
  QGeoMapType = WAIT['QGeoMapType']
  QGeoMappingManagerEngine = WAIT['QGeoMappingManagerEngine']
  QGeoProjection = WAIT['QGeoProjection']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoMapPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGeoMapPrivate: a plain Python object standing in
  front of one C++ QGeoMapPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGeoMapPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoMapPrivate that has a ritual and that Python can
  call so far, 19 names in all: 'q_func', 'setCameraCapabilities',
  'cameraCapabilities', 'get', 'supportedMapItemTypes', 'addMapItem',
  'removeMapItem', 'changeViewportSize', 'changeCameraData',
  'changeActiveMapType', 'mapWidth', 'mapHeight', 'setCopyrightVisible',
  'copyrightVisible', 'maximumCenterLatitudeAtZoom',
  'minimumCenterLatitudeAtZoom', 'setVisibleArea', 'visibleArea',
  'clampVisibleArea'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QGeoMapPrivate that Python can read are
  attributes, 10 in all: 'm_viewportSize', 'm_geoProjection', 'm_engine',
  'm_cameraData', 'm_activeMapType', 'm_mapItems', 'm_cameraCapabilities',
  'm_copyrightVisible', 'm_maximumViewportLatitude',
  'm_minimumViewportLatitude'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGeoMap *QGeoMapPrivate::q_func() const': takes in Python
    what 'QGeoMap *QGeoMapPrivate::q_func()' takes.
  - Qt's 'QGeoMapPrivate::~QGeoMapPrivate()': the destructor: Python never
    removes a C++ QGeoMapPrivate.
  - Qt's 'writes the data member QPointer<QGeoMappingManagerEngine>
    QGeoMapPrivate::m_engine': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  1 of the 23 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QGeoMapPrivate is created at the first use, not by
    'QGeoMapPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoMapPrivate.
  - Each name of Qt's QGeoMapPrivate that has no cute function yet,
    'geoProjection', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoMap)
  def get(map: QGeoMap) -> Optional[QGeoMapPrivate]:
    """
    Calls Qt's 'const QGeoMapPrivate *QGeoMapPrivate::get(const QGeoMap
    &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#get

    Parameters
    ----------

    map : QGeoMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QGeoMapPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QGeoMapPrivate *QGeoMapPrivate::get(const QGeoMap &map)
    address = Rituals.callFrom(
        'QtLocation', 'ritual_ZN14QGeoMapPrivate3getERK7QGeoMap',
        CuteMixin._addressOf(map),
    )
    return QGeoMapPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapPrivate'

  #  A C++ QGeoMapPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoMapPrivate'

  #  The functions Qt calls itself that QGeoMapPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'supportedMapItemTypes': (
          ('_ZNK14QGeoMapPrivate21supportedMapItemTypesEv',
           ('int', 'flags', 'QtLocation:QGeoMap.ItemType'),
           ()),
      ),
      'addMapItem': (
          ('_ZN14QGeoMapPrivate10addMapItemEP26QDeclarativeGeoMapItemBase',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtLocation:QDeclarativeGeoMapItemBase'),
           )),
      ),
      'removeMapItem': (
          ('_ZN14QGeoMapPrivate13removeMapItemEP26QDeclarativeGeoMapItemBas'
           'e',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtLocation:QDeclarativeGeoMapItemBase'),
           )),
      ),
      'changeViewportSize': (
          ('_ZN14QGeoMapPrivate18changeViewportSizeERK5QSize',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QSize'),
           )),
      ),
      'changeCameraData': (
          ('_ZN14QGeoMapPrivate16changeCameraDataERK14QGeoCameraData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtLocation:QGeoCameraData'),
           )),
      ),
      'changeActiveMapType': (
          ('_ZN14QGeoMapPrivate19changeActiveMapTypeERK11QGeoMapType',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtLocation:QGeoMapType'),
           )),
      ),
      'mapWidth': (
          ('_ZNK14QGeoMapPrivate8mapWidthEv',
           ('double', 'number', ''),
           ()),
      ),
      'mapHeight': (
          ('_ZNK14QGeoMapPrivate9mapHeightEv',
           ('double', 'number', ''),
           ()),
      ),
      'setCopyrightVisible': (
          ('_ZN14QGeoMapPrivate19setCopyrightVisibleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'copyrightVisible': (
          ('_ZNK14QGeoMapPrivate16copyrightVisibleEv',
           ('bool', 'number', ''),
           ()),
      ),
      'maximumCenterLatitudeAtZoom': (
          ('_ZNK14QGeoMapPrivate27maximumCenterLatitudeAtZoomERK14QGeoCamer'
           'aData',
           ('double', 'number', ''),
           (
               ('address', 'value', 'QtLocation:QGeoCameraData'),
           )),
      ),
      'minimumCenterLatitudeAtZoom': (
          ('_ZNK14QGeoMapPrivate27minimumCenterLatitudeAtZoomERK14QGeoCamer'
           'aData',
           ('double', 'number', ''),
           (
               ('address', 'value', 'QtLocation:QGeoCameraData'),
           )),
      ),
      'setVisibleArea': (
          ('_ZN14QGeoMapPrivate14setVisibleAreaERK6QRectF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'visibleArea': (
          ('_ZNK14QGeoMapPrivate11visibleAreaEv',
           ('address', 'value', 'QtCore:QRectF'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMapPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_viewportSize = Field()
  m_geoProjection = Field()
  m_engine = Field()
  m_cameraData = Field()
  m_activeMapType = Field()
  m_mapItems = Field()
  m_cameraCapabilities = Field()
  m_copyrightVisible = Field()
  m_maximumViewportLatitude = Field()
  m_minimumViewportLatitude = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_viewportSize.GET
  def _getM_viewportSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QGeoMapPrivate::m_viewportSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGeoMapPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QGeoMapPrivate::m_viewportSize
    address = self.uglySide.call(
        'ritual_get_14QGeoMapPrivate14m_viewportSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_geoProjection.GET
  def _getM_geoProjection(self) -> Optional[QGeoProjection]:
    """
    Reads Qt's data member 'QGeoProjection *
    QGeoMapPrivate::m_geoProjection'.
    """
    #  reads the data member QGeoProjection * QGeoMapPrivate::m_geoProjection
    address = self.uglySide.call(
        'ritual_get_14QGeoMapPrivate15m_geoProjection',
    )
    from . import QGeoProjection
    return QGeoProjection._cuteAt(address)

  @m_engine.GET
  def _getM_engine(self) -> Optional[QGeoMappingManagerEngine]:
    """
    Reads Qt's data member 'QPointer<QGeoMappingManagerEngine>
    QGeoMapPrivate::m_engine'.
    """
    #  reads the data member QPointer<QGeoMappingManagerEngine>
    #      QGeoMapPrivate::m_engine
    address = self.uglySide.call('ritual_get_14QGeoMapPrivate8m_engine')
    from . import QGeoMappingManagerEngine
    return QGeoMappingManagerEngine._cuteAt(address)

  @m_cameraData.GET
  def _getM_cameraData(self) -> QGeoCameraData:
    """
    Reads Qt's data member 'QGeoCameraData QGeoMapPrivate::m_cameraData' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QGeoCameraData QGeoMapPrivate::m_cameraData
    address = self.uglySide.call('ritual_get_14QGeoMapPrivate12m_cameraData')
    from . import QGeoCameraData
    return QGeoCameraData._cuteInside(address, self)

  @m_activeMapType.GET
  def _getM_activeMapType(self) -> QGeoMapType:
    """
    Reads Qt's data member 'QGeoMapType QGeoMapPrivate::m_activeMapType' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QGeoMapType QGeoMapPrivate::m_activeMapType
    address = self.uglySide.call(
        'ritual_get_14QGeoMapPrivate15m_activeMapType',
    )
    from . import QGeoMapType
    return QGeoMapType._cuteInside(address, self)

  @m_mapItems.GET
  def _getM_mapItems(self) -> QList[QDeclarativeGeoMapItemBase]:
    """
    Reads Qt's data member 'QList<QDeclarativeGeoMapItemBase *>
    QGeoMapPrivate::m_mapItems' in place: what it gives stands for the member
    itself, and a change made through it changes this QGeoMapPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QDeclarativeGeoMapItemBase *>
    #      QGeoMapPrivate::m_mapItems
    address = self.uglySide.call('ritual_get_14QGeoMapPrivate10m_mapItems')
    from . import QDeclarativeGeoMapItemBase
    return QList[QDeclarativeGeoMapItemBase]._cuteInside(address, self)

  @m_cameraCapabilities.GET
  def _getM_cameraCapabilities(self) -> QGeoCameraCapabilities:
    """
    Reads Qt's data member 'QGeoCameraCapabilities
    QGeoMapPrivate::m_cameraCapabilities' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoMapPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoCameraCapabilities
    #      QGeoMapPrivate::m_cameraCapabilities
    address = self.uglySide.call(
        'ritual_get_14QGeoMapPrivate20m_cameraCapabilities',
    )
    from . import QGeoCameraCapabilities
    return QGeoCameraCapabilities._cuteInside(address, self)

  @m_copyrightVisible.GET
  def _getM_copyrightVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapPrivate::m_copyrightVisible'.
    """
    #  reads the data member bool QGeoMapPrivate::m_copyrightVisible
    return self.uglySide.call(
        'ritual_get_14QGeoMapPrivate18m_copyrightVisible',
    )

  @m_maximumViewportLatitude.GET
  def _getM_maximumViewportLatitude(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoMapPrivate::m_maximumViewportLatitude'.
    """
    #  reads the data member double QGeoMapPrivate::m_maximumViewportLatitude
    return self.uglySide.call(
        'ritual_get_14QGeoMapPrivate25m_maximumViewportLatitude',
    )

  @m_minimumViewportLatitude.GET
  def _getM_minimumViewportLatitude(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoMapPrivate::m_minimumViewportLatitude'.
    """
    #  reads the data member double QGeoMapPrivate::m_minimumViewportLatitude
    return self.uglySide.call(
        'ritual_get_14QGeoMapPrivate25m_minimumViewportLatitude',
    )

  def cameraCapabilities(self) -> QGeoCameraCapabilities:
    """
    Calls Qt's 'const QGeoCameraCapabilities
    &QGeoMapPrivate::cameraCapabilities() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#cameraCapabilities

    Returns
    -------

    QGeoCameraCapabilities
      A new cute QGeoCameraCapabilities around the copy Qt gave back. Python
      owns it.
    """
    #  const QGeoCameraCapabilities &QGeoMapPrivate::cameraCapabilities()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QGeoMapPrivate18cameraCapabilitiesEv',
    )
    from . import QGeoCameraCapabilities
    return QGeoCameraCapabilities._cuteOwning(address)

  def supportedMapItemTypes(self) -> QGeoMap.ItemTypes:
    """
    Calls Qt's 'QGeoMap::ItemTypes QGeoMapPrivate::supportedMapItemTypes()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#supportedMapItemTypes

    Returns
    -------

    QGeoMap.ItemTypes
      The value standing for the combination Qt gave back.
    """
    #  QGeoMap::ItemTypes QGeoMapPrivate::supportedMapItemTypes() const
    ritual = 'ritual_ZNK14QGeoMapPrivate21supportedMapItemTypesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QGeoMapPrivate21supportedMapItemTypesEv'
    return QGeoMap.ItemTypes(self.uglySide.call(ritual))

  def mapWidth(self) -> float:
    """
    Calls Qt's 'double QGeoMapPrivate::mapWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#mapWidth
    """
    #  double QGeoMapPrivate::mapWidth() const
    ritual = 'ritual_ZNK14QGeoMapPrivate8mapWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QGeoMapPrivate8mapWidthEv'
    return self.uglySide.call(ritual)

  def mapHeight(self) -> float:
    """
    Calls Qt's 'double QGeoMapPrivate::mapHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#mapHeight
    """
    #  double QGeoMapPrivate::mapHeight() const
    ritual = 'ritual_ZNK14QGeoMapPrivate9mapHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QGeoMapPrivate9mapHeightEv'
    return self.uglySide.call(ritual)

  def copyrightVisible(self) -> bool:
    """
    Calls Qt's 'bool QGeoMapPrivate::copyrightVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#copyrightVisible
    """
    #  bool QGeoMapPrivate::copyrightVisible() const
    ritual = 'ritual_ZNK14QGeoMapPrivate16copyrightVisibleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QGeoMapPrivate16copyrightVisibleEv'
    return self.uglySide.call(ritual)

  @overload(QGeoCameraData)
  def maximumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double QGeoMapPrivate::maximumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#maximumCenterLatitudeAtZoom

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.
    """
    #  double QGeoMapPrivate::maximumCenterLatitudeAtZoom(const
    #      QGeoCameraData &cameraData) const
    ritual = (
        'ritual_ZNK14QGeoMapPrivate27maximumCenterLatitudeAtZoomERK14QGeoCa'
        'meraData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QGeoMapPrivate27maximumCenterLatitudeAtZoomERK14'
          'QGeoCameraData')
    return self.uglySide.call(ritual, self._valueOf(cameraData))

  @overload(QGeoCameraData)
  def minimumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double QGeoMapPrivate::minimumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#minimumCenterLatitudeAtZoom

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.
    """
    #  double QGeoMapPrivate::minimumCenterLatitudeAtZoom(const
    #      QGeoCameraData &cameraData) const
    ritual = (
        'ritual_ZNK14QGeoMapPrivate27minimumCenterLatitudeAtZoomERK14QGeoCa'
        'meraData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QGeoMapPrivate27minimumCenterLatitudeAtZoomERK14'
          'QGeoCameraData')
    return self.uglySide.call(ritual, self._valueOf(cameraData))

  def visibleArea(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGeoMapPrivate::visibleArea() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#visibleArea

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGeoMapPrivate::visibleArea() const
    ritual = 'ritual_ZNK14QGeoMapPrivate11visibleAreaEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QGeoMapPrivate11visibleAreaEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QRectF)
  def clampVisibleArea(self, visibleArea: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QGeoMapPrivate::clampVisibleArea(const QRectF
    &visibleArea) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#clampVisibleArea

    Parameters
    ----------

    visibleArea : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGeoMapPrivate::clampVisibleArea(const QRectF &visibleArea)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QGeoMapPrivate16clampVisibleAreaERK6QRectF',
        self._valueOf(visibleArea),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_viewportSize.SET
  def _setM_viewportSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QGeoMapPrivate::m_viewportSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_viewportSize', value, QSize)
    #  writes the data member QSize QGeoMapPrivate::m_viewportSize
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate14m_viewportSize', self._valueOf(value),
    )

  @m_geoProjection.SET
  def _setM_geoProjection(self, value: QGeoProjection) -> None:
    """
    Writes Qt's data member 'QGeoProjection *
    QGeoMapPrivate::m_geoProjection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoProjection
    if not isinstance(value, (QGeoProjection, NoneType)):
      raise TypeException('m_geoProjection', value, QGeoProjection, NoneType)
    #  writes the data member QGeoProjection *
    #      QGeoMapPrivate::m_geoProjection
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate15m_geoProjection',
        self._addressOf(value),
    )

  @m_cameraData.SET
  def _setM_cameraData(self, value: QGeoCameraData) -> None:
    """
    Writes Qt's data member 'QGeoCameraData QGeoMapPrivate::m_cameraData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoCameraData
    if not isinstance(value, QGeoCameraData):
      raise TypeException('m_cameraData', value, QGeoCameraData)
    #  writes the data member QGeoCameraData QGeoMapPrivate::m_cameraData
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate12m_cameraData', self._valueOf(value),
    )

  @m_activeMapType.SET
  def _setM_activeMapType(self, value: QGeoMapType) -> None:
    """
    Writes Qt's data member 'QGeoMapType QGeoMapPrivate::m_activeMapType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoMapType
    if not isinstance(value, QGeoMapType):
      raise TypeException('m_activeMapType', value, QGeoMapType)
    #  writes the data member QGeoMapType QGeoMapPrivate::m_activeMapType
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate15m_activeMapType', self._valueOf(value),
    )

  @m_mapItems.SET
  def _setM_mapItems(self, value: QList[QDeclarativeGeoMapItemBase]) -> None:
    """
    Writes Qt's data member 'QList<QDeclarativeGeoMapItemBase *>
    QGeoMapPrivate::m_mapItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDeclarativeGeoMapItemBase
    if isinstance(value, (list, tuple)):
      value = QList[QDeclarativeGeoMapItemBase](value)
    if not isinstance(value, QList[QDeclarativeGeoMapItemBase]):
      raise TypeException(
          'm_mapItems', value, QList[QDeclarativeGeoMapItemBase])
    #  writes the data member QList<QDeclarativeGeoMapItemBase *>
    #      QGeoMapPrivate::m_mapItems
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate10m_mapItems', self._valueOf(value),
    )

  @m_cameraCapabilities.SET
  def _setM_cameraCapabilities(self, value: QGeoCameraCapabilities) -> None:
    """
    Writes Qt's data member 'QGeoCameraCapabilities
    QGeoMapPrivate::m_cameraCapabilities'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGeoCameraCapabilities
    if not isinstance(value, QGeoCameraCapabilities):
      raise TypeException(
          'm_cameraCapabilities', value, QGeoCameraCapabilities)
    #  writes the data member QGeoCameraCapabilities
    #      QGeoMapPrivate::m_cameraCapabilities
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate20m_cameraCapabilities',
        self._valueOf(value),
    )

  @m_copyrightVisible.SET
  def _setM_copyrightVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapPrivate::m_copyrightVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_copyrightVisible', value, bool)
    #  writes the data member bool QGeoMapPrivate::m_copyrightVisible
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate18m_copyrightVisible', value,
    )

  @m_maximumViewportLatitude.SET
  def _setM_maximumViewportLatitude(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoMapPrivate::m_maximumViewportLatitude'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maximumViewportLatitude', value, int, float)
    #  writes the data member double
    #      QGeoMapPrivate::m_maximumViewportLatitude
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate25m_maximumViewportLatitude', value,
    )

  @m_minimumViewportLatitude.SET
  def _setM_minimumViewportLatitude(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoMapPrivate::m_minimumViewportLatitude'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minimumViewportLatitude', value, int, float)
    #  writes the data member double
    #      QGeoMapPrivate::m_minimumViewportLatitude
    self.uglySide.call(
        'ritual_set_14QGeoMapPrivate25m_minimumViewportLatitude', value,
    )

  @overload(QGeoCameraCapabilities)
  def setCameraCapabilities(
      self,
      cameraCapabilities: QGeoCameraCapabilities,
  ) -> None:
    """
    Calls Qt's 'void QGeoMapPrivate::setCameraCapabilities(const
    QGeoCameraCapabilities &cameraCapabilities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#setCameraCapabilities

    Parameters
    ----------

    cameraCapabilities : QGeoCameraCapabilities
      Passed on as a value: Qt reads the C++ QGeoCameraCapabilities, which
      stays Python's own.
    """
    #  void QGeoMapPrivate::setCameraCapabilities(const
    #      QGeoCameraCapabilities &cameraCapabilities)
    self.uglySide.call(
        'ritual_ZN14QGeoMapPrivate21setCameraCapabilitiesERK22QGeoCameraCap'
        'abilities',
        self._valueOf(cameraCapabilities),
    )

  @overload(bool)
  def setCopyrightVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QGeoMapPrivate::setCopyrightVisible(bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#setCopyrightVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QGeoMapPrivate::setCopyrightVisible(bool visible)
    ritual = 'ritual_ZN14QGeoMapPrivate19setCopyrightVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGeoMapPrivate19setCopyrightVisibleEb'
    self.uglySide.call(ritual, visible)

  @overload(QRectF)
  def setVisibleArea(self, visibleArea: QRectF) -> None:
    """
    Calls Qt's 'void QGeoMapPrivate::setVisibleArea(const QRectF
    &visibleArea)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#setVisibleArea

    Parameters
    ----------

    visibleArea : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGeoMapPrivate::setVisibleArea(const QRectF &visibleArea)
    ritual = 'ritual_ZN14QGeoMapPrivate14setVisibleAreaERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QGeoMapPrivate14setVisibleAreaERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(visibleArea))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QGeoMappingManagerEngine, QGeoProjection)
  @overload(QGeoMappingManagerEngine, NoneType)
  @overload(NoneType, QGeoProjection)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      engine: Optional[QGeoMappingManagerEngine],
      geoProjection: Optional[QGeoProjection],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGeoMapPrivate::QGeoMapPrivate(QGeoMappingManagerEngine *engine,
    QGeoProjection *geoProjection)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#QGeoMapPrivate

    Parameters
    ----------

    engine : Optional[QGeoMappingManagerEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    geoProjection : Optional[QGeoProjection]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGeoMapPrivate::QGeoMapPrivate(QGeoMappingManagerEngine *engine,
    #      QGeoProjection *geoProjection)
    self._noteCreation(QGeoMapPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN14QGeoMapPrivateC1EP24QGeoMappingManagerEngineP14QGeoProj'
        'ection',
        self._addressOf(engine), self._addressOf(geoProjection),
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

  def q_func(self) -> Optional[QGeoMap]:
    """
    Calls Qt's 'QGeoMap *QGeoMapPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#q_func

    Returns
    -------

    Optional[QGeoMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoMap *QGeoMapPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QGeoMapPrivate6q_funcEv')
    return QGeoMap._cuteAt(address)

  @overload(QDeclarativeGeoMapItemBase)
  @overload(NoneType)
  def addMapItem(self, item: Optional[QDeclarativeGeoMapItemBase]) -> None:
    """
    Calls Qt's 'void QGeoMapPrivate::addMapItem(QDeclarativeGeoMapItemBase
    *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#addMapItem

    Parameters
    ----------

    item : Optional[QDeclarativeGeoMapItemBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGeoMapPrivate::addMapItem(QDeclarativeGeoMapItemBase *item)
    ritual = (
        'ritual_ZN14QGeoMapPrivate10addMapItemEP26QDeclarativeGeoMapItemBas'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGeoMapPrivate10addMapItemEP26QDeclarativeGeoMapI'
          'temBase')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QDeclarativeGeoMapItemBase)
  @overload(NoneType)
  def removeMapItem(
      self,
      item: Optional[QDeclarativeGeoMapItemBase],
  ) -> None:
    """
    Calls Qt's 'void QGeoMapPrivate::removeMapItem(QDeclarativeGeoMapItemBase
    *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeomapprivate.html#removeMapItem

    Parameters
    ----------

    item : Optional[QDeclarativeGeoMapItemBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGeoMapPrivate::removeMapItem(QDeclarativeGeoMapItemBase *item)
    ritual = (
        'ritual_ZN14QGeoMapPrivate13removeMapItemEP26QDeclarativeGeoMapItem'
        'Base')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QGeoMapPrivate13removeMapItemEP26QDeclarativeGeoM'
          'apItemBase')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QSize)
  @abstract
  def changeViewportSize(self, size: QSize) -> None:
    """
    Qt's 'void QGeoMapPrivate::changeViewportSize(const QSize &size)', an
    abstract method: a class built on QGeoMapPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#changeViewportSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """

  @overload(QGeoCameraData)
  @abstract
  def changeCameraData(self, oldCameraData: QGeoCameraData) -> None:
    """
    Qt's 'void QGeoMapPrivate::changeCameraData(const QGeoCameraData
    &oldCameraData)', an abstract method: a class built on QGeoMapPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#changeCameraData

    Parameters
    ----------

    oldCameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.
    """

  @overload(QGeoMapType)
  @abstract
  def changeActiveMapType(self, mapType: QGeoMapType) -> None:
    """
    Qt's 'void QGeoMapPrivate::changeActiveMapType(const QGeoMapType
    &mapType)', an abstract method: a class built on QGeoMapPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomapprivate.html#changeActiveMapType

    Parameters
    ----------

    mapType : QGeoMapType
      Passed on as a value: Qt reads the C++ QGeoMapType, which stays
      Python's own.
    """

  @staticmethod
  def geoProjection(*__, **_) -> Never:
    """
    Qt's 'const QGeoProjection *QGeoMapPrivate::geoProjection() const':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QGeoMapPrivate.geoProjection' has no cute function yet. Qt's "
        "'const QGeoProjection *QGeoMapPrivate::geoProjection() const': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
