"""
QRhiGraphicsPipeline binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost,
#  save 'setShaderStages', 'setTargetBlends', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QRhiImplementation, QRhiRenderPassDescriptor
  from . import QRhiShaderResourceBindings, QRhiShaderStage
  from . import QRhiVertexInputLayout
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QRhiVertexInputLayout = WAIT['QRhiVertexInputLayout']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiGraphicsPipeline(QRhiResource):
  """
  The cute side of Qt's QRhiGraphicsPipeline: a plain Python object standing
  in front of one C++ QRhiGraphicsPipeline.

  It is built on the cute 'QRhiResource', as Qt's QRhiGraphicsPipeline is
  built on Qt's QRhiResource, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiGraphicsPipeline that has a ritual and that
  Python can call so far, 58 names in all: 'resourceType', 'flags',
  'setFlags', 'topology', 'setTopology', 'cullMode', 'setCullMode',
  'frontFace', 'setFrontFace', 'setTargetBlends', 'cbeginTargetBlends',
  'cendTargetBlends', 'targetBlendAt', 'targetBlendCount', 'hasDepthTest',
  'setDepthTest', 'hasDepthWrite', 'setDepthWrite', 'hasDepthClamp',
  'setDepthClamp', 'depthOp', 'setDepthOp', 'hasStencilTest',
  'setStencilTest', 'stencilFront', 'setStencilFront', 'stencilBack',
  'setStencilBack', 'stencilReadMask', 'setStencilReadMask',
  'stencilWriteMask', 'setStencilWriteMask', 'sampleCount', 'setSampleCount',
  'lineWidth', 'setLineWidth', 'depthBias', 'setDepthBias',
  'slopeScaledDepthBias', 'setSlopeScaledDepthBias', 'setShaderStages',
  'cbeginShaderStages', 'cendShaderStages', 'shaderStageAt',
  'shaderStageCount', 'vertexInputLayout', 'setVertexInputLayout',
  'shaderResourceBindings', 'setShaderResourceBindings',
  'renderPassDescriptor', 'setRenderPassDescriptor',
  'patchControlPointCount', 'setPatchControlPointCount', 'polygonMode',
  'setPolygonMode', 'multiViewCount', 'setMultiViewCount', 'create'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QRhiGraphicsPipeline that Python can read are attributes, 23 in all:
  'm_flags', 'm_topology', 'm_cullMode', 'm_frontFace', 'm_depthTest',
  'm_depthWrite', 'm_depthClamp', 'm_depthOp', 'm_stencilTest',
  'm_stencilFront', 'm_stencilBack', 'm_stencilReadMask',
  'm_stencilWriteMask', 'm_sampleCount', 'm_lineWidth', 'm_depthBias',
  'm_slopeScaledDepthBias', 'm_patchControlPointCount', 'm_polygonMode',
  'm_multiViewCount', 'm_vertexInputLayout', 'm_shaderResourceBindings',
  'm_renderPassDesc'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QRhiGraphicsPipeline::setTargetBlends(std::initializer_list<TargetBlend>
    list)': its ritual is not called: 'setTargetBlends' takes one iterable
    of Python for this form too, by the ritual written by hand.
  - Qt's 'void QRhiGraphicsPipeline::setShaderStages(std::
    initializer_list<QRhiShaderStage> list)': its ritual is not called:
    'setShaderStages' takes one iterable of Python for this form too, by
    the ritual written by hand.

  What has no ritual
  ------------------

  None of the 61 functions Qt declares: its 2 templates, 'setTargetBlends'
  and 'setShaderStages', have a ritual written by hand each.

  What to expect
  --------------

  - The C++ QRhiGraphicsPipeline is created at the first use, not by
    'QRhiGraphicsPipeline(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiGraphicsPipeline.
  - Qt's templates taking a pair of iterators, 'setTargetBlends' and
    'setShaderStages', are written by hand: the pair is one iterable of
    Python, as 'setShaderStages(first, last)' is 'setShaderStages([a, b])',
    and the list in braces of C++ is called the same way. What is no
    iterable, or holds anything but objects of the class Qt takes, is
    refused with 'TypeException' and never reaches C++.
  """

  #  The enums Qt writes inside QRhiGraphicsPipeline, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class BlendFactor(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::BlendFactor' of Qt, with the 19 names Qt
    gives in it.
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
    The enum 'QRhiGraphicsPipeline::BlendOp' of Qt, with the 5 names Qt gives
    in it.
    """

    Add = Kee[int](0)
    Subtract = Kee[int](1)
    ReverseSubtract = Kee[int](2)
    Min = Kee[int](3)
    Max = Kee[int](4)

  class ColorMaskComponent(CuteFlags):
    """
    The flags enum 'QRhiGraphicsPipeline::ColorMaskComponent' of Qt, with the
    4 names Qt gives in it. Qt names the type of its combinations
    'QRhiGraphicsPipeline::ColorMask'.
    """

    R = 0x1
    G = 0x2
    B = 0x4
    A = 0x8

  ColorMask = ColorMaskComponent

  class CompareOp(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::CompareOp' of Qt, with the 8 names Qt
    gives in it.
    """

    Never = Kee[int](0)
    Less = Kee[int](1)
    Equal = Kee[int](2)
    LessOrEqual = Kee[int](3)
    Greater = Kee[int](4)
    NotEqual = Kee[int](5)
    GreaterOrEqual = Kee[int](6)
    Always = Kee[int](7)

  class CullMode(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::CullMode' of Qt, with the 3 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    Front = Kee[int](1)
    Back = Kee[int](2)

  class Flag(CuteFlags):
    """
    The flags enum 'QRhiGraphicsPipeline::Flag' of Qt, with the 6 names Qt
    gives in it. Qt names the type of its combinations
    'QRhiGraphicsPipeline::Flags'.
    """

    UsesBlendConstants = 0x1
    UsesStencilRef = 0x2
    UsesScissor = 0x4
    CompileShadersWithDebugInfo = 0x8
    UsesShadingRate = 0x10
    UsesIndirectDraws = 0x20

  Flags = Flag

  class FrontFace(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::FrontFace' of Qt, with the 2 names Qt
    gives in it.
    """

    CCW = Kee[int](0)
    CW = Kee[int](1)

  class PolygonMode(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::PolygonMode' of Qt, with the 2 names Qt
    gives in it.
    """

    Fill = Kee[int](0)
    Line = Kee[int](1)

  class StencilOp(CuteNum):
    """
    The enum 'QRhiGraphicsPipeline::StencilOp' of Qt, with the 8 names Qt
    gives in it.
    """

    StencilZero = Kee[int](0)
    Keep = Kee[int](1)
    Replace = Kee[int](2)
    IncrementAndClamp = Kee[int](3)
    DecrementAndClamp = Kee[int](4)
    Invert = Kee[int](5)
    IncrementAndWrap = Kee[int](6)
    DecrementAndWrap = Kee[int](7)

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

  #  The classes Qt writes inside QRhiGraphicsPipeline, each a class in here
  #  as in C++.

  class StencilOpState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGraphicsPipeline::StencilOpState: a plain
    Python object standing in front of one C++
    QRhiGraphicsPipeline::StencilOpState.

    C++ hands a QRhiGraphicsPipeline::StencilOpState around as a copy, so
    every C++ QRhiGraphicsPipeline::StencilOpState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiGraphicsPipeline::StencilOpState yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiGraphicsPipeline::StencilOpState::~StencilOpState()': the
      destructor: Python removes its C++ QRhiGraphicsPipeline::StencilOpState
      by it, and has no other use for it.
    - Qt's 'reads the data member StencilOp
      QRhiGraphicsPipeline::StencilOpState::failOp': gives the enum
      'QRhiGraphicsPipeline::StencilOp', whose class cannot be named here.
    - Qt's 'reads the data member StencilOp
      QRhiGraphicsPipeline::StencilOpState::depthFailOp': gives the enum
      'QRhiGraphicsPipeline::StencilOp', whose class cannot be named here.
    - Qt's 'reads the data member StencilOp
      QRhiGraphicsPipeline::StencilOpState::passOp': gives the enum
      'QRhiGraphicsPipeline::StencilOp', whose class cannot be named here.
    - Qt's 'reads the data member CompareOp
      QRhiGraphicsPipeline::StencilOpState::compareOp': gives the enum
      'QRhiGraphicsPipeline::CompareOp', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QRhiGraphicsPipeline::StencilOpState is created at the first
      use, not by 'QRhiGraphicsPipeline::StencilOpState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiGraphicsPipeline::StencilOpState back gives a
      copy the ritual made for Python, in a new cute
      QRhiGraphicsPipeline::StencilOpState.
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

    #  Qt's '~QRhiGraphicsPipeline::StencilOpState()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QRhiGraphicsPipeline::StencilOpState behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN20QRhiGraphicsPipeline14StencilOpStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StencilOpState:
      """
      Gives a new QRhiGraphicsPipeline::StencilOpState made by Qt's copy
      constructor: a C++ QRhiGraphicsPipeline::StencilOpState of its own,
      which Python owns, holding what this one holds.
      """
      return QRhiGraphicsPipeline.StencilOpState(self)

    def __deepcopy__(self, memo: dict) -> StencilOpState:
      """As '__copy__': C++ copies a QRhiGraphicsPipeline::StencilOpState whole."""
      return QRhiGraphicsPipeline.StencilOpState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGraphicsPipeline::StencilOpState::StencilOpState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigraphicspipeline-stencilopstate.html
      """
      #  QRhiGraphicsPipeline::StencilOpState::StencilOpState()
      self._noteCreation(
          QRhiGraphicsPipeline.StencilOpState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN20QRhiGraphicsPipeline14StencilOpStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiGraphicsPipeline.StencilOpState) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGraphicsPipeline::StencilOpState::StencilOpState(const
      QRhiGraphicsPipeline::StencilOpState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigraphicspipeline-stencilopstate.html

      Parameters
      ----------

      other : QRhiGraphicsPipeline.StencilOpState
        Passed on as a value: Qt reads the C++
        QRhiGraphicsPipeline::StencilOpState, which stays Python's own.
      """
      #  QRhiGraphicsPipeline::StencilOpState::StencilOpState(const
      #      QRhiGraphicsPipeline::StencilOpState &other)
      self._noteCreation(
          QRhiGraphicsPipeline.StencilOpState, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QRhiGraphicsPipeline14StencilOpStateC1ERKS0_',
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

  class TargetBlend(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGraphicsPipeline::TargetBlend: a plain Python
    object standing in front of one C++ QRhiGraphicsPipeline::TargetBlend.

    C++ hands a QRhiGraphicsPipeline::TargetBlend around as a copy, so every
    C++ QRhiGraphicsPipeline::TargetBlend behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QRhiGraphicsPipeline::TargetBlend yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiGraphicsPipeline::TargetBlend that Python can read are attributes, 1
    in all: 'enable'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiGraphicsPipeline::TargetBlend::~TargetBlend()': the
      destructor: Python removes its C++ QRhiGraphicsPipeline::TargetBlend by
      it, and has no other use for it.
    - Qt's 'reads the data member ColorMask
      QRhiGraphicsPipeline::TargetBlend::colorWrite': gives the enum
      'QRhiGraphicsPipeline::ColorMaskComponent', whose class cannot be named
      here.
    - Qt's 'reads the data member BlendFactor
      QRhiGraphicsPipeline::TargetBlend::srcColor': gives the enum
      'QRhiGraphicsPipeline::BlendFactor', whose class cannot be named here.
    - Qt's 'reads the data member BlendFactor
      QRhiGraphicsPipeline::TargetBlend::dstColor': gives the enum
      'QRhiGraphicsPipeline::BlendFactor', whose class cannot be named here.
    - Qt's 'reads the data member BlendOp
      QRhiGraphicsPipeline::TargetBlend::opColor': gives the enum
      'QRhiGraphicsPipeline::BlendOp', whose class cannot be named here.
    - Qt's 'reads the data member BlendFactor
      QRhiGraphicsPipeline::TargetBlend::srcAlpha': gives the enum
      'QRhiGraphicsPipeline::BlendFactor', whose class cannot be named here.
    - Qt's 'reads the data member BlendFactor
      QRhiGraphicsPipeline::TargetBlend::dstAlpha': gives the enum
      'QRhiGraphicsPipeline::BlendFactor', whose class cannot be named here.
    - Qt's 'reads the data member BlendOp
      QRhiGraphicsPipeline::TargetBlend::opAlpha': gives the enum
      'QRhiGraphicsPipeline::BlendOp', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QRhiGraphicsPipeline::TargetBlend is created at the first use,
      not by 'QRhiGraphicsPipeline::TargetBlend(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiGraphicsPipeline::TargetBlend back gives a copy
      the ritual made for Python, in a new cute
      QRhiGraphicsPipeline::TargetBlend.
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

    #  Qt's '~QRhiGraphicsPipeline::TargetBlend()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiGraphicsPipeline::TargetBlend
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QRhiGraphicsPipeline11TargetBlendD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGraphicsPipeline::TargetBlend, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    enable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @enable.GET
    def _getEnable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QRhiGraphicsPipeline::TargetBlend::enable'.
      """
      #  reads the data member bool QRhiGraphicsPipeline::TargetBlend::enable
      return self.uglySide.call(
          'ritual_get_20QRhiGraphicsPipeline11TargetBlend6enable',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
          'ritual_set_20QRhiGraphicsPipeline11TargetBlend6enable', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TargetBlend:
      """
      Gives a new QRhiGraphicsPipeline::TargetBlend made by Qt's copy
      constructor: a C++ QRhiGraphicsPipeline::TargetBlend of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiGraphicsPipeline.TargetBlend(self)

    def __deepcopy__(self, memo: dict) -> TargetBlend:
      """As '__copy__': C++ copies a QRhiGraphicsPipeline::TargetBlend whole."""
      return QRhiGraphicsPipeline.TargetBlend(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGraphicsPipeline::TargetBlend::TargetBlend()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigraphicspipeline-targetblend.html
      """
      #  QRhiGraphicsPipeline::TargetBlend::TargetBlend()
      self._noteCreation(
          QRhiGraphicsPipeline.TargetBlend, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN20QRhiGraphicsPipeline11TargetBlendC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiGraphicsPipeline.TargetBlend) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGraphicsPipeline::TargetBlend::TargetBlend(const
      QRhiGraphicsPipeline::TargetBlend &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigraphicspipeline-targetblend.html

      Parameters
      ----------

      other : QRhiGraphicsPipeline.TargetBlend
        Passed on as a value: Qt reads the C++
        QRhiGraphicsPipeline::TargetBlend, which stays Python's own.
      """
      #  QRhiGraphicsPipeline::TargetBlend::TargetBlend(const
      #      QRhiGraphicsPipeline::TargetBlend &other)
      self._noteCreation(
          QRhiGraphicsPipeline.TargetBlend, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN20QRhiGraphicsPipeline11TargetBlendC1ERKS0_',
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
  __qt_class__ = 'QRhiGraphicsPipeline'

  #  What C++ makes a QRhiGraphicsPipeline of, unasked, where a
  #  QRhiGraphicsPipeline is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QRhiGraphicsPipeline is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QRhiImplementation',)

  #  A C++ QRhiGraphicsPipeline Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiGraphicsPipeline'

  #  The functions Qt calls itself that QRhiGraphicsPipeline is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN20QRhiGraphicsPipeline6createEv',
           ('bool', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiGraphicsPipeline, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_flags = Field()
  m_topology = Field()
  m_cullMode = Field()
  m_frontFace = Field()
  m_depthTest = Field()
  m_depthWrite = Field()
  m_depthClamp = Field()
  m_depthOp = Field()
  m_stencilTest = Field()
  m_stencilFront = Field()
  m_stencilBack = Field()
  m_stencilReadMask = Field()
  m_stencilWriteMask = Field()
  m_sampleCount = Field()
  m_lineWidth = Field()
  m_depthBias = Field()
  m_slopeScaledDepthBias = Field()
  m_patchControlPointCount = Field()
  m_polygonMode = Field()
  m_multiViewCount = Field()
  m_vertexInputLayout = Field()
  m_shaderResourceBindings = Field()
  m_renderPassDesc = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::Flags
    QRhiGraphicsPipeline::m_flags'.
    """
    #  reads the data member Flags QRhiGraphicsPipeline::m_flags
    return QRhiGraphicsPipeline.Flags(self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline7m_flags',
    ))

  @m_topology.GET
  def _getM_topology(self) -> Topology:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::Topology
    QRhiGraphicsPipeline::m_topology'.
    """
    #  reads the data member Topology QRhiGraphicsPipeline::m_topology
    return QRhiGraphicsPipeline.Topology(self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline10m_topology',
    ))

  @m_cullMode.GET
  def _getM_cullMode(self) -> CullMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CullMode
    QRhiGraphicsPipeline::m_cullMode'.
    """
    #  reads the data member CullMode QRhiGraphicsPipeline::m_cullMode
    return QRhiGraphicsPipeline.CullMode(self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline10m_cullMode',
    ))

  @m_frontFace.GET
  def _getM_frontFace(self) -> FrontFace:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::FrontFace
    QRhiGraphicsPipeline::m_frontFace'.
    """
    #  reads the data member FrontFace QRhiGraphicsPipeline::m_frontFace
    return QRhiGraphicsPipeline.FrontFace(self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline11m_frontFace',
    ))

  @m_depthTest.GET
  def _getM_depthTest(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGraphicsPipeline::m_depthTest'.
    """
    #  reads the data member bool QRhiGraphicsPipeline::m_depthTest
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline11m_depthTest',
    )

  @m_depthWrite.GET
  def _getM_depthWrite(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGraphicsPipeline::m_depthWrite'.
    """
    #  reads the data member bool QRhiGraphicsPipeline::m_depthWrite
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline12m_depthWrite',
    )

  @m_depthClamp.GET
  def _getM_depthClamp(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGraphicsPipeline::m_depthClamp'.
    """
    #  reads the data member bool QRhiGraphicsPipeline::m_depthClamp
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline12m_depthClamp',
    )

  @m_depthOp.GET
  def _getM_depthOp(self) -> CompareOp:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QRhiGraphicsPipeline::m_depthOp'.
    """
    #  reads the data member CompareOp QRhiGraphicsPipeline::m_depthOp
    return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline9m_depthOp',
    ))

  @m_stencilTest.GET
  def _getM_stencilTest(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGraphicsPipeline::m_stencilTest'.
    """
    #  reads the data member bool QRhiGraphicsPipeline::m_stencilTest
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline13m_stencilTest',
    )

  @m_stencilFront.GET
  def _getM_stencilFront(self) -> StencilOpState:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QRhiGraphicsPipeline::m_stencilFront' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QRhiGraphicsPipeline. It keeps this object alive while it is held.
    """
    #  reads the data member StencilOpState
    #      QRhiGraphicsPipeline::m_stencilFront
    address = self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline14m_stencilFront',
    )
    return QRhiGraphicsPipeline.StencilOpState._cuteInside(address, self)

  @m_stencilBack.GET
  def _getM_stencilBack(self) -> StencilOpState:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QRhiGraphicsPipeline::m_stencilBack' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QRhiGraphicsPipeline. It keeps this object alive while it is held.
    """
    #  reads the data member StencilOpState
    #      QRhiGraphicsPipeline::m_stencilBack
    address = self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline13m_stencilBack',
    )
    return QRhiGraphicsPipeline.StencilOpState._cuteInside(address, self)

  @m_stencilReadMask.GET
  def _getM_stencilReadMask(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiGraphicsPipeline::m_stencilReadMask'.
    """
    #  reads the data member quint32 QRhiGraphicsPipeline::m_stencilReadMask
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline17m_stencilReadMask',
    )

  @m_stencilWriteMask.GET
  def _getM_stencilWriteMask(self) -> int:
    """
    Reads Qt's data member 'quint32
    QRhiGraphicsPipeline::m_stencilWriteMask'.
    """
    #  reads the data member quint32 QRhiGraphicsPipeline::m_stencilWriteMask
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline18m_stencilWriteMask',
    )

  @m_sampleCount.GET
  def _getM_sampleCount(self) -> int:
    """
    Reads Qt's data member 'int QRhiGraphicsPipeline::m_sampleCount'.
    """
    #  reads the data member int QRhiGraphicsPipeline::m_sampleCount
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline13m_sampleCount',
    )

  @m_lineWidth.GET
  def _getM_lineWidth(self) -> float:
    """
    Reads Qt's data member 'float QRhiGraphicsPipeline::m_lineWidth'.
    """
    #  reads the data member float QRhiGraphicsPipeline::m_lineWidth
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline11m_lineWidth',
    )

  @m_depthBias.GET
  def _getM_depthBias(self) -> int:
    """
    Reads Qt's data member 'int QRhiGraphicsPipeline::m_depthBias'.
    """
    #  reads the data member int QRhiGraphicsPipeline::m_depthBias
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline11m_depthBias',
    )

  @m_slopeScaledDepthBias.GET
  def _getM_slopeScaledDepthBias(self) -> float:
    """
    Reads Qt's data member 'float
    QRhiGraphicsPipeline::m_slopeScaledDepthBias'.
    """
    #  reads the data member float
    #      QRhiGraphicsPipeline::m_slopeScaledDepthBias
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline22m_slopeScaledDepthBias',
    )

  @m_patchControlPointCount.GET
  def _getM_patchControlPointCount(self) -> int:
    """
    Reads Qt's data member 'int
    QRhiGraphicsPipeline::m_patchControlPointCount'.
    """
    #  reads the data member int
    #      QRhiGraphicsPipeline::m_patchControlPointCount
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline24m_patchControlPointCount',
    )

  @m_polygonMode.GET
  def _getM_polygonMode(self) -> PolygonMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QRhiGraphicsPipeline::m_polygonMode'.
    """
    #  reads the data member PolygonMode QRhiGraphicsPipeline::m_polygonMode
    return QRhiGraphicsPipeline.PolygonMode(self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline13m_polygonMode',
    ))

  @m_multiViewCount.GET
  def _getM_multiViewCount(self) -> int:
    """
    Reads Qt's data member 'int QRhiGraphicsPipeline::m_multiViewCount'.
    """
    #  reads the data member int QRhiGraphicsPipeline::m_multiViewCount
    return self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline16m_multiViewCount',
    )

  @m_vertexInputLayout.GET
  def _getM_vertexInputLayout(self) -> QRhiVertexInputLayout:
    """
    Reads Qt's data member 'QRhiVertexInputLayout
    QRhiGraphicsPipeline::m_vertexInputLayout' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRhiGraphicsPipeline. It keeps this object alive while it is held.
    """
    #  reads the data member QRhiVertexInputLayout
    #      QRhiGraphicsPipeline::m_vertexInputLayout
    address = self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline19m_vertexInputLayout',
    )
    from . import QRhiVertexInputLayout
    return QRhiVertexInputLayout._cuteInside(address, self)

  @m_shaderResourceBindings.GET
  def _getM_shaderResourceBindings(
      self,
  ) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    QRhiGraphicsPipeline::m_shaderResourceBindings'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      QRhiGraphicsPipeline::m_shaderResourceBindings
    address = self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline24m_shaderResourceBindings',
    )
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @m_renderPassDesc.GET
  def _getM_renderPassDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QRhiGraphicsPipeline::m_renderPassDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QRhiGraphicsPipeline::m_renderPassDesc
    address = self.uglySide.call(
        'ritual_get_20QRhiGraphicsPipeline16m_renderPassDesc',
    )
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def resourceType(self) -> QRhiResource.Type:
    """
    Calls Qt's 'QRhiResource::Type QRhiGraphicsPipeline::resourceType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#resourceType

    Returns
    -------

    QRhiResource.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiResource.Type(number)' gives.
    """
    #  QRhiResource::Type QRhiGraphicsPipeline::resourceType() const
    ritual = 'ritual_ZNK20QRhiGraphicsPipeline12resourceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QRhiGraphicsPipeline12resourceTypeEv'
    return QRhiResource.Type(self.uglySide.call(ritual))

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiGraphicsPipeline::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigraphicspipeline.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiGraphicsPipeline::flags() const
    return QRhiGraphicsPipeline.Flags(self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline5flagsEv',
    ))

  def topology(self) -> Topology:
    """
    Calls Qt's 'Topology QRhiGraphicsPipeline::topology() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigraphicspipeline.html#topology

    Returns
    -------

    Topology
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Topology(number)' gives.
    """
    #  Topology QRhiGraphicsPipeline::topology() const
    return QRhiGraphicsPipeline.Topology(self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline8topologyEv',
    ))

  def cullMode(self) -> CullMode:
    """
    Calls Qt's 'CullMode QRhiGraphicsPipeline::cullMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigraphicspipeline.html#cullMode

    Returns
    -------

    CullMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'CullMode(number)' gives.
    """
    #  CullMode QRhiGraphicsPipeline::cullMode() const
    return QRhiGraphicsPipeline.CullMode(self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline8cullModeEv',
    ))

  def frontFace(self) -> FrontFace:
    """
    Calls Qt's 'FrontFace QRhiGraphicsPipeline::frontFace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#frontFace

    Returns
    -------

    FrontFace
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FrontFace(number)' gives.
    """
    #  FrontFace QRhiGraphicsPipeline::frontFace() const
    return QRhiGraphicsPipeline.FrontFace(self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline9frontFaceEv',
    ))

  def cbeginTargetBlends(self) -> Optional[TargetBlend]:
    """
    Calls Qt's 'const TargetBlend *QRhiGraphicsPipeline::cbeginTargetBlends()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#cbeginTargetBlends

    Returns
    -------

    Optional[TargetBlend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const TargetBlend *QRhiGraphicsPipeline::cbeginTargetBlends() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline18cbeginTargetBlendsEv',
    )
    return QRhiGraphicsPipeline.TargetBlend._cuteAt(address)

  def cendTargetBlends(self) -> Optional[TargetBlend]:
    """
    Calls Qt's 'const TargetBlend *QRhiGraphicsPipeline::cendTargetBlends()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#cendTargetBlends

    Returns
    -------

    Optional[TargetBlend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const TargetBlend *QRhiGraphicsPipeline::cendTargetBlends() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline16cendTargetBlendsEv',
    )
    return QRhiGraphicsPipeline.TargetBlend._cuteAt(address)

  @overload(int)
  def targetBlendAt(self, index: int) -> Optional[TargetBlend]:
    """
    Calls Qt's 'const TargetBlend
    *QRhiGraphicsPipeline::targetBlendAt(qsizetype index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#targetBlendAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[TargetBlend]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const TargetBlend *QRhiGraphicsPipeline::targetBlendAt(qsizetype
    #      index) const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline13targetBlendAtEx', index,
    )
    return QRhiGraphicsPipeline.TargetBlend._cuteAt(address)

  def targetBlendCount(self) -> int:
    """
    Calls Qt's 'qsizetype QRhiGraphicsPipeline::targetBlendCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#targetBlendCount
    """
    #  qsizetype QRhiGraphicsPipeline::targetBlendCount() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline16targetBlendCountEv',
    )

  def hasDepthTest(self) -> bool:
    """
    Calls Qt's 'bool QRhiGraphicsPipeline::hasDepthTest() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#hasDepthTest
    """
    #  bool QRhiGraphicsPipeline::hasDepthTest() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline12hasDepthTestEv',
    )

  def hasDepthWrite(self) -> bool:
    """
    Calls Qt's 'bool QRhiGraphicsPipeline::hasDepthWrite() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#hasDepthWrite
    """
    #  bool QRhiGraphicsPipeline::hasDepthWrite() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline13hasDepthWriteEv',
    )

  def hasDepthClamp(self) -> bool:
    """
    Calls Qt's 'bool QRhiGraphicsPipeline::hasDepthClamp() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#hasDepthClamp
    """
    #  bool QRhiGraphicsPipeline::hasDepthClamp() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline13hasDepthClampEv',
    )

  def depthOp(self) -> CompareOp:
    """
    Calls Qt's 'CompareOp QRhiGraphicsPipeline::depthOp() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigraphicspipeline.html#depthOp

    Returns
    -------

    CompareOp
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'CompareOp(number)' gives.
    """
    #  CompareOp QRhiGraphicsPipeline::depthOp() const
    return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline7depthOpEv',
    ))

  def hasStencilTest(self) -> bool:
    """
    Calls Qt's 'bool QRhiGraphicsPipeline::hasStencilTest() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#hasStencilTest
    """
    #  bool QRhiGraphicsPipeline::hasStencilTest() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline14hasStencilTestEv',
    )

  def stencilFront(self) -> StencilOpState:
    """
    Calls Qt's 'StencilOpState QRhiGraphicsPipeline::stencilFront() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#stencilFront

    Returns
    -------

    StencilOpState
      A new cute QRhiGraphicsPipeline::StencilOpState around the copy Qt gave
      back. Python owns it.
    """
    #  StencilOpState QRhiGraphicsPipeline::stencilFront() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline12stencilFrontEv',
    )
    return QRhiGraphicsPipeline.StencilOpState._cuteOwning(address)

  def stencilBack(self) -> StencilOpState:
    """
    Calls Qt's 'StencilOpState QRhiGraphicsPipeline::stencilBack() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#stencilBack

    Returns
    -------

    StencilOpState
      A new cute QRhiGraphicsPipeline::StencilOpState around the copy Qt gave
      back. Python owns it.
    """
    #  StencilOpState QRhiGraphicsPipeline::stencilBack() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline11stencilBackEv',
    )
    return QRhiGraphicsPipeline.StencilOpState._cuteOwning(address)

  def stencilReadMask(self) -> int:
    """
    Calls Qt's 'quint32 QRhiGraphicsPipeline::stencilReadMask() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#stencilReadMask
    """
    #  quint32 QRhiGraphicsPipeline::stencilReadMask() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline15stencilReadMaskEv',
    )

  def stencilWriteMask(self) -> int:
    """
    Calls Qt's 'quint32 QRhiGraphicsPipeline::stencilWriteMask() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#stencilWriteMask
    """
    #  quint32 QRhiGraphicsPipeline::stencilWriteMask() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline16stencilWriteMaskEv',
    )

  def sampleCount(self) -> int:
    """
    Calls Qt's 'int QRhiGraphicsPipeline::sampleCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#sampleCount
    """
    #  int QRhiGraphicsPipeline::sampleCount() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline11sampleCountEv',
    )

  def lineWidth(self) -> float:
    """
    Calls Qt's 'float QRhiGraphicsPipeline::lineWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#lineWidth
    """
    #  float QRhiGraphicsPipeline::lineWidth() const
    return self.uglySide.call('ritual_ZNK20QRhiGraphicsPipeline9lineWidthEv')

  def depthBias(self) -> int:
    """
    Calls Qt's 'int QRhiGraphicsPipeline::depthBias() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#depthBias
    """
    #  int QRhiGraphicsPipeline::depthBias() const
    return self.uglySide.call('ritual_ZNK20QRhiGraphicsPipeline9depthBiasEv')

  def slopeScaledDepthBias(self) -> float:
    """
    Calls Qt's 'float QRhiGraphicsPipeline::slopeScaledDepthBias() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#slopeScaledDepthBias
    """
    #  float QRhiGraphicsPipeline::slopeScaledDepthBias() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline20slopeScaledDepthBiasEv',
    )

  def cbeginShaderStages(self) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage
    *QRhiGraphicsPipeline::cbeginShaderStages() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#cbeginShaderStages

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QRhiGraphicsPipeline::cbeginShaderStages()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline18cbeginShaderStagesEv',
    )
    from . import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  def cendShaderStages(self) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage
    *QRhiGraphicsPipeline::cendShaderStages() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#cendShaderStages

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QRhiGraphicsPipeline::cendShaderStages() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline16cendShaderStagesEv',
    )
    from . import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  @overload(int)
  def shaderStageAt(self, index: int) -> Optional[QRhiShaderStage]:
    """
    Calls Qt's 'const QRhiShaderStage
    *QRhiGraphicsPipeline::shaderStageAt(qsizetype index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#shaderStageAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiShaderStage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiShaderStage *QRhiGraphicsPipeline::shaderStageAt(qsizetype
    #      index) const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline13shaderStageAtEx', index,
    )
    from . import QRhiShaderStage
    return QRhiShaderStage._cuteAt(address)

  def shaderStageCount(self) -> int:
    """
    Calls Qt's 'qsizetype QRhiGraphicsPipeline::shaderStageCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#shaderStageCount
    """
    #  qsizetype QRhiGraphicsPipeline::shaderStageCount() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline16shaderStageCountEv',
    )

  def vertexInputLayout(self) -> QRhiVertexInputLayout:
    """
    Calls Qt's 'QRhiVertexInputLayout
    QRhiGraphicsPipeline::vertexInputLayout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#vertexInputLayout

    Returns
    -------

    QRhiVertexInputLayout
      A new cute QRhiVertexInputLayout around the copy Qt gave back. Python
      owns it.
    """
    #  QRhiVertexInputLayout QRhiGraphicsPipeline::vertexInputLayout() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline17vertexInputLayoutEv',
    )
    from . import QRhiVertexInputLayout
    return QRhiVertexInputLayout._cuteOwning(address)

  def shaderResourceBindings(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QRhiGraphicsPipeline::shaderResourceBindings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#shaderResourceBindings

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShaderResourceBindings
    #      *QRhiGraphicsPipeline::shaderResourceBindings() const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline22shaderResourceBindingsEv',
    )
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  def renderPassDescriptor(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Calls Qt's 'QRhiRenderPassDescriptor
    *QRhiGraphicsPipeline::renderPassDescriptor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#renderPassDescriptor

    Returns
    -------

    Optional[QRhiRenderPassDescriptor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderPassDescriptor *QRhiGraphicsPipeline::renderPassDescriptor()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline20renderPassDescriptorEv',
    )
    from . import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  def patchControlPointCount(self) -> int:
    """
    Calls Qt's 'int QRhiGraphicsPipeline::patchControlPointCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#patchControlPointCount
    """
    #  int QRhiGraphicsPipeline::patchControlPointCount() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline22patchControlPointCountEv',
    )

  def polygonMode(self) -> PolygonMode:
    """
    Calls Qt's 'PolygonMode QRhiGraphicsPipeline::polygonMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#polygonMode

    Returns
    -------

    PolygonMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'PolygonMode(number)'
      gives.
    """
    #  PolygonMode QRhiGraphicsPipeline::polygonMode() const
    return QRhiGraphicsPipeline.PolygonMode(self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline11polygonModeEv',
    ))

  def multiViewCount(self) -> int:
    """
    Calls Qt's 'int QRhiGraphicsPipeline::multiViewCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#multiViewCount
    """
    #  int QRhiGraphicsPipeline::multiViewCount() const
    return self.uglySide.call(
        'ritual_ZNK20QRhiGraphicsPipeline14multiViewCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::Flags
    QRhiGraphicsPipeline::m_flags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.Flags):
      raise TypeException('m_flags', value, QRhiGraphicsPipeline.Flags)
    #  writes the data member Flags QRhiGraphicsPipeline::m_flags
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline7m_flags', value.value,
    )

  @m_topology.SET
  def _setM_topology(self, value: Topology) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::Topology
    QRhiGraphicsPipeline::m_topology'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.Topology):
      raise TypeException('m_topology', value, QRhiGraphicsPipeline.Topology)
    #  writes the data member Topology QRhiGraphicsPipeline::m_topology
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline10m_topology', value.value,
    )

  @m_cullMode.SET
  def _setM_cullMode(self, value: CullMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CullMode
    QRhiGraphicsPipeline::m_cullMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.CullMode):
      raise TypeException('m_cullMode', value, QRhiGraphicsPipeline.CullMode)
    #  writes the data member CullMode QRhiGraphicsPipeline::m_cullMode
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline10m_cullMode', value.value,
    )

  @m_frontFace.SET
  def _setM_frontFace(self, value: FrontFace) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::FrontFace
    QRhiGraphicsPipeline::m_frontFace'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.FrontFace):
      raise TypeException(
          'm_frontFace', value, QRhiGraphicsPipeline.FrontFace)
    #  writes the data member FrontFace QRhiGraphicsPipeline::m_frontFace
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline11m_frontFace', value.value,
    )

  @m_depthTest.SET
  def _setM_depthTest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGraphicsPipeline::m_depthTest'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthTest', value, bool)
    #  writes the data member bool QRhiGraphicsPipeline::m_depthTest
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline11m_depthTest', value,
    )

  @m_depthWrite.SET
  def _setM_depthWrite(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGraphicsPipeline::m_depthWrite'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthWrite', value, bool)
    #  writes the data member bool QRhiGraphicsPipeline::m_depthWrite
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline12m_depthWrite', value,
    )

  @m_depthClamp.SET
  def _setM_depthClamp(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGraphicsPipeline::m_depthClamp'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_depthClamp', value, bool)
    #  writes the data member bool QRhiGraphicsPipeline::m_depthClamp
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline12m_depthClamp', value,
    )

  @m_depthOp.SET
  def _setM_depthOp(self, value: CompareOp) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QRhiGraphicsPipeline::m_depthOp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.CompareOp):
      raise TypeException('m_depthOp', value, QRhiGraphicsPipeline.CompareOp)
    #  writes the data member CompareOp QRhiGraphicsPipeline::m_depthOp
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline9m_depthOp', value.value,
    )

  @m_stencilTest.SET
  def _setM_stencilTest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGraphicsPipeline::m_stencilTest'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_stencilTest', value, bool)
    #  writes the data member bool QRhiGraphicsPipeline::m_stencilTest
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline13m_stencilTest', value,
    )

  @m_stencilFront.SET
  def _setM_stencilFront(self, value: StencilOpState) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QRhiGraphicsPipeline::m_stencilFront'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.StencilOpState):
      raise TypeException(
          'm_stencilFront', value, QRhiGraphicsPipeline.StencilOpState)
    #  writes the data member StencilOpState
    #      QRhiGraphicsPipeline::m_stencilFront
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline14m_stencilFront',
        self._valueOf(value),
    )

  @m_stencilBack.SET
  def _setM_stencilBack(self, value: StencilOpState) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QRhiGraphicsPipeline::m_stencilBack'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.StencilOpState):
      raise TypeException(
          'm_stencilBack', value, QRhiGraphicsPipeline.StencilOpState)
    #  writes the data member StencilOpState
    #      QRhiGraphicsPipeline::m_stencilBack
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline13m_stencilBack',
        self._valueOf(value),
    )

  @m_stencilReadMask.SET
  def _setM_stencilReadMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiGraphicsPipeline::m_stencilReadMask'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stencilReadMask', value, int)
    #  writes the data member quint32 QRhiGraphicsPipeline::m_stencilReadMask
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline17m_stencilReadMask', value,
    )

  @m_stencilWriteMask.SET
  def _setM_stencilWriteMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QRhiGraphicsPipeline::m_stencilWriteMask'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_stencilWriteMask', value, int)
    #  writes the data member quint32
    #      QRhiGraphicsPipeline::m_stencilWriteMask
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline18m_stencilWriteMask', value,
    )

  @m_sampleCount.SET
  def _setM_sampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiGraphicsPipeline::m_sampleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sampleCount', value, int)
    #  writes the data member int QRhiGraphicsPipeline::m_sampleCount
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline13m_sampleCount', value,
    )

  @m_lineWidth.SET
  def _setM_lineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QRhiGraphicsPipeline::m_lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lineWidth', value, int, float)
    #  writes the data member float QRhiGraphicsPipeline::m_lineWidth
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline11m_lineWidth', value,
    )

  @m_depthBias.SET
  def _setM_depthBias(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiGraphicsPipeline::m_depthBias'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_depthBias', value, int)
    #  writes the data member int QRhiGraphicsPipeline::m_depthBias
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline11m_depthBias', value,
    )

  @m_slopeScaledDepthBias.SET
  def _setM_slopeScaledDepthBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QRhiGraphicsPipeline::m_slopeScaledDepthBias'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_slopeScaledDepthBias', value, int, float)
    #  writes the data member float
    #      QRhiGraphicsPipeline::m_slopeScaledDepthBias
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline22m_slopeScaledDepthBias', value,
    )

  @m_patchControlPointCount.SET
  def _setM_patchControlPointCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QRhiGraphicsPipeline::m_patchControlPointCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_patchControlPointCount', value, int)
    #  writes the data member int
    #      QRhiGraphicsPipeline::m_patchControlPointCount
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline24m_patchControlPointCount', value,
    )

  @m_polygonMode.SET
  def _setM_polygonMode(self, value: PolygonMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QRhiGraphicsPipeline::m_polygonMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.PolygonMode):
      raise TypeException(
          'm_polygonMode', value, QRhiGraphicsPipeline.PolygonMode)
    #  writes the data member PolygonMode QRhiGraphicsPipeline::m_polygonMode
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline13m_polygonMode', value.value,
    )

  @m_multiViewCount.SET
  def _setM_multiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRhiGraphicsPipeline::m_multiViewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_multiViewCount', value, int)
    #  writes the data member int QRhiGraphicsPipeline::m_multiViewCount
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline16m_multiViewCount', value,
    )

  @m_vertexInputLayout.SET
  def _setM_vertexInputLayout(self, value: QRhiVertexInputLayout) -> None:
    """
    Writes Qt's data member 'QRhiVertexInputLayout
    QRhiGraphicsPipeline::m_vertexInputLayout'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiVertexInputLayout
    if not isinstance(value, QRhiVertexInputLayout):
      raise TypeException(
          'm_vertexInputLayout', value, QRhiVertexInputLayout)
    #  writes the data member QRhiVertexInputLayout
    #      QRhiGraphicsPipeline::m_vertexInputLayout
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline19m_vertexInputLayout',
        self._valueOf(value),
    )

  @m_shaderResourceBindings.SET
  def _setM_shaderResourceBindings(
      self,
      value: QRhiShaderResourceBindings,
  ) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    QRhiGraphicsPipeline::m_shaderResourceBindings'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'm_shaderResourceBindings', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      QRhiGraphicsPipeline::m_shaderResourceBindings
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline24m_shaderResourceBindings',
        self._addressOf(value),
    )

  @m_renderPassDesc.SET
  def _setM_renderPassDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QRhiGraphicsPipeline::m_renderPassDesc'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_renderPassDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QRhiGraphicsPipeline::m_renderPassDesc
    self.uglySide.call(
        'ritual_set_20QRhiGraphicsPipeline16m_renderPassDesc',
        self._addressOf(value),
    )

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setFlags(Flags f)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setFlags

    Parameters
    ----------

    f : Flags
      Passed on as its number.
    """
    #  void QRhiGraphicsPipeline::setFlags(Flags f)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline8setFlagsE6QFlagsINS_4FlagEE',
        f.value,
    )

  @overload(Topology)
  def setTopology(self, t: Topology) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setTopology(Topology t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setTopology

    Parameters
    ----------

    t : Topology
      Passed on as its number.
    """
    #  void QRhiGraphicsPipeline::setTopology(Topology t)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline11setTopologyENS_8TopologyE',
        t.value,
    )

  @overload(CullMode)
  def setCullMode(self, mode: CullMode) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setCullMode(CullMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setCullMode

    Parameters
    ----------

    mode : CullMode
      Passed on as its number.
    """
    #  void QRhiGraphicsPipeline::setCullMode(CullMode mode)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline11setCullModeENS_8CullModeE',
        mode.value,
    )

  @overload(FrontFace)
  def setFrontFace(self, f: FrontFace) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setFrontFace(FrontFace f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setFrontFace

    Parameters
    ----------

    f : FrontFace
      Passed on as its number.
    """
    #  void QRhiGraphicsPipeline::setFrontFace(FrontFace f)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline12setFrontFaceENS_9FrontFaceE',
        f.value,
    )

  @overload(bool)
  def setDepthTest(self, enable: bool) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setDepthTest(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setDepthTest

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setDepthTest(bool enable)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline12setDepthTestEb', enable,
    )

  @overload(bool)
  def setDepthWrite(self, enable: bool) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setDepthWrite(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setDepthWrite

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setDepthWrite(bool enable)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline13setDepthWriteEb', enable,
    )

  @overload(bool)
  def setDepthClamp(self, enable: bool) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setDepthClamp(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setDepthClamp

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setDepthClamp(bool enable)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline13setDepthClampEb', enable,
    )

  @overload(CompareOp)
  def setDepthOp(self, op: CompareOp) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setDepthOp(CompareOp op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setDepthOp

    Parameters
    ----------

    op : CompareOp
      Passed on as its number.
    """
    #  void QRhiGraphicsPipeline::setDepthOp(CompareOp op)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline10setDepthOpENS_9CompareOpE',
        op.value,
    )

  @overload(bool)
  def setStencilTest(self, enable: bool) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilTest(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setStencilTest

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setStencilTest(bool enable)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline14setStencilTestEb', enable,
    )

  @overload(StencilOpState)
  def setStencilFront(self, state: StencilOpState) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilFront(const
    StencilOpState &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setStencilFront

    Parameters
    ----------

    state : StencilOpState
      Passed on as a value: Qt reads the C++
      QRhiGraphicsPipeline::StencilOpState, which stays Python's own.
    """
    #  void QRhiGraphicsPipeline::setStencilFront(const StencilOpState
    #      &state)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline15setStencilFrontERKNS_14StencilOpS'
        'tateE',
        self._valueOf(state),
    )

  @overload(StencilOpState)
  def setStencilBack(self, state: StencilOpState) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilBack(const
    StencilOpState &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setStencilBack

    Parameters
    ----------

    state : StencilOpState
      Passed on as a value: Qt reads the C++
      QRhiGraphicsPipeline::StencilOpState, which stays Python's own.
    """
    #  void QRhiGraphicsPipeline::setStencilBack(const StencilOpState &state)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline14setStencilBackERKNS_14StencilOpSt'
        'ateE',
        self._valueOf(state),
    )

  @overload(int)
  def setStencilReadMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilReadMask(quint32 mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setStencilReadMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setStencilReadMask(quint32 mask)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline18setStencilReadMaskEj', mask,
    )

  @overload(int)
  def setStencilWriteMask(self, mask: int) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setStencilWriteMask(quint32
    mask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setStencilWriteMask

    Parameters
    ----------

    mask : int
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setStencilWriteMask(quint32 mask)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline19setStencilWriteMaskEj', mask,
    )

  @overload(int)
  def setSampleCount(self, s: int) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setSampleCount(int s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setSampleCount

    Parameters
    ----------

    s : int
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setSampleCount(int s)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline14setSampleCountEi', s,
    )

  @overload(float)
  def setLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setLineWidth(float width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setLineWidth(float width)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline12setLineWidthEf', width,
    )

  @overload(int)
  def setDepthBias(self, bias: int) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setDepthBias(int bias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setDepthBias

    Parameters
    ----------

    bias : int
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setDepthBias(int bias)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline12setDepthBiasEi', bias,
    )

  @overload(float)
  def setSlopeScaledDepthBias(self, bias: float) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setSlopeScaledDepthBias(float
    bias)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setSlopeScaledDepthBias

    Parameters
    ----------

    bias : float
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setSlopeScaledDepthBias(float bias)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline23setSlopeScaledDepthBiasEf', bias,
    )

  @overload(QRhiVertexInputLayout)
  def setVertexInputLayout(self, layout: QRhiVertexInputLayout) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setVertexInputLayout(const
    QRhiVertexInputLayout &layout)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setVertexInputLayout

    Parameters
    ----------

    layout : QRhiVertexInputLayout
      Passed on as a value: Qt reads the C++ QRhiVertexInputLayout, which
      stays Python's own.
    """
    #  void QRhiGraphicsPipeline::setVertexInputLayout(const
    #      QRhiVertexInputLayout &layout)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline20setVertexInputLayoutERK21QRhiVert'
        'exInputLayout',
        self._valueOf(layout),
    )

  @overload(QRhiShaderResourceBindings)
  @overload(NoneType)
  def setShaderResourceBindings(
      self,
      srb: Optional[QRhiShaderResourceBindings],
  ) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setShaderResourceBindings(
    QRhiShaderResourceBindings *srb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html

    Parameters
    ----------

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGraphicsPipeline::setShaderResourceBindings(
    #      QRhiShaderResourceBindings *srb)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline25setShaderResourceBindingsEP26QRhi'
        'ShaderResourceBindings',
        self._addressOf(srb),
    )

  @overload(QRhiRenderPassDescriptor)
  @overload(NoneType)
  def setRenderPassDescriptor(
      self,
      desc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void
    QRhiGraphicsPipeline::setRenderPassDescriptor(QRhiRenderPassDescriptor
    *desc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setRenderPassDescriptor

    Parameters
    ----------

    desc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGraphicsPipeline::setRenderPassDescriptor(
    #      QRhiRenderPassDescriptor *desc)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline23setRenderPassDescriptorEP24QRhiRe'
        'nderPassDescriptor',
        self._addressOf(desc),
    )

  @overload(int)
  def setPatchControlPointCount(self, count: int) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setPatchControlPointCount(int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setPatchControlPointCount(int count)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline25setPatchControlPointCountEi',
        count,
    )

  @overload(PolygonMode)
  def setPolygonMode(self, mode: PolygonMode) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setPolygonMode(PolygonMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setPolygonMode

    Parameters
    ----------

    mode : PolygonMode
      Passed on as its number.
    """
    #  void QRhiGraphicsPipeline::setPolygonMode(PolygonMode mode)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline14setPolygonModeENS_11PolygonModeE',
        mode.value,
    )

  @overload(int)
  def setMultiViewCount(self, count: int) -> None:
    """
    Calls Qt's 'void QRhiGraphicsPipeline::setMultiViewCount(int count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setMultiViewCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QRhiGraphicsPipeline::setMultiViewCount(int count)
    self.uglySide.call(
        'ritual_ZN20QRhiGraphicsPipeline17setMultiViewCountEi', count,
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

  @overload(QRhiImplementation)
  @overload(NoneType)
  def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGraphicsPipeline::QRhiGraphicsPipeline(QRhiImplementation *rhi)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#QRhiGraphicsPipeline

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QRhiGraphicsPipeline::QRhiGraphicsPipeline(QRhiImplementation *rhi)
    self._noteCreation(QRhiGraphicsPipeline, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QRhiGraphicsPipelineC1EP18QRhiImplementation',
        self._addressOf(rhi),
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

  @abstract
  def create(self) -> bool:
    """
    Qt's 'bool QRhiGraphicsPipeline::create()', an abstract method: a class
    built on QRhiGraphicsPipeline writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhigraphicspipeline.html#create
    """

  def setShaderStages(self, list: Iterable[QRhiShaderStage]) -> None:
    """
    Sets the shader stages of the pipeline, as Qt's template 'void
    QRhiGraphicsPipeline::setShaderStages<InputIterator>(InputIterator
    first, InputIterator last)' and Qt's 'void
    QRhiGraphicsPipeline::setShaderStages(std::
    initializer_list<QRhiShaderStage> list)': the pair of iterators and the
    list in braces of C++ are one iterable of Python, as
    'setShaderStages([vertexStage, fragmentStage])'. Written by hand: a
    ritual written by hand runs Qt's template over the objects, and Qt
    keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setShaderStages

    Parameters
    ----------

    list : Iterable[QRhiShaderStage]
      A list, a tuple, a generator, a cute 'QList[QRhiShaderStage]' or any
      other iterable of Python, holding QRhiShaderStage objects and nothing
      else. An empty one leaves the pipeline without shader stages.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiShaderStage. Nothing reaches C++ then, and the pipeline keeps
      what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    from . import QRhiShaderStage
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiShaderStage):
        raise TypeException('list[%d]' % index, item, QRhiShaderStage)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_shader_stages',
        ctypes.addressof(array), len(items),
    )

  def setTargetBlends(self, list: Iterable[TargetBlend]) -> None:
    """
    Sets the blend settings of the color targets of the pipeline, as Qt's
    template 'void
    QRhiGraphicsPipeline::setTargetBlends<InputIterator>(InputIterator
    first, InputIterator last)' and Qt's 'void
    QRhiGraphicsPipeline::setTargetBlends(std::initializer_list<TargetBlend>
    list)': the pair of iterators and the list in braces of C++ are one
    iterable of Python, as 'setTargetBlends([first, second])'. Written by
    hand: a ritual written by hand runs Qt's template over the objects,
    and Qt keeps a copy of each.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigraphicspipeline.html#setTargetBlends

    Parameters
    ----------

    list : Iterable[TargetBlend]
      A list, a tuple, a generator or any other iterable of Python, holding
      QRhiGraphicsPipeline.TargetBlend objects and nothing else. An empty
      one leaves the pipeline without target blends.

    Raises
    ------

    TypeException
      'list' is no iterable, or holds something that is no
      QRhiGraphicsPipeline.TargetBlend. Nothing reaches C++ then, and the
      pipeline keeps what it had.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in from worktoy.
    from worktoy.waitaminute import TypeException
    try:
      iterator = iter(list)
    except TypeError as typeError:
      raise TypeException('list', list, Iterable) from typeError
    items = [*iterator]
    for index, item in enumerate(items):
      if not isinstance(item, QRhiGraphicsPipeline.TargetBlend):
        raise TypeException(
            'list[%d]' % index, item, QRhiGraphicsPipeline.TargetBlend)
    #  The ritual takes the addresses of the objects, as an array, and
    #  their count. 'items' holds the objects until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    self.uglySide.call(
        'ritual_cute_rhi_set_target_blends',
        ctypes.addressof(array), len(items),
    )
