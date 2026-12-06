"""
SkyMaterialBackgroundPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SkyMaterialBackgroundPass to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGLayerRenderData, QSSGRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderer = WAIT['QSSGRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class SkyMaterialBackgroundPass(QSSGRenderPass):
  """
  The cute side of Qt's SkyMaterialBackgroundPass: a plain Python object
  standing in front of one C++ SkyMaterialBackgroundPass.

  It is built on the cute 'QSSGRenderPass', as Qt's SkyMaterialBackgroundPass
  is built on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a SkyMaterialBackgroundPass around as a copy, so every C++
  SkyMaterialBackgroundPass behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's SkyMaterialBackgroundPass that has a ritual and that
  Python can call so far, 3 names in all: 'renderPrep', 'passType',
  'resetForFrame'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  SkyMaterialBackgroundPass that Python can read are attributes, 9 in all:
  'layer', 'rpDesc', 'ps', 'skipTonemapping', 'ready', 'scaleDivisor',
  'pipeline', 'backgroundSrb', 'offscreenTexture'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SkyMaterialBackgroundPass::~SkyMaterialBackgroundPass()': the
    destructor: Python removes its C++ SkyMaterialBackgroundPass by it, and
    has no other use for it.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    SkyMaterialBackgroundPass::pipeline': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'SkyMaterialBackgroundPass; 1
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ SkyMaterialBackgroundPass is created at the first use, not by
    'SkyMaterialBackgroundPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SkyMaterialBackgroundPass back gives a copy the
    ritual made for Python, in a new cute SkyMaterialBackgroundPass.
  - Each name of Qt's SkyMaterialBackgroundPass that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SkyMaterialBackgroundPass'

  #  Qt's '~SkyMaterialBackgroundPass()'. Naming it makes this a value class:
  #  Python owns every C++ SkyMaterialBackgroundPass behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25SkyMaterialBackgroundPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SkyMaterialBackgroundPass, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  layer = Field()
  rpDesc = Field()
  ps = Field()
  skipTonemapping = Field()
  ready = Field()
  scaleDivisor = Field()
  pipeline = Field()
  backgroundSrb = Field()
  offscreenTexture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layer.GET
  def _getLayer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer *
    SkyMaterialBackgroundPass::layer'.
    """
    #  reads the data member QSSGRenderLayer *
    #      SkyMaterialBackgroundPass::layer
    address = self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass5layer',
    )
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  @rpDesc.GET
  def _getRpDesc(self) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    SkyMaterialBackgroundPass::rpDesc'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      SkyMaterialBackgroundPass::rpDesc
    address = self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass6rpDesc',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    SkyMaterialBackgroundPass::ps' in place: what it gives stands for the
    member itself, and a change made through it changes this
    SkyMaterialBackgroundPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      SkyMaterialBackgroundPass::ps
    address = self.uglySide.call('ritual_get_25SkyMaterialBackgroundPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @skipTonemapping.GET
  def _getSkipTonemapping(self) -> bool:
    """
    Reads Qt's data member 'bool SkyMaterialBackgroundPass::skipTonemapping'.
    """
    #  reads the data member bool SkyMaterialBackgroundPass::skipTonemapping
    return self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass15skipTonemapping',
    )

  @ready.GET
  def _getReady(self) -> bool:
    """
    Reads Qt's data member 'bool SkyMaterialBackgroundPass::ready'.
    """
    #  reads the data member bool SkyMaterialBackgroundPass::ready
    return self.uglySide.call('ritual_get_25SkyMaterialBackgroundPass5ready')

  @scaleDivisor.GET
  def _getScaleDivisor(self) -> int:
    """
    Reads Qt's data member 'int SkyMaterialBackgroundPass::scaleDivisor'.
    """
    #  reads the data member int SkyMaterialBackgroundPass::scaleDivisor
    return self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass12scaleDivisor',
    )

  @pipeline.GET
  def _getPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    SkyMaterialBackgroundPass::pipeline'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      SkyMaterialBackgroundPass::pipeline
    address = self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass8pipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'SkyMaterialBackgroundPass__ssp_QSSGRhiShaderPipeline')

  @backgroundSrb.GET
  def _getBackgroundSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    SkyMaterialBackgroundPass::backgroundSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      SkyMaterialBackgroundPass::backgroundSrb
    address = self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass13backgroundSrb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @offscreenTexture.GET
  def _getOffscreenTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    SkyMaterialBackgroundPass::offscreenTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      SkyMaterialBackgroundPass::offscreenTexture
    address = self.uglySide.call(
        'ritual_get_25SkyMaterialBackgroundPass16offscreenTexture',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type SkyMaterialBackgroundPass::passType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/skymaterialbackgroundpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type SkyMaterialBackgroundPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK25SkyMaterialBackgroundPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layer.SET
  def _setLayer(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer *
    SkyMaterialBackgroundPass::layer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('layer', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer *
    #      SkyMaterialBackgroundPass::layer
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass5layer',
        self._addressOf(value),
    )

  @rpDesc.SET
  def _setRpDesc(self, value: QRhiRenderPassDescriptor) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    SkyMaterialBackgroundPass::rpDesc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'rpDesc', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      SkyMaterialBackgroundPass::rpDesc
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass6rpDesc',
        self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    SkyMaterialBackgroundPass::ps'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      SkyMaterialBackgroundPass::ps
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass2ps', self._valueOf(value),
    )

  @skipTonemapping.SET
  def _setSkipTonemapping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    SkyMaterialBackgroundPass::skipTonemapping'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipTonemapping', value, bool)
    #  writes the data member bool SkyMaterialBackgroundPass::skipTonemapping
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass15skipTonemapping', value,
    )

  @ready.SET
  def _setReady(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SkyMaterialBackgroundPass::ready'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ready', value, bool)
    #  writes the data member bool SkyMaterialBackgroundPass::ready
    self.uglySide.call('ritual_set_25SkyMaterialBackgroundPass5ready', value)

  @scaleDivisor.SET
  def _setScaleDivisor(self, value: int) -> None:
    """
    Writes Qt's data member 'int SkyMaterialBackgroundPass::scaleDivisor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scaleDivisor', value, int)
    #  writes the data member int SkyMaterialBackgroundPass::scaleDivisor
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass12scaleDivisor', value,
    )

  @backgroundSrb.SET
  def _setBackgroundSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    SkyMaterialBackgroundPass::backgroundSrb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'backgroundSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      SkyMaterialBackgroundPass::backgroundSrb
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass13backgroundSrb',
        self._addressOf(value),
    )

  @offscreenTexture.SET
  def _setOffscreenTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    SkyMaterialBackgroundPass::offscreenTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'offscreenTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      SkyMaterialBackgroundPass::offscreenTexture
    self.uglySide.call(
        'ritual_set_25SkyMaterialBackgroundPass16offscreenTexture',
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
    - Qt's 'SkyMaterialBackgroundPass::SkyMaterialBackgroundPass()': leans on
      'SkyMaterialBackgroundPass::renderPass(QSSGRenderer&)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'SkyMaterialBackgroundPass::SkyMaterialBackgroundPass(const
      SkyMaterialBackgroundPass &other)': leans on
      'SkyMaterialBackgroundPass::renderPass(QSSGRenderer&)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'SkyMaterialBackgroundPass.__init__' has no cute function yet. "
        "Qt's 'SkyMaterialBackgroundPass::SkyMaterialBackgroundPass()': "
        "leans on 'SkyMaterialBackgroundPass::renderPass(QSSGRenderer&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken. Qt's "
        "'SkyMaterialBackgroundPass::SkyMaterialBackgroundPass(const "
        "SkyMaterialBackgroundPass &other)': leans on "
        "'SkyMaterialBackgroundPass::renderPass(QSSGRenderer&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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

  @overload(QSSGRenderer, QSSGLayerRenderData)
  def renderPrep(
      self,
      renderer: QSSGRenderer,
      data: QSSGLayerRenderData,
  ) -> None:
    """
    Calls Qt's 'void SkyMaterialBackgroundPass::renderPrep(QSSGRenderer
    &renderer, QSSGLayerRenderData &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/skymaterialbackgroundpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void SkyMaterialBackgroundPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN25SkyMaterialBackgroundPass10renderPrepER12QSSGRendererR1'
        '9QSSGLayerRenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void SkyMaterialBackgroundPass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/skymaterialbackgroundpass.html#resetForFrame
    """
    #  void SkyMaterialBackgroundPass::resetForFrame()
    self.uglySide.call(
        'ritual_ZN25SkyMaterialBackgroundPass13resetForFrameEv',
    )
