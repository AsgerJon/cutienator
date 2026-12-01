"""
ScatterSeriesRenderCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatterseriesrendercache_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ScatterSeriesRenderCache to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import SeriesRenderCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QScatter3DSeries, ScatterObjectBufferHelper
  from . import ScatterPointBufferHelper, TextureHelper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  ScatterObjectBufferHelper = WAIT['ScatterObjectBufferHelper']
  ScatterPointBufferHelper = WAIT['ScatterPointBufferHelper']
  TextureHelper = WAIT['TextureHelper']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScatterSeriesRenderCache(SeriesRenderCache):
  """
  The cute side of Qt's ScatterSeriesRenderCache: a plain Python object
  standing in front of one C++ ScatterSeriesRenderCache.

  It is built on the cute 'SeriesRenderCache', as Qt's
  ScatterSeriesRenderCache is built on Qt's SeriesRenderCache, and has
  everything that class has.

  C++ hands a ScatterSeriesRenderCache around as a copy, so every C++
  ScatterSeriesRenderCache behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's ScatterSeriesRenderCache that has a ritual and that
  Python can call so far, 18 names in all: 'cleanup', 'series',
  'setItemSize', 'itemSize', 'setSelectionIndexOffset',
  'selectionIndexOffset', 'setStaticBufferDirty', 'staticBufferDirty',
  'oldArraySize', 'setOldArraySize', 'oldMeshFileName', 'setOldMeshFileName',
  'setBufferObject', 'bufferObject', 'setBufferPoints', 'bufferPoints',
  'setVisibilityChanged', 'visibilityChanged'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's ScatterSeriesRenderCache that Python can read are
  attributes, 11 in all: 'm_renderArray', 'm_itemSize',
  'm_selectionIndexOffset', 'm_staticBufferDirty', 'm_oldRenderArraySize',
  'm_oldMeshFileName', 'm_scatterBufferObj', 'm_scatterBufferPoints',
  'm_updateIndices', 'm_bufferIndices', 'm_visibilityChanged'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'ScatterSeriesRenderCache::~ScatterSeriesRenderCache()': the
    destructor: Python removes its C++ ScatterSeriesRenderCache by it, and
    has no other use for it.
  - Qt's 'ScatterRenderItemArray &ScatterSeriesRenderCache::renderArray()':
    gives 'QList<ScatterRenderItem>', which has no cute class yet.
  - Qt's 'QList<int> &ScatterSeriesRenderCache::updateIndices()': gives
    'QList<int>', which has no cute class yet.
  - Qt's 'QList<int> &ScatterSeriesRenderCache::bufferIndices()': gives
    'QList<int>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 leans on 'SeriesRenderCache.

  What to expect
  --------------

  - The C++ ScatterSeriesRenderCache is created at the first use, not by
    'ScatterSeriesRenderCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ScatterSeriesRenderCache back gives a copy the ritual
    made for Python, in a new cute ScatterSeriesRenderCache.
  - Each name of Qt's ScatterSeriesRenderCache that has no cute function yet,
    '__init__', 'bufferIndices', 'renderArray', 'updateIndices', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ScatterSeriesRenderCache'

  #  A C++ ScatterSeriesRenderCache Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_ScatterSeriesRenderCache'

  #  Qt's '~ScatterSeriesRenderCache()'. Naming it makes this a value class:
  #  Python owns every C++ ScatterSeriesRenderCache behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24ScatterSeriesRenderCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ScatterSeriesRenderCache, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_renderArray = Field()
  m_itemSize = Field()
  m_selectionIndexOffset = Field()
  m_staticBufferDirty = Field()
  m_oldRenderArraySize = Field()
  m_oldMeshFileName = Field()
  m_scatterBufferObj = Field()
  m_scatterBufferPoints = Field()
  m_updateIndices = Field()
  m_bufferIndices = Field()
  m_visibilityChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderArray.GET
  def _getM_renderArray(self) -> QList[ScatterRenderItem]:
    """
    Reads Qt's data member 'ScatterRenderItemArray
    ScatterSeriesRenderCache::m_renderArray' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterSeriesRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member ScatterRenderItemArray
    #      ScatterSeriesRenderCache::m_renderArray
    address = self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache13m_renderArray',
    )
    from . import ScatterRenderItem
    return QList[ScatterRenderItem]._cuteInside(address, self)

  @m_itemSize.GET
  def _getM_itemSize(self) -> float:
    """
    Reads Qt's data member 'float ScatterSeriesRenderCache::m_itemSize'.
    """
    #  reads the data member float ScatterSeriesRenderCache::m_itemSize
    return self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache10m_itemSize',
    )

  @m_selectionIndexOffset.GET
  def _getM_selectionIndexOffset(self) -> int:
    """
    Reads Qt's data member 'int
    ScatterSeriesRenderCache::m_selectionIndexOffset'.
    """
    #  reads the data member int
    #      ScatterSeriesRenderCache::m_selectionIndexOffset
    return self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache22m_selectionIndexOffset',
    )

  @m_staticBufferDirty.GET
  def _getM_staticBufferDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    ScatterSeriesRenderCache::m_staticBufferDirty'.
    """
    #  reads the data member bool
    #      ScatterSeriesRenderCache::m_staticBufferDirty
    return self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache19m_staticBufferDirty',
    )

  @m_oldRenderArraySize.GET
  def _getM_oldRenderArraySize(self) -> int:
    """
    Reads Qt's data member 'int
    ScatterSeriesRenderCache::m_oldRenderArraySize'.
    """
    #  reads the data member int
    #      ScatterSeriesRenderCache::m_oldRenderArraySize
    return self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache20m_oldRenderArraySize',
    )

  @m_oldMeshFileName.GET
  def _getM_oldMeshFileName(self) -> str:
    """
    Reads Qt's data member 'QString
    ScatterSeriesRenderCache::m_oldMeshFileName'.
    """
    #  reads the data member QString
    #      ScatterSeriesRenderCache::m_oldMeshFileName
    return self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache17m_oldMeshFileName',
    )

  @m_scatterBufferObj.GET
  def _getM_scatterBufferObj(self) -> Optional[ScatterObjectBufferHelper]:
    """
    Reads Qt's data member 'ScatterObjectBufferHelper *
    ScatterSeriesRenderCache::m_scatterBufferObj'.
    """
    #  reads the data member ScatterObjectBufferHelper *
    #      ScatterSeriesRenderCache::m_scatterBufferObj
    address = self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache18m_scatterBufferObj',
    )
    from . import ScatterObjectBufferHelper
    return ScatterObjectBufferHelper._cuteAt(address)

  @m_scatterBufferPoints.GET
  def _getM_scatterBufferPoints(self) -> Optional[ScatterPointBufferHelper]:
    """
    Reads Qt's data member 'ScatterPointBufferHelper *
    ScatterSeriesRenderCache::m_scatterBufferPoints'.
    """
    #  reads the data member ScatterPointBufferHelper *
    #      ScatterSeriesRenderCache::m_scatterBufferPoints
    address = self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache21m_scatterBufferPoints',
    )
    from . import ScatterPointBufferHelper
    return ScatterPointBufferHelper._cuteAt(address)

  @m_updateIndices.GET
  def _getM_updateIndices(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    ScatterSeriesRenderCache::m_updateIndices' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterSeriesRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      ScatterSeriesRenderCache::m_updateIndices
    address = self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache15m_updateIndices',
    )
    return QList[int]._cuteInside(address, self)

  @m_bufferIndices.GET
  def _getM_bufferIndices(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    ScatterSeriesRenderCache::m_bufferIndices' in place: what it gives stands
    for the member itself, and a change made through it changes this
    ScatterSeriesRenderCache. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      ScatterSeriesRenderCache::m_bufferIndices
    address = self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache15m_bufferIndices',
    )
    return QList[int]._cuteInside(address, self)

  @m_visibilityChanged.GET
  def _getM_visibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    ScatterSeriesRenderCache::m_visibilityChanged'.
    """
    #  reads the data member bool
    #      ScatterSeriesRenderCache::m_visibilityChanged
    return self.uglySide.call(
        'ritual_get_24ScatterSeriesRenderCache19m_visibilityChanged',
    )

  def series(self) -> Optional[QScatter3DSeries]:
    """
    Calls Qt's 'QScatter3DSeries *ScatterSeriesRenderCache::series() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#series

    Returns
    -------

    Optional[QScatter3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScatter3DSeries *ScatterSeriesRenderCache::series() const
    address = self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache6seriesEv',
    )
    from . import QScatter3DSeries
    return QScatter3DSeries._cuteAt(address)

  def itemSize(self) -> float:
    """
    Calls Qt's 'float ScatterSeriesRenderCache::itemSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#itemSize
    """
    #  float ScatterSeriesRenderCache::itemSize() const
    return self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache8itemSizeEv',
    )

  def selectionIndexOffset(self) -> int:
    """
    Calls Qt's 'int ScatterSeriesRenderCache::selectionIndexOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#selectionIndexOffset
    """
    #  int ScatterSeriesRenderCache::selectionIndexOffset() const
    return self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache20selectionIndexOffsetEv',
    )

  def staticBufferDirty(self) -> bool:
    """
    Calls Qt's 'bool ScatterSeriesRenderCache::staticBufferDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#staticBufferDirty
    """
    #  bool ScatterSeriesRenderCache::staticBufferDirty() const
    return self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache17staticBufferDirtyEv',
    )

  def oldArraySize(self) -> int:
    """
    Calls Qt's 'int ScatterSeriesRenderCache::oldArraySize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#oldArraySize
    """
    #  int ScatterSeriesRenderCache::oldArraySize() const
    return self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache12oldArraySizeEv',
    )

  def oldMeshFileName(self) -> str:
    """
    Calls Qt's 'const QString &ScatterSeriesRenderCache::oldMeshFileName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#oldMeshFileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &ScatterSeriesRenderCache::oldMeshFileName() const
    return self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache15oldMeshFileNameEv',
    )

  def bufferObject(self) -> Optional[ScatterObjectBufferHelper]:
    """
    Calls Qt's 'ScatterObjectBufferHelper
    *ScatterSeriesRenderCache::bufferObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#bufferObject

    Returns
    -------

    Optional[ScatterObjectBufferHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ScatterObjectBufferHelper *ScatterSeriesRenderCache::bufferObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache12bufferObjectEv',
    )
    from . import ScatterObjectBufferHelper
    return ScatterObjectBufferHelper._cuteAt(address)

  def bufferPoints(self) -> Optional[ScatterPointBufferHelper]:
    """
    Calls Qt's 'ScatterPointBufferHelper
    *ScatterSeriesRenderCache::bufferPoints() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#bufferPoints

    Returns
    -------

    Optional[ScatterPointBufferHelper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ScatterPointBufferHelper *ScatterSeriesRenderCache::bufferPoints()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache12bufferPointsEv',
    )
    from . import ScatterPointBufferHelper
    return ScatterPointBufferHelper._cuteAt(address)

  def visibilityChanged(self) -> bool:
    """
    Calls Qt's 'bool ScatterSeriesRenderCache::visibilityChanged() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#visibilityChanged
    """
    #  bool ScatterSeriesRenderCache::visibilityChanged() const
    return self.uglySide.call(
        'ritual_ZNK24ScatterSeriesRenderCache17visibilityChangedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderArray.SET
  def _setM_renderArray(self, value: QList[ScatterRenderItem]) -> None:
    """
    Writes Qt's data member 'ScatterRenderItemArray
    ScatterSeriesRenderCache::m_renderArray'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ScatterRenderItem
    if isinstance(value, (list, tuple)):
      value = QList[ScatterRenderItem](value)
    if not isinstance(value, QList[ScatterRenderItem]):
      raise TypeException('m_renderArray', value, QList[ScatterRenderItem])
    #  writes the data member ScatterRenderItemArray
    #      ScatterSeriesRenderCache::m_renderArray
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache13m_renderArray',
        self._valueOf(value),
    )

  @m_itemSize.SET
  def _setM_itemSize(self, value: float) -> None:
    """
    Writes Qt's data member 'float ScatterSeriesRenderCache::m_itemSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_itemSize', value, int, float)
    #  writes the data member float ScatterSeriesRenderCache::m_itemSize
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache10m_itemSize', value,
    )

  @m_selectionIndexOffset.SET
  def _setM_selectionIndexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    ScatterSeriesRenderCache::m_selectionIndexOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionIndexOffset', value, int)
    #  writes the data member int
    #      ScatterSeriesRenderCache::m_selectionIndexOffset
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache22m_selectionIndexOffset',
        value,
    )

  @m_staticBufferDirty.SET
  def _setM_staticBufferDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterSeriesRenderCache::m_staticBufferDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_staticBufferDirty', value, bool)
    #  writes the data member bool
    #      ScatterSeriesRenderCache::m_staticBufferDirty
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache19m_staticBufferDirty', value,
    )

  @m_oldRenderArraySize.SET
  def _setM_oldRenderArraySize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    ScatterSeriesRenderCache::m_oldRenderArraySize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_oldRenderArraySize', value, int)
    #  writes the data member int
    #      ScatterSeriesRenderCache::m_oldRenderArraySize
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache20m_oldRenderArraySize', value,
    )

  @m_oldMeshFileName.SET
  def _setM_oldMeshFileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    ScatterSeriesRenderCache::m_oldMeshFileName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_oldMeshFileName', value, str)
    #  writes the data member QString
    #      ScatterSeriesRenderCache::m_oldMeshFileName
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache17m_oldMeshFileName', value,
    )

  @m_scatterBufferObj.SET
  def _setM_scatterBufferObj(self, value: ScatterObjectBufferHelper) -> None:
    """
    Writes Qt's data member 'ScatterObjectBufferHelper *
    ScatterSeriesRenderCache::m_scatterBufferObj'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ScatterObjectBufferHelper
    if not isinstance(value, (ScatterObjectBufferHelper, NoneType)):
      raise TypeException(
          'm_scatterBufferObj', value, ScatterObjectBufferHelper, NoneType)
    #  writes the data member ScatterObjectBufferHelper *
    #      ScatterSeriesRenderCache::m_scatterBufferObj
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache18m_scatterBufferObj',
        self._addressOf(value),
    )

  @m_scatterBufferPoints.SET
  def _setM_scatterBufferPoints(
      self,
      value: ScatterPointBufferHelper,
  ) -> None:
    """
    Writes Qt's data member 'ScatterPointBufferHelper *
    ScatterSeriesRenderCache::m_scatterBufferPoints'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ScatterPointBufferHelper
    if not isinstance(value, (ScatterPointBufferHelper, NoneType)):
      raise TypeException(
          'm_scatterBufferPoints', value, ScatterPointBufferHelper, NoneType)
    #  writes the data member ScatterPointBufferHelper *
    #      ScatterSeriesRenderCache::m_scatterBufferPoints
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache21m_scatterBufferPoints',
        self._addressOf(value),
    )

  @m_updateIndices.SET
  def _setM_updateIndices(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    ScatterSeriesRenderCache::m_updateIndices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_updateIndices', value, QList[int])
    #  writes the data member QList<int>
    #      ScatterSeriesRenderCache::m_updateIndices
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache15m_updateIndices',
        self._valueOf(value),
    )

  @m_bufferIndices.SET
  def _setM_bufferIndices(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    ScatterSeriesRenderCache::m_bufferIndices'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_bufferIndices', value, QList[int])
    #  writes the data member QList<int>
    #      ScatterSeriesRenderCache::m_bufferIndices
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache15m_bufferIndices',
        self._valueOf(value),
    )

  @m_visibilityChanged.SET
  def _setM_visibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    ScatterSeriesRenderCache::m_visibilityChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visibilityChanged', value, bool)
    #  writes the data member bool
    #      ScatterSeriesRenderCache::m_visibilityChanged
    self.uglySide.call(
        'ritual_set_24ScatterSeriesRenderCache19m_visibilityChanged', value,
    )

  @overload(float)
  def setItemSize(self, size: float) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::setItemSize(float size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setItemSize

    Parameters
    ----------

    size : float
      Passed on as it is.
    """
    #  void ScatterSeriesRenderCache::setItemSize(float size)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache11setItemSizeEf', size,
    )

  @overload(int)
  def setSelectionIndexOffset(self, offset: int) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::setSelectionIndexOffset(int
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void ScatterSeriesRenderCache::setSelectionIndexOffset(int offset)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache23setSelectionIndexOffsetEi',
        offset,
    )

  @overload(bool)
  def setStaticBufferDirty(self, state: bool) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::setStaticBufferDirty(bool
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setStaticBufferDirty

    Parameters
    ----------

    state : bool
      Passed on as it is.
    """
    #  void ScatterSeriesRenderCache::setStaticBufferDirty(bool state)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache20setStaticBufferDirtyEb', state,
    )

  @overload(int)
  def setOldArraySize(self, size: int) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::setOldArraySize(int size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setOldArraySize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void ScatterSeriesRenderCache::setOldArraySize(int size)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache15setOldArraySizeEi', size,
    )

  @overload(str)
  def setOldMeshFileName(self, meshFileName: str) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::setOldMeshFileName(const
    QString &meshFileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setOldMeshFileName

    Parameters
    ----------

    meshFileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void ScatterSeriesRenderCache::setOldMeshFileName(const QString
    #      &meshFileName)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache18setOldMeshFileNameERK7QString',
        meshFileName,
    )

  @overload(ScatterObjectBufferHelper)
  @overload(NoneType)
  def setBufferObject(
      self,
      object: Optional[ScatterObjectBufferHelper],
  ) -> None:
    """
    Calls Qt's 'void
    ScatterSeriesRenderCache::setBufferObject(ScatterObjectBufferHelper
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setBufferObject

    Parameters
    ----------

    object : Optional[ScatterObjectBufferHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ScatterSeriesRenderCache::setBufferObject(
    #      ScatterObjectBufferHelper *object)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache15setBufferObjectEP25ScatterObj'
        'ectBufferHelper',
        self._addressOf(object),
    )

  @overload(ScatterPointBufferHelper)
  @overload(NoneType)
  def setBufferPoints(
      self,
      object: Optional[ScatterPointBufferHelper],
  ) -> None:
    """
    Calls Qt's 'void
    ScatterSeriesRenderCache::setBufferPoints(ScatterPointBufferHelper
    *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setBufferPoints

    Parameters
    ----------

    object : Optional[ScatterPointBufferHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      ScatterSeriesRenderCache::setBufferPoints(ScatterPointBufferHelper
    #      *object)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache15setBufferPointsEP24ScatterPoi'
        'ntBufferHelper',
        self._addressOf(object),
    )

  @overload(bool)
  def setVisibilityChanged(self, changed: bool) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::setVisibilityChanged(bool
    changed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#setVisibilityChanged

    Parameters
    ----------

    changed : bool
      Passed on as it is.
    """
    #  void ScatterSeriesRenderCache::setVisibilityChanged(bool changed)
    self.uglySide.call(
        'ritual_ZN24ScatterSeriesRenderCache20setVisibilityChangedEb',
        changed,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's
      'ScatterSeriesRenderCache::ScatterSeriesRenderCache(QAbstract3DSeries
      *series, Abstract3DRenderer *renderer)': leans on
      'SeriesRenderCache::populate(bool)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'ScatterSeriesRenderCache::ScatterSeriesRenderCache(const
      ScatterSeriesRenderCache &other)': leans on
      'SeriesRenderCache::populate(bool)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ScatterSeriesRenderCache.__init__' has no cute function yet. Qt's "
        "'ScatterSeriesRenderCache::ScatterSeriesRenderCache(QAbstract3DSeri"
        "es *series, Abstract3DRenderer *renderer)': leans on "
        "'SeriesRenderCache::populate(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's "
        "'ScatterSeriesRenderCache::ScatterSeriesRenderCache(const "
        "ScatterSeriesRenderCache &other)': leans on "
        "'SeriesRenderCache::populate(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(TextureHelper)
  @overload(NoneType)
  def cleanup(self, texHelper: Optional[TextureHelper]) -> None:
    """
    Calls Qt's 'void ScatterSeriesRenderCache::cleanup(TextureHelper
    *texHelper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatterseriesrendercache.html#cleanup

    Parameters
    ----------

    texHelper : Optional[TextureHelper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void ScatterSeriesRenderCache::cleanup(TextureHelper *texHelper)
    ritual = 'ritual_ZN24ScatterSeriesRenderCache7cleanupEP13TextureHelper'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24ScatterSeriesRenderCache7cleanupEP13TextureHelper')
    self.uglySide.call(ritual, self._addressOf(texHelper))

  @staticmethod
  def bufferIndices(*__, **_) -> Never:
    """
    Qt's 'QList<int> &ScatterSeriesRenderCache::bufferIndices()': gives
    'QList<int>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'ScatterSeriesRenderCache.bufferIndices' has no cute function yet. "
        "Qt's 'QList<int> &ScatterSeriesRenderCache::bufferIndices()': "
        "gives 'QList<int>', which has no cute class yet.")

  @staticmethod
  def renderArray(*__, **_) -> Never:
    """
    Qt's 'ScatterRenderItemArray &ScatterSeriesRenderCache::renderArray()':
    gives 'QList<ScatterRenderItem>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'ScatterSeriesRenderCache.renderArray' has no cute function yet. "
        "Qt's 'ScatterRenderItemArray "
        "&ScatterSeriesRenderCache::renderArray()': gives "
        "'QList<ScatterRenderItem>', which has no cute class yet.")

  @staticmethod
  def updateIndices(*__, **_) -> Never:
    """
    Qt's 'QList<int> &ScatterSeriesRenderCache::updateIndices()': gives
    'QList<int>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'ScatterSeriesRenderCache.updateIndices' has no cute function yet. "
        "Qt's 'QList<int> &ScatterSeriesRenderCache::updateIndices()': "
        "gives 'QList<int>', which has no cute class yet.")
