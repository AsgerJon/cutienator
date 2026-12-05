"""
QSSGReflectionMapEntry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderreflectionmap_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGReflectionMapEntry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap
from ..QtQuick3DUtils import QSSGRenderTextureCubeFace
from . import QSSGRenderReflectionProbe

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QRhiRenderBuffer, QRhiTexture
  from . import QSSGRhiContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiRenderBuffer = WAIT['QRhiRenderBuffer']
  QRhiTexture = WAIT['QRhiTexture']
  QSSGRhiContext = WAIT['QSSGRhiContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGReflectionMapEntry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGReflectionMapEntry: a plain Python object
  standing in front of one C++ QSSGReflectionMapEntry.

  C++ hands a QSSGReflectionMapEntry around as a copy, so every C++
  QSSGReflectionMapEntry behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGReflectionMapEntry that has a ritual and that
  Python can call so far, 4 names in all: 'withRhiTexturedCubeMap',
  'withRhiCubeMap', 'renderMips', 'destroyRhiResources'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGReflectionMapEntry that Python can read are attributes, 21 in all:
  'm_probeIndex', 'm_rhiCube', 'm_rhiPrefilteredCube', 'm_rhiDepthStencil',
  'm_rhiRenderPassDesc', 'm_prefilterPipeline', 'm_irradiancePipeline',
  'm_prefilterSrb', 'm_irradianceSrb', 'm_prefilterVertBuffer',
  'm_prefilterFragBuffer', 'm_irradianceFragBuffer',
  'm_rhiPrefilterRenderPassDesc', 'm_prefilterMipLevelSizes',
  'm_viewProjection', 'm_needsRender', 'm_rendered', 'm_timeSlicing',
  'm_timeSliceFrame', 'm_timeSliceFace', 'profilingId'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGReflectionMapEntry::~QSSGReflectionMapEntry()': the destructor:
    Python removes its C++ QSSGReflectionMapEntry by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGReflectionMapEntry is created at the first use, not by
    'QSSGReflectionMapEntry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGReflectionMapEntry back gives a copy the ritual
    made for Python, in a new cute QSSGReflectionMapEntry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, QRhiTexture)
  @overload(int, NoneType)
  def withRhiTexturedCubeMap(
      probeIdx: int,
      preFiltered: Optional[QRhiTexture],
  ) -> QSSGReflectionMapEntry:
    """
    Calls Qt's 'QSSGReflectionMapEntry
    QSSGReflectionMapEntry::withRhiTexturedCubeMap(quint32 probeIdx,
    QRhiTexture *preFiltered)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgreflectionmapentry.html#withRhiTexturedCubeMap

    Parameters
    ----------

    probeIdx : int
      Passed on as it is.

    preFiltered : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGReflectionMapEntry
      A new cute QSSGReflectionMapEntry around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGReflectionMapEntry
    #      QSSGReflectionMapEntry::withRhiTexturedCubeMap(quint32 probeIdx,
    #      QRhiTexture *preFiltered)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN22QSSGReflectionMapEntry22withRhiTexturedCubeMapEjP11QRhi'
        'Texture',
        probeIdx, CuteMixin._addressOf(preFiltered),
    )
    return QSSGReflectionMapEntry._cuteOwning(address)

  @staticmethod
  @overload(int, QRhiTexture, QRhiTexture, QRhiRenderBuffer)
  @overload(int, QRhiTexture, QRhiTexture, NoneType)
  @overload(int, QRhiTexture, NoneType, QRhiRenderBuffer)
  @overload(int, QRhiTexture, NoneType, NoneType)
  @overload(int, NoneType, QRhiTexture, QRhiRenderBuffer)
  @overload(int, NoneType, QRhiTexture, NoneType)
  @overload(int, NoneType, NoneType, QRhiRenderBuffer)
  @overload(int, NoneType, NoneType, NoneType)
  def withRhiCubeMap(
      probeIdx: int,
      cube: Optional[QRhiTexture],
      prefiltered: Optional[QRhiTexture],
      depthStencil: Optional[QRhiRenderBuffer],
  ) -> QSSGReflectionMapEntry:
    """
    Calls Qt's 'QSSGReflectionMapEntry
    QSSGReflectionMapEntry::withRhiCubeMap(quint32 probeIdx, QRhiTexture
    *cube, QRhiTexture *prefiltered, QRhiRenderBuffer *depthStencil)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgreflectionmapentry.html#withRhiCubeMap

    Parameters
    ----------

    probeIdx : int
      Passed on as it is.

    cube : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prefiltered : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    depthStencil : Optional[QRhiRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGReflectionMapEntry
      A new cute QSSGReflectionMapEntry around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGReflectionMapEntry QSSGReflectionMapEntry::withRhiCubeMap(quint32
    #      probeIdx, QRhiTexture *cube, QRhiTexture *prefiltered,
    #      QRhiRenderBuffer *depthStencil)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN22QSSGReflectionMapEntry14withRhiCubeMapEjP11QRhiTextureS'
        '1_P16QRhiRenderBuffer',
        probeIdx, CuteMixin._addressOf(cube),
        CuteMixin._addressOf(prefiltered),
        CuteMixin._addressOf(depthStencil),
    )
    return QSSGReflectionMapEntry._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGReflectionMapEntry'

  #  Qt's '~QSSGReflectionMapEntry()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGReflectionMapEntry behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QSSGReflectionMapEntryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGReflectionMapEntry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_probeIndex = Field()
  m_rhiCube = Field()
  m_rhiPrefilteredCube = Field()
  m_rhiDepthStencil = Field()
  m_rhiRenderPassDesc = Field()
  m_prefilterPipeline = Field()
  m_irradiancePipeline = Field()
  m_prefilterSrb = Field()
  m_irradianceSrb = Field()
  m_prefilterVertBuffer = Field()
  m_prefilterFragBuffer = Field()
  m_irradianceFragBuffer = Field()
  m_rhiPrefilterRenderPassDesc = Field()
  m_prefilterMipLevelSizes = Field()
  m_viewProjection = Field()
  m_needsRender = Field()
  m_rendered = Field()
  m_timeSlicing = Field()
  m_timeSliceFrame = Field()
  m_timeSliceFace = Field()
  profilingId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_probeIndex.GET
  def _getM_probeIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGReflectionMapEntry::m_probeIndex'.
    """
    #  reads the data member quint32 QSSGReflectionMapEntry::m_probeIndex
    return self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry12m_probeIndex',
    )

  @m_rhiCube.GET
  def _getM_rhiCube(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSSGReflectionMapEntry::m_rhiCube'.
    """
    #  reads the data member QRhiTexture * QSSGReflectionMapEntry::m_rhiCube
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry9m_rhiCube',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_rhiPrefilteredCube.GET
  def _getM_rhiPrefilteredCube(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGReflectionMapEntry::m_rhiPrefilteredCube'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGReflectionMapEntry::m_rhiPrefilteredCube
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry20m_rhiPrefilteredCube',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_rhiDepthStencil.GET
  def _getM_rhiDepthStencil(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QSSGReflectionMapEntry::m_rhiDepthStencil'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QSSGReflectionMapEntry::m_rhiDepthStencil
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry17m_rhiDepthStencil',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_rhiRenderPassDesc.GET
  def _getM_rhiRenderPassDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGReflectionMapEntry::m_rhiRenderPassDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGReflectionMapEntry::m_rhiRenderPassDesc
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry19m_rhiRenderPassDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_prefilterPipeline.GET
  def _getM_prefilterPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QSSGReflectionMapEntry::m_prefilterPipeline'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QSSGReflectionMapEntry::m_prefilterPipeline
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry19m_prefilterPipeline',
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @m_irradiancePipeline.GET
  def _getM_irradiancePipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline *
    QSSGReflectionMapEntry::m_irradiancePipeline'.
    """
    #  reads the data member QRhiGraphicsPipeline *
    #      QSSGReflectionMapEntry::m_irradiancePipeline
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry20m_irradiancePipeline',
    )
    from ..QtGui import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  @m_prefilterSrb.GET
  def _getM_prefilterSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGReflectionMapEntry::m_prefilterSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGReflectionMapEntry::m_prefilterSrb
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry14m_prefilterSrb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @m_irradianceSrb.GET
  def _getM_irradianceSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QSSGReflectionMapEntry::m_irradianceSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QSSGReflectionMapEntry::m_irradianceSrb
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry15m_irradianceSrb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @m_prefilterVertBuffer.GET
  def _getM_prefilterVertBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSSGReflectionMapEntry::m_prefilterVertBuffer'.
    """
    #  reads the data member QRhiBuffer *
    #      QSSGReflectionMapEntry::m_prefilterVertBuffer
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry21m_prefilterVertBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @m_prefilterFragBuffer.GET
  def _getM_prefilterFragBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSSGReflectionMapEntry::m_prefilterFragBuffer'.
    """
    #  reads the data member QRhiBuffer *
    #      QSSGReflectionMapEntry::m_prefilterFragBuffer
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry21m_prefilterFragBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @m_irradianceFragBuffer.GET
  def _getM_irradianceFragBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer *
    QSSGReflectionMapEntry::m_irradianceFragBuffer'.
    """
    #  reads the data member QRhiBuffer *
    #      QSSGReflectionMapEntry::m_irradianceFragBuffer
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry22m_irradianceFragBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @m_rhiPrefilterRenderPassDesc.GET
  def _getM_rhiPrefilterRenderPassDesc(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QSSGReflectionMapEntry::m_rhiPrefilterRenderPassDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QSSGReflectionMapEntry::m_rhiPrefilterRenderPassDesc
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry28m_rhiPrefilterRenderPassDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_prefilterMipLevelSizes.GET
  def _getM_prefilterMipLevelSizes(self) -> QMap[int, QSize]:
    """
    Reads Qt's data member 'QMap<int, QSize>
    QSSGReflectionMapEntry::m_prefilterMipLevelSizes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGReflectionMapEntry. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QSize>
    #      QSSGReflectionMapEntry::m_prefilterMipLevelSizes
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry24m_prefilterMipLevelSizes',
    )
    from ..QtCore import QSize
    return QMap[int, QSize]._cuteInside(address, self)

  @m_viewProjection.GET
  def _getM_viewProjection(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QSSGReflectionMapEntry::m_viewProjection' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGReflectionMapEntry. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QSSGReflectionMapEntry::m_viewProjection
    address = self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry16m_viewProjection',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_needsRender.GET
  def _getM_needsRender(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGReflectionMapEntry::m_needsRender'.
    """
    #  reads the data member bool QSSGReflectionMapEntry::m_needsRender
    return self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry13m_needsRender',
    )

  @m_rendered.GET
  def _getM_rendered(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGReflectionMapEntry::m_rendered'.
    """
    #  reads the data member bool QSSGReflectionMapEntry::m_rendered
    return self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry10m_rendered',
    )

  @m_timeSlicing.GET
  def _getM_timeSlicing(
      self,
  ) -> QSSGRenderReflectionProbe.ReflectionTimeSlicing:
    """
    Reads Qt's data member 'QSSGRenderReflectionProbe::ReflectionTimeSlicing
    QSSGReflectionMapEntry::m_timeSlicing'.
    """
    #  reads the data member QSSGRenderReflectionProbe::ReflectionTimeSlicing
    #      QSSGReflectionMapEntry::m_timeSlicing
    return QSSGRenderReflectionProbe.ReflectionTimeSlicing(
        self.uglySide.call(
            'ritual_get_22QSSGReflectionMapEntry13m_timeSlicing',
        ))

  @m_timeSliceFrame.GET
  def _getM_timeSliceFrame(self) -> int:
    """
    Reads Qt's data member 'int QSSGReflectionMapEntry::m_timeSliceFrame'.
    """
    #  reads the data member int QSSGReflectionMapEntry::m_timeSliceFrame
    return self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry16m_timeSliceFrame',
    )

  @m_timeSliceFace.GET
  def _getM_timeSliceFace(self) -> QSSGRenderTextureCubeFace:
    """
    Reads Qt's data member 'QSSGRenderTextureCubeFace
    QSSGReflectionMapEntry::m_timeSliceFace'.
    """
    #  reads the data member QSSGRenderTextureCubeFace
    #      QSSGReflectionMapEntry::m_timeSliceFace
    return QSSGRenderTextureCubeFace(self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry15m_timeSliceFace',
    ))

  @profilingId.GET
  def _getProfilingId(self) -> int:
    """
    Reads Qt's data member 'int QSSGReflectionMapEntry::profilingId'.
    """
    #  reads the data member int QSSGReflectionMapEntry::profilingId
    return self.uglySide.call(
        'ritual_get_22QSSGReflectionMapEntry11profilingId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_probeIndex.SET
  def _setM_probeIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGReflectionMapEntry::m_probeIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_probeIndex', value, int)
    #  writes the data member quint32 QSSGReflectionMapEntry::m_probeIndex
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry12m_probeIndex', value,
    )

  @m_rhiCube.SET
  def _setM_rhiCube(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGReflectionMapEntry::m_rhiCube'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_rhiCube', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSSGReflectionMapEntry::m_rhiCube
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry9m_rhiCube',
        self._addressOf(value),
    )

  @m_rhiPrefilteredCube.SET
  def _setM_rhiPrefilteredCube(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGReflectionMapEntry::m_rhiPrefilteredCube'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_rhiPrefilteredCube', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGReflectionMapEntry::m_rhiPrefilteredCube
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry20m_rhiPrefilteredCube',
        self._addressOf(value),
    )

  @m_rhiDepthStencil.SET
  def _setM_rhiDepthStencil(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QSSGReflectionMapEntry::m_rhiDepthStencil'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_rhiDepthStencil', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QSSGReflectionMapEntry::m_rhiDepthStencil
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry17m_rhiDepthStencil',
        self._addressOf(value),
    )

  @m_rhiRenderPassDesc.SET
  def _setM_rhiRenderPassDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGReflectionMapEntry::m_rhiRenderPassDesc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_rhiRenderPassDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGReflectionMapEntry::m_rhiRenderPassDesc
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry19m_rhiRenderPassDesc',
        self._addressOf(value),
    )

  @m_prefilterPipeline.SET
  def _setM_prefilterPipeline(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QSSGReflectionMapEntry::m_prefilterPipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException(
          'm_prefilterPipeline', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QSSGReflectionMapEntry::m_prefilterPipeline
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry19m_prefilterPipeline',
        self._addressOf(value),
    )

  @m_irradiancePipeline.SET
  def _setM_irradiancePipeline(self, value: QRhiGraphicsPipeline) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline *
    QSSGReflectionMapEntry::m_irradiancePipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiGraphicsPipeline
    if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
      raise TypeException(
          'm_irradiancePipeline', value, QRhiGraphicsPipeline, NoneType)
    #  writes the data member QRhiGraphicsPipeline *
    #      QSSGReflectionMapEntry::m_irradiancePipeline
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry20m_irradiancePipeline',
        self._addressOf(value),
    )

  @m_prefilterSrb.SET
  def _setM_prefilterSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGReflectionMapEntry::m_prefilterSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'm_prefilterSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGReflectionMapEntry::m_prefilterSrb
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry14m_prefilterSrb',
        self._addressOf(value),
    )

  @m_irradianceSrb.SET
  def _setM_irradianceSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QSSGReflectionMapEntry::m_irradianceSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'm_irradianceSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QSSGReflectionMapEntry::m_irradianceSrb
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry15m_irradianceSrb',
        self._addressOf(value),
    )

  @m_prefilterVertBuffer.SET
  def _setM_prefilterVertBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSSGReflectionMapEntry::m_prefilterVertBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException(
          'm_prefilterVertBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSSGReflectionMapEntry::m_prefilterVertBuffer
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry21m_prefilterVertBuffer',
        self._addressOf(value),
    )

  @m_prefilterFragBuffer.SET
  def _setM_prefilterFragBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSSGReflectionMapEntry::m_prefilterFragBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException(
          'm_prefilterFragBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSSGReflectionMapEntry::m_prefilterFragBuffer
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry21m_prefilterFragBuffer',
        self._addressOf(value),
    )

  @m_irradianceFragBuffer.SET
  def _setM_irradianceFragBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer *
    QSSGReflectionMapEntry::m_irradianceFragBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException(
          'm_irradianceFragBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer *
    #      QSSGReflectionMapEntry::m_irradianceFragBuffer
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry22m_irradianceFragBuffer',
        self._addressOf(value),
    )

  @m_rhiPrefilterRenderPassDesc.SET
  def _setM_rhiPrefilterRenderPassDesc(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QSSGReflectionMapEntry::m_rhiPrefilterRenderPassDesc'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_rhiPrefilterRenderPassDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QSSGReflectionMapEntry::m_rhiPrefilterRenderPassDesc
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry28m_rhiPrefilterRenderPassDesc',
        self._addressOf(value),
    )

  @m_prefilterMipLevelSizes.SET
  def _setM_prefilterMipLevelSizes(self, value: QMap[int, QSize]) -> None:
    """
    Writes Qt's data member 'QMap<int, QSize>
    QSSGReflectionMapEntry::m_prefilterMipLevelSizes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if isinstance(value, (list, tuple)):
      value = QMap[int, QSize](value)
    if not isinstance(value, QMap[int, QSize]):
      raise TypeException(
          'm_prefilterMipLevelSizes', value, QMap[int, QSize])
    #  writes the data member QMap<int, QSize>
    #      QSSGReflectionMapEntry::m_prefilterMipLevelSizes
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry24m_prefilterMipLevelSizes',
        self._valueOf(value),
    )

  @m_viewProjection.SET
  def _setM_viewProjection(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QSSGReflectionMapEntry::m_viewProjection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_viewProjection', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QSSGReflectionMapEntry::m_viewProjection
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry16m_viewProjection',
        self._valueOf(value),
    )

  @m_needsRender.SET
  def _setM_needsRender(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGReflectionMapEntry::m_needsRender'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsRender', value, bool)
    #  writes the data member bool QSSGReflectionMapEntry::m_needsRender
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry13m_needsRender', value,
    )

  @m_rendered.SET
  def _setM_rendered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGReflectionMapEntry::m_rendered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rendered', value, bool)
    #  writes the data member bool QSSGReflectionMapEntry::m_rendered
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry10m_rendered', value,
    )

  @m_timeSlicing.SET
  def _setM_timeSlicing(
      self,
      value: QSSGRenderReflectionProbe.ReflectionTimeSlicing,
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderReflectionProbe::ReflectionTimeSlicing
    QSSGReflectionMapEntry::m_timeSlicing'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderReflectionProbe.ReflectionTimeSlicing):
      raise TypeException(
          'm_timeSlicing', value, QSSGRenderReflectionProbe.ReflectionTimeSlicing)
    #  writes the data member
    #      QSSGRenderReflectionProbe::ReflectionTimeSlicing
    #      QSSGReflectionMapEntry::m_timeSlicing
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry13m_timeSlicing', value.value,
    )

  @m_timeSliceFrame.SET
  def _setM_timeSliceFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGReflectionMapEntry::m_timeSliceFrame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeSliceFrame', value, int)
    #  writes the data member int QSSGReflectionMapEntry::m_timeSliceFrame
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry16m_timeSliceFrame', value,
    )

  @m_timeSliceFace.SET
  def _setM_timeSliceFace(self, value: QSSGRenderTextureCubeFace) -> None:
    """
    Writes Qt's data member 'QSSGRenderTextureCubeFace
    QSSGReflectionMapEntry::m_timeSliceFace'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderTextureCubeFace):
      raise TypeException(
          'm_timeSliceFace', value, QSSGRenderTextureCubeFace)
    #  writes the data member QSSGRenderTextureCubeFace
    #      QSSGReflectionMapEntry::m_timeSliceFace
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry15m_timeSliceFace', value.value,
    )

  @profilingId.SET
  def _setProfilingId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGReflectionMapEntry::profilingId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('profilingId', value, int)
    #  writes the data member int QSSGReflectionMapEntry::profilingId
    self.uglySide.call(
        'ritual_set_22QSSGReflectionMapEntry11profilingId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGReflectionMapEntry:
    """
    Gives a new QSSGReflectionMapEntry made by Qt's copy constructor: a C++
    QSSGReflectionMapEntry of its own, which Python owns, holding what this
    one holds.
    """
    return QSSGReflectionMapEntry(self)

  def __deepcopy__(self, memo: dict) -> QSSGReflectionMapEntry:
    """As '__copy__': C++ copies a QSSGReflectionMapEntry whole."""
    return QSSGReflectionMapEntry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGReflectionMapEntry::QSSGReflectionMapEntry()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgreflectionmapentry.html#QSSGReflectionMapEntry
    """
    #  QSSGReflectionMapEntry::QSSGReflectionMapEntry()
    self._noteCreation(QSSGReflectionMapEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGReflectionMapEntryC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGReflectionMapEntry) -> None:
    """
    Notes what was given, for Qt's
    'QSSGReflectionMapEntry::QSSGReflectionMapEntry(const
    QSSGReflectionMapEntry &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgreflectionmapentry.html#QSSGReflectionMapEntry

    Parameters
    ----------

    other : QSSGReflectionMapEntry
      Passed on as a value: Qt reads the C++ QSSGReflectionMapEntry, which
      stays Python's own.
    """
    #  QSSGReflectionMapEntry::QSSGReflectionMapEntry(const
    #      QSSGReflectionMapEntry &other)
    self._noteCreation(QSSGReflectionMapEntry, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN22QSSGReflectionMapEntryC1ERKS_',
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

  @overload(QSSGRhiContext)
  @overload(NoneType)
  def renderMips(self, rhiCtx: Optional[QSSGRhiContext]) -> None:
    """
    Calls Qt's 'void QSSGReflectionMapEntry::renderMips(QSSGRhiContext
    *rhiCtx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgreflectionmapentry.html#renderMips

    Parameters
    ----------

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGReflectionMapEntry::renderMips(QSSGRhiContext *rhiCtx)
    self.uglySide.call(
        'ritual_ZN22QSSGReflectionMapEntry10renderMipsEP14QSSGRhiContext',
        self._addressOf(rhiCtx),
    )

  def destroyRhiResources(self) -> None:
    """
    Calls Qt's 'void QSSGReflectionMapEntry::destroyRhiResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgreflectionmapentry.html#destroyRhiResources
    """
    #  void QSSGReflectionMapEntry::destroyRhiResources()
    self.uglySide.call(
        'ritual_ZN22QSSGReflectionMapEntry19destroyRhiResourcesEv',
    )
