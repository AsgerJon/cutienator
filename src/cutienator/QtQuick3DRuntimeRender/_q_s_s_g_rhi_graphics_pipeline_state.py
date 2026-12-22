"""
QSSGRhiGraphicsPipelineState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRhiGraphicsPipelineState in
#  'ssg/qssgrhicontext.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiGraphicsPipeline, QRhiScissor, QRhiViewport

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple, Union


class QSSGRhiGraphicsPipelineState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiGraphicsPipelineState: how Qt Quick 3D draws:
  the blending, the depth, the stencil buffer, the viewport.
  'QSSGFrameData.getPipelineState' gives that of the scene, and
  'QSSGRenderHelpers.prepareRenderables' takes one for the models an
  extension draws.

  A program makes one, as in C++. C++ copies one whole, so every C++ object
  behind a cute one is Python's own.

  What exists
  -----------

  Every data member Qt declares for a program, 17 attributes: 'depthFunc',
  'cullMode', 'targetBlend', 'polygonMode', 'stencilOpFrontState',
  'stencilWriteMask', 'stencilRef', 'depthBias', 'samples',
  'colorAttachmentCount', 'viewCount', 'slopeScaledDepthBias', 'lineWidth',
  'flags', 'viewport', 'scissor' and 'userSetCullMode'. It can be made from
  Python, in 2 ways; see '__init__'.
  """

  class Flag(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QSSGRhiGraphicsPipelineState::Flag' of Qt, with the 5
    names Qt gives in it. Qt names the type of its combinations
    'QSSGRhiGraphicsPipelineState::Flags'.
    """

    DepthTestEnabled = 0x1
    DepthWriteEnabled = 0x2
    BlendEnabled = 0x4
    UsesStencilRef = 0x8
    UsesScissor = 0x10

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiGraphicsPipelineState'

  #  The destructor the compiler writes for the class. Naming it makes this
  #  a value class: Python owns every C++ object behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_pipeline_state_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  depthFunc = Field()
  cullMode = Field()
  targetBlend = Field()
  polygonMode = Field()
  stencilOpFrontState = Field()
  stencilWriteMask = Field()
  stencilRef = Field()
  depthBias = Field()
  samples = Field()
  colorAttachmentCount = Field()
  viewCount = Field()
  slopeScaledDepthBias = Field()
  lineWidth = Field()
  flags = Field()
  viewport = Field()
  scissor = Field()
  userSetCullMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depthFunc.GET
  def _getDepthFunc(self) -> QRhiGraphicsPipeline.CompareOp:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QSSGRhiGraphicsPipelineState::depthFunc': which of two points at one
    place is drawn, by their depth.
    """
    #  reads the data member QRhiGraphicsPipeline::CompareOp
    #      QSSGRhiGraphicsPipelineState::depthFunc
    return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
        'ritual_cute_pipeline_state_get', 0))

  @cullMode.GET
  def _getCullMode(self) -> QRhiGraphicsPipeline.CullMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CullMode
    QSSGRhiGraphicsPipelineState::cullMode': which side of a surface is not
    drawn.
    """
    #  reads the data member QRhiGraphicsPipeline::CullMode
    #      QSSGRhiGraphicsPipelineState::cullMode
    return QRhiGraphicsPipeline.CullMode(self.uglySide.call(
        'ritual_cute_pipeline_state_get', 1))

  @polygonMode.GET
  def _getPolygonMode(self) -> QRhiGraphicsPipeline.PolygonMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QSSGRhiGraphicsPipelineState::polygonMode': whether surfaces are filled
    or drawn as lines.
    """
    #  reads the data member QRhiGraphicsPipeline::PolygonMode
    #      QSSGRhiGraphicsPipelineState::polygonMode
    return QRhiGraphicsPipeline.PolygonMode(self.uglySide.call(
        'ritual_cute_pipeline_state_get', 2))

  @stencilWriteMask.GET
  def _getStencilWriteMask(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilWriteMask': the bits written into
    the stencil buffer.
    """
    #  reads the data member quint32
    #      QSSGRhiGraphicsPipelineState::stencilWriteMask
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get', 3)

  @stencilRef.GET
  def _getStencilRef(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilRef': the number the stencil buffer
    is compared with.
    """
    #  reads the data member quint32 QSSGRhiGraphicsPipelineState::stencilRef
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get', 4)

  @depthBias.GET
  def _getDepthBias(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiGraphicsPipelineState::depthBias':
    what is added to the depth of a point.
    """
    #  reads the data member int QSSGRhiGraphicsPipelineState::depthBias
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get', 5)

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiGraphicsPipelineState::samples': the
    samples of a pixel.
    """
    #  reads the data member int QSSGRhiGraphicsPipelineState::samples
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get', 6)

  @colorAttachmentCount.GET
  def _getColorAttachmentCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRhiGraphicsPipelineState::colorAttachmentCount': how many textures
    are drawn into at once; Qt keeps the blending of 8.
    """
    #  reads the data member int
    #      QSSGRhiGraphicsPipelineState::colorAttachmentCount
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get', 7)

  @viewCount.GET
  def _getViewCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiGraphicsPipelineState::viewCount': how
    many views are drawn in one pass.
    """
    #  reads the data member int QSSGRhiGraphicsPipelineState::viewCount
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get', 8)

  @slopeScaledDepthBias.GET
  def _getSlopeScaledDepthBias(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRhiGraphicsPipelineState::slopeScaledDepthBias': what is added to the
    depth of a point of a slope, by how steep it is.
    """
    #  reads the data member float
    #      QSSGRhiGraphicsPipelineState::slopeScaledDepthBias
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get_real', 0)

  @lineWidth.GET
  def _getLineWidth(self) -> float:
    """
    Reads Qt's data member 'float QSSGRhiGraphicsPipelineState::lineWidth':
    how wide a line is drawn.
    """
    #  reads the data member float QSSGRhiGraphicsPipelineState::lineWidth
    return self.uglySide.call(
        'ritual_cute_pipeline_state_get_real', 1)

  @stencilOpFrontState.GET
  def _getStencilOpFrontState(self) -> QRhiGraphicsPipeline.StencilOpState:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QSSGRhiGraphicsPipelineState::stencilOpFrontState' in place: what it
    gives stands for the member itself, and a change made through it changes
    this state. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiGraphicsPipeline::StencilOpState
    #      QSSGRhiGraphicsPipelineState::stencilOpFrontState
    address = self.uglySide.call('ritual_cute_pipeline_state_stencil')
    return QRhiGraphicsPipeline.StencilOpState._cuteInside(address, self)

  @viewport.GET
  def _getViewport(self) -> QRhiViewport:
    """
    Reads Qt's data member 'QRhiViewport
    QSSGRhiGraphicsPipelineState::viewport' in place: what it gives stands
    for the member itself, and a change made through it changes this state.
    It keeps this object alive while it is held.
    """
    #  reads the data member QRhiViewport
    #      QSSGRhiGraphicsPipelineState::viewport
    address = self.uglySide.call('ritual_cute_pipeline_state_viewport')
    return QRhiViewport._cuteInside(address, self)

  @scissor.GET
  def _getScissor(self) -> QRhiScissor:
    """
    Reads Qt's data member 'QRhiScissor
    QSSGRhiGraphicsPipelineState::scissor' in place: what it gives stands for
    the member itself, and a change made through it changes this state. It
    keeps this object alive while it is held.
    """
    #  reads the data member QRhiScissor
    #      QSSGRhiGraphicsPipelineState::scissor
    address = self.uglySide.call('ritual_cute_pipeline_state_scissor')
    return QRhiScissor._cuteInside(address, self)

  @targetBlend.GET
  def _getTargetBlend(
      self) -> Tuple[QRhiGraphicsPipeline.TargetBlend, ...]:
    """
    Reads Qt's data member 'std::array<QRhiGraphicsPipeline::TargetBlend, 8>
    QSSGRhiGraphicsPipelineState::targetBlend' in place: the blending of each
    of the 8 textures a pass can draw into. A change of one of them changes
    this state: 'state.targetBlend[0].enable = True'.
    """
    #  reads the data member std::array<QRhiGraphicsPipeline::TargetBlend, 8>
    #      QSSGRhiGraphicsPipelineState::targetBlend
    wanted = QRhiGraphicsPipeline.TargetBlend
    return (*(wanted._cuteInside(self.uglySide.call(
        'ritual_cute_pipeline_state_target_blend', place), self)
        for place in range(8)),)

  @flags.GET
  def _getFlags(self) -> Flags:
    """Reads Qt's data member 'Flags
    QSSGRhiGraphicsPipelineState::flags'."""
    #  reads the data member Flags QSSGRhiGraphicsPipelineState::flags
    return QSSGRhiGraphicsPipelineState.Flag(
        self.uglySide.call('ritual_cute_pipeline_state_get', 9))

  @userSetCullMode.GET
  def _getUserSetCullMode(self) -> bool:
    """Reads Qt's data member 'bool
    QSSGRhiGraphicsPipelineState::userSetCullMode'."""
    #  reads the data member bool
    #      QSSGRhiGraphicsPipelineState::userSetCullMode
    given = self.uglySide.call('ritual_cute_pipeline_state_get', 10)
    return True if given else False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _writeNamed(
      self, name: str, place: int, value: Any, wanted: type) -> None:
    """
    Writes the data member at a place that holds a member of an enum.

    Raises
    ------

    TypeException
      What is given is not of that enum.

    ValueError
      It is a member without a name, which stands for nothing in Qt.
    """
    if not isinstance(value, wanted):
      raise TypeException(name, value, wanted)
    if wanted.isNameless(value):
      infoSpec = """'%s' takes one of the names of QRhiGraphicsPipeline.%s,
      and %d has none."""
      info = infoSpec % (name, wanted.__name__, value.value)
      raise ValueError(' '.join(info.split()))
    self.uglySide.call('ritual_cute_pipeline_state_set', place, value.value)

  def _writeWhole(
      self, name: str, place: int, value: Any, low: int, high: int) -> None:
    """
    Writes the data member at a place that holds a whole number.

    Raises
    ------

    TypeException
      What is given is no 'int'.

    ValueError
      It is none the member can have.
    """
    if isinstance(value, bool) or not isinstance(value, int):
      raise TypeException(name, value, int)
    if not low <= value <= high:
      infoSpec = "'%s' is from %d to %d, and cannot be %d."
      raise ValueError(infoSpec % (name, low, high, value))
    self.uglySide.call('ritual_cute_pipeline_state_set', place, value)

  @depthFunc.SET
  def _setDepthFunc(self, value: QRhiGraphicsPipeline.CompareOp) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QSSGRhiGraphicsPipelineState::depthFunc'.
    """
    #  writes the data member QRhiGraphicsPipeline::CompareOp
    #      QSSGRhiGraphicsPipelineState::depthFunc
    self._writeNamed('depthFunc', 0, value, QRhiGraphicsPipeline.CompareOp)

  @cullMode.SET
  def _setCullMode(self, value: QRhiGraphicsPipeline.CullMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CullMode
    QSSGRhiGraphicsPipelineState::cullMode'.
    """
    #  writes the data member QRhiGraphicsPipeline::CullMode
    #      QSSGRhiGraphicsPipelineState::cullMode
    self._writeNamed('cullMode', 1, value, QRhiGraphicsPipeline.CullMode)

  @polygonMode.SET
  def _setPolygonMode(self, value: QRhiGraphicsPipeline.PolygonMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QSSGRhiGraphicsPipelineState::polygonMode'.
    """
    #  writes the data member QRhiGraphicsPipeline::PolygonMode
    #      QSSGRhiGraphicsPipelineState::polygonMode
    self._writeNamed(
        'polygonMode', 2, value, QRhiGraphicsPipeline.PolygonMode)

  @stencilWriteMask.SET
  def _setStencilWriteMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilWriteMask'.
    """
    #  writes the data member quint32
    #      QSSGRhiGraphicsPipelineState::stencilWriteMask
    self._writeWhole('stencilWriteMask', 3, value, 0, 4294967295)

  @stencilRef.SET
  def _setStencilRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilRef'.
    """
    #  writes the data member quint32
    #      QSSGRhiGraphicsPipelineState::stencilRef
    self._writeWhole('stencilRef', 4, value, 0, 4294967295)

  @depthBias.SET
  def _setDepthBias(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiGraphicsPipelineState::depthBias'.
    """
    #  writes the data member int QSSGRhiGraphicsPipelineState::depthBias
    self._writeWhole('depthBias', 5, value, -2147483648, 2147483647)

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiGraphicsPipelineState::samples'.
    """
    #  writes the data member int QSSGRhiGraphicsPipelineState::samples
    self._writeWhole('samples', 6, value, 1, 64)

  @colorAttachmentCount.SET
  def _setColorAttachmentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRhiGraphicsPipelineState::colorAttachmentCount'.
    """
    #  writes the data member int
    #      QSSGRhiGraphicsPipelineState::colorAttachmentCount
    self._writeWhole('colorAttachmentCount', 7, value, 0, 8)

  @viewCount.SET
  def _setViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiGraphicsPipelineState::viewCount'.
    """
    #  writes the data member int QSSGRhiGraphicsPipelineState::viewCount
    self._writeWhole('viewCount', 8, value, 0, 64)

  @slopeScaledDepthBias.SET
  def _setSlopeScaledDepthBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRhiGraphicsPipelineState::slopeScaledDepthBias'.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('slopeScaledDepthBias', value, float)
    #  writes the data member float
    #      QSSGRhiGraphicsPipelineState::slopeScaledDepthBias
    self.uglySide.call(
        'ritual_cute_pipeline_state_set_real', 0, float(value))

  @lineWidth.SET
  def _setLineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRhiGraphicsPipelineState::lineWidth'.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
      raise TypeException('lineWidth', value, float)
    #  writes the data member float QSSGRhiGraphicsPipelineState::lineWidth
    self.uglySide.call(
        'ritual_cute_pipeline_state_set_real', 1, float(value))

  @stencilOpFrontState.SET
  def _setStencilOpFrontState(
      self, value: QRhiGraphicsPipeline.StencilOpState) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QSSGRhiGraphicsPipelineState::stencilOpFrontState'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.StencilOpState):
      raise TypeException(
          'stencilOpFrontState', value, QRhiGraphicsPipeline.StencilOpState)
    #  writes the data member QRhiGraphicsPipeline::StencilOpState
    #      QSSGRhiGraphicsPipelineState::stencilOpFrontState
    self.uglySide.call(
        'ritual_cute_pipeline_state_set_stencil', self._valueOf(value))

  @viewport.SET
  def _setViewport(self, value: QRhiViewport) -> None:
    """
    Writes Qt's data member 'QRhiViewport
    QSSGRhiGraphicsPipelineState::viewport'.
    """
    if not isinstance(value, QRhiViewport):
      raise TypeException(
          'viewport', value, QRhiViewport)
    #  writes the data member QRhiViewport
    #      QSSGRhiGraphicsPipelineState::viewport
    self.uglySide.call(
        'ritual_cute_pipeline_state_set_viewport', self._valueOf(value))

  @scissor.SET
  def _setScissor(self, value: QRhiScissor) -> None:
    """
    Writes Qt's data member 'QRhiScissor
    QSSGRhiGraphicsPipelineState::scissor'.
    """
    if not isinstance(value, QRhiScissor):
      raise TypeException(
          'scissor', value, QRhiScissor)
    #  writes the data member QRhiScissor
    #      QSSGRhiGraphicsPipelineState::scissor
    self.uglySide.call(
        'ritual_cute_pipeline_state_set_scissor', self._valueOf(value))

  @targetBlend.SET
  def _setTargetBlend(
      self,
      value: Union[
          List[QRhiGraphicsPipeline.TargetBlend],
          Tuple[QRhiGraphicsPipeline.TargetBlend, ...]],
  ) -> None:
    """
    Writes Qt's data member 'std::array<QRhiGraphicsPipeline::TargetBlend, 8>
    QSSGRhiGraphicsPipelineState::targetBlend' whole, from up to 8 of them.
    The places after the last are set as they begin, as in C++.

    Raises
    ------

    TypeException
      What is given is no list or tuple of 'TargetBlend'.

    ValueError
      It holds more than 8.
    """
    wanted = QRhiGraphicsPipeline.TargetBlend
    if not isinstance(value, (list, tuple)):
      raise TypeException('targetBlend', value, list, tuple)
    if len(value) > 8:
      infoSpec = """'targetBlend' holds 8 of them, one for each texture a
      pass can draw into, and was given %d."""
      raise ValueError(' '.join((infoSpec % len(value)).split()))
    for one in value:
      if not isinstance(one, wanted):
        raise TypeException('targetBlend', one, wanted)
    #  Copied before the first is written: they may be this state's own.
    copies = [wanted(one) for one in value]
    copies += [wanted() for _ in range(8 - len(copies))]
    #  writes the data member std::array<QRhiGraphicsPipeline::TargetBlend,
    #      8> QSSGRhiGraphicsPipelineState::targetBlend
    for place, one in enumerate(copies):
      self.uglySide.call(
          'ritual_cute_pipeline_state_set_target_blend', place,
          self._valueOf(one))

  @flags.SET
  def _setFlags(self, value: Flags) -> None:
    """Writes Qt's data member 'Flags
    QSSGRhiGraphicsPipelineState::flags'."""
    wanted = QSSGRhiGraphicsPipelineState.Flag
    if not isinstance(value, wanted):
      raise TypeException('flags', value, wanted)
    #  writes the data member Flags QSSGRhiGraphicsPipelineState::flags
    self.uglySide.call('ritual_cute_pipeline_state_set', 9, value.value)

  @userSetCullMode.SET
  def _setUserSetCullMode(self, value: bool) -> None:
    """Writes Qt's data member 'bool
    QSSGRhiGraphicsPipelineState::userSetCullMode'."""
    if not isinstance(value, bool):
      raise TypeException('userSetCullMode', value, bool)
    #  writes the data member bool
    #      QSSGRhiGraphicsPipelineState::userSetCullMode
    self.uglySide.call(
        'ritual_cute_pipeline_state_set', 10, 1 if value else 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiGraphicsPipelineState:
    """Gives a new QSSGRhiGraphicsPipelineState made by C++'s copy
    constructor, holding what this one holds."""
    return QSSGRhiGraphicsPipelineState(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiGraphicsPipelineState:
    """As '__copy__': C++ copies a QSSGRhiGraphicsPipelineState whole."""
    return QSSGRhiGraphicsPipelineState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """Notes the making of a state as Qt begins one, for Qt's
    'QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()', which is
    called at the first use."""
    #  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()
    self._noteCreation(
        QSSGRhiGraphicsPipelineState, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_pipeline_state_make'))

  @overload(THIS)
  def __init__(self, other: QSSGRhiGraphicsPipelineState) -> None:
    """Makes a copy of what another state holds now."""
    #  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState(const
    #      QSSGRhiGraphicsPipelineState &other)
    self._noteCreation(
        QSSGRhiGraphicsPipelineState, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_pipeline_state_copy',
            self._valueOf(other)))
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
