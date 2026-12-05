"""
QSGBatchRenderer::GraphicsState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::GraphicsState to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QRhiGraphicsPipeline
from . import QSGGeometry


class GraphicsState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::GraphicsState: a plain Python
  object standing in front of one C++ QSGBatchRenderer::GraphicsState.

  C++ hands a QSGBatchRenderer::GraphicsState around as a copy, so every C++
  QSGBatchRenderer::GraphicsState behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::GraphicsState yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::GraphicsState that Python can read are attributes, 19 in
  all: 'depthTest', 'depthWrite', 'depthFunc', 'blending', 'srcColor',
  'dstColor', 'srcAlpha', 'dstAlpha', 'opColor', 'opAlpha', 'colorWrite',
  'cullMode', 'usesScissor', 'stencilTest', 'sampleCount', 'drawMode',
  'lineWidth', 'polygonMode', 'multiViewCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::GraphicsState::~GraphicsState()': the destructor:
    Python removes its C++ QSGBatchRenderer::GraphicsState by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::GraphicsState is created at the first use, not
    by 'QSGBatchRenderer::GraphicsState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::GraphicsState back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::GraphicsState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::GraphicsState'

  #  Qt's '~QSGBatchRenderer::GraphicsState()'. Naming it makes this a value
  #  class: Python owns every C++ QSGBatchRenderer::GraphicsState behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer13GraphicsStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::GraphicsState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  depthTest = Field()
  depthWrite = Field()
  depthFunc = Field()
  blending = Field()
  srcColor = Field()
  dstColor = Field()
  srcAlpha = Field()
  dstAlpha = Field()
  opColor = Field()
  opAlpha = Field()
  colorWrite = Field()
  cullMode = Field()
  usesScissor = Field()
  stencilTest = Field()
  sampleCount = Field()
  drawMode = Field()
  lineWidth = Field()
  polygonMode = Field()
  multiViewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depthTest.GET
  def _getDepthTest(self) -> bool:
    """
    Reads Qt's data member 'bool QSGBatchRenderer::GraphicsState::depthTest'.
    """
    #  reads the data member bool QSGBatchRenderer::GraphicsState::depthTest
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState9depthTest',
    )

  @depthWrite.GET
  def _getDepthWrite(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::depthWrite'.
    """
    #  reads the data member bool QSGBatchRenderer::GraphicsState::depthWrite
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState10depthWrite',
    )

  @depthFunc.GET
  def _getDepthFunc(self) -> QRhiGraphicsPipeline.CompareOp:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QSGBatchRenderer::GraphicsState::depthFunc'.
    """
    #  reads the data member QRhiGraphicsPipeline::CompareOp
    #      QSGBatchRenderer::GraphicsState::depthFunc
    return QRhiGraphicsPipeline.CompareOp(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState9depthFunc',
    ))

  @blending.GET
  def _getBlending(self) -> bool:
    """
    Reads Qt's data member 'bool QSGBatchRenderer::GraphicsState::blending'.
    """
    #  reads the data member bool QSGBatchRenderer::GraphicsState::blending
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8blending',
    )

  @srcColor.GET
  def _getSrcColor(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::srcColor'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::srcColor
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8srcColor',
    ))

  @dstColor.GET
  def _getDstColor(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::dstColor'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::dstColor
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8dstColor',
    ))

  @srcAlpha.GET
  def _getSrcAlpha(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::srcAlpha'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::srcAlpha
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8srcAlpha',
    ))

  @dstAlpha.GET
  def _getDstAlpha(self) -> QRhiGraphicsPipeline.BlendFactor:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::dstAlpha'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::dstAlpha
    return QRhiGraphicsPipeline.BlendFactor(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8dstAlpha',
    ))

  @opColor.GET
  def _getOpColor(self) -> QRhiGraphicsPipeline.BlendOp:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendOp
    QSGBatchRenderer::GraphicsState::opColor'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendOp
    #      QSGBatchRenderer::GraphicsState::opColor
    return QRhiGraphicsPipeline.BlendOp(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState7opColor',
    ))

  @opAlpha.GET
  def _getOpAlpha(self) -> QRhiGraphicsPipeline.BlendOp:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::BlendOp
    QSGBatchRenderer::GraphicsState::opAlpha'.
    """
    #  reads the data member QRhiGraphicsPipeline::BlendOp
    #      QSGBatchRenderer::GraphicsState::opAlpha
    return QRhiGraphicsPipeline.BlendOp(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState7opAlpha',
    ))

  @colorWrite.GET
  def _getColorWrite(self) -> QRhiGraphicsPipeline.ColorMask:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::ColorMask
    QSGBatchRenderer::GraphicsState::colorWrite'.
    """
    #  reads the data member QRhiGraphicsPipeline::ColorMask
    #      QSGBatchRenderer::GraphicsState::colorWrite
    return QRhiGraphicsPipeline.ColorMask(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState10colorWrite',
    ))

  @cullMode.GET
  def _getCullMode(self) -> QRhiGraphicsPipeline.CullMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::CullMode
    QSGBatchRenderer::GraphicsState::cullMode'.
    """
    #  reads the data member QRhiGraphicsPipeline::CullMode
    #      QSGBatchRenderer::GraphicsState::cullMode
    return QRhiGraphicsPipeline.CullMode(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8cullMode',
    ))

  @usesScissor.GET
  def _getUsesScissor(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::usesScissor'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::GraphicsState::usesScissor
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState11usesScissor',
    )

  @stencilTest.GET
  def _getStencilTest(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::stencilTest'.
    """
    #  reads the data member bool
    #      QSGBatchRenderer::GraphicsState::stencilTest
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState11stencilTest',
    )

  @sampleCount.GET
  def _getSampleCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::GraphicsState::sampleCount'.
    """
    #  reads the data member int QSGBatchRenderer::GraphicsState::sampleCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState11sampleCount',
    )

  @drawMode.GET
  def _getDrawMode(self) -> QSGGeometry.DrawingMode:
    """
    Reads Qt's data member 'QSGGeometry::DrawingMode
    QSGBatchRenderer::GraphicsState::drawMode'.
    """
    #  reads the data member QSGGeometry::DrawingMode
    #      QSGBatchRenderer::GraphicsState::drawMode
    return QSGGeometry.DrawingMode(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState8drawMode',
    ))

  @lineWidth.GET
  def _getLineWidth(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBatchRenderer::GraphicsState::lineWidth'.
    """
    #  reads the data member float QSGBatchRenderer::GraphicsState::lineWidth
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState9lineWidth',
    )

  @polygonMode.GET
  def _getPolygonMode(self) -> QRhiGraphicsPipeline.PolygonMode:
    """
    Reads Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QSGBatchRenderer::GraphicsState::polygonMode'.
    """
    #  reads the data member QRhiGraphicsPipeline::PolygonMode
    #      QSGBatchRenderer::GraphicsState::polygonMode
    return QRhiGraphicsPipeline.PolygonMode(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState11polygonMode',
    ))

  @multiViewCount.GET
  def _getMultiViewCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSGBatchRenderer::GraphicsState::multiViewCount'.
    """
    #  reads the data member int
    #      QSGBatchRenderer::GraphicsState::multiViewCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer13GraphicsState14multiViewCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @depthTest.SET
  def _setDepthTest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::depthTest'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('depthTest', value, bool)
    #  writes the data member bool QSGBatchRenderer::GraphicsState::depthTest
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState9depthTest', value,
    )

  @depthWrite.SET
  def _setDepthWrite(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::depthWrite'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('depthWrite', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::GraphicsState::depthWrite
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState10depthWrite', value,
    )

  @depthFunc.SET
  def _setDepthFunc(self, value: QRhiGraphicsPipeline.CompareOp) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CompareOp
    QSGBatchRenderer::GraphicsState::depthFunc'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.CompareOp):
      raise TypeException('depthFunc', value, QRhiGraphicsPipeline.CompareOp)
    #  writes the data member QRhiGraphicsPipeline::CompareOp
    #      QSGBatchRenderer::GraphicsState::depthFunc
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState9depthFunc',
        value.value,
    )

  @blending.SET
  def _setBlending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGBatchRenderer::GraphicsState::blending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blending', value, bool)
    #  writes the data member bool QSGBatchRenderer::GraphicsState::blending
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8blending', value,
    )

  @srcColor.SET
  def _setSrcColor(self, value: QRhiGraphicsPipeline.BlendFactor) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::srcColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'srcColor', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::srcColor
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8srcColor', value.value,
    )

  @dstColor.SET
  def _setDstColor(self, value: QRhiGraphicsPipeline.BlendFactor) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::dstColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'dstColor', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::dstColor
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8dstColor', value.value,
    )

  @srcAlpha.SET
  def _setSrcAlpha(self, value: QRhiGraphicsPipeline.BlendFactor) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::srcAlpha'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'srcAlpha', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::srcAlpha
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8srcAlpha', value.value,
    )

  @dstAlpha.SET
  def _setDstAlpha(self, value: QRhiGraphicsPipeline.BlendFactor) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendFactor
    QSGBatchRenderer::GraphicsState::dstAlpha'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendFactor):
      raise TypeException(
          'dstAlpha', value, QRhiGraphicsPipeline.BlendFactor)
    #  writes the data member QRhiGraphicsPipeline::BlendFactor
    #      QSGBatchRenderer::GraphicsState::dstAlpha
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8dstAlpha', value.value,
    )

  @opColor.SET
  def _setOpColor(self, value: QRhiGraphicsPipeline.BlendOp) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendOp
    QSGBatchRenderer::GraphicsState::opColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendOp):
      raise TypeException('opColor', value, QRhiGraphicsPipeline.BlendOp)
    #  writes the data member QRhiGraphicsPipeline::BlendOp
    #      QSGBatchRenderer::GraphicsState::opColor
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState7opColor', value.value,
    )

  @opAlpha.SET
  def _setOpAlpha(self, value: QRhiGraphicsPipeline.BlendOp) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::BlendOp
    QSGBatchRenderer::GraphicsState::opAlpha'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.BlendOp):
      raise TypeException('opAlpha', value, QRhiGraphicsPipeline.BlendOp)
    #  writes the data member QRhiGraphicsPipeline::BlendOp
    #      QSGBatchRenderer::GraphicsState::opAlpha
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState7opAlpha', value.value,
    )

  @colorWrite.SET
  def _setColorWrite(self, value: QRhiGraphicsPipeline.ColorMask) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::ColorMask
    QSGBatchRenderer::GraphicsState::colorWrite'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.ColorMask):
      raise TypeException(
          'colorWrite', value, QRhiGraphicsPipeline.ColorMask)
    #  writes the data member QRhiGraphicsPipeline::ColorMask
    #      QSGBatchRenderer::GraphicsState::colorWrite
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState10colorWrite',
        value.value,
    )

  @cullMode.SET
  def _setCullMode(self, value: QRhiGraphicsPipeline.CullMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::CullMode
    QSGBatchRenderer::GraphicsState::cullMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.CullMode):
      raise TypeException('cullMode', value, QRhiGraphicsPipeline.CullMode)
    #  writes the data member QRhiGraphicsPipeline::CullMode
    #      QSGBatchRenderer::GraphicsState::cullMode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8cullMode', value.value,
    )

  @usesScissor.SET
  def _setUsesScissor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::usesScissor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('usesScissor', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::GraphicsState::usesScissor
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState11usesScissor', value,
    )

  @stencilTest.SET
  def _setStencilTest(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGBatchRenderer::GraphicsState::stencilTest'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stencilTest', value, bool)
    #  writes the data member bool
    #      QSGBatchRenderer::GraphicsState::stencilTest
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState11stencilTest', value,
    )

  @sampleCount.SET
  def _setSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::GraphicsState::sampleCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sampleCount', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::GraphicsState::sampleCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState11sampleCount', value,
    )

  @drawMode.SET
  def _setDrawMode(self, value: QSGGeometry.DrawingMode) -> None:
    """
    Writes Qt's data member 'QSGGeometry::DrawingMode
    QSGBatchRenderer::GraphicsState::drawMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGGeometry.DrawingMode):
      raise TypeException('drawMode', value, QSGGeometry.DrawingMode)
    #  writes the data member QSGGeometry::DrawingMode
    #      QSGBatchRenderer::GraphicsState::drawMode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState8drawMode', value.value,
    )

  @lineWidth.SET
  def _setLineWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBatchRenderer::GraphicsState::lineWidth'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lineWidth', value, int, float)
    #  writes the data member float
    #      QSGBatchRenderer::GraphicsState::lineWidth
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState9lineWidth', value,
    )

  @polygonMode.SET
  def _setPolygonMode(self, value: QRhiGraphicsPipeline.PolygonMode) -> None:
    """
    Writes Qt's data member 'QRhiGraphicsPipeline::PolygonMode
    QSGBatchRenderer::GraphicsState::polygonMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiGraphicsPipeline.PolygonMode):
      raise TypeException(
          'polygonMode', value, QRhiGraphicsPipeline.PolygonMode)
    #  writes the data member QRhiGraphicsPipeline::PolygonMode
    #      QSGBatchRenderer::GraphicsState::polygonMode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState11polygonMode',
        value.value,
    )

  @multiViewCount.SET
  def _setMultiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::GraphicsState::multiViewCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('multiViewCount', value, int)
    #  writes the data member int
    #      QSGBatchRenderer::GraphicsState::multiViewCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer13GraphicsState14multiViewCount',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GraphicsState:
    """
    Gives a new QSGBatchRenderer::GraphicsState made by Qt's copy
    constructor: a C++ QSGBatchRenderer::GraphicsState of its own, which
    Python owns, holding what this one holds.
    """
    return GraphicsState(self)

  def __deepcopy__(self, memo: dict) -> GraphicsState:
    """As '__copy__': C++ copies a QSGBatchRenderer::GraphicsState whole."""
    return GraphicsState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::GraphicsState::GraphicsState()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-graphicsstate.html#GraphicsState
    """
    #  QSGBatchRenderer::GraphicsState::GraphicsState()
    self._noteCreation(GraphicsState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer13GraphicsStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GraphicsState) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::GraphicsState::GraphicsState(const
    QSGBatchRenderer::GraphicsState &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-graphicsstate.html#GraphicsState

    Parameters
    ----------

    other : GraphicsState
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::GraphicsState,
      which stays Python's own.
    """
    #  QSGBatchRenderer::GraphicsState::GraphicsState(const
    #      QSGBatchRenderer::GraphicsState &other)
    self._noteCreation(GraphicsState, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer13GraphicsStateC1ERKS0_',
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
