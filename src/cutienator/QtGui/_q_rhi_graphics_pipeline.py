"""
QRhiGraphicsPipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiGraphicsPipeline in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum, WAIT
from . import QRhiResource, QRhiShaderStage, QRhiVertexInputLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhiGraphicsPipeline(QRhiResource):
  """
  The cute side of Qt's QRhiGraphicsPipeline: everything about how
  shapes are drawn, fixed in one object: the shaders, how the buffers
  of corners are laid out, what the shaders read, what is drawn into,
  and the settings of culling, depth and stencil.
  'QRhiCommandBuffer.setGraphicsPipeline' says which one the draws that
  follow use.

  It is built on the cute 'QRhiResource', as Qt's QRhiGraphicsPipeline
  is built on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newGraphicsPipeline()'. Python never removes the
  C++ object by itself; see 'QRhiResource'.

  How one is made
  ---------------

  'pipeline = rhi.newGraphicsPipeline()', then what it is to hold, then
  'pipeline.create()', which has to answer True before it is drawn
  with. Qt makes none without these four:

  - 'setShaderStages([...])': a QRhiShaderStage for the vertex stage,
    and one for the fragment stage, each with a shader that is valid;
  - 'setVertexInputLayout(layout)';
  - 'setShaderResourceBindings(bindings)';
  - 'setRenderPassDescriptor(descriptor)', as
    'renderTarget.renderPassDescriptor()'.

  What exists
  -----------

  The four above with their getters ('shaderStageAt',
  'shaderStageCount', 'vertexInputLayout', 'shaderResourceBindings',
  'renderPassDescriptor'), 'create', and the settings, each with its
  setter: 'flags', 'topology', 'cullMode', 'frontFace', 'hasDepthTest',
  'hasDepthWrite', 'hasDepthClamp', 'depthOp', 'hasStencilTest',
  'stencilReadMask', 'stencilWriteMask', 'sampleCount', 'lineWidth',
  'depthBias', 'slopeScaledDepthBias', 'patchControlPointCount',
  'polygonMode', 'multiViewCount'; and the enums 'Flag', 'Topology',
  'CullMode', 'FrontFace', 'ColorMaskComponent', 'BlendFactor',
  'BlendOp', 'CompareOp', 'StencilOp' and 'PolygonMode'.

  What to expect
  --------------

  - 'setShaderStages' takes a list of Python, where C++ takes a list in
    braces or two iterators. The pipeline keeps a copy of each element.
  - 'shaderStageAt' gives a copy, where C++ gives the address of the
    element inside the pipeline.
  - A setting changed after 'create()' has no effect until the next
    'create()'.

  What is left out, and why
  -------------------------

  - Qt's 'setTargetBlends', 'targetBlendAt', 'targetBlendCount' and the
    iterators of them: each gives or takes a
    'QRhiGraphicsPipeline::TargetBlend', a struct written inside the
    class, which has no cute form yet. Without them Qt draws with no
    blending and writes all four channels.
  - Qt's 'stencilFront', 'setStencilFront', 'stencilBack' and
    'setStencilBack': a 'QRhiGraphicsPipeline::StencilOpState', a struct
    written inside the class, which has no cute form yet.
  - Qt's 'cbeginShaderStages' and 'cendShaderStages': iterators of C++;
    the count and 'shaderStageAt' stand for them.
  """

  class Flag(CuteFlags):
    """
    The flags enum 'QRhiGraphicsPipeline::Flag' of Qt, with the 6 names
    Qt gives in it. Qt names the type of its combinations
    'QRhiGraphicsPipeline::Flags'.
    """

    UsesBlendConstants = 0x1
    UsesStencilRef = 0x2
    UsesScissor = 0x4
    CompileShadersWithDebugInfo = 0x8
    UsesShadingRate = 0x10
    UsesIndirectDraws = 0x20

  Flags = Flag

  class Topology(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::Topology' of Qt, with the 7 names Qt
    gives in it.
    """

    Triangles = Kee[int](0)
    TriangleStrip = Kee[int](1)
    TriangleFan = Kee[int](2)
    Lines = Kee[int](3)
    LineStrip = Kee[int](4)
    Points = Kee[int](5)
    Patches = Kee[int](6)

  class CullMode(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::CullMode' of Qt, with the 3 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    Front = Kee[int](1)
    Back = Kee[int](2)

  class FrontFace(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::FrontFace' of Qt, with the 2 names
    Qt gives in it.
    """

    CCW = Kee[int](0)
    CW = Kee[int](1)

  class ColorMaskComponent(CuteFlags):
    """
    The flags enum 'QRhiGraphicsPipeline::ColorMaskComponent' of Qt,
    with the 4 names Qt gives in it. Qt names the type of its
    combinations 'QRhiGraphicsPipeline::ColorMask'.
    """

    R = 0x1
    G = 0x2
    B = 0x4
    A = 0x8

  ColorMask = ColorMaskComponent

  class BlendFactor(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::BlendFactor' of Qt, with the 19
    names Qt gives in it.
    """

    Zero = Kee[int](0)
    One = Kee[int](1)
    SrcColor = Kee[int](2)
    OneMinusSrcColor = Kee[int](3)
    DstColor = Kee[int](4)
    OneMinusDstColor = Kee[int](5)
    SrcAlpha = Kee[int](6)
    OneMinusSrcAlpha = Kee[int](7)
    DstAlpha = Kee[int](8)
    OneMinusDstAlpha = Kee[int](9)
    ConstantColor = Kee[int](10)
    OneMinusConstantColor = Kee[int](11)
    ConstantAlpha = Kee[int](12)
    OneMinusConstantAlpha = Kee[int](13)
    SrcAlphaSaturate = Kee[int](14)
    Src1Color = Kee[int](15)
    OneMinusSrc1Color = Kee[int](16)
    Src1Alpha = Kee[int](17)
    OneMinusSrc1Alpha = Kee[int](18)

  class BlendOp(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::BlendOp' of Qt, with the 5 names Qt
    gives in it.
    """

    Add = Kee[int](0)
    Subtract = Kee[int](1)
    ReverseSubtract = Kee[int](2)
    Min = Kee[int](3)
    Max = Kee[int](4)

  class CompareOp(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::CompareOp' of Qt, with the 8 names
    Qt gives in it.
    """

    Never = Kee[int](0)
    Less = Kee[int](1)
    Equal = Kee[int](2)
    LessOrEqual = Kee[int](3)
    Greater = Kee[int](4)
    NotEqual = Kee[int](5)
    GreaterOrEqual = Kee[int](6)
    Always = Kee[int](7)

  class StencilOp(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::StencilOp' of Qt, with the 8 names
    Qt gives in it.
    """

    StencilZero = Kee[int](0)
    Keep = Kee[int](1)
    Replace = Kee[int](2)
    IncrementAndClamp = Kee[int](3)
    DecrementAndClamp = Kee[int](4)
    Invert = Kee[int](5)
    IncrementAndWrap = Kee[int](6)
    DecrementAndWrap = Kee[int](7)

  class PolygonMode(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::PolygonMode' of Qt, with the 2 names
    Qt gives in it.
    """

    Fill = Kee[int](0)
    Line = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiGraphicsPipeline'

  #  A program may use a QRhiGraphicsPipeline and may not make one: Qt's
  #  QRhi alone makes them. So calling the class raises 'EldritchError';
  #  see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiGraphicsPipeline::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiGraphicsPipeline::flags() const
    return QRhiGraphicsPipeline.Flags(self.uglySide.call(
        'ritual_cute_rhi_pipeline_flags',
    ))

  def topology(self) -> Topology:
    """Calls Qt's 'Topology QRhiGraphicsPipeline::topology() const'."""
    #  Topology QRhiGraphicsPipeline::topology() const
    return QRhiGraphicsPipeline.Topology(self.uglySide.call(
        'ritual_cute_rhi_pipeline_topology',
    ))

  def cullMode(self) -> CullMode:
    """Calls Qt's 'CullMode QRhiGraphicsPipeline::cullMode() const'."""
    #  CullMode QRhiGraphicsPipeline::cullMode() const
    return QRhiGraphicsPipeline.CullMode(self.uglySide.call(
        'ritual_cute_rhi_pipeline_cull_mode',
    ))

  def frontFace(self) -> FrontFace:
    """Calls Qt's 'FrontFace QRhiGraphicsPipeline::frontFace() const'."""
    #  FrontFace QRhiGraphicsPipeline::frontFace() const
    return QRhiGraphicsPipeline.FrontFace(self.uglySide.call(
        'ritual_cute_rhi_pipeline_front_face',
    ))

  def hasDepthTest(self) -> bool:
    """Calls Qt's 'bool QRhiGraphicsPipeline::hasDepthTest() const'."""
    #  bool QRhiGraphicsPipeline::hasDepthTest() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_has_depth_test')

  def hasDepthWrite(self) -> bool:
    """Calls Qt's 'bool QRhiGraphicsPipeline::hasDepthWrite() const'."""
    #  bool QRhiGraphicsPipeline::hasDepthWrite() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_has_depth_write')

  def hasDepthClamp(self) -> bool:
    """Calls Qt's 'bool QRhiGraphicsPipeline::hasDepthClamp() const'."""
    #  bool QRhiGraphicsPipeline::hasDepthClamp() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_has_depth_clamp')

  def depthOp(self) -> CompareOp:
    """Calls Qt's 'CompareOp QRhiGraphicsPipeline::depthOp() const'."""
    #  CompareOp QRhiGraphicsPipeline::depthOp() const
    return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
        'ritual_cute_rhi_pipeline_depth_op',
    ))

  def hasStencilTest(self) -> bool:
    """Calls Qt's 'bool QRhiGraphicsPipeline::hasStencilTest() const'."""
    #  bool QRhiGraphicsPipeline::hasStencilTest() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_has_stencil_test')

  def stencilReadMask(self) -> int:
    """Calls Qt's 'quint32 QRhiGraphicsPipeline::stencilReadMask()
    const'."""
    #  quint32 QRhiGraphicsPipeline::stencilReadMask() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_stencil_read_mask')

  def stencilWriteMask(self) -> int:
    """Calls Qt's 'quint32 QRhiGraphicsPipeline::stencilWriteMask()
    const'."""
    #  quint32 QRhiGraphicsPipeline::stencilWriteMask() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_stencil_write_mask')

  def sampleCount(self) -> int:
    """Calls Qt's 'int QRhiGraphicsPipeline::sampleCount() const'."""
    #  int QRhiGraphicsPipeline::sampleCount() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_sample_count')

  def lineWidth(self) -> float:
    """Calls Qt's 'float QRhiGraphicsPipeline::lineWidth() const'."""
    #  float QRhiGraphicsPipeline::lineWidth() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_line_width')

  def depthBias(self) -> int:
    """Calls Qt's 'int QRhiGraphicsPipeline::depthBias() const'."""
    #  int QRhiGraphicsPipeline::depthBias() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_depth_bias')

  def slopeScaledDepthBias(self) -> float:
    """Calls Qt's 'float QRhiGraphicsPipeline::slopeScaledDepthBias()
    const'."""
    #  float QRhiGraphicsPipeline::slopeScaledDepthBias() const
    return self.uglySide.call(
        'ritual_cute_rhi_pipeline_slope_scaled_depth_bias')

  def shaderStageCount(self) -> int:
    """Calls Qt's 'qsizetype QRhiGraphicsPipeline::shaderStageCount()
    const'."""
    #  qsizetype QRhiGraphicsPipeline::shaderStageCount() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_shader_stage_count')

  def vertexInputLayout(self) -> QRhiVertexInputLayout:
    """
    Calls Qt's 'QRhiVertexInputLayout
    QRhiGraphicsPipeline::vertexInputLayout() const'.

    Returns
    -------

    QRhiVertexInputLayout
      A new cute QRhiVertexInputLayout around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiVertexInputLayout QRhiGraphicsPipeline::vertexInputLayout() const
    address = self.uglySide.call(
        'ritual_cute_rhi_pipeline_vertex_input_layout')
    return QRhiVertexInputLayout._cuteOwning(address)

  def shaderResourceBindings(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QRhiGraphicsPipeline::shaderResourceBindings() const'.

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute QRhiShaderResourceBindings standing for the object the
      pipeline was given, or None.
    """
    #  QRhiShaderResourceBindings
    #      *QRhiGraphicsPipeline::shaderResourceBindings() const
    address = self.uglySide.call('ritual_cute_rhi_pipeline_bindings')
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  def renderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiGraphicsPipeline::renderPassDescriptor() const'.

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute QRhiRenderPassDescriptor standing for the descriptor the
      pipeline was given, or None.
    """
    #  QRhiRenderPassDescriptor
    #      *QRhiGraphicsPipeline::renderPassDescriptor() const
    address = self.uglySide.call(
        'ritual_cute_rhi_pipeline_render_pass_descriptor')
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def patchControlPointCount(self) -> int:
    """Calls Qt's 'int QRhiGraphicsPipeline::patchControlPointCount()
    const'."""
    #  int QRhiGraphicsPipeline::patchControlPointCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_pipeline_patch_control_point_count')

  def polygonMode(self) -> PolygonMode:
    """Calls Qt's 'PolygonMode QRhiGraphicsPipeline::polygonMode()
    const'."""
    #  PolygonMode QRhiGraphicsPipeline::polygonMode() const
    return QRhiGraphicsPipeline.PolygonMode(self.uglySide.call(
        'ritual_cute_rhi_pipeline_polygon_mode',
    ))

  def multiViewCount(self) -> int:
    """Calls Qt's 'int QRhiGraphicsPipeline::multiViewCount() const'."""
    #  int QRhiGraphicsPipeline::multiViewCount() const
    return self.uglySide.call('ritual_cute_rhi_pipeline_multi_view_count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setFlags(Flags f)'."""
    #  void QRhiGraphicsPipeline::setFlags(Flags f)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_flags', f.value)

  @overload(Topology)
  def setTopology(self, t: Topology) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setTopology(Topology t)'."""
    #  void QRhiGraphicsPipeline::setTopology(Topology t)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_topology', t.value)

  @overload(CullMode)
  def setCullMode(self, mode: CullMode) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setCullMode(CullMode
    mode)'."""
    #  void QRhiGraphicsPipeline::setCullMode(CullMode mode)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_cull_mode', mode.value)

  @overload(FrontFace)
  def setFrontFace(self, f: FrontFace) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setFrontFace(FrontFace
    f)'."""
    #  void QRhiGraphicsPipeline::setFrontFace(FrontFace f)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_front_face', f.value)

  @overload(bool)
  def setDepthTest(self, enable: bool) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setDepthTest(bool
    enable)'."""
    #  void QRhiGraphicsPipeline::setDepthTest(bool enable)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_depth_test', enable)

  @overload(bool)
  def setDepthWrite(self, enable: bool) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setDepthWrite(bool
    enable)'."""
    #  void QRhiGraphicsPipeline::setDepthWrite(bool enable)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_depth_write', enable)

  @overload(bool)
  def setDepthClamp(self, enable: bool) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setDepthClamp(bool
    enable)'."""
    #  void QRhiGraphicsPipeline::setDepthClamp(bool enable)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_depth_clamp', enable)

  @overload(CompareOp)
  def setDepthOp(self, op: CompareOp) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setDepthOp(CompareOp op)'."""
    #  void QRhiGraphicsPipeline::setDepthOp(CompareOp op)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_depth_op', op.value)

  @overload(bool)
  def setStencilTest(self, enable: bool) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setStencilTest(bool
    enable)'."""
    #  void QRhiGraphicsPipeline::setStencilTest(bool enable)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_stencil_test', enable)

  @overload(int)
  def setStencilReadMask(self, mask: int) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setStencilReadMask(quint32
    mask)'."""
    #  void QRhiGraphicsPipeline::setStencilReadMask(quint32 mask)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_stencil_read_mask', mask)

  @overload(int)
  def setStencilWriteMask(self, mask: int) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setStencilWriteMask(quint32
    mask)'."""
    #  void QRhiGraphicsPipeline::setStencilWriteMask(quint32 mask)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_stencil_write_mask', mask)

  @overload(int)
  def setSampleCount(self, s: int) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setSampleCount(int s)'."""
    #  void QRhiGraphicsPipeline::setSampleCount(int s)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_sample_count', s)

  @overload(float)
  def setLineWidth(self, width: float) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setLineWidth(float width)';
    the number is passed on as one of C's 'float'."""
    #  void QRhiGraphicsPipeline::setLineWidth(float width)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_line_width', width)

  @overload(int)
  def setDepthBias(self, bias: int) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setDepthBias(int bias)'."""
    #  void QRhiGraphicsPipeline::setDepthBias(int bias)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_depth_bias', bias)

  @overload(float)
  def setSlopeScaledDepthBias(self, bias: float) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setSlopeScaledDepthBias(float
    bias)'; the number is passed on as one of C's 'float'."""
    #  void QRhiGraphicsPipeline::setSlopeScaledDepthBias(float bias)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_slope_scaled_depth_bias', bias)

  @overload(list)
  def setShaderStages(self, list: List[QRhiShaderStage]) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setShaderStages(InputIterator
    first, InputIterator last)': the stages given take the place of
    those the pipeline had.

    Parameters
    ----------

    list : List[QRhiShaderStage]
      A list of Python. The pipeline keeps a copy of each element, which
      stays Python's own.

    Raises
    ------

    TypeException
      An element is no QRhiShaderStage. Nothing reaches C++ then.
    """
    #  template<typename InputIterator> void
    #      QRhiGraphicsPipeline::setShaderStages(InputIterator first,
    #      InputIterator last)
    addresses = []
    for item in list:
      if not isinstance(item, QRhiShaderStage):
        raise TypeException('stage', item, QRhiShaderStage)
      addresses.append(self._valueOf(item))
    #  Held by a name until the ritual has run.
    held = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_shader_stages',
        ctypes.addressof(held), len(held))

  @overload(QRhiVertexInputLayout)
  def setVertexInputLayout(self, layout: QRhiVertexInputLayout) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setVertexInputLayout(const
    QRhiVertexInputLayout &layout)'.

    Parameters
    ----------

    layout : QRhiVertexInputLayout
      Passed on as a value: the pipeline keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QRhiGraphicsPipeline::setVertexInputLayout(const
    #      QRhiVertexInputLayout &layout)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_vertex_input_layout',
        self._valueOf(layout))

  @overload(QRhiShaderResourceBindings)
  @overload(NoneType)
  def setShaderResourceBindings(
      self,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setShaderResourceBindings(
    QRhiShaderResourceBindings *srb)'.

    Parameters
    ----------

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object, which the pipeline
      does not keep alive. None is passed on as no object.
    """
    #  void QRhiGraphicsPipeline::setShaderResourceBindings(
    #      QRhiShaderResourceBindings *srb)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_bindings', self._addressOf(srb))

  @overload(QRhiRenderPassDescriptor)
  @overload(NoneType)
  def setRenderPassDescriptor(
      self,
      desc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setRenderPassDescriptor(
    QRhiRenderPassDescriptor *desc)'.

    Parameters
    ----------

    desc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object, which the pipeline
      does not keep alive. None is passed on as no object.
    """
    #  void QRhiGraphicsPipeline::setRenderPassDescriptor(
    #      QRhiRenderPassDescriptor *desc)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_render_pass_descriptor',
        self._addressOf(desc))

  @overload(int)
  def setPatchControlPointCount(self, count: int) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setPatchControlPointCount(int
    count)'."""
    #  void QRhiGraphicsPipeline::setPatchControlPointCount(int count)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_patch_control_point_count', count)

  @overload(PolygonMode)
  def setPolygonMode(self, mode: PolygonMode) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setPolygonMode(PolygonMode
    mode)'."""
    #  void QRhiGraphicsPipeline::setPolygonMode(PolygonMode mode)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_polygon_mode', mode.value)

  @overload(int)
  def setMultiViewCount(self, count: int) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setMultiViewCount(int
    count)'."""
    #  void QRhiGraphicsPipeline::setMultiViewCount(int count)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_multi_view_count', count)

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

  @overload(int)
  def shaderStageAt(self, index: int) -> QRhiShaderStage:
    """
    Calls Qt's 'const QRhiShaderStage
    *QRhiGraphicsPipeline::shaderStageAt(qsizetype index) const'.

    Returns
    -------

    QRhiShaderStage
      A new cute QRhiShaderStage around a copy of the stage at 'index'.
      Python owns it; changing it changes nothing in the pipeline.

    Raises
    ------

    IndexError
      The pipeline has no stage at 'index'.
    """
    #  const QRhiShaderStage *QRhiGraphicsPipeline::shaderStageAt(qsizetype
    #      index) const
    if not 0 <= index < self.shaderStageCount():
      infoSpec = """QRhiGraphicsPipeline.shaderStageAt: no stage at %d,
      the pipeline has %d."""
      info = infoSpec % (index, self.shaderStageCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_pipeline_shader_stage_at', index)
    return QRhiShaderStage._cuteOwning(address)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiGraphicsPipeline::create()': makes what the
    pipeline has on the graphics card, of everything it holds now.

    Returns
    -------

    bool
      Whether Qt made it. False, with Qt's warning, where the pipeline
      has no stages, a stage whose shader is not valid, no vertex stage,
      no render pass descriptor or no shader resource bindings.
    """
    #  bool QRhiGraphicsPipeline::create()
    return self.uglySide.call('ritual_cute_rhi_pipeline_create')
