"""
SurfaceObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/surfaceobject_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SurfaceObject to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import AbstractObjectHelper

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtGui import QColor, QVector2D, QVector3D
  from . import Surface3DRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QVector2D = WAIT['QVector2D']
  QVector3D = WAIT['QVector3D']
  Surface3DRenderer = WAIT['Surface3DRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SurfaceObject(AbstractObjectHelper):
  """
  The cute side of Qt's SurfaceObject: a plain Python object standing in
  front of one C++ SurfaceObject.

  It is built on the cute 'AbstractObjectHelper', as Qt's SurfaceObject is
  built on Qt's AbstractObjectHelper, and has everything that class has.

  C++ hands a SurfaceObject around as a copy, so every C++ SurfaceObject
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's SurfaceObject that has a ritual and that Python can
  call so far, 23 names in all: 'createSmoothIndices',
  'createCoarseSubSection', 'createSmoothGridlineIndices',
  'createCoarseGridlineIndices', 'uploadBuffers', 'gridElementBuf', 'uvBuf',
  'gridIndexCount', 'vertexAt', 'clear', 'minYValue', 'maxYValue',
  'activateSurfaceTexture', 'setLineColor', 'wireframeColor',
  'createCoarseIndices', 'createNormals', 'createSmoothNormalBodyLine',
  'createSmoothNormalUpperLine', 'createSmoothNormalBodyLineItem',
  'createSmoothNormalUpperLineItem', 'normal', 'createBuffers'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  SurfaceObject that Python can read are attributes, 18 in all:
  'm_surfaceType', 'm_columns', 'm_rows', 'm_gridElementbuffer',
  'm_gridIndexCount', 'm_vertices', 'm_normals', 'm_axisCacheX',
  'm_axisCacheY', 'm_axisCacheZ', 'm_renderer', 'm_minY', 'm_maxY',
  'm_uvTextureBuffer', 'm_returnTextureBuffer', 'm_dataDimension',
  'm_oldDataDimension', 'm_wireframeColor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SurfaceObject::~SurfaceObject()': the destructor: Python removes
    its C++ SurfaceObject by it, and has no other use for it.
  - Qt's 'void SurfaceObject::smoothUVs(const QSurfaceDataArray &dataArray,
    const QSurfaceDataArray &modelArray)': names 'QSurfaceDataArray', which
    has no cute class yet.
  - Qt's 'void SurfaceObject::coarseUVs(const QSurfaceDataArray &dataArray,
    const QSurfaceDataArray &modelArray)': names 'QSurfaceDataArray', which
    has no cute class yet.
  - Qt's 'void SurfaceObject::checkDirections(const QSurfaceDataArray
    &array)': names 'QSurfaceDataArray', which has no cute class yet.

  What has no ritual
  ------------------

  7 of the 36 functions Qt declares: 7 leans on 'Abstract3DRenderer.

  What to expect
  --------------

  - The C++ SurfaceObject is created at the first use, not by
    'SurfaceObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SurfaceObject back gives a copy the ritual made for
    Python, in a new cute SurfaceObject.
  - Each name of Qt's SurfaceObject that has no cute function yet,
    'checkDirections', 'coarseUVs', 'getNormalizedVertex', 'setUpData',
    'setUpSmoothData', 'smoothUVs', 'updateCoarseItem', 'updateCoarseRow',
    'updateSmoothItem', 'updateSmoothRow', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside SurfaceObject, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DataDimension(CuteFlags):
    """
    The flags enum 'SurfaceObject::DataDimension' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'SurfaceObject::DataDimensions'.
    """

    BothAscending = 0x0
    XDescending = 0x1
    ZDescending = 0x2
    BothDescending = 0x3

  DataDimensions = DataDimension

  class SurfaceType(CuteNum):
    """
    The enum 'SurfaceObject::SurfaceType' of Qt, with the 3 names Qt gives in
    it.
    """

    SurfaceSmooth = Kee[int](0)
    SurfaceFlat = Kee[int](1)
    Undefined = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SurfaceObject'

  #  What C++ makes a SurfaceObject of, unasked, where a SurfaceObject is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a SurfaceObject is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Surface3DRenderer',)

  #  A C++ SurfaceObject Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SurfaceObject'

  #  Qt's '~SurfaceObject()'. Naming it makes this a value class: Python owns
  #  every C++ SurfaceObject behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13SurfaceObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SurfaceObject, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_surfaceType = Field()
  m_columns = Field()
  m_rows = Field()
  m_gridElementbuffer = Field()
  m_gridIndexCount = Field()
  m_vertices = Field()
  m_normals = Field()
  m_axisCacheX = Field()
  m_axisCacheY = Field()
  m_axisCacheZ = Field()
  m_renderer = Field()
  m_minY = Field()
  m_maxY = Field()
  m_uvTextureBuffer = Field()
  m_returnTextureBuffer = Field()
  m_dataDimension = Field()
  m_oldDataDimension = Field()
  m_wireframeColor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceType.GET
  def _getM_surfaceType(self) -> SurfaceType:
    """
    Reads Qt's data member 'SurfaceObject::SurfaceType
    SurfaceObject::m_surfaceType'.
    """
    #  reads the data member SurfaceType SurfaceObject::m_surfaceType
    return SurfaceObject.SurfaceType(self.uglySide.call(
        'ritual_get_13SurfaceObject13m_surfaceType',
    ))

  @m_columns.GET
  def _getM_columns(self) -> int:
    """
    Reads Qt's data member 'int SurfaceObject::m_columns'.
    """
    #  reads the data member int SurfaceObject::m_columns
    return self.uglySide.call('ritual_get_13SurfaceObject9m_columns')

  @m_rows.GET
  def _getM_rows(self) -> int:
    """
    Reads Qt's data member 'int SurfaceObject::m_rows'.
    """
    #  reads the data member int SurfaceObject::m_rows
    return self.uglySide.call('ritual_get_13SurfaceObject6m_rows')

  @m_gridElementbuffer.GET
  def _getM_gridElementbuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint SurfaceObject::m_gridElementbuffer'.
    """
    #  reads the data member GLuint SurfaceObject::m_gridElementbuffer
    return self.uglySide.call(
        'ritual_get_13SurfaceObject19m_gridElementbuffer',
    )

  @m_gridIndexCount.GET
  def _getM_gridIndexCount(self) -> int:
    """
    Reads Qt's data member 'GLuint SurfaceObject::m_gridIndexCount'.
    """
    #  reads the data member GLuint SurfaceObject::m_gridIndexCount
    return self.uglySide.call('ritual_get_13SurfaceObject16m_gridIndexCount')

  @m_vertices.GET
  def _getM_vertices(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D> SurfaceObject::m_vertices' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SurfaceObject. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QVector3D> SurfaceObject::m_vertices
    address = self.uglySide.call('ritual_get_13SurfaceObject10m_vertices')
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_normals.GET
  def _getM_normals(self) -> QList[QVector3D]:
    """
    Reads Qt's data member 'QList<QVector3D> SurfaceObject::m_normals' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SurfaceObject. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QVector3D> SurfaceObject::m_normals
    address = self.uglySide.call('ritual_get_13SurfaceObject9m_normals')
    from ..QtGui import QVector3D
    return QList[QVector3D]._cuteInside(address, self)

  @m_axisCacheX.GET
  def _getM_axisCacheX(self) -> Optional[AxisRenderCache]:
    """
    Reads Qt's data member 'AxisRenderCache & SurfaceObject::m_axisCacheX'.
    """
    #  reads the data member AxisRenderCache & SurfaceObject::m_axisCacheX
    address = self.uglySide.call('ritual_get_13SurfaceObject12m_axisCacheX')
    from . import AxisRenderCache
    return AxisRenderCache._cuteAt(address)

  @m_axisCacheY.GET
  def _getM_axisCacheY(self) -> Optional[AxisRenderCache]:
    """
    Reads Qt's data member 'AxisRenderCache & SurfaceObject::m_axisCacheY'.
    """
    #  reads the data member AxisRenderCache & SurfaceObject::m_axisCacheY
    address = self.uglySide.call('ritual_get_13SurfaceObject12m_axisCacheY')
    from . import AxisRenderCache
    return AxisRenderCache._cuteAt(address)

  @m_axisCacheZ.GET
  def _getM_axisCacheZ(self) -> Optional[AxisRenderCache]:
    """
    Reads Qt's data member 'AxisRenderCache & SurfaceObject::m_axisCacheZ'.
    """
    #  reads the data member AxisRenderCache & SurfaceObject::m_axisCacheZ
    address = self.uglySide.call('ritual_get_13SurfaceObject12m_axisCacheZ')
    from . import AxisRenderCache
    return AxisRenderCache._cuteAt(address)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[Surface3DRenderer]:
    """
    Reads Qt's data member 'Surface3DRenderer * SurfaceObject::m_renderer'.
    """
    #  reads the data member Surface3DRenderer * SurfaceObject::m_renderer
    address = self.uglySide.call('ritual_get_13SurfaceObject10m_renderer')
    from . import Surface3DRenderer
    return Surface3DRenderer._cuteAt(address)

  @m_minY.GET
  def _getM_minY(self) -> float:
    """
    Reads Qt's data member 'float SurfaceObject::m_minY'.
    """
    #  reads the data member float SurfaceObject::m_minY
    return self.uglySide.call('ritual_get_13SurfaceObject6m_minY')

  @m_maxY.GET
  def _getM_maxY(self) -> float:
    """
    Reads Qt's data member 'float SurfaceObject::m_maxY'.
    """
    #  reads the data member float SurfaceObject::m_maxY
    return self.uglySide.call('ritual_get_13SurfaceObject6m_maxY')

  @m_uvTextureBuffer.GET
  def _getM_uvTextureBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint SurfaceObject::m_uvTextureBuffer'.
    """
    #  reads the data member GLuint SurfaceObject::m_uvTextureBuffer
    return self.uglySide.call(
        'ritual_get_13SurfaceObject17m_uvTextureBuffer',
    )

  @m_returnTextureBuffer.GET
  def _getM_returnTextureBuffer(self) -> bool:
    """
    Reads Qt's data member 'bool SurfaceObject::m_returnTextureBuffer'.
    """
    #  reads the data member bool SurfaceObject::m_returnTextureBuffer
    return self.uglySide.call(
        'ritual_get_13SurfaceObject21m_returnTextureBuffer',
    )

  @m_dataDimension.GET
  def _getM_dataDimension(self) -> DataDimensions:
    """
    Reads Qt's data member 'SurfaceObject::DataDimensions
    SurfaceObject::m_dataDimension'.
    """
    #  reads the data member SurfaceObject::DataDimensions
    #      SurfaceObject::m_dataDimension
    return SurfaceObject.DataDimensions(self.uglySide.call(
        'ritual_get_13SurfaceObject15m_dataDimension',
    ))

  @m_oldDataDimension.GET
  def _getM_oldDataDimension(self) -> DataDimensions:
    """
    Reads Qt's data member 'SurfaceObject::DataDimensions
    SurfaceObject::m_oldDataDimension'.
    """
    #  reads the data member SurfaceObject::DataDimensions
    #      SurfaceObject::m_oldDataDimension
    return SurfaceObject.DataDimensions(self.uglySide.call(
        'ritual_get_13SurfaceObject18m_oldDataDimension',
    ))

  @m_wireframeColor.GET
  def _getM_wireframeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor SurfaceObject::m_wireframeColor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this SurfaceObject. It keeps this object alive while it is held.
    """
    #  reads the data member QColor SurfaceObject::m_wireframeColor
    address = self.uglySide.call(
        'ritual_get_13SurfaceObject16m_wireframeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  def minYValue(self) -> float:
    """
    Calls Qt's 'float SurfaceObject::minYValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#minYValue
    """
    #  float SurfaceObject::minYValue() const
    return self.uglySide.call('ritual_ZNK13SurfaceObject9minYValueEv')

  def maxYValue(self) -> float:
    """
    Calls Qt's 'float SurfaceObject::maxYValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#maxYValue
    """
    #  float SurfaceObject::maxYValue() const
    return self.uglySide.call('ritual_ZNK13SurfaceObject9maxYValueEv')

  def wireframeColor(self) -> QColor:
    """
    Calls Qt's 'const QColor &SurfaceObject::wireframeColor() const'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#wireframeColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  const QColor &SurfaceObject::wireframeColor() const
    address = self.uglySide.call(
        'ritual_ZNK13SurfaceObject14wireframeColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_surfaceType.SET
  def _setM_surfaceType(self, value: SurfaceType) -> None:
    """
    Writes Qt's data member 'SurfaceObject::SurfaceType
    SurfaceObject::m_surfaceType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, SurfaceObject.SurfaceType):
      raise TypeException('m_surfaceType', value, SurfaceObject.SurfaceType)
    #  writes the data member SurfaceType SurfaceObject::m_surfaceType
    self.uglySide.call(
        'ritual_set_13SurfaceObject13m_surfaceType', value.value,
    )

  @m_columns.SET
  def _setM_columns(self, value: int) -> None:
    """
    Writes Qt's data member 'int SurfaceObject::m_columns'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_columns', value, int)
    #  writes the data member int SurfaceObject::m_columns
    self.uglySide.call('ritual_set_13SurfaceObject9m_columns', value)

  @m_rows.SET
  def _setM_rows(self, value: int) -> None:
    """
    Writes Qt's data member 'int SurfaceObject::m_rows'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rows', value, int)
    #  writes the data member int SurfaceObject::m_rows
    self.uglySide.call('ritual_set_13SurfaceObject6m_rows', value)

  @m_gridElementbuffer.SET
  def _setM_gridElementbuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint SurfaceObject::m_gridElementbuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gridElementbuffer', value, int)
    #  writes the data member GLuint SurfaceObject::m_gridElementbuffer
    self.uglySide.call(
        'ritual_set_13SurfaceObject19m_gridElementbuffer', value,
    )

  @m_gridIndexCount.SET
  def _setM_gridIndexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint SurfaceObject::m_gridIndexCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_gridIndexCount', value, int)
    #  writes the data member GLuint SurfaceObject::m_gridIndexCount
    self.uglySide.call('ritual_set_13SurfaceObject16m_gridIndexCount', value)

  @m_vertices.SET
  def _setM_vertices(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D> SurfaceObject::m_vertices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_vertices', value, QList[QVector3D])
    #  writes the data member QList<QVector3D> SurfaceObject::m_vertices
    self.uglySide.call(
        'ritual_set_13SurfaceObject10m_vertices', self._valueOf(value),
    )

  @m_normals.SET
  def _setM_normals(self, value: QList[QVector3D]) -> None:
    """
    Writes Qt's data member 'QList<QVector3D> SurfaceObject::m_normals'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if isinstance(value, (list, tuple)):
      value = QList[QVector3D](value)
    if not isinstance(value, QList[QVector3D]):
      raise TypeException('m_normals', value, QList[QVector3D])
    #  writes the data member QList<QVector3D> SurfaceObject::m_normals
    self.uglySide.call(
        'ritual_set_13SurfaceObject9m_normals', self._valueOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: Surface3DRenderer) -> None:
    """
    Writes Qt's data member 'Surface3DRenderer * SurfaceObject::m_renderer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import Surface3DRenderer
    if not isinstance(value, (Surface3DRenderer, NoneType)):
      raise TypeException('m_renderer', value, Surface3DRenderer, NoneType)
    #  writes the data member Surface3DRenderer * SurfaceObject::m_renderer
    self.uglySide.call(
        'ritual_set_13SurfaceObject10m_renderer', self._addressOf(value),
    )

  @m_minY.SET
  def _setM_minY(self, value: float) -> None:
    """
    Writes Qt's data member 'float SurfaceObject::m_minY'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minY', value, int, float)
    #  writes the data member float SurfaceObject::m_minY
    self.uglySide.call('ritual_set_13SurfaceObject6m_minY', value)

  @m_maxY.SET
  def _setM_maxY(self, value: float) -> None:
    """
    Writes Qt's data member 'float SurfaceObject::m_maxY'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxY', value, int, float)
    #  writes the data member float SurfaceObject::m_maxY
    self.uglySide.call('ritual_set_13SurfaceObject6m_maxY', value)

  @m_uvTextureBuffer.SET
  def _setM_uvTextureBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint SurfaceObject::m_uvTextureBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uvTextureBuffer', value, int)
    #  writes the data member GLuint SurfaceObject::m_uvTextureBuffer
    self.uglySide.call(
        'ritual_set_13SurfaceObject17m_uvTextureBuffer', value,
    )

  @m_returnTextureBuffer.SET
  def _setM_returnTextureBuffer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SurfaceObject::m_returnTextureBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_returnTextureBuffer', value, bool)
    #  writes the data member bool SurfaceObject::m_returnTextureBuffer
    self.uglySide.call(
        'ritual_set_13SurfaceObject21m_returnTextureBuffer', value,
    )

  @m_dataDimension.SET
  def _setM_dataDimension(self, value: DataDimensions) -> None:
    """
    Writes Qt's data member 'SurfaceObject::DataDimensions
    SurfaceObject::m_dataDimension'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, SurfaceObject.DataDimensions):
      raise TypeException(
          'm_dataDimension', value, SurfaceObject.DataDimensions)
    #  writes the data member SurfaceObject::DataDimensions
    #      SurfaceObject::m_dataDimension
    self.uglySide.call(
        'ritual_set_13SurfaceObject15m_dataDimension', value.value,
    )

  @m_oldDataDimension.SET
  def _setM_oldDataDimension(self, value: DataDimensions) -> None:
    """
    Writes Qt's data member 'SurfaceObject::DataDimensions
    SurfaceObject::m_oldDataDimension'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, SurfaceObject.DataDimensions):
      raise TypeException(
          'm_oldDataDimension', value, SurfaceObject.DataDimensions)
    #  writes the data member SurfaceObject::DataDimensions
    #      SurfaceObject::m_oldDataDimension
    self.uglySide.call(
        'ritual_set_13SurfaceObject18m_oldDataDimension', value.value,
    )

  @m_wireframeColor.SET
  def _setM_wireframeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor SurfaceObject::m_wireframeColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_wireframeColor', value, QColor)
    #  writes the data member QColor SurfaceObject::m_wireframeColor
    self.uglySide.call(
        'ritual_set_13SurfaceObject16m_wireframeColor', self._valueOf(value),
    )

  @overload(QColor)
  def setLineColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void SurfaceObject::setLineColor(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#setLineColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void SurfaceObject::setLineColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject12setLineColorERK6QColor',
        self._valueOf(color),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SurfaceObject:
    """
    Gives a new SurfaceObject made by Qt's copy constructor: a C++
    SurfaceObject of its own, which Python owns, holding what this one holds.
    """
    return SurfaceObject(self)

  def __deepcopy__(self, memo: dict) -> SurfaceObject:
    """As '__copy__': C++ copies a SurfaceObject whole."""
    return SurfaceObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Surface3DRenderer)
  @overload(NoneType)
  def __init__(self, renderer: Optional[Surface3DRenderer]) -> None:
    """
    Notes what was given, for Qt's
    'SurfaceObject::SurfaceObject(Surface3DRenderer *renderer)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#SurfaceObject

    Parameters
    ----------

    renderer : Optional[Surface3DRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  SurfaceObject::SurfaceObject(Surface3DRenderer *renderer)
    self._noteCreation(SurfaceObject, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN13SurfaceObjectC1EP17Surface3DRenderer',
        self._addressOf(renderer),
    ))

  @overload(THIS)
  def __init__(self, other: SurfaceObject) -> None:
    """
    Notes what was given, for Qt's 'SurfaceObject::SurfaceObject(const
    SurfaceObject &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#SurfaceObject

    Parameters
    ----------

    other : SurfaceObject
      Passed on as a value: Qt reads the C++ SurfaceObject, which stays
      Python's own.
    """
    #  SurfaceObject::SurfaceObject(const SurfaceObject &other)
    self._noteCreation(SurfaceObject, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN13SurfaceObjectC1ERKS_',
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

  @overload(int, int, int, int)
  def createSmoothIndices(
      self,
      x: int,
      y: int,
      endX: int,
      endY: int,
  ) -> None:
    """
    Calls Qt's 'void SurfaceObject::createSmoothIndices(int x, int y, int
    endX, int endY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createSmoothIndices

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    endX : int
      Passed on as it is.

    endY : int
      Passed on as it is.
    """
    #  void SurfaceObject::createSmoothIndices(int x, int y, int endX, int
    #      endY)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject19createSmoothIndicesEiiii',
        x, y, endX, endY,
    )

  @overload(int, int, int, int)
  def createCoarseSubSection(
      self,
      x: int,
      y: int,
      columns: int,
      rows: int,
  ) -> None:
    """
    Calls Qt's 'void SurfaceObject::createCoarseSubSection(int x, int y, int
    columns, int rows)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createCoarseSubSection

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    columns : int
      Passed on as it is.

    rows : int
      Passed on as it is.
    """
    #  void SurfaceObject::createCoarseSubSection(int x, int y, int columns,
    #      int rows)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject22createCoarseSubSectionEiiii',
        x, y, columns, rows,
    )

  @overload(int, int, int, int)
  def createSmoothGridlineIndices(
      self,
      x: int,
      y: int,
      endX: int,
      endY: int,
  ) -> None:
    """
    Calls Qt's 'void SurfaceObject::createSmoothGridlineIndices(int x, int y,
    int endX, int endY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createSmoothGridlineIndices

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    endX : int
      Passed on as it is.

    endY : int
      Passed on as it is.
    """
    #  void SurfaceObject::createSmoothGridlineIndices(int x, int y, int
    #      endX, int endY)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject27createSmoothGridlineIndicesEiiii',
        x, y, endX, endY,
    )

  @overload(int, int, int, int)
  def createCoarseGridlineIndices(
      self,
      x: int,
      y: int,
      endX: int,
      endY: int,
  ) -> None:
    """
    Calls Qt's 'void SurfaceObject::createCoarseGridlineIndices(int x, int y,
    int endX, int endY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createCoarseGridlineIndices

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    endX : int
      Passed on as it is.

    endY : int
      Passed on as it is.
    """
    #  void SurfaceObject::createCoarseGridlineIndices(int x, int y, int
    #      endX, int endY)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject27createCoarseGridlineIndicesEiiii',
        x, y, endX, endY,
    )

  def uploadBuffers(self) -> None:
    """
    Calls Qt's 'void SurfaceObject::uploadBuffers()'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#uploadBuffers
    """
    #  void SurfaceObject::uploadBuffers()
    self.uglySide.call('ritual_ZN13SurfaceObject13uploadBuffersEv')

  def gridElementBuf(self) -> int:
    """
    Calls Qt's 'GLuint SurfaceObject::gridElementBuf()'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#gridElementBuf
    """
    #  GLuint SurfaceObject::gridElementBuf()
    return self.uglySide.call('ritual_ZN13SurfaceObject14gridElementBufEv')

  def uvBuf(self) -> int:
    """
    Calls Qt's 'GLuint SurfaceObject::uvBuf()'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#uvBuf
    """
    #  GLuint SurfaceObject::uvBuf()
    ritual = 'ritual_ZN13SurfaceObject5uvBufEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13SurfaceObject5uvBufEv'
    return self.uglySide.call(ritual)

  def gridIndexCount(self) -> int:
    """
    Calls Qt's 'GLuint SurfaceObject::gridIndexCount()'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#gridIndexCount
    """
    #  GLuint SurfaceObject::gridIndexCount()
    return self.uglySide.call('ritual_ZN13SurfaceObject14gridIndexCountEv')

  @overload(int, int)
  def vertexAt(self, column: int, row: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D SurfaceObject::vertexAt(int column, int row)'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#vertexAt

    Parameters
    ----------

    column : int
      Passed on as it is.

    row : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D SurfaceObject::vertexAt(int column, int row)
    address = self.uglySide.call(
        'ritual_ZN13SurfaceObject8vertexAtEii', column, row,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def clear(self) -> None:
    """
    Calls Qt's 'void SurfaceObject::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#clear
    """
    #  void SurfaceObject::clear()
    self.uglySide.call('ritual_ZN13SurfaceObject5clearEv')

  @overload(bool)
  def activateSurfaceTexture(self, value: bool) -> None:
    """
    Calls Qt's 'void SurfaceObject::activateSurfaceTexture(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#activateSurfaceTexture

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void SurfaceObject::activateSurfaceTexture(bool value)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject22activateSurfaceTextureEb', value,
    )

  @overload(int, int, int, int)
  def createCoarseIndices(
      self,
      p: int,
      row: int,
      upperRow: int,
      j: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void SurfaceObject::createCoarseIndices(GLint *indices, int
    &p, int row, int upperRow, int j)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createCoarseIndices

    Parameters
    ----------

    p : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    row : int
      Passed on as it is.

    upperRow : int
      Passed on as it is.

    j : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'indices' and 'p', in that order.
    """
    #  void SurfaceObject::createCoarseIndices(GLint *indices, int &p, int
    #      row, int upperRow, int j)
    indices = ctypes.c_int()
    p = ctypes.c_int(p)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject19createCoarseIndicesEPiRiiii',
        ctypes.addressof(indices), ctypes.addressof(p), row, upperRow, j,
    )
    return indices.value, p.value

  @overload(int, int, int, int)
  def createNormals(self, p: int, row: int, upperRow: int, j: int) -> int:
    """
    Calls Qt's 'void SurfaceObject::createNormals(int &p, int row, int
    upperRow, int j)'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#createNormals

    Parameters
    ----------

    p : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    row : int
      Passed on as it is.

    upperRow : int
      Passed on as it is.

    j : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'p', in that order.
    """
    #  void SurfaceObject::createNormals(int &p, int row, int upperRow, int
    #      j)
    p = ctypes.c_int(p)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject13createNormalsERiiii',
        ctypes.addressof(p), row, upperRow, j,
    )
    return p.value

  @overload(int, int)
  def createSmoothNormalBodyLine(self, totalIndex: int, column: int) -> int:
    """
    Calls Qt's 'void SurfaceObject::createSmoothNormalBodyLine(int
    &totalIndex, int column)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createSmoothNormalBodyLine

    Parameters
    ----------

    totalIndex : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    column : int
      Passed on as it is.

    Returns
    -------

    int
      What Qt left in 'totalIndex', in that order.
    """
    #  void SurfaceObject::createSmoothNormalBodyLine(int &totalIndex, int
    #      column)
    totalIndex = ctypes.c_int(totalIndex)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject26createSmoothNormalBodyLineERii',
        ctypes.addressof(totalIndex), column,
    )
    return totalIndex.value

  @overload(int)
  def createSmoothNormalUpperLine(self, totalIndex: int) -> int:
    """
    Calls Qt's 'void SurfaceObject::createSmoothNormalUpperLine(int
    &totalIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createSmoothNormalUpperLine

    Parameters
    ----------

    totalIndex : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    int
      What Qt left in 'totalIndex', in that order.
    """
    #  void SurfaceObject::createSmoothNormalUpperLine(int &totalIndex)
    totalIndex = ctypes.c_int(totalIndex)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject27createSmoothNormalUpperLineERi',
        ctypes.addressof(totalIndex),
    )
    return totalIndex.value

  @overload(int, int)
  def createSmoothNormalBodyLineItem(self, x: int, y: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D SurfaceObject::createSmoothNormalBodyLineItem(int
    x, int y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createSmoothNormalBodyLineItem

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D SurfaceObject::createSmoothNormalBodyLineItem(int x, int y)
    address = self.uglySide.call(
        'ritual_ZN13SurfaceObject30createSmoothNormalBodyLineItemEii', x, y,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(int, int)
  def createSmoothNormalUpperLineItem(self, x: int, y: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D SurfaceObject::createSmoothNormalUpperLineItem(int
    x, int y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/surfaceobject.html#createSmoothNormalUpperLineItem

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D SurfaceObject::createSmoothNormalUpperLineItem(int x, int y)
    address = self.uglySide.call(
        'ritual_ZN13SurfaceObject31createSmoothNormalUpperLineItemEii', x, y,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QVector3D, QVector3D, QVector3D)
  def normal(self, a: QVector3D, b: QVector3D, c: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D SurfaceObject::normal(const QVector3D &a, const
    QVector3D &b, const QVector3D &c)'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#normal

    Parameters
    ----------

    a : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    b : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    c : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D SurfaceObject::normal(const QVector3D &a, const QVector3D
    #      &b, const QVector3D &c)
    address = self.uglySide.call(
        'ritual_ZN13SurfaceObject6normalERK9QVector3DS2_S2_',
        self._valueOf(a), self._valueOf(b), self._valueOf(c),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QList[QVector3D], QList[QVector2D], QList[QVector3D], object)
  def createBuffers(
      self,
      vertices: QList[QVector3D],
      uvs: QList[QVector2D],
      normals: QList[QVector3D],
      indices: object,
  ) -> None:
    """
    Calls Qt's 'void SurfaceObject::createBuffers(const QList<QVector3D>
    &vertices, const QList<QVector2D> &uvs, const QList<QVector3D> &normals,
    const GLint *indices)'.

    Qt's own words: https://doc.qt.io/qt-6/surfaceobject.html#createBuffers

    Parameters
    ----------

    vertices : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    uvs : QList[QVector2D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    normals : QList[QVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    indices : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void SurfaceObject::createBuffers(const QList<QVector3D> &vertices,
    #      const QList<QVector2D> &uvs, const QList<QVector3D> &normals,
    #      const GLint *indices)
    indices = self._memoryOf(indices, ctypes.c_int, False)
    self.uglySide.call(
        'ritual_ZN13SurfaceObject13createBuffersERK5QListI9QVector3DERKS0_I'
        '9QVector2DES4_PKi',
        self._valueOf(vertices), self._valueOf(uvs), self._valueOf(normals),
        indices[0],
    )

  @staticmethod
  def checkDirections(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::checkDirections(const QSurfaceDataArray
    &array)': names 'QSurfaceDataArray', which has no cute class yet.
    """
    raise NotImplementedError(
        "'SurfaceObject.checkDirections' has no cute function yet. Qt's "
        "'void SurfaceObject::checkDirections(const QSurfaceDataArray "
        "&array)': names 'QSurfaceDataArray', which has no cute class yet.")

  @staticmethod
  def coarseUVs(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::coarseUVs(const QSurfaceDataArray &dataArray,
    const QSurfaceDataArray &modelArray)': names 'QSurfaceDataArray', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'SurfaceObject.coarseUVs' has no cute function yet. Qt's 'void "
        "SurfaceObject::coarseUVs(const QSurfaceDataArray &dataArray, const "
        "QSurfaceDataArray &modelArray)': names 'QSurfaceDataArray', which "
        "has no cute class yet.")

  @staticmethod
  def getNormalizedVertex(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::getNormalizedVertex(const QSurfaceDataItem
    &data, QVector3D &vertex, bool polar, bool flipXZ)': leans on
    'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, float&)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.getNormalizedVertex' has no cute function yet. Qt's "
        "'void SurfaceObject::getNormalizedVertex(const QSurfaceDataItem "
        "&data, QVector3D &vertex, bool polar, bool flipXZ)': leans on "
        "'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, "
        "float&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def setUpData(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::setUpData(const QSurfaceDataArray &dataArray,
    const QRect &space, bool changeGeometry, bool polar, bool flipXZ)': leans
    on 'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&,
    float&) const', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.setUpData' has no cute function yet. Qt's 'void "
        "SurfaceObject::setUpData(const QSurfaceDataArray &dataArray, const "
        "QRect &space, bool changeGeometry, bool polar, bool flipXZ)': "
        "leans on 'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, "
        "float&, float&) const', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setUpSmoothData(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::setUpSmoothData(const QSurfaceDataArray
    &dataArray, const QRect &space, bool changeGeometry, bool polar, bool
    flipXZ)': leans on 'Abstract3DRenderer::calculatePolarXZ(QVector3D
    const&, float&, float&) const', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.setUpSmoothData' has no cute function yet. Qt's "
        "'void SurfaceObject::setUpSmoothData(const QSurfaceDataArray "
        "&dataArray, const QRect &space, bool changeGeometry, bool polar, "
        "bool flipXZ)': leans on "
        "'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, "
        "float&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def smoothUVs(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::smoothUVs(const QSurfaceDataArray &dataArray,
    const QSurfaceDataArray &modelArray)': names 'QSurfaceDataArray', which
    has no cute class yet.
    """
    raise NotImplementedError(
        "'SurfaceObject.smoothUVs' has no cute function yet. Qt's 'void "
        "SurfaceObject::smoothUVs(const QSurfaceDataArray &dataArray, const "
        "QSurfaceDataArray &modelArray)': names 'QSurfaceDataArray', which "
        "has no cute class yet.")

  @staticmethod
  def updateCoarseItem(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::updateCoarseItem(const QSurfaceDataArray
    &dataArray, int row, int column, bool polar)': leans on
    'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, float&)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.updateCoarseItem' has no cute function yet. Qt's "
        "'void SurfaceObject::updateCoarseItem(const QSurfaceDataArray "
        "&dataArray, int row, int column, bool polar)': leans on "
        "'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, "
        "float&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateCoarseRow(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::updateCoarseRow(const QSurfaceDataArray
    &dataArray, int rowIndex, bool polar)': leans on
    'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, float&)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.updateCoarseRow' has no cute function yet. Qt's "
        "'void SurfaceObject::updateCoarseRow(const QSurfaceDataArray "
        "&dataArray, int rowIndex, bool polar)': leans on "
        "'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, "
        "float&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateSmoothItem(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::updateSmoothItem(const QSurfaceDataArray
    &dataArray, int row, int column, bool polar)': leans on
    'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, float&)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.updateSmoothItem' has no cute function yet. Qt's "
        "'void SurfaceObject::updateSmoothItem(const QSurfaceDataArray "
        "&dataArray, int row, int column, bool polar)': leans on "
        "'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, "
        "float&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateSmoothRow(*__, **_) -> Never:
    """
    Qt's 'void SurfaceObject::updateSmoothRow(const QSurfaceDataArray
    &dataArray, int startRow, bool polar)': leans on
    'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, float&)
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'SurfaceObject.updateSmoothRow' has no cute function yet. Qt's "
        "'void SurfaceObject::updateSmoothRow(const QSurfaceDataArray "
        "&dataArray, int startRow, bool polar)': leans on "
        "'Abstract3DRenderer::calculatePolarXZ(QVector3D const&, float&, "
        "float&) const', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
