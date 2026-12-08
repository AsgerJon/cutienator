"""
Scatter3DRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/scatter3drenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Scatter3DRenderer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import Abstract3DRenderer, QAbstract3DAxis, QAbstract3DGraph
from . import QAbstract3DSeries, Scatter3DController

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMatrix4x4, QVector3D
  from . import Q3DCamera, Q3DScene, QScatter3DSeries, QScatterDataItem
  from . import ScatterRenderItem, SeriesRenderCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Q3DCamera = WAIT['Q3DCamera']
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']
  QMatrix4x4 = WAIT['QMatrix4x4']
  QScatter3DSeries = WAIT['QtDataVisualization:QScatter3DSeries']
  QScatterDataItem = WAIT['QtDataVisualization:QScatterDataItem']
  QVector3D = WAIT['QVector3D']
  ScatterRenderItem = WAIT['ScatterRenderItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scatter3DRenderer(Abstract3DRenderer):
  """
  The cute side of Qt's Scatter3DRenderer: a plain Python object standing in
  front of one C++ Scatter3DRenderer.

  It is built on the cute 'Abstract3DRenderer', as Qt's Scatter3DRenderer is
  built on Qt's Abstract3DRenderer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Scatter3DRenderer that has a ritual and that Python
  can call so far, 39 names in all: 'metaObject', 'tr', 'updateData',
  'updateSeries', 'createNewCache', 'updateItems', 'updateScene',
  'updateAxisLabels', 'updateAxisTitleVisibility', 'updateOptimizationHint',
  'updateMargin', 'convertPositionToTranslation', 'clickedIndex',
  'resetClickedStatus', 'render', 'updateSelectedItem', 'contextCleanup',
  'initializeOpenGL', 'fixCameraTarget', 'getVisibleItemBounds',
  'initShaders', 'initGradientShaders', 'initStaticSelectedItemShaders',
  'updateShadowQuality', 'updateTextures', 'fixMeshFileName', 'drawScene',
  'drawLabels', 'loadBackgroundMesh', 'initSelectionShader',
  'initBackgroundShaders', 'initStaticPointShaders', 'initSelectionBuffer',
  'initDepthShader', 'updateDepthBuffer', 'initPointShader',
  'calculateTranslation', 'calculateSceneScalingFactors', 'updateRenderItem'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's Scatter3DRenderer that Python
  can read are attributes, 32 in all: 'm_selectedItem', 'm_updateLabels',
  'm_dotShader', 'm_dotGradientShader', 'm_staticSelectedItemGradientShader',
  'm_staticSelectedItemShader', 'm_pointShader', 'm_depthShader',
  'm_selectionShader', 'm_backgroundShader', 'm_staticGradientPointShader',
  'm_bgrTexture', 'm_selectionTexture', 'm_depthFrameBuffer',
  'm_selectionFrameBuffer', 'm_selectionDepthBuffer',
  'm_shadowQualityToShader', 'm_shadowQualityMultiplier', 'm_scaleX',
  'm_scaleY', 'm_scaleZ', 'm_selectedItemIndex', 'm_selectedSeriesCache',
  'm_oldSelectedSeriesCache', 'm_dotSizeScale', 'm_dummyRenderItem',
  'm_maxItemSize', 'm_clickedIndex', 'm_havePointSeries', 'm_haveMeshSeries',
  'm_haveUniformColorMeshSeries', 'm_haveGradientMeshSeries'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Scatter3DRenderer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int Scatter3DRenderer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'Scatter3DRenderer::~Scatter3DRenderer()': the destructor: Python
    never removes a C++ Scatter3DRenderer.

  What has no ritual
  ------------------

  6 of the 48 functions Qt declares: 2 not a gap; 2 forbidden; 1 takes or
  gives a type that cannot be passed yet; 1 leans on 'Abstract3DRenderer.

  What to expect
  --------------

  - The C++ Scatter3DRenderer is created at the first use, not by
    'Scatter3DRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Scatter3DRenderer.
  - Qt tells when it has removed the C++ Scatter3DRenderer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Scatter3DRenderer that has no cute function yet,
    '__init__', 'selectionColorToSeriesAndIndex', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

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
    Calls Qt's 'QString Scatter3DRenderer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#tr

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
    #  QString Scatter3DRenderer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN17Scatter3DRenderer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Scatter3DRenderer'

  #  A C++ Scatter3DRenderer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Scatter3DRenderer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Scatter3DRenderer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_selectedItem = Field()
  m_updateLabels = Field()
  m_dotShader = Field()
  m_dotGradientShader = Field()
  m_staticSelectedItemGradientShader = Field()
  m_staticSelectedItemShader = Field()
  m_pointShader = Field()
  m_depthShader = Field()
  m_selectionShader = Field()
  m_backgroundShader = Field()
  m_staticGradientPointShader = Field()
  m_bgrTexture = Field()
  m_selectionTexture = Field()
  m_depthFrameBuffer = Field()
  m_selectionFrameBuffer = Field()
  m_selectionDepthBuffer = Field()
  m_shadowQualityToShader = Field()
  m_shadowQualityMultiplier = Field()
  m_scaleX = Field()
  m_scaleY = Field()
  m_scaleZ = Field()
  m_selectedItemIndex = Field()
  m_selectedSeriesCache = Field()
  m_oldSelectedSeriesCache = Field()
  m_dotSizeScale = Field()
  m_dummyRenderItem = Field()
  m_maxItemSize = Field()
  m_clickedIndex = Field()
  m_havePointSeries = Field()
  m_haveMeshSeries = Field()
  m_haveUniformColorMeshSeries = Field()
  m_haveGradientMeshSeries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selectedItem.GET
  def _getM_selectedItem(self) -> Optional[ScatterRenderItem]:
    """
    Reads Qt's data member 'ScatterRenderItem *
    Scatter3DRenderer::m_selectedItem'.
    """
    #  reads the data member ScatterRenderItem *
    #      Scatter3DRenderer::m_selectedItem
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer14m_selectedItem',
    )
    from . import ScatterRenderItem
    return ScatterRenderItem._cuteAt(address)

  @m_updateLabels.GET
  def _getM_updateLabels(self) -> bool:
    """
    Reads Qt's data member 'bool Scatter3DRenderer::m_updateLabels'.
    """
    #  reads the data member bool Scatter3DRenderer::m_updateLabels
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer14m_updateLabels',
    )

  @m_dotShader.GET
  def _getM_dotShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * Scatter3DRenderer::m_dotShader'.
    """
    #  reads the data member ShaderHelper * Scatter3DRenderer::m_dotShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer11m_dotShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_dotGradientShader.GET
  def _getM_dotGradientShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_dotGradientShader'.
    """
    #  reads the data member ShaderHelper *
    #      Scatter3DRenderer::m_dotGradientShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer19m_dotGradientShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_staticSelectedItemGradientShader.GET
  def _getM_staticSelectedItemGradientShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_staticSelectedItemGradientShader'.
    """
    #  reads the data member ShaderHelper *
    #      Scatter3DRenderer::m_staticSelectedItemGradientShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer34m_staticSelectedItemGradientShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_staticSelectedItemShader.GET
  def _getM_staticSelectedItemShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_staticSelectedItemShader'.
    """
    #  reads the data member ShaderHelper *
    #      Scatter3DRenderer::m_staticSelectedItemShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer26m_staticSelectedItemShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_pointShader.GET
  def _getM_pointShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * Scatter3DRenderer::m_pointShader'.
    """
    #  reads the data member ShaderHelper * Scatter3DRenderer::m_pointShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer13m_pointShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_depthShader.GET
  def _getM_depthShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper * Scatter3DRenderer::m_depthShader'.
    """
    #  reads the data member ShaderHelper * Scatter3DRenderer::m_depthShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer13m_depthShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_selectionShader.GET
  def _getM_selectionShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_selectionShader'.
    """
    #  reads the data member ShaderHelper *
    #      Scatter3DRenderer::m_selectionShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer17m_selectionShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_backgroundShader.GET
  def _getM_backgroundShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_backgroundShader'.
    """
    #  reads the data member ShaderHelper *
    #      Scatter3DRenderer::m_backgroundShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer18m_backgroundShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_staticGradientPointShader.GET
  def _getM_staticGradientPointShader(self) -> Optional[ShaderHelper]:
    """
    Reads Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_staticGradientPointShader'.
    """
    #  reads the data member ShaderHelper *
    #      Scatter3DRenderer::m_staticGradientPointShader
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer27m_staticGradientPointShader',
    )
    from . import ShaderHelper
    return ShaderHelper._cuteAt(address)

  @m_bgrTexture.GET
  def _getM_bgrTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint Scatter3DRenderer::m_bgrTexture'.
    """
    #  reads the data member GLuint Scatter3DRenderer::m_bgrTexture
    return self.uglySide.call('ritual_get_17Scatter3DRenderer12m_bgrTexture')

  @m_selectionTexture.GET
  def _getM_selectionTexture(self) -> int:
    """
    Reads Qt's data member 'GLuint Scatter3DRenderer::m_selectionTexture'.
    """
    #  reads the data member GLuint Scatter3DRenderer::m_selectionTexture
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer18m_selectionTexture',
    )

  @m_depthFrameBuffer.GET
  def _getM_depthFrameBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint Scatter3DRenderer::m_depthFrameBuffer'.
    """
    #  reads the data member GLuint Scatter3DRenderer::m_depthFrameBuffer
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer18m_depthFrameBuffer',
    )

  @m_selectionFrameBuffer.GET
  def _getM_selectionFrameBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint
    Scatter3DRenderer::m_selectionFrameBuffer'.
    """
    #  reads the data member GLuint Scatter3DRenderer::m_selectionFrameBuffer
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer22m_selectionFrameBuffer',
    )

  @m_selectionDepthBuffer.GET
  def _getM_selectionDepthBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint
    Scatter3DRenderer::m_selectionDepthBuffer'.
    """
    #  reads the data member GLuint Scatter3DRenderer::m_selectionDepthBuffer
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer22m_selectionDepthBuffer',
    )

  @m_shadowQualityToShader.GET
  def _getM_shadowQualityToShader(self) -> float:
    """
    Reads Qt's data member 'GLfloat
    Scatter3DRenderer::m_shadowQualityToShader'.
    """
    #  reads the data member GLfloat
    #      Scatter3DRenderer::m_shadowQualityToShader
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer23m_shadowQualityToShader',
    )

  @m_shadowQualityMultiplier.GET
  def _getM_shadowQualityMultiplier(self) -> int:
    """
    Reads Qt's data member 'GLint
    Scatter3DRenderer::m_shadowQualityMultiplier'.
    """
    #  reads the data member GLint
    #      Scatter3DRenderer::m_shadowQualityMultiplier
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer25m_shadowQualityMultiplier',
    )

  @m_scaleX.GET
  def _getM_scaleX(self) -> float:
    """
    Reads Qt's data member 'float Scatter3DRenderer::m_scaleX'.
    """
    #  reads the data member float Scatter3DRenderer::m_scaleX
    return self.uglySide.call('ritual_get_17Scatter3DRenderer8m_scaleX')

  @m_scaleY.GET
  def _getM_scaleY(self) -> float:
    """
    Reads Qt's data member 'float Scatter3DRenderer::m_scaleY'.
    """
    #  reads the data member float Scatter3DRenderer::m_scaleY
    return self.uglySide.call('ritual_get_17Scatter3DRenderer8m_scaleY')

  @m_scaleZ.GET
  def _getM_scaleZ(self) -> float:
    """
    Reads Qt's data member 'float Scatter3DRenderer::m_scaleZ'.
    """
    #  reads the data member float Scatter3DRenderer::m_scaleZ
    return self.uglySide.call('ritual_get_17Scatter3DRenderer8m_scaleZ')

  @m_selectedItemIndex.GET
  def _getM_selectedItemIndex(self) -> int:
    """
    Reads Qt's data member 'int Scatter3DRenderer::m_selectedItemIndex'.
    """
    #  reads the data member int Scatter3DRenderer::m_selectedItemIndex
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer19m_selectedItemIndex',
    )

  @m_selectedSeriesCache.GET
  def _getM_selectedSeriesCache(self) -> Optional[ScatterSeriesRenderCache]:
    """
    Reads Qt's data member 'ScatterSeriesRenderCache *
    Scatter3DRenderer::m_selectedSeriesCache'.
    """
    #  reads the data member ScatterSeriesRenderCache *
    #      Scatter3DRenderer::m_selectedSeriesCache
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer21m_selectedSeriesCache',
    )
    from . import ScatterSeriesRenderCache
    return ScatterSeriesRenderCache._cuteAt(address)

  @m_oldSelectedSeriesCache.GET
  def _getM_oldSelectedSeriesCache(
      self,
  ) -> Optional[ScatterSeriesRenderCache]:
    """
    Reads Qt's data member 'ScatterSeriesRenderCache *
    Scatter3DRenderer::m_oldSelectedSeriesCache'.
    """
    #  reads the data member ScatterSeriesRenderCache *
    #      Scatter3DRenderer::m_oldSelectedSeriesCache
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer24m_oldSelectedSeriesCache',
    )
    from . import ScatterSeriesRenderCache
    return ScatterSeriesRenderCache._cuteAt(address)

  @m_dotSizeScale.GET
  def _getM_dotSizeScale(self) -> float:
    """
    Reads Qt's data member 'GLfloat Scatter3DRenderer::m_dotSizeScale'.
    """
    #  reads the data member GLfloat Scatter3DRenderer::m_dotSizeScale
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer14m_dotSizeScale',
    )

  @m_dummyRenderItem.GET
  def _getM_dummyRenderItem(self) -> ScatterRenderItem:
    """
    Reads Qt's data member 'ScatterRenderItem
    Scatter3DRenderer::m_dummyRenderItem' in place: what it gives stands for
    the member itself, and a change made through it changes this
    Scatter3DRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member ScatterRenderItem
    #      Scatter3DRenderer::m_dummyRenderItem
    address = self.uglySide.call(
        'ritual_get_17Scatter3DRenderer17m_dummyRenderItem',
    )
    from . import ScatterRenderItem
    return ScatterRenderItem._cuteInside(address, self)

  @m_maxItemSize.GET
  def _getM_maxItemSize(self) -> float:
    """
    Reads Qt's data member 'GLfloat Scatter3DRenderer::m_maxItemSize'.
    """
    #  reads the data member GLfloat Scatter3DRenderer::m_maxItemSize
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer13m_maxItemSize',
    )

  @m_clickedIndex.GET
  def _getM_clickedIndex(self) -> int:
    """
    Reads Qt's data member 'int Scatter3DRenderer::m_clickedIndex'.
    """
    #  reads the data member int Scatter3DRenderer::m_clickedIndex
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer14m_clickedIndex',
    )

  @m_havePointSeries.GET
  def _getM_havePointSeries(self) -> bool:
    """
    Reads Qt's data member 'bool Scatter3DRenderer::m_havePointSeries'.
    """
    #  reads the data member bool Scatter3DRenderer::m_havePointSeries
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer17m_havePointSeries',
    )

  @m_haveMeshSeries.GET
  def _getM_haveMeshSeries(self) -> bool:
    """
    Reads Qt's data member 'bool Scatter3DRenderer::m_haveMeshSeries'.
    """
    #  reads the data member bool Scatter3DRenderer::m_haveMeshSeries
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer16m_haveMeshSeries',
    )

  @m_haveUniformColorMeshSeries.GET
  def _getM_haveUniformColorMeshSeries(self) -> bool:
    """
    Reads Qt's data member 'bool
    Scatter3DRenderer::m_haveUniformColorMeshSeries'.
    """
    #  reads the data member bool
    #      Scatter3DRenderer::m_haveUniformColorMeshSeries
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer28m_haveUniformColorMeshSeries',
    )

  @m_haveGradientMeshSeries.GET
  def _getM_haveGradientMeshSeries(self) -> bool:
    """
    Reads Qt's data member 'bool
    Scatter3DRenderer::m_haveGradientMeshSeries'.
    """
    #  reads the data member bool Scatter3DRenderer::m_haveGradientMeshSeries
    return self.uglySide.call(
        'ritual_get_17Scatter3DRenderer24m_haveGradientMeshSeries',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Scatter3DRenderer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Scatter3DRenderer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17Scatter3DRenderer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def clickedIndex(self) -> int:
    """
    Calls Qt's 'int Scatter3DRenderer::clickedIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#clickedIndex
    """
    #  int Scatter3DRenderer::clickedIndex() const
    return self.uglySide.call(
        'ritual_ZNK17Scatter3DRenderer12clickedIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selectedItem.SET
  def _setM_selectedItem(self, value: ScatterRenderItem) -> None:
    """
    Writes Qt's data member 'ScatterRenderItem *
    Scatter3DRenderer::m_selectedItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ScatterRenderItem
    if not isinstance(value, (ScatterRenderItem, NoneType)):
      raise TypeException(
          'm_selectedItem', value, ScatterRenderItem, NoneType)
    #  writes the data member ScatterRenderItem *
    #      Scatter3DRenderer::m_selectedItem
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer14m_selectedItem',
        self._addressOf(value),
    )

  @m_updateLabels.SET
  def _setM_updateLabels(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Scatter3DRenderer::m_updateLabels'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updateLabels', value, bool)
    #  writes the data member bool Scatter3DRenderer::m_updateLabels
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer14m_updateLabels', value,
    )

  @m_dotShader.SET
  def _setM_dotShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper * Scatter3DRenderer::m_dotShader'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_dotShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * Scatter3DRenderer::m_dotShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer11m_dotShader',
        self._addressOf(value),
    )

  @m_dotGradientShader.SET
  def _setM_dotGradientShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_dotGradientShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_dotGradientShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Scatter3DRenderer::m_dotGradientShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer19m_dotGradientShader',
        self._addressOf(value),
    )

  @m_staticSelectedItemGradientShader.SET
  def _setM_staticSelectedItemGradientShader(
      self,
      value: ShaderHelper,
  ) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_staticSelectedItemGradientShader'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_staticSelectedItemGradientShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Scatter3DRenderer::m_staticSelectedItemGradientShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer34m_staticSelectedItemGradientShader',
        self._addressOf(value),
    )

  @m_staticSelectedItemShader.SET
  def _setM_staticSelectedItemShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_staticSelectedItemShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_staticSelectedItemShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Scatter3DRenderer::m_staticSelectedItemShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer26m_staticSelectedItemShader',
        self._addressOf(value),
    )

  @m_pointShader.SET
  def _setM_pointShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_pointShader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_pointShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * Scatter3DRenderer::m_pointShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer13m_pointShader',
        self._addressOf(value),
    )

  @m_depthShader.SET
  def _setM_depthShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_depthShader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_depthShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper * Scatter3DRenderer::m_depthShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer13m_depthShader',
        self._addressOf(value),
    )

  @m_selectionShader.SET
  def _setM_selectionShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_selectionShader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException('m_selectionShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Scatter3DRenderer::m_selectionShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer17m_selectionShader',
        self._addressOf(value),
    )

  @m_backgroundShader.SET
  def _setM_backgroundShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_backgroundShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_backgroundShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Scatter3DRenderer::m_backgroundShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer18m_backgroundShader',
        self._addressOf(value),
    )

  @m_staticGradientPointShader.SET
  def _setM_staticGradientPointShader(self, value: ShaderHelper) -> None:
    """
    Writes Qt's data member 'ShaderHelper *
    Scatter3DRenderer::m_staticGradientPointShader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ShaderHelper
    if not isinstance(value, (ShaderHelper, NoneType)):
      raise TypeException(
          'm_staticGradientPointShader', value, ShaderHelper, NoneType)
    #  writes the data member ShaderHelper *
    #      Scatter3DRenderer::m_staticGradientPointShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer27m_staticGradientPointShader',
        self._addressOf(value),
    )

  @m_bgrTexture.SET
  def _setM_bgrTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Scatter3DRenderer::m_bgrTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bgrTexture', value, int)
    #  writes the data member GLuint Scatter3DRenderer::m_bgrTexture
    self.uglySide.call('ritual_set_17Scatter3DRenderer12m_bgrTexture', value)

  @m_selectionTexture.SET
  def _setM_selectionTexture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Scatter3DRenderer::m_selectionTexture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionTexture', value, int)
    #  writes the data member GLuint Scatter3DRenderer::m_selectionTexture
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer18m_selectionTexture', value,
    )

  @m_depthFrameBuffer.SET
  def _setM_depthFrameBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint Scatter3DRenderer::m_depthFrameBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthFrameBuffer', value, int)
    #  writes the data member GLuint Scatter3DRenderer::m_depthFrameBuffer
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer18m_depthFrameBuffer', value,
    )

  @m_selectionFrameBuffer.SET
  def _setM_selectionFrameBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    Scatter3DRenderer::m_selectionFrameBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionFrameBuffer', value, int)
    #  writes the data member GLuint
    #      Scatter3DRenderer::m_selectionFrameBuffer
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer22m_selectionFrameBuffer', value,
    )

  @m_selectionDepthBuffer.SET
  def _setM_selectionDepthBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint
    Scatter3DRenderer::m_selectionDepthBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectionDepthBuffer', value, int)
    #  writes the data member GLuint
    #      Scatter3DRenderer::m_selectionDepthBuffer
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer22m_selectionDepthBuffer', value,
    )

  @m_shadowQualityToShader.SET
  def _setM_shadowQualityToShader(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat
    Scatter3DRenderer::m_shadowQualityToShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_shadowQualityToShader', value, int, float)
    #  writes the data member GLfloat
    #      Scatter3DRenderer::m_shadowQualityToShader
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer23m_shadowQualityToShader', value,
    )

  @m_shadowQualityMultiplier.SET
  def _setM_shadowQualityMultiplier(self, value: int) -> None:
    """
    Writes Qt's data member 'GLint
    Scatter3DRenderer::m_shadowQualityMultiplier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shadowQualityMultiplier', value, int)
    #  writes the data member GLint
    #      Scatter3DRenderer::m_shadowQualityMultiplier
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer25m_shadowQualityMultiplier', value,
    )

  @m_scaleX.SET
  def _setM_scaleX(self, value: float) -> None:
    """
    Writes Qt's data member 'float Scatter3DRenderer::m_scaleX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleX', value, int, float)
    #  writes the data member float Scatter3DRenderer::m_scaleX
    self.uglySide.call('ritual_set_17Scatter3DRenderer8m_scaleX', value)

  @m_scaleY.SET
  def _setM_scaleY(self, value: float) -> None:
    """
    Writes Qt's data member 'float Scatter3DRenderer::m_scaleY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleY', value, int, float)
    #  writes the data member float Scatter3DRenderer::m_scaleY
    self.uglySide.call('ritual_set_17Scatter3DRenderer8m_scaleY', value)

  @m_scaleZ.SET
  def _setM_scaleZ(self, value: float) -> None:
    """
    Writes Qt's data member 'float Scatter3DRenderer::m_scaleZ'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleZ', value, int, float)
    #  writes the data member float Scatter3DRenderer::m_scaleZ
    self.uglySide.call('ritual_set_17Scatter3DRenderer8m_scaleZ', value)

  @m_selectedItemIndex.SET
  def _setM_selectedItemIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int Scatter3DRenderer::m_selectedItemIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_selectedItemIndex', value, int)
    #  writes the data member int Scatter3DRenderer::m_selectedItemIndex
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer19m_selectedItemIndex', value,
    )

  @m_selectedSeriesCache.SET
  def _setM_selectedSeriesCache(
      self,
      value: ScatterSeriesRenderCache,
  ) -> None:
    """
    Writes Qt's data member 'ScatterSeriesRenderCache *
    Scatter3DRenderer::m_selectedSeriesCache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import ScatterSeriesRenderCache
    if not isinstance(value, (ScatterSeriesRenderCache, NoneType)):
      raise TypeException(
          'm_selectedSeriesCache', value, ScatterSeriesRenderCache, NoneType)
    #  writes the data member ScatterSeriesRenderCache *
    #      Scatter3DRenderer::m_selectedSeriesCache
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer21m_selectedSeriesCache',
        self._addressOf(value),
    )

  @m_oldSelectedSeriesCache.SET
  def _setM_oldSelectedSeriesCache(
      self,
      value: ScatterSeriesRenderCache,
  ) -> None:
    """
    Writes Qt's data member 'ScatterSeriesRenderCache *
    Scatter3DRenderer::m_oldSelectedSeriesCache'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import ScatterSeriesRenderCache
    if not isinstance(value, (ScatterSeriesRenderCache, NoneType)):
      raise TypeException(
          'm_oldSelectedSeriesCache', value, ScatterSeriesRenderCache, NoneType)
    #  writes the data member ScatterSeriesRenderCache *
    #      Scatter3DRenderer::m_oldSelectedSeriesCache
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer24m_oldSelectedSeriesCache',
        self._addressOf(value),
    )

  @m_dotSizeScale.SET
  def _setM_dotSizeScale(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Scatter3DRenderer::m_dotSizeScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dotSizeScale', value, int, float)
    #  writes the data member GLfloat Scatter3DRenderer::m_dotSizeScale
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer14m_dotSizeScale', value,
    )

  @m_dummyRenderItem.SET
  def _setM_dummyRenderItem(self, value: ScatterRenderItem) -> None:
    """
    Writes Qt's data member 'ScatterRenderItem
    Scatter3DRenderer::m_dummyRenderItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import ScatterRenderItem
    if not isinstance(value, ScatterRenderItem):
      raise TypeException('m_dummyRenderItem', value, ScatterRenderItem)
    #  writes the data member ScatterRenderItem
    #      Scatter3DRenderer::m_dummyRenderItem
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer17m_dummyRenderItem',
        self._valueOf(value),
    )

  @m_maxItemSize.SET
  def _setM_maxItemSize(self, value: float) -> None:
    """
    Writes Qt's data member 'GLfloat Scatter3DRenderer::m_maxItemSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_maxItemSize', value, int, float)
    #  writes the data member GLfloat Scatter3DRenderer::m_maxItemSize
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer13m_maxItemSize', value,
    )

  @m_clickedIndex.SET
  def _setM_clickedIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int Scatter3DRenderer::m_clickedIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_clickedIndex', value, int)
    #  writes the data member int Scatter3DRenderer::m_clickedIndex
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer14m_clickedIndex', value,
    )

  @m_havePointSeries.SET
  def _setM_havePointSeries(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Scatter3DRenderer::m_havePointSeries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_havePointSeries', value, bool)
    #  writes the data member bool Scatter3DRenderer::m_havePointSeries
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer17m_havePointSeries', value,
    )

  @m_haveMeshSeries.SET
  def _setM_haveMeshSeries(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Scatter3DRenderer::m_haveMeshSeries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveMeshSeries', value, bool)
    #  writes the data member bool Scatter3DRenderer::m_haveMeshSeries
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer16m_haveMeshSeries', value,
    )

  @m_haveUniformColorMeshSeries.SET
  def _setM_haveUniformColorMeshSeries(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Scatter3DRenderer::m_haveUniformColorMeshSeries'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveUniformColorMeshSeries', value, bool)
    #  writes the data member bool
    #      Scatter3DRenderer::m_haveUniformColorMeshSeries
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer28m_haveUniformColorMeshSeries',
        value,
    )

  @m_haveGradientMeshSeries.SET
  def _setM_haveGradientMeshSeries(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Scatter3DRenderer::m_haveGradientMeshSeries'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveGradientMeshSeries', value, bool)
    #  writes the data member bool
    #      Scatter3DRenderer::m_haveGradientMeshSeries
    self.uglySide.call(
        'ritual_set_17Scatter3DRenderer24m_haveGradientMeshSeries', value,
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
    Qt's 'Scatter3DRenderer::Scatter3DRenderer(Scatter3DController
    *controller)': leans on 'Abstract3DRenderer::needRender()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Scatter3DRenderer.__init__' has no cute function yet. Qt's "
        "'Scatter3DRenderer::Scatter3DRenderer(Scatter3DController "
        "*controller)': leans on 'Abstract3DRenderer::needRender()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def updateData(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateData()'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#updateData
    """
    #  void Scatter3DRenderer::updateData()
    ritual = 'ritual_ZN17Scatter3DRenderer10updateDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer10updateDataEv'
    self.uglySide.call(ritual)

  @overload(QList[QAbstract3DSeries])
  def updateSeries(self, seriesList: QList[QAbstract3DSeries]) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateSeries(const
    QList<QAbstract3DSeries *> &seriesList)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateSeries

    Parameters
    ----------

    seriesList : QList[QAbstract3DSeries]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Scatter3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
    #      &seriesList)
    ritual = (
        'ritual_ZN17Scatter3DRenderer12updateSeriesERK5QListIP17QAbstract3D'
        'SeriesE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer12updateSeriesERK5QListIP17QAbst'
          'ract3DSeriesE')
    self.uglySide.call(ritual, self._valueOf(seriesList))

  @overload(QAbstract3DSeries)
  @overload(NoneType)
  def createNewCache(
      self,
      series: Optional[QAbstract3DSeries],
  ) -> Optional[SeriesRenderCache]:
    """
    Calls Qt's 'SeriesRenderCache
    *Scatter3DRenderer::createNewCache(QAbstract3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#createNewCache

    Parameters
    ----------

    series : Optional[QAbstract3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[SeriesRenderCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  SeriesRenderCache *Scatter3DRenderer::createNewCache(QAbstract3DSeries
    #      *series)
    ritual = (
        'ritual_ZN17Scatter3DRenderer14createNewCacheEP17QAbstract3DSeries')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer14createNewCacheEP17QAbstract3DS'
          'eries')
    address = self.uglySide.call(ritual, self._addressOf(series))
    from . import SeriesRenderCache
    return SeriesRenderCache._cuteAt(address)

  @overload(QList[Scatter3DController.ChangeItem])
  def updateItems(
      self,
      items: QList[Scatter3DController.ChangeItem],
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateItems(const
    QList<Scatter3DController::ChangeItem> &items)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#updateItems

    Parameters
    ----------

    items : QList[Scatter3DController.ChangeItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Scatter3DRenderer::updateItems(const
    #      QList<Scatter3DController::ChangeItem> &items)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer11updateItemsERK5QListIN19Scatter3DCon'
        'troller10ChangeItemEE',
        self._valueOf(items),
    )

  @overload(Q3DScene)
  @overload(NoneType)
  def updateScene(self, scene: Optional[Q3DScene]) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateScene(Q3DScene *scene)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#updateScene

    Parameters
    ----------

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DRenderer::updateScene(Q3DScene *scene)
    ritual = 'ritual_ZN17Scatter3DRenderer11updateSceneEP8Q3DScene'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer11updateSceneEP8Q3DScene'
    self.uglySide.call(ritual, self._addressOf(scene))

  @overload(QAbstract3DAxis.AxisOrientation, QStringList)
  def updateAxisLabels(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      labels: QStringList,
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientation
    orientation, const QStringList &labels)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateAxisLabels

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    labels : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Scatter3DRenderer::updateAxisLabels(QAbstract3DAxis::
    #      AxisOrientation orientation, const QStringList &labels)
    ritual = (
        'ritual_ZN17Scatter3DRenderer16updateAxisLabelsEN15QAbstract3DAxis1'
        '5AxisOrientationERK5QListI7QStringE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer16updateAxisLabelsEN15QAbstract3'
          'DAxis15AxisOrientationERK5QListI7QStringE')
    self.uglySide.call(ritual, orientation.value, self._valueOf(labels))

  @overload(QAbstract3DAxis.AxisOrientation, bool)
  def updateAxisTitleVisibility(
      self,
      orientation: QAbstract3DAxis.AxisOrientation,
      visible: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::
    AxisOrientation orientation, bool visible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateAxisTitleVisibility

    Parameters
    ----------

    orientation : QAbstract3DAxis.AxisOrientation
      Passed on as its number.

    visible : bool
      Passed on as it is.
    """
    #  void Scatter3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::
    #      AxisOrientation orientation, bool visible)
    ritual = (
        'ritual_ZN17Scatter3DRenderer25updateAxisTitleVisibilityEN15QAbstra'
        'ct3DAxis15AxisOrientationEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer25updateAxisTitleVisibilityEN15Q'
          'Abstract3DAxis15AxisOrientationEb')
    self.uglySide.call(ritual, orientation.value, visible)

  @overload(QAbstract3DGraph.OptimizationHints)
  def updateOptimizationHint(
      self,
      hint: QAbstract3DGraph.OptimizationHints,
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DRenderer::updateOptimizationHint(QAbstract3DGraph::
    OptimizationHints hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateOptimizationHint

    Parameters
    ----------

    hint : QAbstract3DGraph.OptimizationHints
      Passed on as its number.
    """
    #  void Scatter3DRenderer::updateOptimizationHint(QAbstract3DGraph::
    #      OptimizationHints hint)
    ritual = (
        'ritual_ZN17Scatter3DRenderer22updateOptimizationHintE6QFlagsIN16QA'
        'bstract3DGraph16OptimizationHintEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer22updateOptimizationHintE6QFlags'
          'IN16QAbstract3DGraph16OptimizationHintEE')
    self.uglySide.call(ritual, hint.value)

  @overload(float)
  def updateMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateMargin(float margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void Scatter3DRenderer::updateMargin(float margin)
    ritual = 'ritual_ZN17Scatter3DRenderer12updateMarginEf'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer12updateMarginEf'
    self.uglySide.call(ritual, margin)

  @overload(QVector3D, bool)
  def convertPositionToTranslation(
      self,
      position: QVector3D,
      isAbsolute: bool,
  ) -> QVector3D:
    """
    Calls Qt's 'QVector3D
    Scatter3DRenderer::convertPositionToTranslation(const QVector3D
    &position, bool isAbsolute)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    isAbsolute : bool
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Scatter3DRenderer::convertPositionToTranslation(const
    #      QVector3D &position, bool isAbsolute)
    ritual = (
        'ritual_ZN17Scatter3DRenderer28convertPositionToTranslationERK9QVec'
        'tor3Db')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer28convertPositionToTranslationER'
          'K9QVector3Db')
    address = self.uglySide.call(ritual, self._valueOf(position), isAbsolute)
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def resetClickedStatus(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::resetClickedStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#resetClickedStatus
    """
    #  void Scatter3DRenderer::resetClickedStatus()
    self.uglySide.call('ritual_ZN17Scatter3DRenderer18resetClickedStatusEv')

  @overload(int)
  def render(self, defaultFboHandle: int) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::render(GLuint defaultFboHandle)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#render

    Parameters
    ----------

    defaultFboHandle : int
      Passed on as it is.
    """
    #  void Scatter3DRenderer::render(GLuint defaultFboHandle)
    ritual = 'ritual_ZN17Scatter3DRenderer6renderEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer6renderEj'
    self.uglySide.call(ritual, defaultFboHandle)

  @overload(int, QScatter3DSeries)
  @overload(int, NoneType)
  def updateSelectedItem(
      self,
      index: int,
      series: Optional[QScatter3DSeries],
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateSelectedItem(int index,
    QScatter3DSeries *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateSelectedItem

    Parameters
    ----------

    index : int
      Passed on as it is.

    series : Optional[QScatter3DSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Scatter3DRenderer::updateSelectedItem(int index, QScatter3DSeries
    #      *series)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer18updateSelectedItemEiP16QScatter3DSer'
        'ies',
        index, self._addressOf(series),
    )

  def contextCleanup(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::contextCleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#contextCleanup
    """
    #  void Scatter3DRenderer::contextCleanup()
    ritual = 'ritual_ZN17Scatter3DRenderer14contextCleanupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer14contextCleanupEv'
    self.uglySide.call(ritual)

  def initializeOpenGL(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initializeOpenGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initializeOpenGL
    """
    #  void Scatter3DRenderer::initializeOpenGL()
    ritual = 'ritual_ZN17Scatter3DRenderer16initializeOpenGLEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer16initializeOpenGLEv'
    self.uglySide.call(ritual)

  @overload(QVector3D)
  def fixCameraTarget(self, target: QVector3D) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::fixCameraTarget(QVector3D &target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#fixCameraTarget

    Parameters
    ----------

    target : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Scatter3DRenderer::fixCameraTarget(QVector3D &target)
    ritual = 'ritual_ZN17Scatter3DRenderer15fixCameraTargetER9QVector3D'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer15fixCameraTargetER9QVector3D')
    self.uglySide.call(ritual, self._addressOf(target))

  @overload(QVector3D, QVector3D)
  def getVisibleItemBounds(
      self,
      minBounds: QVector3D,
      maxBounds: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::getVisibleItemBounds(QVector3D
    &minBounds, QVector3D &maxBounds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#getVisibleItemBounds

    Parameters
    ----------

    minBounds : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    maxBounds : QVector3D
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Scatter3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
    #      QVector3D &maxBounds)
    ritual = (
        'ritual_ZN17Scatter3DRenderer20getVisibleItemBoundsER9QVector3DS1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer20getVisibleItemBoundsER9QVector'
          '3DS1_')
    self.uglySide.call(
        ritual, self._addressOf(minBounds), self._addressOf(maxBounds),
    )

  @overload(str, str)
  def initShaders(self, vertexShader: str, fragmentShader: str) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#initShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Scatter3DRenderer::initShaders(const QString &vertexShader, const
    #      QString &fragmentShader)
    ritual = 'ritual_ZN17Scatter3DRenderer11initShadersERK7QStringS2_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer11initShadersERK7QStringS2_'
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str)
  def initGradientShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initGradientShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initGradientShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Scatter3DRenderer::initGradientShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    ritual = (
        'ritual_ZN17Scatter3DRenderer19initGradientShadersERK7QStringS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer19initGradientShadersERK7QString'
          'S2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str, str, str)
  def initStaticSelectedItemShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
      gradientVertexShader: str,
      gradientFragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initStaticSelectedItemShaders(const
    QString &vertexShader, const QString &fragmentShader, const QString
    &gradientVertexShader, const QString &gradientFragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.

    gradientVertexShader : str
      Passed on as it is: a QString is made of it for the call.

    gradientFragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Scatter3DRenderer::initStaticSelectedItemShaders(const QString
    #      &vertexShader, const QString &fragmentShader, const QString
    #      &gradientVertexShader, const QString &gradientFragmentShader)
    ritual = (
        'ritual_ZN17Scatter3DRenderer29initStaticSelectedItemShadersERK7QSt'
        'ringS2_S2_S2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer29initStaticSelectedItemShadersE'
          'RK7QStringS2_S2_S2_')
    self.uglySide.call(
        ritual,
        vertexShader, fragmentShader, gradientVertexShader,
        gradientFragmentShader,
    )

  @overload(QAbstract3DGraph.ShadowQuality)
  def updateShadowQuality(
      self,
      quality: QAbstract3DGraph.ShadowQuality,
  ) -> None:
    """
    Calls Qt's 'void
    Scatter3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQuality
    quality)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateShadowQuality

    Parameters
    ----------

    quality : QAbstract3DGraph.ShadowQuality
      Passed on as its number.
    """
    #  void Scatter3DRenderer::updateShadowQuality(QAbstract3DGraph::
    #      ShadowQuality quality)
    ritual = (
        'ritual_ZN17Scatter3DRenderer19updateShadowQualityEN16QAbstract3DGr'
        'aph13ShadowQualityE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer19updateShadowQualityEN16QAbstra'
          'ct3DGraph13ShadowQualityE')
    self.uglySide.call(ritual, quality.value)

  def updateTextures(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateTextures
    """
    #  void Scatter3DRenderer::updateTextures()
    ritual = 'ritual_ZN17Scatter3DRenderer14updateTexturesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer14updateTexturesEv'
    self.uglySide.call(ritual)

  @overload(str, QAbstract3DSeries.Mesh)
  def fixMeshFileName(
      self,
      fileName: str,
      mesh: QAbstract3DSeries.Mesh,
  ) -> str:
    """
    Calls Qt's 'void Scatter3DRenderer::fixMeshFileName(QString &fileName,
    QAbstract3DSeries::Mesh mesh)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#fixMeshFileName

    Parameters
    ----------

    fileName : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    mesh : QAbstract3DSeries.Mesh
      Passed on as its number.

    Returns
    -------

    str
      What Qt left in 'fileName', in that order.
    """
    #  void Scatter3DRenderer::fixMeshFileName(QString &fileName,
    #      QAbstract3DSeries::Mesh mesh)
    fileName = Rituals.holdText(fileName)
    ritual = (
        'ritual_ZN17Scatter3DRenderer15fixMeshFileNameER7QStringN17QAbstrac'
        't3DSeries4MeshE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer15fixMeshFileNameER7QStringN17QA'
          'bstract3DSeries4MeshE')
    self.uglySide.call(ritual, fileName, mesh.value)
    return Rituals.releaseText(fileName)

  @overload(int)
  def drawScene(self, defaultFboHandle: int) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::drawScene(GLuint defaultFboHandle)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#drawScene

    Parameters
    ----------

    defaultFboHandle : int
      Passed on as it is.
    """
    #  void Scatter3DRenderer::drawScene(GLuint defaultFboHandle)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer9drawSceneEj', defaultFboHandle,
    )

  @overload(bool, Q3DCamera, QMatrix4x4, QMatrix4x4)
  @overload(bool, NoneType, QMatrix4x4, QMatrix4x4)
  def drawLabels(
      self,
      drawSelection: bool,
      activeCamera: Optional[Q3DCamera],
      viewMatrix: QMatrix4x4,
      projectionMatrix: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::drawLabels(bool drawSelection, const
    Q3DCamera *activeCamera, const QMatrix4x4 &viewMatrix, const QMatrix4x4
    &projectionMatrix)'.

    Qt's own words: https://doc.qt.io/qt-6/scatter3drenderer.html#drawLabels

    Parameters
    ----------

    drawSelection : bool
      Passed on as it is.

    activeCamera : Optional[Q3DCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projectionMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Scatter3DRenderer::drawLabels(bool drawSelection, const Q3DCamera
    #      *activeCamera, const QMatrix4x4 &viewMatrix, const QMatrix4x4
    #      &projectionMatrix)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer10drawLabelsEbPK9Q3DCameraRK10QMatrix4'
        'x4S5_',
        drawSelection, self._addressOf(activeCamera),
        self._valueOf(viewMatrix), self._valueOf(projectionMatrix),
    )

  def loadBackgroundMesh(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::loadBackgroundMesh()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#loadBackgroundMesh
    """
    #  void Scatter3DRenderer::loadBackgroundMesh()
    self.uglySide.call('ritual_ZN17Scatter3DRenderer18loadBackgroundMeshEv')

  def initSelectionShader(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initSelectionShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initSelectionShader
    """
    #  void Scatter3DRenderer::initSelectionShader()
    self.uglySide.call('ritual_ZN17Scatter3DRenderer19initSelectionShaderEv')

  @overload(str, str)
  def initBackgroundShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initBackgroundShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initBackgroundShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Scatter3DRenderer::initBackgroundShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    ritual = (
        'ritual_ZN17Scatter3DRenderer21initBackgroundShadersERK7QStringS2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17Scatter3DRenderer21initBackgroundShadersERK7QStri'
          'ngS2_')
    self.uglySide.call(ritual, vertexShader, fragmentShader)

  @overload(str, str)
  def initStaticPointShaders(
      self,
      vertexShader: str,
      fragmentShader: str,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initStaticPointShaders(const QString
    &vertexShader, const QString &fragmentShader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initStaticPointShaders

    Parameters
    ----------

    vertexShader : str
      Passed on as it is: a QString is made of it for the call.

    fragmentShader : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void Scatter3DRenderer::initStaticPointShaders(const QString
    #      &vertexShader, const QString &fragmentShader)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer22initStaticPointShadersERK7QStringS2_',
        vertexShader, fragmentShader,
    )

  def initSelectionBuffer(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initSelectionBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initSelectionBuffer
    """
    #  void Scatter3DRenderer::initSelectionBuffer()
    ritual = 'ritual_ZN17Scatter3DRenderer19initSelectionBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer19initSelectionBufferEv'
    self.uglySide.call(ritual)

  def initDepthShader(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initDepthShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initDepthShader
    """
    #  void Scatter3DRenderer::initDepthShader()
    self.uglySide.call('ritual_ZN17Scatter3DRenderer15initDepthShaderEv')

  def updateDepthBuffer(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateDepthBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateDepthBuffer
    """
    #  void Scatter3DRenderer::updateDepthBuffer()
    ritual = 'ritual_ZN17Scatter3DRenderer17updateDepthBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17Scatter3DRenderer17updateDepthBufferEv'
    self.uglySide.call(ritual)

  def initPointShader(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::initPointShader()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#initPointShader
    """
    #  void Scatter3DRenderer::initPointShader()
    self.uglySide.call('ritual_ZN17Scatter3DRenderer15initPointShaderEv')

  @overload(ScatterRenderItem)
  def calculateTranslation(self, item: ScatterRenderItem) -> None:
    """
    Calls Qt's 'void
    Scatter3DRenderer::calculateTranslation(ScatterRenderItem &item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#calculateTranslation

    Parameters
    ----------

    item : ScatterRenderItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Scatter3DRenderer::calculateTranslation(ScatterRenderItem &item)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer20calculateTranslationER17ScatterRende'
        'rItem',
        self._addressOf(item),
    )

  def calculateSceneScalingFactors(self) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::calculateSceneScalingFactors()'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html
    """
    #  void Scatter3DRenderer::calculateSceneScalingFactors()
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer28calculateSceneScalingFactorsEv',
    )

  @overload(QScatterDataItem, ScatterRenderItem)
  def updateRenderItem(
      self,
      dataItem: QScatterDataItem,
      renderItem: ScatterRenderItem,
  ) -> None:
    """
    Calls Qt's 'void Scatter3DRenderer::updateRenderItem(const
    QScatterDataItem &dataItem, ScatterRenderItem &renderItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/scatter3drenderer.html#updateRenderItem

    Parameters
    ----------

    dataItem : QScatterDataItem
      Passed on as a value: Qt reads the C++ QScatterDataItem, which stays
      Python's own.

    renderItem : ScatterRenderItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Scatter3DRenderer::updateRenderItem(const QScatterDataItem
    #      &dataItem, ScatterRenderItem &renderItem)
    self.uglySide.call(
        'ritual_ZN17Scatter3DRenderer16updateRenderItemERK16QScatterDataIte'
        'mR17ScatterRenderItem',
        self._valueOf(dataItem), self._addressOf(renderItem),
    )

  @staticmethod
  def selectionColorToSeriesAndIndex(*__, **_) -> Never:
    """
    Qt's 'void Scatter3DRenderer::selectionColorToSeriesAndIndex(const
    QVector4D &color, int &index, QAbstract3DSeries *&series)': takes or
    gives a type that cannot be passed yet: QAbstract3DSeries *&.
    """
    raise NotImplementedError(
        "'Scatter3DRenderer.selectionColorToSeriesAndIndex' has no cute "
        "function yet. Qt's 'void "
        "Scatter3DRenderer::selectionColorToSeriesAndIndex(const QVector4D "
        "&color, int &index, QAbstract3DSeries *&series)': takes or gives a "
        "type that cannot be passed yet: QAbstract3DSeries *&.")
