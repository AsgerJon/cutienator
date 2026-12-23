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

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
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
  'stencilFront', 'stencilBack', 'stencilReadMask', 'stencilWriteMask',
  'sampleCount', 'lineWidth', 'depthBias', 'slopeScaledDepthBias',
  'patchControlPointCount', 'polygonMode', 'multiViewCount'; blending,
  by 'setTargetBlends', 'targetBlendAt' and 'targetBlendCount'; the
  enumerating classes 'Flag', 'Topology', 'CullMode', 'FrontFace',
  'ColorMaskComponent', 'BlendFactor', 'BlendOp', 'CompareOp',
  'StencilOp' and 'PolygonMode'; and the two structs Qt writes inside
  the class, 'TargetBlend' and 'StencilOpState', each a class in here
  with Qt's data members as attributes. Every function Qt's
  QRhiGraphicsPipeline has is here, save the iterators named below.

  What to expect
  --------------

  - 'setShaderStages' takes a list of Python, where C++ takes a list in
    braces or two iterators. The pipeline keeps a copy of each element.
  - 'shaderStageAt' gives a copy, where C++ gives the address of the
    element inside the pipeline.
  - 'setTargetBlends' takes a list of Python as well, one 'TargetBlend'
    for each colour attachment of what is drawn into, and
    'targetBlendAt' gives a copy. A pipeline just made holds none, and
    Qt then draws as with one 'TargetBlend' just made: no blending, all
    four channels written.
  - 'stencilFront' and 'stencilBack' give a copy: changing it changes
    nothing in the pipeline until it is handed to 'setStencilFront' or
    'setStencilBack'. The stencil test does nothing until
    'setStencilTest(True)'.
  - A setting changed after 'create()' has no effect until the next
    'create()'.

  What is left out, and why
  -------------------------

  - Qt's 'cbeginShaderStages', 'cendShaderStages', 'cbeginTargetBlends'
    and 'cendTargetBlends': iterators of C++; the counts,
    'shaderStageAt' and 'targetBlendAt' stand for them.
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

  #  The structs Qt writes inside QRhiGraphicsPipeline, each a class in
  #  here as in C++.

  class TargetBlend(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGraphicsPipeline::TargetBlend: how what a
    pipeline draws is mixed with what one colour attachment of the render
    target holds already, and which of the four channels are written.
    'QRhiGraphicsPipeline.setTargetBlends' takes a list of them, one for each
    colour attachment.

    A struct of C++ with data members alone, which a program makes,
    'QRhiGraphicsPipeline.TargetBlend()', and whose attributes it then sets.
    C++ hands one around as a copy, so every C++ object behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 8 in all, named here with
    what each holds in one just made: 'colorWrite' (a 'ColorMask': all four
    channels), 'enable' (False: no blending), 'srcColor' ('BlendFactor.One'),
    'dstColor' ('BlendFactor.OneMinusSrcAlpha'), 'opColor' ('BlendOp.Add'),
    'srcAlpha' ('BlendFactor.One'), 'dstAlpha'
    ('BlendFactor.OneMinusSrcAlpha'), 'opAlpha' ('BlendOp.Add'); see the
    section 'NAMESPACE'. With these, setting 'enable' to True alone blends as
    Qt Quick does, for colours multiplied by their alpha beforehand. It can
    be made from Python, in 2 ways; see '__init__'.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a number is no 'BlendFactor'.
    - The enumerating classes are those of the class it is written in, as
      'QRhiGraphicsPipeline.BlendFactor'.
    - Qt has no '==' for the struct: two of them are equal in Python only
      where they are the same object.
    - A pipeline keeps a copy of what 'setTargetBlends' hands it: changing a
      TargetBlend afterwards changes nothing in the pipeline.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGraphicsPipeline::TargetBlend'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_target_blend_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGraphicsPipeline::TargetBlend, each read
    #  and written by rituals of its own.
    colorWrite = Field()
    enable = Field()
    srcColor = Field()
    dstColor = Field()
    opColor = Field()
    srcAlpha = Field()
    dstAlpha = Field()
    opAlpha = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @colorWrite.GET
    def _getColorWrite(self) -> ColorMask:
      """
      Reads Qt's data member 'ColorMask
      QRhiGraphicsPipeline::TargetBlend::colorWrite'.
      """
      #  reads the data member ColorMask
      #      QRhiGraphicsPipeline::TargetBlend::colorWrite
      return QRhiGraphicsPipeline.ColorMask(self.uglySide.call(
          'ritual_cute_rhi_target_blend_color_write',
      ))

    @enable.GET
    def _getEnable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QRhiGraphicsPipeline::TargetBlend::enable'.
      """
      #  reads the data member bool QRhiGraphicsPipeline::TargetBlend::enable
      return self.uglySide.call('ritual_cute_rhi_target_blend_enable')

    @srcColor.GET
    def _getSrcColor(self) -> BlendFactor:
      """
      Reads Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::srcColor'.
      """
      #  reads the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::srcColor
      return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
          'ritual_cute_rhi_target_blend_src_color',
      ))

    @dstColor.GET
    def _getDstColor(self) -> BlendFactor:
      """
      Reads Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::dstColor'.
      """
      #  reads the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::dstColor
      return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
          'ritual_cute_rhi_target_blend_dst_color',
      ))

    @opColor.GET
    def _getOpColor(self) -> BlendOp:
      """
      Reads Qt's data member 'BlendOp
      QRhiGraphicsPipeline::TargetBlend::opColor'.
      """
      #  reads the data member BlendOp
      #      QRhiGraphicsPipeline::TargetBlend::opColor
      return QRhiGraphicsPipeline.BlendOp(self.uglySide.call(
          'ritual_cute_rhi_target_blend_op_color',
      ))

    @srcAlpha.GET
    def _getSrcAlpha(self) -> BlendFactor:
      """
      Reads Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::srcAlpha'.
      """
      #  reads the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::srcAlpha
      return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
          'ritual_cute_rhi_target_blend_src_alpha',
      ))

    @dstAlpha.GET
    def _getDstAlpha(self) -> BlendFactor:
      """
      Reads Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::dstAlpha'.
      """
      #  reads the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::dstAlpha
      return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
          'ritual_cute_rhi_target_blend_dst_alpha',
      ))

    @opAlpha.GET
    def _getOpAlpha(self) -> BlendOp:
      """
      Reads Qt's data member 'BlendOp
      QRhiGraphicsPipeline::TargetBlend::opAlpha'.
      """
      #  reads the data member BlendOp
      #      QRhiGraphicsPipeline::TargetBlend::opAlpha
      return QRhiGraphicsPipeline.BlendOp(self.uglySide.call(
          'ritual_cute_rhi_target_blend_op_alpha',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @colorWrite.SET
    def _setColorWrite(self, value: ColorMask) -> None:
      """
      Writes Qt's data member 'ColorMask
      QRhiGraphicsPipeline::TargetBlend::colorWrite'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.ColorMask):
        raise TypeException(
            'colorWrite', value, QRhiGraphicsPipeline.ColorMask)
      #  writes the data member ColorMask
      #      QRhiGraphicsPipeline::TargetBlend::colorWrite
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_color_write',
          self._namedNumber('colorWrite', value),
      )

    @enable.SET
    def _setEnable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QRhiGraphicsPipeline::TargetBlend::enable'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('enable', value, bool)
      #  writes the data member bool
      #      QRhiGraphicsPipeline::TargetBlend::enable
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_enable', value,
      )

    @srcColor.SET
    def _setSrcColor(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::srcColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
        raise TypeException(
            'srcColor', value, QRhiGraphicsPipeline.BlendFactor)
      #  writes the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::srcColor
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_src_color',
          self._namedNumber('srcColor', value),
      )

    @dstColor.SET
    def _setDstColor(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::dstColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
        raise TypeException(
            'dstColor', value, QRhiGraphicsPipeline.BlendFactor)
      #  writes the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::dstColor
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_dst_color',
          self._namedNumber('dstColor', value),
      )

    @opColor.SET
    def _setOpColor(self, value: BlendOp) -> None:
      """
      Writes Qt's data member 'BlendOp
      QRhiGraphicsPipeline::TargetBlend::opColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.BlendOp):
        raise TypeException('opColor', value, QRhiGraphicsPipeline.BlendOp)
      #  writes the data member BlendOp
      #      QRhiGraphicsPipeline::TargetBlend::opColor
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_op_color',
          self._namedNumber('opColor', value),
      )

    @srcAlpha.SET
    def _setSrcAlpha(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::srcAlpha'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
        raise TypeException(
            'srcAlpha', value, QRhiGraphicsPipeline.BlendFactor)
      #  writes the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::srcAlpha
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_src_alpha',
          self._namedNumber('srcAlpha', value),
      )

    @dstAlpha.SET
    def _setDstAlpha(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member 'BlendFactor
      QRhiGraphicsPipeline::TargetBlend::dstAlpha'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
        raise TypeException(
            'dstAlpha', value, QRhiGraphicsPipeline.BlendFactor)
      #  writes the data member BlendFactor
      #      QRhiGraphicsPipeline::TargetBlend::dstAlpha
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_dst_alpha',
          self._namedNumber('dstAlpha', value),
      )

    @opAlpha.SET
    def _setOpAlpha(self, value: BlendOp) -> None:
      """
      Writes Qt's data member 'BlendOp
      QRhiGraphicsPipeline::TargetBlend::opAlpha'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.BlendOp):
        raise TypeException('opAlpha', value, QRhiGraphicsPipeline.BlendOp)
      #  writes the data member BlendOp
      #      QRhiGraphicsPipeline::TargetBlend::opAlpha
      self.uglySide.call(
          'ritual_cute_rhi_target_blend_set_op_alpha',
          self._namedNumber('opAlpha', value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TargetBlend:
      """
      Gives a new TargetBlend made by C++'s copy constructor: a C++ object of
      its own, which Python owns, holding what this one holds.
      """
      return QRhiGraphicsPipeline.TargetBlend(self)

    def __deepcopy__(self, memo: dict) -> TargetBlend:
      """As '__copy__': C++ copies a TargetBlend whole."""
      return QRhiGraphicsPipeline.TargetBlend(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGraphicsPipeline::TargetBlend::TargetBlend()', which is called at
      the first use: every data member as Qt's declaration sets it.
      """
      #  QRhiGraphicsPipeline::TargetBlend::TargetBlend()
      self._noteCreation(
          QRhiGraphicsPipeline.TargetBlend, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_target_blend_new',
          ))

    @overload(THIS)
    def __init__(self, other: TargetBlend) -> None:
      """
      Calls Qt's 'QRhiGraphicsPipeline::TargetBlend::TargetBlend(const
      QRhiGraphicsPipeline::TargetBlend &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : TargetBlend
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiGraphicsPipeline::TargetBlend::TargetBlend(const
      #      QRhiGraphicsPipeline::TargetBlend &other)
      self._noteCreation(
          QRhiGraphicsPipeline.TargetBlend, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_target_blend_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  class StencilOpState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGraphicsPipeline::StencilOpState: what the
    stencil test of a pipeline does on the faces of one side: how the stencil
    value is compared, and what becomes of it where the stencil test fails,
    where the depth test fails, and where both pass.
    'QRhiGraphicsPipeline.setStencilFront' and 'setStencilBack' take one, for
    the faces turned to the viewer and for those turned away; the test itself
    is switched on by 'setStencilTest(True)'.

    A struct of C++ with data members alone, which a program makes,
    'QRhiGraphicsPipeline.StencilOpState()', and whose attributes it then
    sets. C++ hands one around as a copy, so every C++ object behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data members of Qt's struct are attributes, 4 in all, named here with
    what each holds in one just made: 'failOp' ('StencilOp.Keep'),
    'depthFailOp' ('StencilOp.Keep'), 'passOp' ('StencilOp.Keep'),
    'compareOp' ('CompareOp.Always'); see the section 'NAMESPACE'. It can be
    made from Python, in 2 ways; see '__init__'.

    What to expect
    --------------

    - Each attribute is read and written in the C++ object at once. Anything
      but what the member holds is refused with 'TypeException', and never
      reaches C++: a number is no 'StencilOp'.
    - The enumerating classes are those of the class it is written in, as
      'QRhiGraphicsPipeline.StencilOp'.
    - Qt has no '==' for the struct: two of them are equal in Python only
      where they are the same object.
    - A pipeline keeps a copy of what 'setStencilFront' and 'setStencilBack'
      hand it, and 'stencilFront' and 'stencilBack' give a copy: changing a
      StencilOpState changes nothing in a pipeline.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGraphicsPipeline::StencilOpState'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_stencil_op_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGraphicsPipeline::StencilOpState, each
    #  read and written by rituals of its own.
    failOp = Field()
    depthFailOp = Field()
    passOp = Field()
    compareOp = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @failOp.GET
    def _getFailOp(self) -> StencilOp:
      """
      Reads Qt's data member 'StencilOp
      QRhiGraphicsPipeline::StencilOpState::failOp'.
      """
      #  reads the data member StencilOp
      #      QRhiGraphicsPipeline::StencilOpState::failOp
      return QRhiGraphicsPipeline.StencilOp(self.uglySide.call(
          'ritual_cute_rhi_stencil_op_fail_op',
      ))

    @depthFailOp.GET
    def _getDepthFailOp(self) -> StencilOp:
      """
      Reads Qt's data member 'StencilOp
      QRhiGraphicsPipeline::StencilOpState::depthFailOp'.
      """
      #  reads the data member StencilOp
      #      QRhiGraphicsPipeline::StencilOpState::depthFailOp
      return QRhiGraphicsPipeline.StencilOp(self.uglySide.call(
          'ritual_cute_rhi_stencil_op_depth_fail_op',
      ))

    @passOp.GET
    def _getPassOp(self) -> StencilOp:
      """
      Reads Qt's data member 'StencilOp
      QRhiGraphicsPipeline::StencilOpState::passOp'.
      """
      #  reads the data member StencilOp
      #      QRhiGraphicsPipeline::StencilOpState::passOp
      return QRhiGraphicsPipeline.StencilOp(self.uglySide.call(
          'ritual_cute_rhi_stencil_op_pass_op',
      ))

    @compareOp.GET
    def _getCompareOp(self) -> CompareOp:
      """
      Reads Qt's data member 'CompareOp
      QRhiGraphicsPipeline::StencilOpState::compareOp'.
      """
      #  reads the data member CompareOp
      #      QRhiGraphicsPipeline::StencilOpState::compareOp
      return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
          'ritual_cute_rhi_stencil_op_compare_op',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @failOp.SET
    def _setFailOp(self, value: StencilOp) -> None:
      """
      Writes Qt's data member 'StencilOp
      QRhiGraphicsPipeline::StencilOpState::failOp'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.StencilOp):
        raise TypeException('failOp', value, QRhiGraphicsPipeline.StencilOp)
      #  writes the data member StencilOp
      #      QRhiGraphicsPipeline::StencilOpState::failOp
      self.uglySide.call(
          'ritual_cute_rhi_stencil_op_set_fail_op',
          self._namedNumber('failOp', value),
      )

    @depthFailOp.SET
    def _setDepthFailOp(self, value: StencilOp) -> None:
      """
      Writes Qt's data member 'StencilOp
      QRhiGraphicsPipeline::StencilOpState::depthFailOp'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.StencilOp):
        raise TypeException(
            'depthFailOp', value, QRhiGraphicsPipeline.StencilOp)
      #  writes the data member StencilOp
      #      QRhiGraphicsPipeline::StencilOpState::depthFailOp
      self.uglySide.call(
          'ritual_cute_rhi_stencil_op_set_depth_fail_op',
          self._namedNumber('depthFailOp', value),
      )

    @passOp.SET
    def _setPassOp(self, value: StencilOp) -> None:
      """
      Writes Qt's data member 'StencilOp
      QRhiGraphicsPipeline::StencilOpState::passOp'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.StencilOp):
        raise TypeException('passOp', value, QRhiGraphicsPipeline.StencilOp)
      #  writes the data member StencilOp
      #      QRhiGraphicsPipeline::StencilOpState::passOp
      self.uglySide.call(
          'ritual_cute_rhi_stencil_op_set_pass_op',
          self._namedNumber('passOp', value),
      )

    @compareOp.SET
    def _setCompareOp(self, value: CompareOp) -> None:
      """
      Writes Qt's data member 'CompareOp
      QRhiGraphicsPipeline::StencilOpState::compareOp'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.CompareOp):
        raise TypeException(
            'compareOp', value, QRhiGraphicsPipeline.CompareOp)
      #  writes the data member CompareOp
      #      QRhiGraphicsPipeline::StencilOpState::compareOp
      self.uglySide.call(
          'ritual_cute_rhi_stencil_op_set_compare_op',
          self._namedNumber('compareOp', value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StencilOpState:
      """
      Gives a new StencilOpState made by C++'s copy constructor: a C++ object
      of its own, which Python owns, holding what this one holds.
      """
      return QRhiGraphicsPipeline.StencilOpState(self)

    def __deepcopy__(self, memo: dict) -> StencilOpState:
      """As '__copy__': C++ copies a StencilOpState whole."""
      return QRhiGraphicsPipeline.StencilOpState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGraphicsPipeline::StencilOpState::StencilOpState()', which is
      called at the first use: every data member as Qt's declaration sets it.
      """
      #  QRhiGraphicsPipeline::StencilOpState::StencilOpState()
      self._noteCreation(
          QRhiGraphicsPipeline.StencilOpState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_stencil_op_new',
          ))

    @overload(THIS)
    def __init__(self, other: StencilOpState) -> None:
      """
      Calls Qt's 'QRhiGraphicsPipeline::StencilOpState::StencilOpState(const
      QRhiGraphicsPipeline::StencilOpState &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : StencilOpState
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiGraphicsPipeline::StencilOpState::StencilOpState(const
      #      QRhiGraphicsPipeline::StencilOpState &other)
      self._noteCreation(
          QRhiGraphicsPipeline.StencilOpState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_stencil_op_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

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

  def targetBlendCount(self) -> int:
    """Calls Qt's 'qsizetype QRhiGraphicsPipeline::targetBlendCount()
    const': how many 'TargetBlend' the pipeline was given; 0 in one just
    made."""
    #  qsizetype QRhiGraphicsPipeline::targetBlendCount() const
    return self.uglySide.call(
        'ritual_cute_rhi_pipeline_target_blend_count')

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

  def stencilFront(self) -> StencilOpState:
    """
    Calls Qt's 'StencilOpState QRhiGraphicsPipeline::stencilFront()
    const': what the stencil test does on the faces turned to the
    viewer.

    Returns
    -------

    StencilOpState
      A new cute StencilOpState around the copy Qt gave back. Python
      owns it; changing it changes nothing in the pipeline.
    """
    #  StencilOpState QRhiGraphicsPipeline::stencilFront() const
    address = self.uglySide.call('ritual_cute_rhi_pipeline_stencil_front')
    return QRhiGraphicsPipeline.StencilOpState._cuteOwning(address)

  def stencilBack(self) -> StencilOpState:
    """
    Calls Qt's 'StencilOpState QRhiGraphicsPipeline::stencilBack()
    const': what the stencil test does on the faces turned away from
    the viewer.

    Returns
    -------

    StencilOpState
      A new cute StencilOpState around the copy Qt gave back. Python
      owns it; changing it changes nothing in the pipeline.
    """
    #  StencilOpState QRhiGraphicsPipeline::stencilBack() const
    address = self.uglySide.call('ritual_cute_rhi_pipeline_stencil_back')
    return QRhiGraphicsPipeline.StencilOpState._cuteOwning(address)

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
      The very cute QRhiShaderResourceBindings the pipeline was handed, or
      None.
    """
    #  QRhiShaderResourceBindings
    #      *QRhiGraphicsPipeline::shaderResourceBindings() const
    address = self.uglySide.call('ritual_cute_rhi_pipeline_bindings')
    from . import QRhiShaderResourceBindings
    return self._giveHanded(
        'shaderResourceBindings', QRhiShaderResourceBindings, address)

  def renderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiGraphicsPipeline::renderPassDescriptor() const'.

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The very cute QRhiRenderPassDescriptor the pipeline was handed, or
      None. That of a scene is good for the call it was given in.
    """
    #  QRhiRenderPassDescriptor
    #      *QRhiGraphicsPipeline::renderPassDescriptor() const
    address = self.uglySide.call(
        'ritual_cute_rhi_pipeline_render_pass_descriptor')
    from . import QRhiRenderPassDescriptor
    return self._giveHanded(
        'renderPassDescriptor', QRhiRenderPassDescriptor, address)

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
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_flags', self._namedNumber('f', f))

  @overload(Topology)
  def setTopology(self, t: Topology) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setTopology(Topology t)'."""
    #  void QRhiGraphicsPipeline::setTopology(Topology t)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_topology', self._namedNumber('t', t))

  @overload(CullMode)
  def setCullMode(self, mode: CullMode) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setCullMode(CullMode
    mode)'."""
    #  void QRhiGraphicsPipeline::setCullMode(CullMode mode)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_cull_mode',
        self._namedNumber('mode', mode))

  @overload(FrontFace)
  def setFrontFace(self, f: FrontFace) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setFrontFace(FrontFace
    f)'."""
    #  void QRhiGraphicsPipeline::setFrontFace(FrontFace f)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_front_face', self._namedNumber('f', f))

  @overload(list)
  def setTargetBlends(self, list: List[TargetBlend]) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setTargetBlends(InputIterator
    first, InputIterator last)': the blends given take the place of
    those the pipeline had, one for each colour attachment of what is
    drawn into, in their order.

    Parameters
    ----------

    list : List[TargetBlend]
      A list of Python. The pipeline keeps a copy of each element, which
      stays Python's own. An empty list leaves the pipeline with none,
      as one just made.

    Raises
    ------

    TypeException
      An element is no TargetBlend. Nothing reaches C++ then.
    """
    #  template<typename InputIterator> void
    #      QRhiGraphicsPipeline::setTargetBlends(InputIterator first,
    #      InputIterator last)
    addresses = []
    for item in list:
      if not isinstance(item, QRhiGraphicsPipeline.TargetBlend):
        raise TypeException(
            'blend', item, QRhiGraphicsPipeline.TargetBlend)
      addresses.append(
          self._valueOf(item, 'QRhiGraphicsPipeline::TargetBlend'))
    #  Held by a name until the ritual has run.
    held = (ctypes.c_void_p * len(addresses))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_target_blends',
        ctypes.addressof(held), len(held))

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
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_depth_op', self._namedNumber('op', op))

  @overload(bool)
  def setStencilTest(self, enable: bool) -> None:
    """Calls Qt's 'void QRhiGraphicsPipeline::setStencilTest(bool
    enable)'."""
    #  void QRhiGraphicsPipeline::setStencilTest(bool enable)
    self.uglySide.call('ritual_cute_rhi_pipeline_set_stencil_test', enable)

  @overload(StencilOpState)
  def setStencilFront(self, state: StencilOpState) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilFront(const
    StencilOpState &state)': what the stencil test does on the faces
    turned to the viewer.

    Parameters
    ----------

    state : StencilOpState
      Passed on as a value: the pipeline keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QRhiGraphicsPipeline::setStencilFront(const StencilOpState
    #      &state)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_stencil_front',
        self._valueOf(state))

  @overload(StencilOpState)
  def setStencilBack(self, state: StencilOpState) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilBack(const
    StencilOpState &state)': what the stencil test does on the faces
    turned away from the viewer.

    Parameters
    ----------

    state : StencilOpState
      Passed on as a value: the pipeline keeps a copy of the C++ object,
      which stays Python's own.
    """
    #  void QRhiGraphicsPipeline::setStencilBack(const StencilOpState
    #      &state)
    self.uglySide.call(
        'ritual_cute_rhi_pipeline_set_stencil_back',
        self._valueOf(state))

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
      addresses.append(self._valueOf(item, 'QRhiShaderStage'))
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
    self._noteHanded(shaderResourceBindings=srb)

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
    self._noteHanded(renderPassDescriptor=desc)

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
        'ritual_cute_rhi_pipeline_set_polygon_mode',
        self._namedNumber('mode', mode))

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
  def targetBlendAt(self, index: int) -> TargetBlend:
    """
    Calls Qt's 'const TargetBlend
    *QRhiGraphicsPipeline::targetBlendAt(qsizetype index) const'.

    Returns
    -------

    TargetBlend
      A new cute TargetBlend around a copy of the blend at 'index'.
      Python owns it; changing it changes nothing in the pipeline.

    Raises
    ------

    IndexError
      The pipeline has no blend at 'index'.
    """
    #  const TargetBlend *QRhiGraphicsPipeline::targetBlendAt(qsizetype
    #      index) const
    if not 0 <= index < self.targetBlendCount():
      infoSpec = """QRhiGraphicsPipeline.targetBlendAt: no blend at %d,
      the pipeline has %d."""
      info = infoSpec % (index, self.targetBlendCount())
      raise IndexError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_cute_rhi_pipeline_target_blend_at', index)
    return QRhiGraphicsPipeline.TargetBlend._cuteOwning(address)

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

    Raises
    ------

    RuntimeError
      The descriptor or the bindings it was handed were removed, or lent for
      a call that is over: Qt reads each without looking.
    """
    #  bool QRhiGraphicsPipeline::create()
    self._lookAtHanded()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_pipeline_create'))
