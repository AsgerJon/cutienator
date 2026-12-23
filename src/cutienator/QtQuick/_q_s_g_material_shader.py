"""
QSGMaterialShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgmaterialshader.h, Qt 6.12.0. Changes made here are lost, save
#  'RenderState.rhi', 'RenderState.resourceUpdateBatch', 'setShader', written
#  by hand on 2026-12-14, and 'RenderState.opacity',
#  'RenderState.combinedMatrix', 'RenderState.modelViewMatrix',
#  'RenderState.projectionMatrix', 'RenderState.projectionMatrixCount',
#  'RenderState.viewportRect', 'RenderState.deviceRect',
#  'RenderState.determinant', 'RenderState.devicePixelRatio',
#  'RenderState.uniformData', 'RenderState.rhi',
#  'RenderState.resourceUpdateBatch', 'RenderState.__init__',
#  'RenderState._cuteFramed', written by hand on 2026-12-18, and
#  '__ugly_class__', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals, SceneUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QRect
  from ..QtGui import QMatrix4x4
  from ..QtGui import QRhi, QRhiResourceUpdateBatch, QShader
  from . import QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGMaterialShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGMaterialShader: a plain Python object standing in
  front of one C++ QSGMaterialShader.

  What exists
  -----------

  Every function of Qt's QSGMaterialShader that has a ritual and that Python
  can call so far, 9 names in all: 'updateUniformData', 'updateSampledImage',
  'updateGraphicsPipelineState', 'flags', 'setFlag', 'setFlags',
  'combinedImageSamplerCount', 'setShaderFileName', 'setShader'. It can be
  made from Python, in 1 way; see '__init__'.

  'setShader', which takes a QShader, a class of Qt's rendering layer, is
  written by hand: ClassGenerator writes no function that names a class of
  that folder of Qt's headers.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGMaterialShader::~QSGMaterialShader()': the destructor: Python
    never removes a C++ QSGMaterialShader.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 4 not a gap.

  What to expect
  --------------

  - The C++ QSGMaterialShader is created at the first use, not by
    'QSGMaterialShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGMaterialShader.
  - Qt removes a shader that 'createShader' of a material of the program
    gave it, with the window at the latest. Every use of the cute object
    raises 'RuntimeError' from then on. One of Qt's own, which
    'super().createShader' of such a material gave, does so as soon as Qt has
    it back. Written by hand on 2026-12-22 (the ledger's P215); see
    'SceneUgly'.
  - A class of a program built on QSGMaterialShader writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QSGMaterialShader, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QSGMaterialShader::Flag' of Qt, with the 1 names Qt gives
    in it. Qt names the type of its combinations 'QSGMaterialShader::Flags'.
    """

    UpdatesGraphicsPipelineState = 0x1

  Flags = Flag

  class Stage(CuteNum):
    """
    The enum 'QSGMaterialShader::Stage' of Qt, with the 2 names Qt gives in
    it.
    """

    VertexStage = Kee[int](0)
    FragmentStage = Kee[int](1)

  #  The classes Qt writes inside QSGMaterialShader, each a class in here as
  #  in C++.

  class GraphicsPipelineState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGMaterialShader::GraphicsPipelineState: a plain
    Python object standing in front of one C++
    QSGMaterialShader::GraphicsPipelineState.

    C++ hands a QSGMaterialShader::GraphicsPipelineState around as a copy, so
    every C++ QSGMaterialShader::GraphicsPipelineState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGMaterialShader::GraphicsPipelineState yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSGMaterialShader::GraphicsPipelineState that Python can read are
    attributes, 12 in all: 'blendEnable', 'srcColor', 'dstColor',
    'colorWrite', 'blendConstant', 'cullMode', 'polygonMode',
    'separateBlendFactors', 'srcAlpha', 'dstAlpha', 'opColor', 'opAlpha'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSGMaterialShader::GraphicsPipelineState::~GraphicsPipelineState()':
      the destructor: Python removes its C++
      QSGMaterialShader::GraphicsPipelineState by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGMaterialShader::GraphicsPipelineState is created by
      'QSGMaterialShader::GraphicsPipelineState(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGMaterialShader::GraphicsPipelineState back gives
      a copy the ritual made for Python, in a new cute
      QSGMaterialShader::GraphicsPipelineState.
    """

    #  The enums Qt writes inside QSGMaterialShader::GraphicsPipelineState,
    #  each a class in here as in C++, and the names Qt has for the
    #  combinations of its flags enums.

    class BlendFactor(CuteNum):
      """
      The enum 'QSGMaterialShader::GraphicsPipelineState::BlendFactor' of Qt,
      with the 19 names Qt gives in it.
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

    class BlendOp(CuteNum, scoped=True):
      """
      The enum 'QSGMaterialShader::GraphicsPipelineState::BlendOp' of Qt,
      with the 5 names Qt gives in it. C++ keeps these names inside the enum,
      so the class that holds the enum does not have them.
      """

      Add = Kee[int](0)
      Subtract = Kee[int](1)
      ReverseSubtract = Kee[int](2)
      Min = Kee[int](3)
      Max = Kee[int](4)

    class ColorMaskComponent(CuteFlags):
      """
      The flags enum
      'QSGMaterialShader::GraphicsPipelineState::ColorMaskComponent' of Qt,
      with the 4 names Qt gives in it. Qt names the type of its combinations
      'QSGMaterialShader::GraphicsPipelineState::ColorMask'.
      """

      R = 0x1
      G = 0x2
      B = 0x4
      A = 0x8

    ColorMask = ColorMaskComponent

    class CullMode(CuteNum):
      """
      The enum 'QSGMaterialShader::GraphicsPipelineState::CullMode' of Qt,
      with the 3 names Qt gives in it.
      """

      CullNone = Kee[int](0)
      CullFront = Kee[int](1)
      CullBack = Kee[int](2)

    class PolygonMode(CuteNum):
      """
      The enum 'QSGMaterialShader::GraphicsPipelineState::PolygonMode' of Qt,
      with the 2 names Qt gives in it.
      """

      Fill = Kee[int](0)
      Line = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGMaterialShader::GraphicsPipelineState'

    #  Qt's '~QSGMaterialShader::GraphicsPipelineState()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGMaterialShader::GraphicsPipelineState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QSGMaterialShader21GraphicsPipelineStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGMaterialShader::GraphicsPipelineState,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    blendEnable = Field()
    srcColor = Field()
    dstColor = Field()
    colorWrite = Field()
    blendConstant = Field()
    cullMode = Field()
    polygonMode = Field()
    separateBlendFactors = Field()
    srcAlpha = Field()
    dstAlpha = Field()
    opColor = Field()
    opAlpha = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blendEnable.GET
    def _getBlendEnable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGMaterialShader::GraphicsPipelineState::blendEnable'.
      """
      #  reads the data member bool
      #      QSGMaterialShader::GraphicsPipelineState::blendEnable
      return self.uglySide.call(
          'ritual_get_17QSGMaterialShader21GraphicsPipelineState11blendEnab'
          'le',
      )

    @srcColor.GET
    def _getSrcColor(self) -> BlendFactor:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::srcColor'.
      """
      #  reads the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::srcColor
      return QSGMaterialShader.GraphicsPipelineState.BlendFactor(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState8srcCol'
              'or',
          ))

    @dstColor.GET
    def _getDstColor(self) -> BlendFactor:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::dstColor'.
      """
      #  reads the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::dstColor
      return QSGMaterialShader.GraphicsPipelineState.BlendFactor(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState8dstCol'
              'or',
          ))

    @colorWrite.GET
    def _getColorWrite(self) -> ColorMask:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::ColorMask
      QSGMaterialShader::GraphicsPipelineState::colorWrite'.
      """
      #  reads the data member ColorMask
      #      QSGMaterialShader::GraphicsPipelineState::colorWrite
      return QSGMaterialShader.GraphicsPipelineState.ColorMask(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState10color'
              'Write',
          ))

    @blendConstant.GET
    def _getBlendConstant(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QSGMaterialShader::GraphicsPipelineState::blendConstant' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGMaterialShader::GraphicsPipelineState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QColor
      #      QSGMaterialShader::GraphicsPipelineState::blendConstant
      address = self.uglySide.call(
          'ritual_get_17QSGMaterialShader21GraphicsPipelineState13blendCons'
          'tant',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @cullMode.GET
    def _getCullMode(self) -> CullMode:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::CullMode
      QSGMaterialShader::GraphicsPipelineState::cullMode'.
      """
      #  reads the data member CullMode
      #      QSGMaterialShader::GraphicsPipelineState::cullMode
      return QSGMaterialShader.GraphicsPipelineState.CullMode(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState8cullMo'
              'de',
          ))

    @polygonMode.GET
    def _getPolygonMode(self) -> PolygonMode:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::PolygonMode
      QSGMaterialShader::GraphicsPipelineState::polygonMode'.
      """
      #  reads the data member PolygonMode
      #      QSGMaterialShader::GraphicsPipelineState::polygonMode
      return QSGMaterialShader.GraphicsPipelineState.PolygonMode(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState11polyg'
              'onMode',
          ))

    @separateBlendFactors.GET
    def _getSeparateBlendFactors(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGMaterialShader::GraphicsPipelineState::separateBlendFactors'.
      """
      #  reads the data member bool
      #      QSGMaterialShader::GraphicsPipelineState::separateBlendFactors
      return self.uglySide.call(
          'ritual_get_17QSGMaterialShader21GraphicsPipelineState20separateB'
          'lendFactors',
      )

    @srcAlpha.GET
    def _getSrcAlpha(self) -> BlendFactor:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::srcAlpha'.
      """
      #  reads the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::srcAlpha
      return QSGMaterialShader.GraphicsPipelineState.BlendFactor(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState8srcAlp'
              'ha',
          ))

    @dstAlpha.GET
    def _getDstAlpha(self) -> BlendFactor:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::dstAlpha'.
      """
      #  reads the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::dstAlpha
      return QSGMaterialShader.GraphicsPipelineState.BlendFactor(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState8dstAlp'
              'ha',
          ))

    @opColor.GET
    def _getOpColor(self) -> BlendOp:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendOp
      QSGMaterialShader::GraphicsPipelineState::opColor'.
      """
      #  reads the data member BlendOp
      #      QSGMaterialShader::GraphicsPipelineState::opColor
      return QSGMaterialShader.GraphicsPipelineState.BlendOp(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState7opColo'
              'r',
          ))

    @opAlpha.GET
    def _getOpAlpha(self) -> BlendOp:
      """
      Reads Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendOp
      QSGMaterialShader::GraphicsPipelineState::opAlpha'.
      """
      #  reads the data member BlendOp
      #      QSGMaterialShader::GraphicsPipelineState::opAlpha
      return QSGMaterialShader.GraphicsPipelineState.BlendOp(
          self.uglySide.call(
              'ritual_get_17QSGMaterialShader21GraphicsPipelineState7opAlph'
              'a',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @blendEnable.SET
    def _setBlendEnable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGMaterialShader::GraphicsPipelineState::blendEnable'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('blendEnable', value, bool)
      #  writes the data member bool
      #      QSGMaterialShader::GraphicsPipelineState::blendEnable
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState11blendEnab'
          'le',
          value,
      )

    @srcColor.SET
    def _setSrcColor(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::srcColor'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.BlendFactor):
        raise TypeException(
            'srcColor', value, QSGMaterialShader.GraphicsPipelineState.BlendFactor)
      #  writes the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::srcColor
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState8srcColor',
          value.value,
      )

    @dstColor.SET
    def _setDstColor(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::dstColor'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.BlendFactor):
        raise TypeException(
            'dstColor', value, QSGMaterialShader.GraphicsPipelineState.BlendFactor)
      #  writes the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::dstColor
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState8dstColor',
          value.value,
      )

    @colorWrite.SET
    def _setColorWrite(self, value: ColorMask) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::ColorMask
      QSGMaterialShader::GraphicsPipelineState::colorWrite'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.ColorMask):
        raise TypeException(
            'colorWrite', value, QSGMaterialShader.GraphicsPipelineState.ColorMask)
      #  writes the data member ColorMask
      #      QSGMaterialShader::GraphicsPipelineState::colorWrite
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState10colorWrit'
          'e',
          value.value,
      )

    @blendConstant.SET
    def _setBlendConstant(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QSGMaterialShader::GraphicsPipelineState::blendConstant'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('blendConstant', value, QColor)
      #  writes the data member QColor
      #      QSGMaterialShader::GraphicsPipelineState::blendConstant
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState13blendCons'
          'tant',
          self._valueOf(value),
      )

    @cullMode.SET
    def _setCullMode(self, value: CullMode) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::CullMode
      QSGMaterialShader::GraphicsPipelineState::cullMode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.CullMode):
        raise TypeException(
            'cullMode', value, QSGMaterialShader.GraphicsPipelineState.CullMode)
      #  writes the data member CullMode
      #      QSGMaterialShader::GraphicsPipelineState::cullMode
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState8cullMode',
          value.value,
      )

    @polygonMode.SET
    def _setPolygonMode(self, value: PolygonMode) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::PolygonMode
      QSGMaterialShader::GraphicsPipelineState::polygonMode'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.PolygonMode):
        raise TypeException(
            'polygonMode', value, QSGMaterialShader.GraphicsPipelineState.PolygonMode)
      #  writes the data member PolygonMode
      #      QSGMaterialShader::GraphicsPipelineState::polygonMode
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState11polygonMo'
          'de',
          value.value,
      )

    @separateBlendFactors.SET
    def _setSeparateBlendFactors(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGMaterialShader::GraphicsPipelineState::separateBlendFactors'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('separateBlendFactors', value, bool)
      #  writes the data member bool
      #      QSGMaterialShader::GraphicsPipelineState::separateBlendFactors
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState20separateB'
          'lendFactors',
          value,
      )

    @srcAlpha.SET
    def _setSrcAlpha(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::srcAlpha'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.BlendFactor):
        raise TypeException(
            'srcAlpha', value, QSGMaterialShader.GraphicsPipelineState.BlendFactor)
      #  writes the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::srcAlpha
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState8srcAlpha',
          value.value,
      )

    @dstAlpha.SET
    def _setDstAlpha(self, value: BlendFactor) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendFactor
      QSGMaterialShader::GraphicsPipelineState::dstAlpha'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.BlendFactor):
        raise TypeException(
            'dstAlpha', value, QSGMaterialShader.GraphicsPipelineState.BlendFactor)
      #  writes the data member BlendFactor
      #      QSGMaterialShader::GraphicsPipelineState::dstAlpha
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState8dstAlpha',
          value.value,
      )

    @opColor.SET
    def _setOpColor(self, value: BlendOp) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendOp
      QSGMaterialShader::GraphicsPipelineState::opColor'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.BlendOp):
        raise TypeException(
            'opColor', value, QSGMaterialShader.GraphicsPipelineState.BlendOp)
      #  writes the data member BlendOp
      #      QSGMaterialShader::GraphicsPipelineState::opColor
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState7opColor',
          value.value,
      )

    @opAlpha.SET
    def _setOpAlpha(self, value: BlendOp) -> None:
      """
      Writes Qt's data member
      'QSGMaterialShader::GraphicsPipelineState::BlendOp
      QSGMaterialShader::GraphicsPipelineState::opAlpha'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QSGMaterialShader.GraphicsPipelineState.BlendOp):
        raise TypeException(
            'opAlpha', value, QSGMaterialShader.GraphicsPipelineState.BlendOp)
      #  writes the data member BlendOp
      #      QSGMaterialShader::GraphicsPipelineState::opAlpha
      self.uglySide.call(
          'ritual_set_17QSGMaterialShader21GraphicsPipelineState7opAlpha',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GraphicsPipelineState:
      """
      Gives a new QSGMaterialShader::GraphicsPipelineState made by Qt's copy
      constructor: a C++ QSGMaterialShader::GraphicsPipelineState of its own,
      which Python owns, holding what this one holds.
      """
      return QSGMaterialShader.GraphicsPipelineState(self)

    def __deepcopy__(self, memo: dict) -> GraphicsPipelineState:
      """As '__copy__': C++ copies a QSGMaterialShader::GraphicsPipelineState whole."""
      return QSGMaterialShader.GraphicsPipelineState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGMaterialShader::GraphicsPipelineState::GraphicsPipelineState()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-graphicspipelinestate.html
      """
      #  QSGMaterialShader::GraphicsPipelineState::GraphicsPipelineState()
      self._noteCreation(
          QSGMaterialShader.GraphicsPipelineState, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN17QSGMaterialShader21GraphicsPipelineStateC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGMaterialShader.GraphicsPipelineState,
    ) -> None:
      """
      Calls Qt's
      'QSGMaterialShader::GraphicsPipelineState::GraphicsPipelineState(const
      QSGMaterialShader::GraphicsPipelineState &other)' at once, as C++ does:
      Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-graphicspipelinestate.html

      Parameters
      ----------

      other : QSGMaterialShader.GraphicsPipelineState
        Passed on as a value: Qt reads the C++
        QSGMaterialShader::GraphicsPipelineState, which stays Python's own.
      """
      #  QSGMaterialShader::GraphicsPipelineState::GraphicsPipelineState(
      #      const QSGMaterialShader::GraphicsPipelineState &other)
      self._noteCreation(
          QSGMaterialShader.GraphicsPipelineState, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN17QSGMaterialShader21GraphicsPipelineStateC1ERKS0_',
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

  class RenderState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGMaterialShader::RenderState: a plain Python
    object standing in front of one C++ QSGMaterialShader::RenderState.

    C++ hands a QSGMaterialShader::RenderState around as a copy, so every C++
    QSGMaterialShader::RenderState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSGMaterialShader::RenderState that has a ritual
    and that Python can call so far, 13 names in all: 'dirtyStates',
    'isMatrixDirty', 'isOpacityDirty', 'opacity', 'combinedMatrix',
    'modelViewMatrix', 'projectionMatrix', 'projectionMatrixCount',
    'viewportRect', 'deviceRect', 'determinant', 'devicePixelRatio',
    'uniformData'. It can be made from Python, in 2 ways; see '__init__'.

    Written by hand on 2026-12-14, beside those: 'rhi' and
    'resourceUpdateBatch', which give a QRhi and a QRhiResourceUpdateBatch,
    eldritch classes of Qt's rendering layer.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGMaterialShader::RenderState::~RenderState()': the destructor:
      Python removes its C++ QSGMaterialShader::RenderState by it, and has no
      other use for it.

    What has no ritual
    ------------------

    None of the 20 functions Qt declares.

    What to expect
    --------------

    - The C++ QSGMaterialShader::RenderState is created by
      'QSGMaterialShader::RenderState(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGMaterialShader::RenderState back gives a copy
      the ritual made for Python, in a new cute
      QSGMaterialShader::RenderState.
    """

    #  The enums Qt writes inside QSGMaterialShader::RenderState, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class DirtyState(CuteFlags):
      """
      The flags enum 'QSGMaterialShader::RenderState::DirtyState' of Qt, with
      the 4 names Qt gives in it. Qt names the type of its combinations
      'QSGMaterialShader::RenderState::DirtyStates'.
      """

      DirtyMatrix = 0x1
      DirtyOpacity = 0x2
      DirtyCachedMaterialData = 0x4
      DirtyAll = 0xffff

    DirtyStates = DirtyState

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGMaterialShader::RenderState'

    #  Qt's '~QSGMaterialShader::RenderState()'. Naming it makes this a value
    #  class: Python owns every C++ QSGMaterialShader::RenderState behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QSGMaterialShader11RenderStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def dirtyStates(self) -> DirtyStates:
      """
      Calls Qt's 'DirtyStates QSGMaterialShader::RenderState::dirtyStates()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#dirtyStates

      Returns
      -------

      DirtyStates
        The value standing for the combination Qt gave back.
      """
      #  DirtyStates QSGMaterialShader::RenderState::dirtyStates() const
      return QSGMaterialShader.RenderState.DirtyStates(self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState11dirtyStatesEv',
      ))

    def isMatrixDirty(self) -> bool:
      """
      Calls Qt's 'bool QSGMaterialShader::RenderState::isMatrixDirty()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#isMatrixDirty
      """
      #  bool QSGMaterialShader::RenderState::isMatrixDirty() const
      return self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState13isMatrixDirtyEv',
      )

    def isOpacityDirty(self) -> bool:
      """
      Calls Qt's 'bool QSGMaterialShader::RenderState::isOpacityDirty()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html
      """
      #  bool QSGMaterialShader::RenderState::isOpacityDirty() const
      return self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState14isOpacityDirtyEv',
      )

    def opacity(self) -> float:
      """
      Calls Qt's 'float QSGMaterialShader::RenderState::opacity() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#opacity

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  float QSGMaterialShader::RenderState::opacity() const
      self._cuteFramed('QSGMaterialShader::RenderState::opacity')
      return self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState7opacityEv',
      )

    @overload()
    def combinedMatrix(self) -> QMatrix4x4:
      """
      Calls Qt's 'QMatrix4x4 QSGMaterialShader::RenderState::combinedMatrix()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Returns
      -------

      QMatrix4x4
        A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QMatrix4x4 QSGMaterialShader::RenderState::combinedMatrix() const
      self._cuteFramed('QSGMaterialShader::RenderState::combinedMatrix')
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState14combinedMatrixEv',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteOwning(address)

    @overload(int)
    def combinedMatrix(self, index: int) -> QMatrix4x4:
      """
      Calls Qt's 'QMatrix4x4
      QSGMaterialShader::RenderState::combinedMatrix(qsizetype index) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Parameters
      ----------

      index : int
        Passed on as it is.

      Returns
      -------

      QMatrix4x4
        A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.

      IndexError
        There is no such view, where C++ reads memory that is not its own.
      """
      #  QMatrix4x4 QSGMaterialShader::RenderState::combinedMatrix(qsizetype
      #      index) const
      self._cuteFramed('QSGMaterialShader::RenderState::combinedMatrix')
      self._placeAt(index, self.projectionMatrixCount())
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState14combinedMatrixEx',
          index,
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteOwning(address)

    def modelViewMatrix(self) -> QMatrix4x4:
      """
      Calls Qt's 'QMatrix4x4
      QSGMaterialShader::RenderState::modelViewMatrix() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Returns
      -------

      QMatrix4x4
        A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QMatrix4x4 QSGMaterialShader::RenderState::modelViewMatrix() const
      self._cuteFramed('QSGMaterialShader::RenderState::modelViewMatrix')
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState15modelViewMatrixEv',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteOwning(address)

    @overload()
    def projectionMatrix(self) -> QMatrix4x4:
      """
      Calls Qt's 'QMatrix4x4
      QSGMaterialShader::RenderState::projectionMatrix() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Returns
      -------

      QMatrix4x4
        A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QMatrix4x4 QSGMaterialShader::RenderState::projectionMatrix() const
      self._cuteFramed('QSGMaterialShader::RenderState::projectionMatrix')
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState16projectionMatrixEv',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteOwning(address)

    @overload(int)
    def projectionMatrix(self, index: int) -> QMatrix4x4:
      """
      Calls Qt's 'QMatrix4x4
      QSGMaterialShader::RenderState::projectionMatrix(qsizetype index)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Parameters
      ----------

      index : int
        Passed on as it is.

      Returns
      -------

      QMatrix4x4
        A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.

      IndexError
        There is no such view, where C++ reads memory that is not its own.
      """
      #  QMatrix4x4
      #      QSGMaterialShader::RenderState::projectionMatrix(qsizetype
      #      index) const
      self._cuteFramed('QSGMaterialShader::RenderState::projectionMatrix')
      self._placeAt(index, self.projectionMatrixCount())
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState16projectionMatrixEx',
          index,
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteOwning(address)

    def projectionMatrixCount(self) -> int:
      """
      Calls Qt's 'qsizetype
      QSGMaterialShader::RenderState::projectionMatrixCount() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  qsizetype QSGMaterialShader::RenderState::projectionMatrixCount()
      #      const
      self._cuteFramed('QSGMaterialShader::RenderState::projectionMatrixCount')
      return self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState21projectionMatrixCoun'
          'tEv',
      )

    def viewportRect(self) -> QRect:
      """
      Calls Qt's 'QRect QSGMaterialShader::RenderState::viewportRect()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#viewportRect

      Returns
      -------

      QRect
        A new cute QRect around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QRect QSGMaterialShader::RenderState::viewportRect() const
      self._cuteFramed('QSGMaterialShader::RenderState::viewportRect')
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState12viewportRectEv',
      )
      from ..QtCore import QRect
      return QRect._cuteOwning(address)

    def deviceRect(self) -> QRect:
      """
      Calls Qt's 'QRect QSGMaterialShader::RenderState::deviceRect() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#deviceRect

      Returns
      -------

      QRect
        A new cute QRect around the copy Qt gave back. Python owns it.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QRect QSGMaterialShader::RenderState::deviceRect() const
      self._cuteFramed('QSGMaterialShader::RenderState::deviceRect')
      address = self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState10deviceRectEv',
      )
      from ..QtCore import QRect
      return QRect._cuteOwning(address)

    def determinant(self) -> float:
      """
      Calls Qt's 'float QSGMaterialShader::RenderState::determinant() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#determinant

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  float QSGMaterialShader::RenderState::determinant() const
      self._cuteFramed('QSGMaterialShader::RenderState::determinant')
      return self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState11determinantEv',
      )

    def devicePixelRatio(self) -> float:
      """
      Calls Qt's 'float QSGMaterialShader::RenderState::devicePixelRatio()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  float QSGMaterialShader::RenderState::devicePixelRatio() const
      self._cuteFramed('QSGMaterialShader::RenderState::devicePixelRatio')
      return self.uglySide.call(
          'ritual_ZNK17QSGMaterialShader11RenderState16devicePixelRatioEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RenderState:
      """
      Gives a new QSGMaterialShader::RenderState made by Qt's copy
      constructor: a C++ QSGMaterialShader::RenderState of its own, which
      Python owns, holding what this one holds.
      """
      return QSGMaterialShader.RenderState(self)

    def __deepcopy__(self, memo: dict) -> RenderState:
      """As '__copy__': C++ copies a QSGMaterialShader::RenderState whole."""
      return QSGMaterialShader.RenderState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGMaterialShader::RenderState::RenderState()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#RenderState
      """
      #  QSGMaterialShader::RenderState::RenderState()
      self.__no_frame__ = True
      self._noteCreation(
          QSGMaterialShader.RenderState, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QSGMaterialShader11RenderStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSGMaterialShader.RenderState) -> None:
      """
      Calls Qt's 'QSGMaterialShader::RenderState::RenderState(const
      QSGMaterialShader::RenderState &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#RenderState

      Parameters
      ----------

      other : QSGMaterialShader.RenderState
        Passed on as a value: Qt reads the C++
        QSGMaterialShader::RenderState, which stays Python's own.
      """
      #  QSGMaterialShader::RenderState::RenderState(const
      #      QSGMaterialShader::RenderState &other)
      if vars(other).get('__no_frame__', False):
        self.__no_frame__ = True
      self._noteCreation(
          QSGMaterialShader.RenderState, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QSGMaterialShader11RenderStateC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def _cuteFramed(self, function: str) -> None:
      """
      Refuses a function of Qt that reads the renderer of a frame, on a
      RenderState Python made: Qt hands its own to 'updateUniformData' and
      its like during a frame, and one made otherwise stands for none, so
      Qt's functions read what is not there. Written by hand on
      2026-12-18.

      Parameters
      ----------

      function : str
        The function of Qt, for the words of the error.

      Raises
      ------

      ValueError
        Python made this RenderState, or copied it from one it made.
      """
      if vars(self).get('__no_frame__', False):
        infoSpec = """Qt's '%s' reads the renderer of a frame, and this
        RenderState was made by Python, standing for none: use the one Qt
        hands to 'updateUniformData'."""
        raise ValueError(' '.join((infoSpec % function).split()))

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

    def uniformData(self) -> Optional[QByteArray]:
      """
      Calls Qt's 'QByteArray *QSGMaterialShader::RenderState::uniformData()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#uniformData

      Returns
      -------

      Optional[QByteArray]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QByteArray *QSGMaterialShader::RenderState::uniformData()
      self._cuteFramed('QSGMaterialShader::RenderState::uniformData')
      address = self.uglySide.call(
          'ritual_ZN17QSGMaterialShader11RenderState11uniformDataEv',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteAt(address)

    def rhi(self) -> Optional[QRhi]:
      """
      Calls Qt's 'QRhi *QSGMaterialShader::RenderState::rhi()'. Written by
      hand on 2026-12-14: QRhi is an eldritch class, which Qt hands out
      here.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html#rhi

      Returns
      -------

      Optional[QRhi]
        The cute QRhi standing for the rendering layer the scene graph
        draws with. Qt owns it. Only a RenderState Qt hands to a function
        of a QSGMaterialShader while it draws has one.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QRhi *QSGMaterialShader::RenderState::rhi()
      self._cuteFramed('QSGMaterialShader::RenderState::rhi')
      address = self.uglySide.call('ritual_cute_sg_render_state_rhi')
      from ..QtGui import QRhi
      return QRhi._cuteAt(address)

    def resourceUpdateBatch(self) -> Optional[QRhiResourceUpdateBatch]:
      """
      Calls Qt's 'QRhiResourceUpdateBatch
      *QSGMaterialShader::RenderState::resourceUpdateBatch()'. Written by
      hand on 2026-12-14: QRhiResourceUpdateBatch is an eldritch class,
      which Qt hands out here.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgmaterialshader-renderstate.html

      Returns
      -------

      Optional[QRhiResourceUpdateBatch]
        The cute QRhiResourceUpdateBatch standing for the batch the scene
        graph gathers its uploads and copies in, as those of a texture in
        'updateSampledImage'. Qt owns it. Only a RenderState Qt hands to a
        function of a QSGMaterialShader while it draws has one.

      Raises
      ------

      ValueError
        The RenderState was made by Python and stands for no frame: Qt reads
        the renderer of a frame, and C++ ends the program.
      """
      #  QRhiResourceUpdateBatch
      #      *QSGMaterialShader::RenderState::resourceUpdateBatch()
      self._cuteFramed('QSGMaterialShader::RenderState::resourceUpdateBatch')
      address = self.uglySide.call(
          'ritual_cute_sg_render_state_resource_update_batch')
      from ..QtGui import QRhiResourceUpdateBatch
      return QRhiResourceUpdateBatch._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGMaterialShader'

  #  Knows when Qt has removed the C++ object.
  __ugly_class__ = SceneUgly

  #  A C++ QSGMaterialShader Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGMaterialShader'

  #  The functions Qt calls itself that QSGMaterialShader is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateUniformData': (
          ('_ZN17QSGMaterialShader17updateUniformDataERNS_11RenderStateEP11'
           'QSGMaterialS3_',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQuick:QSGMaterialShader.RenderState'),
               ('address', 'address', 'QtQuick:QSGMaterial'),
               ('address', 'address', 'QtQuick:QSGMaterial'),
           )),
      ),
      'updateSampledImage': (
          ('_ZN17QSGMaterialShader18updateSampledImageERNS_11RenderStateEiP'
           'P10QSGTextureP11QSGMaterialS6_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick:QSGMaterialShader.RenderState'),
               ('int', 'number', ''),
               ('address', 'memory', ''),
               ('address', 'address', 'QtQuick:QSGMaterial'),
               ('address', 'address', 'QtQuick:QSGMaterial'),
           )),
      ),
      'updateGraphicsPipelineState': (
          ('_ZN17QSGMaterialShader27updateGraphicsPipelineStateERNS_11Rende'
           'rStateEPNS_21GraphicsPipelineStateEP11QSGMaterialS5_',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQuick:QSGMaterialShader.RenderState'),
               ('address', 'address',
                'QtQuick:QSGMaterialShader.GraphicsPipelineState'),
               ('address', 'address', 'QtQuick:QSGMaterial'),
               ('address', 'address', 'QtQuick:QSGMaterial'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QSGMaterialShader::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterialshader.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QSGMaterialShader::flags() const
    return QSGMaterialShader.Flags(self.uglySide.call(
        'ritual_ZNK17QSGMaterialShader5flagsEv',
    ))

  @overload(int)
  def combinedImageSamplerCount(self, binding: int) -> int:
    """
    Calls Qt's 'int QSGMaterialShader::combinedImageSamplerCount(int binding)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#combinedImageSamplerCount

    Parameters
    ----------

    binding : int
      Passed on as it is.
    """
    #  int QSGMaterialShader::combinedImageSamplerCount(int binding) const
    return self.uglySide.call(
        'ritual_ZNK17QSGMaterialShader25combinedImageSamplerCountEi',
        binding,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Flags)
  @overload(Flags, bool)
  def setFlag(self, flags: Flags, on: bool = True) -> None:
    """
    Calls Qt's 'void QSGMaterialShader::setFlag(Flags flags, bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterialshader.html#setFlag

    Parameters
    ----------

    flags : Flags
      Passed on as its number.

    on : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSGMaterialShader::setFlag(Flags flags, bool on)
    self.uglySide.call(
        'ritual_ZN17QSGMaterialShader7setFlagE6QFlagsINS_4FlagEEb',
        flags.value, on,
    )

  @overload(Flags)
  def setFlags(self, flags: Flags) -> None:
    """
    Calls Qt's 'void QSGMaterialShader::setFlags(Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterialshader.html#setFlags

    Parameters
    ----------

    flags : Flags
      Passed on as its number.
    """
    #  void QSGMaterialShader::setFlags(Flags flags)
    self.uglySide.call(
        'ritual_ZN17QSGMaterialShader8setFlagsE6QFlagsINS_4FlagEE',
        flags.value,
    )

  @overload(Stage, str)
  def setShaderFileName(self, stage: Stage, filename: str) -> None:
    """
    Calls Qt's 'void QSGMaterialShader::setShaderFileName(Stage stage, const
    QString &filename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#setShaderFileName

    Parameters
    ----------

    stage : Stage
      Passed on as its number.

    filename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSGMaterialShader::setShaderFileName(Stage stage, const QString
    #      &filename)
    self.uglySide.call(
        'ritual_ZN17QSGMaterialShader17setShaderFileNameENS_5StageERK7QStri'
        'ng',
        stage.value, filename,
    )

  @overload(Stage, str, int)
  def setShaderFileName(
      self,
      stage: Stage,
      filename: str,
      viewCount: int,
  ) -> None:
    """
    Calls Qt's 'void QSGMaterialShader::setShaderFileName(Stage stage, const
    QString &filename, int viewCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#setShaderFileName

    Parameters
    ----------

    stage : Stage
      Passed on as its number.

    filename : str
      Passed on as it is: a QString is made of it for the call.

    viewCount : int
      Passed on as it is.
    """
    #  void QSGMaterialShader::setShaderFileName(Stage stage, const QString
    #      &filename, int viewCount)
    self.uglySide.call(
        'ritual_ZN17QSGMaterialShader17setShaderFileNameENS_5StageERK7QStri'
        'ngi',
        stage.value, filename, viewCount,
    )

  @overload(Stage, WAIT['QShader'])
  def setShader(self, stage: Stage, shader: QShader) -> None:
    """
    Calls Qt's 'void QSGMaterialShader::setShader(Stage stage, const
    QShader &shader)': the shader of one stage, handed over as an object
    where 'setShaderFileName' names a '.qsb' file. Written by hand on
    2026-12-14: QShader is a class of Qt's rendering layer.

    Qt's own words: https://doc.qt.io/qt-6/qsgmaterialshader.html#setShader

    Parameters
    ----------

    stage : Stage
      Passed on as its number.

    shader : QShader
      Passed on as a value: Qt copies the C++ QShader, which stays
      Python's own.
    """
    #  void QSGMaterialShader::setShader(Stage stage, const QShader &shader)
    self.uglySide.call(
        'ritual_cute_sg_material_shader_set_shader', stage.value,
        self._valueOf(shader),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGMaterialShader::QSGMaterialShader()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#QSGMaterialShader
    """
    #  QSGMaterialShader::QSGMaterialShader()
    self._noteCreation(QSGMaterialShader, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QSGMaterialShaderC1Ev',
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

  @overload(RenderState, QSGMaterial, QSGMaterial)
  @overload(RenderState, QSGMaterial, NoneType)
  @overload(RenderState, NoneType, QSGMaterial)
  @overload(RenderState, NoneType, NoneType)
  def updateUniformData(
      self,
      state: RenderState,
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> bool:
    """
    Calls Qt's 'bool QSGMaterialShader::updateUniformData(RenderState &state,
    QSGMaterial *newMaterial, QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#updateUniformData

    Parameters
    ----------

    state : RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGMaterialShader::updateUniformData(RenderState &state,
    #      QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
    ritual = (
        'ritual_ZN17QSGMaterialShader17updateUniformDataERNS_11RenderStateE'
        'P11QSGMaterialS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSGMaterialShader17updateUniformDataERNS_11Render'
          'StateEP11QSGMaterialS3_')
    return self.uglySide.call(
        ritual,
        self._addressOf(state), self._addressOf(newMaterial),
        self._addressOf(oldMaterial),
    )

  @overload(RenderState, int, object, QSGMaterial, QSGMaterial)
  @overload(RenderState, int, object, QSGMaterial, NoneType)
  @overload(RenderState, int, object, NoneType, QSGMaterial)
  @overload(RenderState, int, object, NoneType, NoneType)
  def updateSampledImage(
      self,
      state: RenderState,
      binding: int,
      texture: object,
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> None:
    """
    Calls Qt's 'void QSGMaterialShader::updateSampledImage(RenderState
    &state, int binding, QSGTexture **texture, QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#updateSampledImage

    Parameters
    ----------

    state : RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    binding : int
      Passed on as it is.

    texture : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGMaterialShader::updateSampledImage(RenderState &state, int
    #      binding, QSGTexture **texture, QSGMaterial *newMaterial,
    #      QSGMaterial *oldMaterial)
    texture = self._memoryOf(texture, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN17QSGMaterialShader18updateSampledImageERNS_11RenderState'
        'EiPP10QSGTextureP11QSGMaterialS6_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSGMaterialShader18updateSampledImageERNS_11Rende'
          'rStateEiPP10QSGTextureP11QSGMaterialS6_')
    self.uglySide.call(
        ritual,
        self._addressOf(state), binding, texture[0],
        self._addressOf(newMaterial), self._addressOf(oldMaterial),
    )

  @overload(RenderState, GraphicsPipelineState, QSGMaterial, QSGMaterial)
  @overload(RenderState, GraphicsPipelineState, QSGMaterial, NoneType)
  @overload(RenderState, GraphicsPipelineState, NoneType, QSGMaterial)
  @overload(RenderState, GraphicsPipelineState, NoneType, NoneType)
  @overload(RenderState, NoneType, QSGMaterial, QSGMaterial)
  @overload(RenderState, NoneType, QSGMaterial, NoneType)
  @overload(RenderState, NoneType, NoneType, QSGMaterial)
  @overload(RenderState, NoneType, NoneType, NoneType)
  def updateGraphicsPipelineState(
      self,
      state: RenderState,
      ps: Optional[GraphicsPipelineState],
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> bool:
    """
    Calls Qt's 'bool
    QSGMaterialShader::updateGraphicsPipelineState(RenderState &state,
    GraphicsPipelineState *ps, QSGMaterial *newMaterial, QSGMaterial
    *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgmaterialshader.html#updateGraphicsPipelineState

    Parameters
    ----------

    state : RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    ps : Optional[GraphicsPipelineState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGMaterialShader::updateGraphicsPipelineState(RenderState
    #      &state, GraphicsPipelineState *ps, QSGMaterial *newMaterial,
    #      QSGMaterial *oldMaterial)
    ritual = (
        'ritual_ZN17QSGMaterialShader27updateGraphicsPipelineStateERNS_11Re'
        'nderStateEPNS_21GraphicsPipelineStateEP11QSGMaterialS5_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QSGMaterialShader27updateGraphicsPipelineStateERN'
          'S_11RenderStateEPNS_21GraphicsPipelineStateEP11QSGMaterialS5_')
    return self.uglySide.call(
        ritual,
        self._addressOf(state), self._addressOf(ps),
        self._addressOf(newMaterial), self._addressOf(oldMaterial),
    )
