"""
QSSGRhiGraphicsPipelineState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrhicontext.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiGraphicsPipeline

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiGraphicsPipelineState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiGraphicsPipelineState: a plain Python object
  standing in front of one C++ QSSGRhiGraphicsPipelineState.

  C++ hands a QSSGRhiGraphicsPipelineState around as a copy, so every C++
  QSSGRhiGraphicsPipelineState behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGRhiGraphicsPipelineState yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRhiGraphicsPipelineState that Python can read are attributes, 17 in
  all: 'depthFunc', 'cullMode', 'polygonMode', 'stencilOpFrontState',
  'stencilWriteMask', 'stencilRef', 'depthBias', 'samples',
  'colorAttachmentCount', 'viewCount', 'slopeScaledDepthBias', 'lineWidth',
  'flags', 'viewport', 'scissor', 'userSetCullMode', 'shaderPipeline'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRhiGraphicsPipelineState::~QSSGRhiGraphicsPipelineState()': the
    destructor: Python removes its C++ QSSGRhiGraphicsPipelineState by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRhiGraphicsPipelineState is created at the first use, not by
    'QSSGRhiGraphicsPipelineState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiGraphicsPipelineState back gives a copy the
    ritual made for Python, in a new cute QSSGRhiGraphicsPipelineState.
  """

  #  The enums Qt writes inside QSSGRhiGraphicsPipelineState, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Flag(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QSSGRhiGraphicsPipelineState::Flag' of Qt, with the 5
    names Qt gives in it. Qt names the type of its combinations
    'QSSGRhiGraphicsPipelineState::Flags'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    DepthTestEnabled = 0x1
    DepthWriteEnabled = 0x2
    BlendEnabled = 0x4
    UsesStencilRef = 0x8
    UsesScissor = 0x10

  Flags = Flag

  #  The classes Qt writes inside QSSGRhiGraphicsPipelineState, each a class
  #  in here as in C++.

  class InputAssemblerState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiGraphicsPipelineState::InputAssemblerState:
    a plain Python object standing in front of one C++
    QSSGRhiGraphicsPipelineState::InputAssemblerState.

    C++ hands a QSSGRhiGraphicsPipelineState::InputAssemblerState around as a
    copy, so every C++ QSSGRhiGraphicsPipelineState::InputAssemblerState
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiGraphicsPipelineState::InputAssemblerState
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSSGRhiGraphicsPipelineState::InputAssemblerState that
    Python can read are attributes, 3 in all: 'inputLayout', 'topology',
    'targetCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiGraphicsPipelineState::InputAssemblerState::
      ~InputAssemblerState()': the destructor: Python removes its C++
      QSSGRhiGraphicsPipelineState::InputAssemblerState by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGRhiGraphicsPipelineState::InputAssemblerState is created at
      the first use, not by
      'QSSGRhiGraphicsPipelineState::InputAssemblerState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiGraphicsPipelineState::InputAssemblerState
      back gives a copy the ritual made for Python, in a new cute
      QSSGRhiGraphicsPipelineState::InputAssemblerState.
    """

    #  The enums Qt writes inside
    #  QSSGRhiGraphicsPipelineState::InputAssemblerState, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class InputSemantic(CuteNum):
      """
      The enum
      'QSSGRhiGraphicsPipelineState::InputAssemblerState::InputSemantic' of
      Qt, with the 11 names Qt gives in it.
      """

      PositionSemantic = Kee[int](0)
      NormalSemantic = Kee[int](1)
      TexCoord0Semantic = Kee[int](2)
      TexCoord1Semantic = Kee[int](3)
      TangentSemantic = Kee[int](4)
      BinormalSemantic = Kee[int](5)
      ColorSemantic = Kee[int](6)
      MaxTargetSemantic = Kee[int](6)
      JointSemantic = Kee[int](7)
      WeightSemantic = Kee[int](8)
      TexCoordLightmapSemantic = Kee[int](9)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiGraphicsPipelineState::InputAssemblerState'

    #  Qt's '~QSSGRhiGraphicsPipelineState::InputAssemblerState()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QSSGRhiGraphicsPipelineState::InputAssemblerState behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QSSGRhiGraphicsPipelineState19InputAssemblerStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSSGRhiGraphicsPipelineState::InputAssemblerState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    inputLayout = Field()
    topology = Field()
    targetCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @inputLayout.GET
    def _getInputLayout(self) -> QRhiVertexInputLayout:
      """
      Reads Qt's data member 'QRhiVertexInputLayout
      QSSGRhiGraphicsPipelineState::InputAssemblerState::inputLayout' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRhiGraphicsPipelineState::InputAssemblerState. It keeps this object
      alive while it is held.
      """
      #  reads the data member QRhiVertexInputLayout
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState::inputLayout
      address = self.uglySide.call(
          'ritual_get_28QSSGRhiGraphicsPipelineState19InputAssemblerState11'
          'inputLayout',
      )
      from ..QtGui import QRhiVertexInputLayout
      return QRhiVertexInputLayout._cuteInside(address, self)

    @topology.GET
    def _getTopology(self) -> QRhiGraphicsPipeline.Topology:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline::Topology
      QSSGRhiGraphicsPipelineState::InputAssemblerState::topology'.
      """
      #  reads the data member QRhiGraphicsPipeline::Topology
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState::topology
      return QRhiGraphicsPipeline.Topology(self.uglySide.call(
          'ritual_get_28QSSGRhiGraphicsPipelineState19InputAssemblerState8t'
          'opology',
      ))

    @targetCount.GET
    def _getTargetCount(self) -> int:
      """
      Reads Qt's data member 'quint8
      QSSGRhiGraphicsPipelineState::InputAssemblerState::targetCount'.
      """
      #  reads the data member quint8
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState::targetCount
      return self.uglySide.call(
          'ritual_get_28QSSGRhiGraphicsPipelineState19InputAssemblerState11'
          'targetCount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @inputLayout.SET
    def _setInputLayout(self, value: QRhiVertexInputLayout) -> None:
      """
      Writes Qt's data member 'QRhiVertexInputLayout
      QSSGRhiGraphicsPipelineState::InputAssemblerState::inputLayout'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiVertexInputLayout
      if not isinstance(value, QRhiVertexInputLayout):
        raise TypeException('inputLayout', value, QRhiVertexInputLayout)
      #  writes the data member QRhiVertexInputLayout
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState::inputLayout
      self.uglySide.call(
          'ritual_set_28QSSGRhiGraphicsPipelineState19InputAssemblerState11'
          'inputLayout',
          self._valueOf(value),
      )

    @topology.SET
    def _setTopology(self, value: QRhiGraphicsPipeline.Topology) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline::Topology
      QSSGRhiGraphicsPipelineState::InputAssemblerState::topology'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGraphicsPipeline.Topology):
        raise TypeException('topology', value, QRhiGraphicsPipeline.Topology)
      #  writes the data member QRhiGraphicsPipeline::Topology
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState::topology
      self.uglySide.call(
          'ritual_set_28QSSGRhiGraphicsPipelineState19InputAssemblerState8t'
          'opology',
          value.value,
      )

    @targetCount.SET
    def _setTargetCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8
      QSSGRhiGraphicsPipelineState::InputAssemblerState::targetCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('targetCount', value, int)
      #  writes the data member quint8
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState::targetCount
      self.uglySide.call(
          'ritual_set_28QSSGRhiGraphicsPipelineState19InputAssemblerState11'
          'targetCount',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InputAssemblerState:
      """
      Gives a new QSSGRhiGraphicsPipelineState::InputAssemblerState made by
      Qt's copy constructor: a C++
      QSSGRhiGraphicsPipelineState::InputAssemblerState of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRhiGraphicsPipelineState.InputAssemblerState(self)

    def __deepcopy__(self, memo: dict) -> InputAssemblerState:
      """As '__copy__': C++ copies a QSSGRhiGraphicsPipelineState::InputAssemblerState whole."""
      return QSSGRhiGraphicsPipelineState.InputAssemblerState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiGraphicsPipelineState::InputAssemblerState::
      InputAssemblerState()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhigraphicspipelinestate-inputassemblerstate.html
      """
      #  QSSGRhiGraphicsPipelineState::InputAssemblerState::
      #      InputAssemblerState()
      self._noteCreation(
          QSSGRhiGraphicsPipelineState.InputAssemblerState,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN28QSSGRhiGraphicsPipelineState19InputAssemblerState'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRhiGraphicsPipelineState.InputAssemblerState,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiGraphicsPipelineState::InputAssemblerState::
      InputAssemblerState(const
      QSSGRhiGraphicsPipelineState::InputAssemblerState &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhigraphicspipelinestate-inputassemblerstate.html

      Parameters
      ----------

      other : QSSGRhiGraphicsPipelineState.InputAssemblerState
        Passed on as a value: Qt reads the C++
        QSSGRhiGraphicsPipelineState::InputAssemblerState, which stays
        Python's own.
      """
      #  QSSGRhiGraphicsPipelineState::InputAssemblerState::
      #      InputAssemblerState(const
      #      QSSGRhiGraphicsPipelineState::InputAssemblerState &other)
      self._noteCreation(
          QSSGRhiGraphicsPipelineState.InputAssemblerState,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN28QSSGRhiGraphicsPipelineState19InputAssemblerState'
              'C1ERKS0_',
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
  __qt_class__ = 'QSSGRhiGraphicsPipelineState'

  #  Qt's '~QSSGRhiGraphicsPipelineState()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRhiGraphicsPipelineState behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QSSGRhiGraphicsPipelineStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiGraphicsPipelineState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  depthFunc = Field()
  cullMode = Field()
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
  shaderPipeline = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depthFunc.GET
  def _getDepthFunc(self) -> QRhiGraphicsPipeline.CompareOp:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QSSGRhiGraphicsPipelineState::depthFunc'.
    """
    #  reads the data member QRhiGraphicsPipeline::CompareOp
    #      QSSGRhiGraphicsPipelineState::depthFunc
    return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState9depthFunc',
    ))

  @cullMode.GET
  def _getCullMode(self) -> QRhiGraphicsPipeline.CullMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CullMode
    QSSGRhiGraphicsPipelineState::cullMode'.
    """
    #  reads the data member QRhiGraphicsPipeline::CullMode
    #      QSSGRhiGraphicsPipelineState::cullMode
    return QRhiGraphicsPipeline.CullMode(self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState8cullMode',
    ))

  @polygonMode.GET
  def _getPolygonMode(self) -> QRhiGraphicsPipeline.PolygonMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QSSGRhiGraphicsPipelineState::polygonMode'.
    """
    #  reads the data member QRhiGraphicsPipeline::PolygonMode
    #      QSSGRhiGraphicsPipelineState::polygonMode
    return QRhiGraphicsPipeline.PolygonMode(self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState11polygonMode',
    ))

  @stencilOpFrontState.GET
  def _getStencilOpFrontState(self) -> QRhiGraphicsPipeline.StencilOpState:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QSSGRhiGraphicsPipelineState::stencilOpFrontState' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRhiGraphicsPipelineState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRhiGraphicsPipeline::StencilOpState
    #      QSSGRhiGraphicsPipelineState::stencilOpFrontState
    address = self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState19stencilOpFrontState',
    )
    return QRhiGraphicsPipeline.StencilOpState._cuteInside(address, self)

  @stencilWriteMask.GET
  def _getStencilWriteMask(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilWriteMask'.
    """
    #  reads the data member quint32
    #      QSSGRhiGraphicsPipelineState::stencilWriteMask
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState16stencilWriteMask',
    )

  @stencilRef.GET
  def _getStencilRef(self) -> int:
    """
    Reads Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilRef'.
    """
    #  reads the data member quint32 QSSGRhiGraphicsPipelineState::stencilRef
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState10stencilRef',
    )

  @depthBias.GET
  def _getDepthBias(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiGraphicsPipelineState::depthBias'.
    """
    #  reads the data member int QSSGRhiGraphicsPipelineState::depthBias
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState9depthBias',
    )

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiGraphicsPipelineState::samples'.
    """
    #  reads the data member int QSSGRhiGraphicsPipelineState::samples
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState7samples',
    )

  @colorAttachmentCount.GET
  def _getColorAttachmentCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRhiGraphicsPipelineState::colorAttachmentCount'.
    """
    #  reads the data member int
    #      QSSGRhiGraphicsPipelineState::colorAttachmentCount
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState20colorAttachmentCount',
    )

  @viewCount.GET
  def _getViewCount(self) -> int:
    """
    Reads Qt's data member 'int QSSGRhiGraphicsPipelineState::viewCount'.
    """
    #  reads the data member int QSSGRhiGraphicsPipelineState::viewCount
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState9viewCount',
    )

  @slopeScaledDepthBias.GET
  def _getSlopeScaledDepthBias(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRhiGraphicsPipelineState::slopeScaledDepthBias'.
    """
    #  reads the data member float
    #      QSSGRhiGraphicsPipelineState::slopeScaledDepthBias
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState20slopeScaledDepthBias',
    )

  @lineWidth.GET
  def _getLineWidth(self) -> float:
    """
    Reads Qt's data member 'float QSSGRhiGraphicsPipelineState::lineWidth'.
    """
    #  reads the data member float QSSGRhiGraphicsPipelineState::lineWidth
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState9lineWidth',
    )

  @flags.GET
  def _getFlags(self) -> Flags:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState::Flags
    QSSGRhiGraphicsPipelineState::flags'.
    """
    #  reads the data member Flags QSSGRhiGraphicsPipelineState::flags
    return QSSGRhiGraphicsPipelineState.Flags(self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState5flags',
    ))

  @viewport.GET
  def _getViewport(self) -> QRhiViewport:
    """
    Reads Qt's data member 'QRhiViewport
    QSSGRhiGraphicsPipelineState::viewport' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRhiGraphicsPipelineState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRhiViewport
    #      QSSGRhiGraphicsPipelineState::viewport
    address = self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState8viewport',
    )
    from ..QtGui import QRhiViewport
    return QRhiViewport._cuteInside(address, self)

  @scissor.GET
  def _getScissor(self) -> QRhiScissor:
    """
    Reads Qt's data member 'QRhiScissor
    QSSGRhiGraphicsPipelineState::scissor' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRhiGraphicsPipelineState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRhiScissor
    #      QSSGRhiGraphicsPipelineState::scissor
    address = self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState7scissor',
    )
    from ..QtGui import QRhiScissor
    return QRhiScissor._cuteInside(address, self)

  @userSetCullMode.GET
  def _getUserSetCullMode(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRhiGraphicsPipelineState::userSetCullMode'.
    """
    #  reads the data member bool
    #      QSSGRhiGraphicsPipelineState::userSetCullMode
    return self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState15userSetCullMode',
    )

  @shaderPipeline.GET
  def _getShaderPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'const QSSGRhiShaderPipeline *
    QSSGRhiGraphicsPipelineState::shaderPipeline'.
    """
    #  reads the data member const QSSGRhiShaderPipeline *
    #      QSSGRhiGraphicsPipelineState::shaderPipeline
    address = self.uglySide.call(
        'ritual_get_28QSSGRhiGraphicsPipelineState14shaderPipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depthFunc.SET
  def _setDepthFunc(self, value: QRhiGraphicsPipeline.CompareOp) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QSSGRhiGraphicsPipelineState::depthFunc'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.CompareOp):
      raise TypeException('depthFunc', value, QRhiGraphicsPipeline.CompareOp)
    #  writes the data member QRhiGraphicsPipeline::CompareOp
    #      QSSGRhiGraphicsPipelineState::depthFunc
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState9depthFunc', value.value,
    )

  @cullMode.SET
  def _setCullMode(self, value: QRhiGraphicsPipeline.CullMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CullMode
    QSSGRhiGraphicsPipelineState::cullMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.CullMode):
      raise TypeException('cullMode', value, QRhiGraphicsPipeline.CullMode)
    #  writes the data member QRhiGraphicsPipeline::CullMode
    #      QSSGRhiGraphicsPipelineState::cullMode
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState8cullMode', value.value,
    )

  @polygonMode.SET
  def _setPolygonMode(self, value: QRhiGraphicsPipeline.PolygonMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QSSGRhiGraphicsPipelineState::polygonMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.PolygonMode):
      raise TypeException(
          'polygonMode', value, QRhiGraphicsPipeline.PolygonMode)
    #  writes the data member QRhiGraphicsPipeline::PolygonMode
    #      QSSGRhiGraphicsPipelineState::polygonMode
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState11polygonMode',
        value.value,
    )

  @stencilOpFrontState.SET
  def _setStencilOpFrontState(
      self,
      value: QRhiGraphicsPipeline.StencilOpState,
  ) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::StencilOpState
    QSSGRhiGraphicsPipelineState::stencilOpFrontState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.StencilOpState):
      raise TypeException(
          'stencilOpFrontState', value, QRhiGraphicsPipeline.StencilOpState)
    #  writes the data member QRhiGraphicsPipeline::StencilOpState
    #      QSSGRhiGraphicsPipelineState::stencilOpFrontState
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState19stencilOpFrontState',
        self._valueOf(value),
    )

  @stencilWriteMask.SET
  def _setStencilWriteMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilWriteMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stencilWriteMask', value, int)
    #  writes the data member quint32
    #      QSSGRhiGraphicsPipelineState::stencilWriteMask
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState16stencilWriteMask', value,
    )

  @stencilRef.SET
  def _setStencilRef(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QSSGRhiGraphicsPipelineState::stencilRef'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stencilRef', value, int)
    #  writes the data member quint32
    #      QSSGRhiGraphicsPipelineState::stencilRef
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState10stencilRef', value,
    )

  @depthBias.SET
  def _setDepthBias(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiGraphicsPipelineState::depthBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depthBias', value, int)
    #  writes the data member int QSSGRhiGraphicsPipelineState::depthBias
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState9depthBias', value,
    )

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiGraphicsPipelineState::samples'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int QSSGRhiGraphicsPipelineState::samples
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState7samples', value,
    )

  @colorAttachmentCount.SET
  def _setColorAttachmentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRhiGraphicsPipelineState::colorAttachmentCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('colorAttachmentCount', value, int)
    #  writes the data member int
    #      QSSGRhiGraphicsPipelineState::colorAttachmentCount
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState20colorAttachmentCount',
        value,
    )

  @viewCount.SET
  def _setViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSSGRhiGraphicsPipelineState::viewCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('viewCount', value, int)
    #  writes the data member int QSSGRhiGraphicsPipelineState::viewCount
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState9viewCount', value,
    )

  @slopeScaledDepthBias.SET
  def _setSlopeScaledDepthBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRhiGraphicsPipelineState::slopeScaledDepthBias'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('slopeScaledDepthBias', value, int, float)
    #  writes the data member float
    #      QSSGRhiGraphicsPipelineState::slopeScaledDepthBias
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState20slopeScaledDepthBias',
        value,
    )

  @lineWidth.SET
  def _setLineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRhiGraphicsPipelineState::lineWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lineWidth', value, int, float)
    #  writes the data member float QSSGRhiGraphicsPipelineState::lineWidth
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState9lineWidth', value,
    )

  @flags.SET
  def _setFlags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState::Flags
    QSSGRhiGraphicsPipelineState::flags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRhiGraphicsPipelineState.Flags):
      raise TypeException('flags', value, QSSGRhiGraphicsPipelineState.Flags)
    #  writes the data member Flags QSSGRhiGraphicsPipelineState::flags
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState5flags', value.value,
    )

  @viewport.SET
  def _setViewport(self, value: QRhiViewport) -> None:
    """
    Writes Qt's data member 'QRhiViewport
    QSSGRhiGraphicsPipelineState::viewport'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiViewport
    if not isinstance(value, QRhiViewport):
      raise TypeException('viewport', value, QRhiViewport)
    #  writes the data member QRhiViewport
    #      QSSGRhiGraphicsPipelineState::viewport
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState8viewport',
        self._valueOf(value),
    )

  @scissor.SET
  def _setScissor(self, value: QRhiScissor) -> None:
    """
    Writes Qt's data member 'QRhiScissor
    QSSGRhiGraphicsPipelineState::scissor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiScissor
    if not isinstance(value, QRhiScissor):
      raise TypeException('scissor', value, QRhiScissor)
    #  writes the data member QRhiScissor
    #      QSSGRhiGraphicsPipelineState::scissor
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState7scissor',
        self._valueOf(value),
    )

  @userSetCullMode.SET
  def _setUserSetCullMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRhiGraphicsPipelineState::userSetCullMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('userSetCullMode', value, bool)
    #  writes the data member bool
    #      QSSGRhiGraphicsPipelineState::userSetCullMode
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState15userSetCullMode', value,
    )

  @shaderPipeline.SET
  def _setShaderPipeline(self, value: QSSGRhiShaderPipeline) -> None:
    """
    Writes Qt's data member 'const QSSGRhiShaderPipeline *
    QSSGRhiGraphicsPipelineState::shaderPipeline'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiShaderPipeline
    if not isinstance(value, (QSSGRhiShaderPipeline, NoneType)):
      raise TypeException(
          'shaderPipeline', value, QSSGRhiShaderPipeline, NoneType)
    #  writes the data member const QSSGRhiShaderPipeline *
    #      QSSGRhiGraphicsPipelineState::shaderPipeline
    self.uglySide.call(
        'ritual_set_28QSSGRhiGraphicsPipelineState14shaderPipeline',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiGraphicsPipelineState:
    """
    Gives a new QSSGRhiGraphicsPipelineState made by Qt's copy constructor: a
    C++ QSSGRhiGraphicsPipelineState of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGRhiGraphicsPipelineState(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiGraphicsPipelineState:
    """As '__copy__': C++ copies a QSSGRhiGraphicsPipelineState whole."""
    return QSSGRhiGraphicsPipelineState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhigraphicspipelinestate.html
    """
    #  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()
    self._noteCreation(
        QSSGRhiGraphicsPipelineState, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRhiGraphicsPipelineStateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiGraphicsPipelineState) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState(const
    QSSGRhiGraphicsPipelineState &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhigraphicspipelinestate.html

    Parameters
    ----------

    other : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.
    """
    #  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState(const
    #      QSSGRhiGraphicsPipelineState &other)
    self._noteCreation(
        QSSGRhiGraphicsPipelineState, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRhiGraphicsPipelineStateC1ERKS_',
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
