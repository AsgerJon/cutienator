"""
QSSGSubsetRenderable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSubsetRenderable to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSSGRenderableObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGRenderGraphObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGSubsetRenderable(QSSGRenderableObject):
  """
  The cute side of Qt's QSSGSubsetRenderable: a plain Python object standing
  in front of one C++ QSSGSubsetRenderable.

  It is built on the cute 'QSSGRenderableObject', as Qt's
  QSSGSubsetRenderable is built on Qt's QSSGRenderableObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGSubsetRenderable that has a ritual and that
  Python can call so far, 1 name in all: 'getMaterial'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QSSGSubsetRenderable that Python can read are
  attributes, 11 in all: 'reflectionProbeIndex',
  'distanceFromReflectionProbe', 'subsetLevelOfDetail', 'reflectionProbe',
  'renderer', 'modelContext', 'subset', 'instanceBuffer', 'opacity',
  'material', 'firstImage'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSubsetRenderable::QSSGSubsetRenderable(Type type,
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    QSSGRenderer *rendr, const QSSGRenderSubset &inSubset, const
    QSSGModelContext &inModelContext, float inOpacity, quint32
    inSubsetLevelOfDetail, const QSSGRenderGraphObject &mat,
    QSSGRenderableImage *inFirstImage, QSSGShaderDefaultMaterialKey
    inShaderKey, const QSSGShaderLightListView &inLights, bool
    anyLightHasShadows)': takes a type Python has no way to hand over yet.
  - Qt's 'reads the data member const QSSGShaderLightListView &
    QSSGSubsetRenderable::lights': gives 'QSSGDataView<QSSGShaderLight>',
    which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGSubsetRenderable is created at the first use, not by
    'QSSGSubsetRenderable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGSubsetRenderable.
  - Each name of Qt's QSSGSubsetRenderable that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QSSGSubsetRenderable, each a class in here
  #  as in C++.

  class RhiPassData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGSubsetRenderable::RhiPassData: a plain Python
    object standing in front of one C++ QSSGSubsetRenderable::RhiPassData.

    C++ hands a QSSGSubsetRenderable::RhiPassData around as a copy, so every
    C++ QSSGSubsetRenderable::RhiPassData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGSubsetRenderable::RhiPassData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGSubsetRenderable::RhiPassData that Python can read are attributes, 2
    in all: 'pipeline', 'srb'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGSubsetRenderable::RhiPassData::~RhiPassData()': the
      destructor: Python removes its C++ QSSGSubsetRenderable::RhiPassData by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGSubsetRenderable::RhiPassData is created at the first use,
      not by 'QSSGSubsetRenderable::RhiPassData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGSubsetRenderable::RhiPassData back gives a copy
      the ritual made for Python, in a new cute
      QSSGSubsetRenderable::RhiPassData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGSubsetRenderable::RhiPassData'

    #  Qt's '~QSSGSubsetRenderable::RhiPassData()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGSubsetRenderable::RhiPassData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QSSGSubsetRenderable11RhiPassDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGSubsetRenderable::RhiPassData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pipeline = Field()
    srb = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pipeline.GET
    def _getPipeline(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSSGSubsetRenderable::RhiPassData::pipeline'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSSGSubsetRenderable::RhiPassData::pipeline
      address = self.uglySide.call(
          'ritual_get_20QSSGSubsetRenderable11RhiPassData8pipeline',
      )
      from ..QtGui import QRhiGraphicsPipeline
      return QRhiGraphicsPipeline._cuteAt(address)

    @srb.GET
    def _getSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSSGSubsetRenderable::RhiPassData::srb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSSGSubsetRenderable::RhiPassData::srb
      address = self.uglySide.call(
          'ritual_get_20QSSGSubsetRenderable11RhiPassData3srb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pipeline.SET
    def _setPipeline(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSSGSubsetRenderable::RhiPassData::pipeline'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiGraphicsPipeline
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException(
            'pipeline', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSSGSubsetRenderable::RhiPassData::pipeline
      self.uglySide.call(
          'ritual_set_20QSSGSubsetRenderable11RhiPassData8pipeline',
          self._addressOf(value),
      )

    @srb.SET
    def _setSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSSGSubsetRenderable::RhiPassData::srb'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'srb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSSGSubsetRenderable::RhiPassData::srb
      self.uglySide.call(
          'ritual_set_20QSSGSubsetRenderable11RhiPassData3srb',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RhiPassData:
      """
      Gives a new QSSGSubsetRenderable::RhiPassData made by Qt's copy
      constructor: a C++ QSSGSubsetRenderable::RhiPassData of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGSubsetRenderable.RhiPassData(self)

    def __deepcopy__(self, memo: dict) -> RhiPassData:
      """As '__copy__': C++ copies a QSSGSubsetRenderable::RhiPassData whole."""
      return QSSGSubsetRenderable.RhiPassData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGSubsetRenderable::RhiPassData::RhiPassData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgsubsetrenderable-rhipassdata.html
      """
      #  QSSGSubsetRenderable::RhiPassData::RhiPassData()
      self._noteCreation(
          QSSGSubsetRenderable.RhiPassData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN20QSSGSubsetRenderable11RhiPassDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGSubsetRenderable.RhiPassData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGSubsetRenderable::RhiPassData::RhiPassData(const
      QSSGSubsetRenderable::RhiPassData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgsubsetrenderable-rhipassdata.html

      Parameters
      ----------

      other : QSSGSubsetRenderable.RhiPassData
        Passed on as a value: Qt reads the C++
        QSSGSubsetRenderable::RhiPassData, which stays Python's own.
      """
      #  QSSGSubsetRenderable::RhiPassData::RhiPassData(const
      #      QSSGSubsetRenderable::RhiPassData &other)
      self._noteCreation(
          QSSGSubsetRenderable.RhiPassData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN20QSSGSubsetRenderable11RhiPassDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSubsetRenderable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSubsetRenderable, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  reflectionProbeIndex = Field()
  distanceFromReflectionProbe = Field()
  subsetLevelOfDetail = Field()
  reflectionProbe = Field()
  renderer = Field()
  modelContext = Field()
  subset = Field()
  instanceBuffer = Field()
  opacity = Field()
  material = Field()
  firstImage = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectionProbeIndex.GET
  def _getReflectionProbeIndex(self) -> int:
    """
    Reads Qt's data member 'int QSSGSubsetRenderable::reflectionProbeIndex'.
    """
    #  reads the data member int QSSGSubsetRenderable::reflectionProbeIndex
    return self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable20reflectionProbeIndex',
    )

  @distanceFromReflectionProbe.GET
  def _getDistanceFromReflectionProbe(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGSubsetRenderable::distanceFromReflectionProbe'.
    """
    #  reads the data member float
    #      QSSGSubsetRenderable::distanceFromReflectionProbe
    return self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable27distanceFromReflectionProbe',
    )

  @subsetLevelOfDetail.GET
  def _getSubsetLevelOfDetail(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGSubsetRenderable::subsetLevelOfDetail'.
    """
    #  reads the data member quint32
    #      QSSGSubsetRenderable::subsetLevelOfDetail
    return self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable19subsetLevelOfDetail',
    )

  @reflectionProbe.GET
  def _getReflectionProbe(self) -> QSSGShaderReflectionProbe:
    """
    Reads Qt's data member 'QSSGShaderReflectionProbe
    QSSGSubsetRenderable::reflectionProbe' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGSubsetRenderable. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderReflectionProbe
    #      QSSGSubsetRenderable::reflectionProbe
    address = self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable15reflectionProbe',
    )
    from . import QSSGShaderReflectionProbe
    return QSSGShaderReflectionProbe._cuteInside(address, self)

  @renderer.GET
  def _getRenderer(self) -> Optional[QSSGRenderer]:
    """
    Reads Qt's data member 'QSSGRenderer * QSSGSubsetRenderable::renderer'.
    """
    #  reads the data member QSSGRenderer * QSSGSubsetRenderable::renderer
    address = self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable8renderer',
    )
    from . import QSSGRenderer
    return QSSGRenderer._cuteAt(address)

  @modelContext.GET
  def _getModelContext(self) -> Optional[QSSGModelContext]:
    """
    Reads Qt's data member 'const QSSGModelContext &
    QSSGSubsetRenderable::modelContext'.
    """
    #  reads the data member const QSSGModelContext &
    #      QSSGSubsetRenderable::modelContext
    address = self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable12modelContext',
    )
    from . import QSSGModelContext
    return QSSGModelContext._cuteAt(address)

  @subset.GET
  def _getSubset(self) -> QSSGRenderSubset:
    """
    Reads Qt's data member 'const QSSGRenderSubset &
    QSSGSubsetRenderable::subset'.
    """
    #  reads the data member const QSSGRenderSubset &
    #      QSSGSubsetRenderable::subset
    address = self.uglySide.call('ritual_get_20QSSGSubsetRenderable6subset')
    from . import QSSGRenderSubset
    return QSSGRenderSubset._cuteOwning(address)

  @instanceBuffer.GET
  def _getInstanceBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSSGSubsetRenderable::instanceBuffer'.
    """
    #  reads the data member QRhiBuffer *
    #      QSSGSubsetRenderable::instanceBuffer
    address = self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable14instanceBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'float QSSGSubsetRenderable::opacity'.
    """
    #  reads the data member float QSSGSubsetRenderable::opacity
    return self.uglySide.call('ritual_get_20QSSGSubsetRenderable7opacity')

  @material.GET
  def _getMaterial(self) -> Optional[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'const QSSGRenderGraphObject &
    QSSGSubsetRenderable::material'.
    """
    #  reads the data member const QSSGRenderGraphObject &
    #      QSSGSubsetRenderable::material
    address = self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable8material',
    )
    from . import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  @firstImage.GET
  def _getFirstImage(self) -> Optional[QSSGRenderableImage]:
    """
    Reads Qt's data member 'QSSGRenderableImage *
    QSSGSubsetRenderable::firstImage'.
    """
    #  reads the data member QSSGRenderableImage *
    #      QSSGSubsetRenderable::firstImage
    address = self.uglySide.call(
        'ritual_get_20QSSGSubsetRenderable10firstImage',
    )
    from . import QSSGRenderableImage
    return QSSGRenderableImage._cuteAt(address)

  def getMaterial(self) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'const QSSGRenderGraphObject
    &QSSGSubsetRenderable::getMaterial() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgsubsetrenderable.html#getMaterial

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QSSGRenderGraphObject &QSSGSubsetRenderable::getMaterial() const
    address = self.uglySide.call(
        'ritual_ZNK20QSSGSubsetRenderable11getMaterialEv',
    )
    from . import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reflectionProbeIndex.SET
  def _setReflectionProbeIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGSubsetRenderable::reflectionProbeIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reflectionProbeIndex', value, int)
    #  writes the data member int QSSGSubsetRenderable::reflectionProbeIndex
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable20reflectionProbeIndex', value,
    )

  @distanceFromReflectionProbe.SET
  def _setDistanceFromReflectionProbe(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGSubsetRenderable::distanceFromReflectionProbe'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('distanceFromReflectionProbe', value, int, float)
    #  writes the data member float
    #      QSSGSubsetRenderable::distanceFromReflectionProbe
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable27distanceFromReflectionProbe',
        value,
    )

  @subsetLevelOfDetail.SET
  def _setSubsetLevelOfDetail(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGSubsetRenderable::subsetLevelOfDetail'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subsetLevelOfDetail', value, int)
    #  writes the data member quint32
    #      QSSGSubsetRenderable::subsetLevelOfDetail
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable19subsetLevelOfDetail', value,
    )

  @reflectionProbe.SET
  def _setReflectionProbe(self, value: QSSGShaderReflectionProbe) -> None:
    """
    Writes Qt's data member 'QSSGShaderReflectionProbe
    QSSGSubsetRenderable::reflectionProbe'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGShaderReflectionProbe
    if not isinstance(value, QSSGShaderReflectionProbe):
      raise TypeException(
          'reflectionProbe', value, QSSGShaderReflectionProbe)
    #  writes the data member QSSGShaderReflectionProbe
    #      QSSGSubsetRenderable::reflectionProbe
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable15reflectionProbe',
        self._valueOf(value),
    )

  @renderer.SET
  def _setRenderer(self, value: QSSGRenderer) -> None:
    """
    Writes Qt's data member 'QSSGRenderer * QSSGSubsetRenderable::renderer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderer
    if not isinstance(value, (QSSGRenderer, NoneType)):
      raise TypeException('renderer', value, QSSGRenderer, NoneType)
    #  writes the data member QSSGRenderer * QSSGSubsetRenderable::renderer
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable8renderer', self._addressOf(value),
    )

  @instanceBuffer.SET
  def _setInstanceBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSSGSubsetRenderable::instanceBuffer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('instanceBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSSGSubsetRenderable::instanceBuffer
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable14instanceBuffer',
        self._addressOf(value),
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGSubsetRenderable::opacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member float QSSGSubsetRenderable::opacity
    self.uglySide.call('ritual_set_20QSSGSubsetRenderable7opacity', value)

  @firstImage.SET
  def _setFirstImage(self, value: QSSGRenderableImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderableImage *
    QSSGSubsetRenderable::firstImage'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderableImage
    if not isinstance(value, (QSSGRenderableImage, NoneType)):
      raise TypeException('firstImage', value, QSSGRenderableImage, NoneType)
    #  writes the data member QSSGRenderableImage *
    #      QSSGSubsetRenderable::firstImage
    self.uglySide.call(
        'ritual_set_20QSSGSubsetRenderable10firstImage',
        self._addressOf(value),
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
    Qt's 'QSSGSubsetRenderable::QSSGSubsetRenderable(Type type,
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    QSSGRenderer *rendr, const QSSGRenderSubset &inSubset, const
    QSSGModelContext &inModelContext, float inOpacity, quint32
    inSubsetLevelOfDetail, const QSSGRenderGraphObject &mat,
    QSSGRenderableImage *inFirstImage, QSSGShaderDefaultMaterialKey
    inShaderKey, const QSSGShaderLightListView &inLights, bool
    anyLightHasShadows)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGSubsetRenderable.__init__' has no cute function yet. Qt's "
        "'QSSGSubsetRenderable::QSSGSubsetRenderable(Type type, "
        "QSSGRenderableObjectFlags inFlags, const QVector3D "
        "&inWorldCenterPt, QSSGRenderer *rendr, const QSSGRenderSubset "
        "&inSubset, const QSSGModelContext &inModelContext, float "
        "inOpacity, quint32 inSubsetLevelOfDetail, const "
        "QSSGRenderGraphObject &mat, QSSGRenderableImage *inFirstImage, "
        "QSSGShaderDefaultMaterialKey inShaderKey, const "
        "QSSGShaderLightListView &inLights, bool anyLightHasShadows)': "
        "takes a type Python has no way to hand over yet.")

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
