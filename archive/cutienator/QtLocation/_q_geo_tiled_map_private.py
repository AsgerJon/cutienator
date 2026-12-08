"""
QGeoTiledMapPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotiledmap_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTiledMapPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QGeoMapPrivate, QGeoTiledMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QSize
  from ..QtQuick import QQuickWindow, QSGNode
  from . import QGeoCameraCapabilities, QGeoCameraData, QGeoMapType
  from . import QGeoTileSpec, QGeoTiledMappingManagerEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoCameraCapabilities = WAIT['QGeoCameraCapabilities']
  QGeoCameraData = WAIT['QGeoCameraData']
  QGeoMapType = WAIT['QGeoMapType']
  QGeoTileSpec = WAIT['QGeoTileSpec']
  QGeoTiledMappingManagerEngine = WAIT['QGeoTiledMappingManagerEngine']
  QQuickWindow = WAIT['QQuickWindow']
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoTiledMapPrivate(QGeoMapPrivate):
  """
  The cute side of Qt's QGeoTiledMapPrivate: a plain Python object standing
  in front of one C++ QGeoTiledMapPrivate.

  It is built on the cute 'QGeoMapPrivate', as Qt's QGeoTiledMapPrivate is
  built on Qt's QGeoMapPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoTiledMapPrivate that has a ritual and that
  Python can call so far, 14 names in all: 'q_func', 'updateSceneGraph',
  'updateTile', 'prefetchTiles', 'activeMapType',
  'onCameraCapabilitiesChanged', 'changeViewportSize', 'changeCameraData',
  'changeActiveMapType', 'changeTileVersion', 'clearScene', 'updateScene',
  'setVisibleArea', 'visibleArea'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QGeoTiledMapPrivate that Python can
  read are attributes, 9 in all: 'm_cache', 'm_visibleTiles',
  'm_prefetchTiles', 'm_mapScene', 'm_tileRequests', 'm_visibleArea',
  'm_maxZoomLevel', 'm_minZoomLevel', 'm_prefetchStyle'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGeoTiledMap *QGeoTiledMapPrivate::q_func() const': takes in
    Python what 'QGeoTiledMap *QGeoTiledMapPrivate::q_func()' takes.
  - Qt's 'QGeoTiledMapPrivate::~QGeoTiledMapPrivate()': the destructor:
    Python never removes a C++ QGeoTiledMapPrivate.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QGeoTiledMapPrivate is created at the first use, not by
    'QGeoTiledMapPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoTiledMapPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTiledMapPrivate'

  #  What C++ makes a QGeoTiledMapPrivate of, unasked, where a
  #  QGeoTiledMapPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QGeoTiledMapPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QGeoTiledMappingManagerEngine',)

  #  A C++ QGeoTiledMapPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoTiledMapPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTiledMapPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_cache = Field()
  m_visibleTiles = Field()
  m_prefetchTiles = Field()
  m_mapScene = Field()
  m_tileRequests = Field()
  m_visibleArea = Field()
  m_maxZoomLevel = Field()
  m_minZoomLevel = Field()
  m_prefetchStyle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cache.GET
  def _getM_cache(self) -> Optional[QAbstractGeoTileCache]:
    """
    Reads Qt's data member 'QAbstractGeoTileCache *
    QGeoTiledMapPrivate::m_cache'.
    """
    #  reads the data member QAbstractGeoTileCache *
    #      QGeoTiledMapPrivate::m_cache
    address = self.uglySide.call('ritual_get_19QGeoTiledMapPrivate7m_cache')
    from . import QAbstractGeoTileCache
    return QAbstractGeoTileCache._cuteAt(address)

  @m_visibleTiles.GET
  def _getM_visibleTiles(self) -> Optional[QGeoCameraTiles]:
    """
    Reads Qt's data member 'QGeoCameraTiles *
    QGeoTiledMapPrivate::m_visibleTiles'.
    """
    #  reads the data member QGeoCameraTiles *
    #      QGeoTiledMapPrivate::m_visibleTiles
    address = self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate14m_visibleTiles',
    )
    from . import QGeoCameraTiles
    return QGeoCameraTiles._cuteAt(address)

  @m_prefetchTiles.GET
  def _getM_prefetchTiles(self) -> Optional[QGeoCameraTiles]:
    """
    Reads Qt's data member 'QGeoCameraTiles *
    QGeoTiledMapPrivate::m_prefetchTiles'.
    """
    #  reads the data member QGeoCameraTiles *
    #      QGeoTiledMapPrivate::m_prefetchTiles
    address = self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate15m_prefetchTiles',
    )
    from . import QGeoCameraTiles
    return QGeoCameraTiles._cuteAt(address)

  @m_mapScene.GET
  def _getM_mapScene(self) -> Optional[QGeoTiledMapScene]:
    """
    Reads Qt's data member 'QGeoTiledMapScene *
    QGeoTiledMapPrivate::m_mapScene'.
    """
    #  reads the data member QGeoTiledMapScene *
    #      QGeoTiledMapPrivate::m_mapScene
    address = self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate10m_mapScene',
    )
    from . import QGeoTiledMapScene
    return QGeoTiledMapScene._cuteAt(address)

  @m_tileRequests.GET
  def _getM_tileRequests(self) -> Optional[QGeoTileRequestManager]:
    """
    Reads Qt's data member 'QGeoTileRequestManager *
    QGeoTiledMapPrivate::m_tileRequests'.
    """
    #  reads the data member QGeoTileRequestManager *
    #      QGeoTiledMapPrivate::m_tileRequests
    address = self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate14m_tileRequests',
    )
    from . import QGeoTileRequestManager
    return QGeoTileRequestManager._cuteAt(address)

  @m_visibleArea.GET
  def _getM_visibleArea(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGeoTiledMapPrivate::m_visibleArea' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoTiledMapPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QGeoTiledMapPrivate::m_visibleArea
    address = self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate13m_visibleArea',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_maxZoomLevel.GET
  def _getM_maxZoomLevel(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapPrivate::m_maxZoomLevel'.
    """
    #  reads the data member int QGeoTiledMapPrivate::m_maxZoomLevel
    return self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate14m_maxZoomLevel',
    )

  @m_minZoomLevel.GET
  def _getM_minZoomLevel(self) -> int:
    """
    Reads Qt's data member 'int QGeoTiledMapPrivate::m_minZoomLevel'.
    """
    #  reads the data member int QGeoTiledMapPrivate::m_minZoomLevel
    return self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate14m_minZoomLevel',
    )

  @m_prefetchStyle.GET
  def _getM_prefetchStyle(self) -> QGeoTiledMap.PrefetchStyle:
    """
    Reads Qt's data member 'QGeoTiledMap::PrefetchStyle
    QGeoTiledMapPrivate::m_prefetchStyle'.
    """
    #  reads the data member QGeoTiledMap::PrefetchStyle
    #      QGeoTiledMapPrivate::m_prefetchStyle
    return QGeoTiledMap.PrefetchStyle(self.uglySide.call(
        'ritual_get_19QGeoTiledMapPrivate15m_prefetchStyle',
    ))

  def activeMapType(self) -> QGeoMapType:
    """
    Calls Qt's 'QGeoMapType QGeoTiledMapPrivate::activeMapType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#activeMapType

    Returns
    -------

    QGeoMapType
      A new cute QGeoMapType around the copy Qt gave back. Python owns it.
    """
    #  QGeoMapType QGeoTiledMapPrivate::activeMapType() const
    address = self.uglySide.call(
        'ritual_ZNK19QGeoTiledMapPrivate13activeMapTypeEv',
    )
    from . import QGeoMapType
    return QGeoMapType._cuteOwning(address)

  def visibleArea(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGeoTiledMapPrivate::visibleArea() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#visibleArea

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGeoTiledMapPrivate::visibleArea() const
    ritual = 'ritual_ZNK19QGeoTiledMapPrivate11visibleAreaEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QGeoTiledMapPrivate11visibleAreaEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cache.SET
  def _setM_cache(self, value: QAbstractGeoTileCache) -> None:
    """
    Writes Qt's data member 'QAbstractGeoTileCache *
    QGeoTiledMapPrivate::m_cache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractGeoTileCache
    if not isinstance(value, (QAbstractGeoTileCache, NoneType)):
      raise TypeException('m_cache', value, QAbstractGeoTileCache, NoneType)
    #  writes the data member QAbstractGeoTileCache *
    #      QGeoTiledMapPrivate::m_cache
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate7m_cache', self._addressOf(value),
    )

  @m_visibleTiles.SET
  def _setM_visibleTiles(self, value: QGeoCameraTiles) -> None:
    """
    Writes Qt's data member 'QGeoCameraTiles *
    QGeoTiledMapPrivate::m_visibleTiles'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGeoCameraTiles
    if not isinstance(value, (QGeoCameraTiles, NoneType)):
      raise TypeException('m_visibleTiles', value, QGeoCameraTiles, NoneType)
    #  writes the data member QGeoCameraTiles *
    #      QGeoTiledMapPrivate::m_visibleTiles
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate14m_visibleTiles',
        self._addressOf(value),
    )

  @m_prefetchTiles.SET
  def _setM_prefetchTiles(self, value: QGeoCameraTiles) -> None:
    """
    Writes Qt's data member 'QGeoCameraTiles *
    QGeoTiledMapPrivate::m_prefetchTiles'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGeoCameraTiles
    if not isinstance(value, (QGeoCameraTiles, NoneType)):
      raise TypeException(
          'm_prefetchTiles', value, QGeoCameraTiles, NoneType)
    #  writes the data member QGeoCameraTiles *
    #      QGeoTiledMapPrivate::m_prefetchTiles
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate15m_prefetchTiles',
        self._addressOf(value),
    )

  @m_mapScene.SET
  def _setM_mapScene(self, value: QGeoTiledMapScene) -> None:
    """
    Writes Qt's data member 'QGeoTiledMapScene *
    QGeoTiledMapPrivate::m_mapScene'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTiledMapScene
    if not isinstance(value, (QGeoTiledMapScene, NoneType)):
      raise TypeException('m_mapScene', value, QGeoTiledMapScene, NoneType)
    #  writes the data member QGeoTiledMapScene *
    #      QGeoTiledMapPrivate::m_mapScene
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate10m_mapScene',
        self._addressOf(value),
    )

  @m_tileRequests.SET
  def _setM_tileRequests(self, value: QGeoTileRequestManager) -> None:
    """
    Writes Qt's data member 'QGeoTileRequestManager *
    QGeoTiledMapPrivate::m_tileRequests'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGeoTileRequestManager
    if not isinstance(value, (QGeoTileRequestManager, NoneType)):
      raise TypeException(
          'm_tileRequests', value, QGeoTileRequestManager, NoneType)
    #  writes the data member QGeoTileRequestManager *
    #      QGeoTiledMapPrivate::m_tileRequests
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate14m_tileRequests',
        self._addressOf(value),
    )

  @m_visibleArea.SET
  def _setM_visibleArea(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGeoTiledMapPrivate::m_visibleArea'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_visibleArea', value, QRectF)
    #  writes the data member QRectF QGeoTiledMapPrivate::m_visibleArea
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate13m_visibleArea',
        self._valueOf(value),
    )

  @m_maxZoomLevel.SET
  def _setM_maxZoomLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapPrivate::m_maxZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxZoomLevel', value, int)
    #  writes the data member int QGeoTiledMapPrivate::m_maxZoomLevel
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate14m_maxZoomLevel', value,
    )

  @m_minZoomLevel.SET
  def _setM_minZoomLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoTiledMapPrivate::m_minZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minZoomLevel', value, int)
    #  writes the data member int QGeoTiledMapPrivate::m_minZoomLevel
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate14m_minZoomLevel', value,
    )

  @m_prefetchStyle.SET
  def _setM_prefetchStyle(self, value: QGeoTiledMap.PrefetchStyle) -> None:
    """
    Writes Qt's data member 'QGeoTiledMap::PrefetchStyle
    QGeoTiledMapPrivate::m_prefetchStyle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoTiledMap.PrefetchStyle):
      raise TypeException(
          'm_prefetchStyle', value, QGeoTiledMap.PrefetchStyle)
    #  writes the data member QGeoTiledMap::PrefetchStyle
    #      QGeoTiledMapPrivate::m_prefetchStyle
    self.uglySide.call(
        'ritual_set_19QGeoTiledMapPrivate15m_prefetchStyle', value.value,
    )

  @overload(QRectF)
  def setVisibleArea(self, visibleArea: QRectF) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::setVisibleArea(const QRectF
    &visibleArea)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#setVisibleArea

    Parameters
    ----------

    visibleArea : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGeoTiledMapPrivate::setVisibleArea(const QRectF &visibleArea)
    ritual = 'ritual_ZN19QGeoTiledMapPrivate14setVisibleAreaERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QGeoTiledMapPrivate14setVisibleAreaERK6QRectF'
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

  @overload(QGeoTiledMappingManagerEngine)
  @overload(NoneType)
  def __init__(
      self,
      engine: Optional[QGeoTiledMappingManagerEngine],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGeoTiledMapPrivate::QGeoTiledMapPrivate(QGeoTiledMappingManagerEngine
    *engine)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#QGeoTiledMapPrivate

    Parameters
    ----------

    engine : Optional[QGeoTiledMappingManagerEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGeoTiledMapPrivate::QGeoTiledMapPrivate(QGeoTiledMappingManagerEngine
    #      *engine)
    self._noteCreation(QGeoTiledMapPrivate, lambda: Rituals.callFrom(
        'QtLocation',
        'ritual_ZN19QGeoTiledMapPrivateC1EP29QGeoTiledMappingManagerEngine',
        self._addressOf(engine),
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

  def q_func(self) -> Optional[QGeoTiledMap]:
    """
    Calls Qt's 'QGeoTiledMap *QGeoTiledMapPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeotiledmapprivate.html#q_func

    Returns
    -------

    Optional[QGeoTiledMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoTiledMap *QGeoTiledMapPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QGeoTiledMapPrivate6q_funcEv')
    return QGeoTiledMap._cuteAt(address)

  @overload(QSGNode, QQuickWindow)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickWindow)
  @overload(NoneType, NoneType)
  def updateSceneGraph(
      self,
      node: Optional[QSGNode],
      window: Optional[QQuickWindow],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QGeoTiledMapPrivate::updateSceneGraph(QSGNode *node,
    QQuickWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#updateSceneGraph

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QGeoTiledMapPrivate::updateSceneGraph(QSGNode *node,
    #      QQuickWindow *window)
    address = self.uglySide.call(
        'ritual_ZN19QGeoTiledMapPrivate16updateSceneGraphEP7QSGNodeP12QQuic'
        'kWindow',
        self._addressOf(node, 'QSGNode'), self._addressOf(window),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @overload(QGeoTileSpec)
  def updateTile(self, spec: QGeoTileSpec) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::updateTile(const QGeoTileSpec
    &spec)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#updateTile

    Parameters
    ----------

    spec : QGeoTileSpec
      Passed on as a value: Qt reads the C++ QGeoTileSpec, which stays
      Python's own.
    """
    #  void QGeoTiledMapPrivate::updateTile(const QGeoTileSpec &spec)
    self.uglySide.call(
        'ritual_ZN19QGeoTiledMapPrivate10updateTileERK12QGeoTileSpec',
        self._valueOf(spec),
    )

  def prefetchTiles(self) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::prefetchTiles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#prefetchTiles
    """
    #  void QGeoTiledMapPrivate::prefetchTiles()
    self.uglySide.call('ritual_ZN19QGeoTiledMapPrivate13prefetchTilesEv')

  @overload(QGeoCameraCapabilities)
  def onCameraCapabilitiesChanged(
      self,
      oldCameraCapabilities: QGeoCameraCapabilities,
  ) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::onCameraCapabilitiesChanged(const
    QGeoCameraCapabilities &oldCameraCapabilities)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html

    Parameters
    ----------

    oldCameraCapabilities : QGeoCameraCapabilities
      Passed on as a value: Qt reads the C++ QGeoCameraCapabilities, which
      stays Python's own.
    """
    #  void QGeoTiledMapPrivate::onCameraCapabilitiesChanged(const
    #      QGeoCameraCapabilities &oldCameraCapabilities)
    self.uglySide.call(
        'ritual_ZN19QGeoTiledMapPrivate27onCameraCapabilitiesChangedERK22QG'
        'eoCameraCapabilities',
        self._valueOf(oldCameraCapabilities),
    )

  @overload(QSize)
  def changeViewportSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::changeViewportSize(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#changeViewportSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QGeoTiledMapPrivate::changeViewportSize(const QSize &size)
    ritual = 'ritual_ZN19QGeoTiledMapPrivate18changeViewportSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QGeoTiledMapPrivate18changeViewportSizeERK5QSize')
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QGeoCameraData)
  def changeCameraData(self, cameraData: QGeoCameraData) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::changeCameraData(const
    QGeoCameraData &cameraData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#changeCameraData

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.
    """
    #  void QGeoTiledMapPrivate::changeCameraData(const QGeoCameraData
    #      &cameraData)
    ritual = (
        'ritual_ZN19QGeoTiledMapPrivate16changeCameraDataERK14QGeoCameraDat'
        'a')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QGeoTiledMapPrivate16changeCameraDataERK14QGeoCam'
          'eraData')
    self.uglySide.call(ritual, self._valueOf(cameraData))

  @overload(QGeoMapType)
  def changeActiveMapType(self, mapType: QGeoMapType) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::changeActiveMapType(const
    QGeoMapType &mapType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#changeActiveMapType

    Parameters
    ----------

    mapType : QGeoMapType
      Passed on as a value: Qt reads the C++ QGeoMapType, which stays
      Python's own.
    """
    #  void QGeoTiledMapPrivate::changeActiveMapType(const QGeoMapType
    #      &mapType)
    ritual = (
        'ritual_ZN19QGeoTiledMapPrivate19changeActiveMapTypeERK11QGeoMapTyp'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QGeoTiledMapPrivate19changeActiveMapTypeERK11QGeo'
          'MapType')
    self.uglySide.call(ritual, self._valueOf(mapType))

  @overload(int)
  def changeTileVersion(self, version: int) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::changeTileVersion(int version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#changeTileVersion

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  void QGeoTiledMapPrivate::changeTileVersion(int version)
    self.uglySide.call(
        'ritual_ZN19QGeoTiledMapPrivate17changeTileVersionEi', version,
    )

  def clearScene(self) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::clearScene()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#clearScene
    """
    #  void QGeoTiledMapPrivate::clearScene()
    self.uglySide.call('ritual_ZN19QGeoTiledMapPrivate10clearSceneEv')

  def updateScene(self) -> None:
    """
    Calls Qt's 'void QGeoTiledMapPrivate::updateScene()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmapprivate.html#updateScene
    """
    #  void QGeoTiledMapPrivate::updateScene()
    self.uglySide.call('ritual_ZN19QGeoTiledMapPrivate11updateSceneEv')
