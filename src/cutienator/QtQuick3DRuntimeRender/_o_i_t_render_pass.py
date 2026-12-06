"""
OITRenderPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means OITRenderPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
from . import QSSGRenderLayer, QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from . import QSSGLayerRenderData, QSSGRenderer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class OITRenderPass(QSSGRenderPass):
  """
  The cute side of Qt's OITRenderPass: a plain Python object standing in
  front of one C++ OITRenderPass.

  It is built on the cute 'QSSGRenderPass', as Qt's OITRenderPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a OITRenderPass around as a copy, so every C++ OITRenderPass
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's OITRenderPass that has a ritual and that Python can
  call so far, 5 names in all: 'renderPrep', 'passType', 'resetForFrame',
  'setMethod', 'linkedListRequiresResize'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's OITRenderPass that Python can read are attributes, 15 in
  all: 'method', 'clearPipeline', 'clearSrb', 'sortedTransparentObjects',
  'ps', 'shaderFeatures', 'rhiCounterImage', 'rhiCounterBuffer',
  'readbackImage', 'rhiDepthTexture', 'renderTarget', 'reportedNodeCount',
  'currentNodeCount', 'results', 'rub'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'OITRenderPass::~OITRenderPass()': the destructor: Python removes
    its C++ OITRenderPass by it, and has no other use for it.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    OITRenderPass::clearPipeline': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 2 leans on 'OITRenderPass; 1 Qt's library
  has no name for it, and its code in Qt's source does not compile apart from
  its file.

  What to expect
  --------------

  - The C++ OITRenderPass is created at the first use, not by
    'OITRenderPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a OITRenderPass back gives a copy the ritual made for
    Python, in a new cute OITRenderPass.
  - Each name of Qt's OITRenderPass that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'OITRenderPass'

  #  Qt's '~OITRenderPass()'. Naming it makes this a value class: Python owns
  #  every C++ OITRenderPass behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13OITRenderPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's OITRenderPass, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  method = Field()
  clearPipeline = Field()
  clearSrb = Field()
  sortedTransparentObjects = Field()
  ps = Field()
  shaderFeatures = Field()
  rhiCounterImage = Field()
  rhiCounterBuffer = Field()
  readbackImage = Field()
  rhiDepthTexture = Field()
  renderTarget = Field()
  reportedNodeCount = Field()
  currentNodeCount = Field()
  results = Field()
  rub = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.GET
  def _getMethod(self) -> QSSGRenderLayer.OITMethod:
    """
    Reads Qt's data member 'QSSGRenderLayer::OITMethod
    OITRenderPass::method'.
    """
    #  reads the data member QSSGRenderLayer::OITMethod OITRenderPass::method
    return QSSGRenderLayer.OITMethod(self.uglySide.call(
        'ritual_get_13OITRenderPass6method',
    ))

  @clearPipeline.GET
  def _getClearPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    OITRenderPass::clearPipeline'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      OITRenderPass::clearPipeline
    address = self.uglySide.call('ritual_get_13OITRenderPass13clearPipeline')
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'OITRenderPass__ssp_QSSGRhiShaderPipeline')

  @clearSrb.GET
  def _getClearSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    OITRenderPass::clearSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      OITRenderPass::clearSrb
    address = self.uglySide.call('ritual_get_13OITRenderPass8clearSrb')
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @sortedTransparentObjects.GET
  def _getSortedTransparentObjects(
      self,
  ) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    OITRenderPass::sortedTransparentObjects' in place: what it gives stands
    for the member itself, and a change made through it changes this
    OITRenderPass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      OITRenderPass::sortedTransparentObjects
    address = self.uglySide.call(
        'ritual_get_13OITRenderPass24sortedTransparentObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState OITRenderPass::ps'
    in place: what it gives stands for the member itself, and a change made
    through it changes this OITRenderPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState OITRenderPass::ps
    address = self.uglySide.call('ritual_get_13OITRenderPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @shaderFeatures.GET
  def _getShaderFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures OITRenderPass::shaderFeatures'
    in place: what it gives stands for the member itself, and a change made
    through it changes this OITRenderPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGShaderFeatures OITRenderPass::shaderFeatures
    address = self.uglySide.call(
        'ritual_get_13OITRenderPass14shaderFeatures',
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  @rhiCounterImage.GET
  def _getRhiCounterImage(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    OITRenderPass::rhiCounterImage'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      OITRenderPass::rhiCounterImage
    address = self.uglySide.call(
        'ritual_get_13OITRenderPass15rhiCounterImage',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @rhiCounterBuffer.GET
  def _getRhiCounterBuffer(self) -> Optional[QRhiBuffer]:
    """
    Reads Qt's data member 'QRhiBuffer * OITRenderPass::rhiCounterBuffer'.
    """
    #  reads the data member QRhiBuffer * OITRenderPass::rhiCounterBuffer
    address = self.uglySide.call(
        'ritual_get_13OITRenderPass16rhiCounterBuffer',
    )
    from ..QtGui import QRhiBuffer
    return QRhiBuffer._cuteAt(address)

  @readbackImage.GET
  def _getReadbackImage(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * OITRenderPass::readbackImage'.
    """
    #  reads the data member QRhiTexture * OITRenderPass::readbackImage
    address = self.uglySide.call('ritual_get_13OITRenderPass13readbackImage')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @rhiDepthTexture.GET
  def _getRhiDepthTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    OITRenderPass::rhiDepthTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      OITRenderPass::rhiDepthTexture
    address = self.uglySide.call(
        'ritual_get_13OITRenderPass15rhiDepthTexture',
    )
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @renderTarget.GET
  def _getRenderTarget(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    OITRenderPass::renderTarget'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      OITRenderPass::renderTarget
    address = self.uglySide.call('ritual_get_13OITRenderPass12renderTarget')
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @reportedNodeCount.GET
  def _getReportedNodeCount(self) -> int:
    """
    Reads Qt's data member 'quint32 OITRenderPass::reportedNodeCount'.
    """
    #  reads the data member quint32 OITRenderPass::reportedNodeCount
    return self.uglySide.call(
        'ritual_get_13OITRenderPass17reportedNodeCount',
    )

  @currentNodeCount.GET
  def _getCurrentNodeCount(self) -> int:
    """
    Reads Qt's data member 'quint32 OITRenderPass::currentNodeCount'.
    """
    #  reads the data member quint32 OITRenderPass::currentNodeCount
    return self.uglySide.call('ritual_get_13OITRenderPass16currentNodeCount')

  @results.GET
  def _getResults(self) -> QList[QRhiReadbackResult]:
    """
    Reads Qt's data member 'QList<QRhiReadbackResult *>
    OITRenderPass::results' in place: what it gives stands for the member
    itself, and a change made through it changes this OITRenderPass. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<QRhiReadbackResult *>
    #      OITRenderPass::results
    address = self.uglySide.call('ritual_get_13OITRenderPass7results')
    from ..QtGui import QRhiReadbackResult
    return QList[QRhiReadbackResult]._cuteInside(address, self)

  @rub.GET
  def _getRub(self) -> Optional[QRhiResourceUpdateBatch]:
    """
    Reads Qt's data member 'QRhiResourceUpdateBatch * OITRenderPass::rub'.
    """
    #  reads the data member QRhiResourceUpdateBatch * OITRenderPass::rub
    address = self.uglySide.call('ritual_get_13OITRenderPass3rub')
    from ..QtGui import QRhiResourceUpdateBatch
    return QRhiResourceUpdateBatch._cuteAt(address)

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type OITRenderPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/oitrenderpass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type OITRenderPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK13OITRenderPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.SET
  def _setMethod(self, value: QSSGRenderLayer.OITMethod) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::OITMethod
    OITRenderPass::method'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.OITMethod):
      raise TypeException('method', value, QSSGRenderLayer.OITMethod)
    #  writes the data member QSSGRenderLayer::OITMethod
    #      OITRenderPass::method
    self.uglySide.call('ritual_set_13OITRenderPass6method', value.value)

  @clearSrb.SET
  def _setClearSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    OITRenderPass::clearSrb'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'clearSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      OITRenderPass::clearSrb
    self.uglySide.call(
        'ritual_set_13OITRenderPass8clearSrb', self._addressOf(value),
    )

  @sortedTransparentObjects.SET
  def _setSortedTransparentObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    OITRenderPass::sortedTransparentObjects'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'sortedTransparentObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      OITRenderPass::sortedTransparentObjects
    self.uglySide.call(
        'ritual_set_13OITRenderPass24sortedTransparentObjects',
        self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState OITRenderPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState OITRenderPass::ps
    self.uglySide.call('ritual_set_13OITRenderPass2ps', self._valueOf(value))

  @shaderFeatures.SET
  def _setShaderFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures
    OITRenderPass::shaderFeatures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('shaderFeatures', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures
    #      OITRenderPass::shaderFeatures
    self.uglySide.call(
        'ritual_set_13OITRenderPass14shaderFeatures', self._valueOf(value),
    )

  @rhiCounterImage.SET
  def _setRhiCounterImage(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    OITRenderPass::rhiCounterImage'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiCounterImage', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      OITRenderPass::rhiCounterImage
    self.uglySide.call(
        'ritual_set_13OITRenderPass15rhiCounterImage',
        self._addressOf(value),
    )

  @rhiCounterBuffer.SET
  def _setRhiCounterBuffer(self, value: QRhiBuffer) -> None:
    """
    Writes Qt's data member 'QRhiBuffer * OITRenderPass::rhiCounterBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiBuffer
    if not isinstance(value, (QRhiBuffer, NoneType)):
      raise TypeException('rhiCounterBuffer', value, QRhiBuffer, NoneType)
    #  writes the data member QRhiBuffer * OITRenderPass::rhiCounterBuffer
    self.uglySide.call(
        'ritual_set_13OITRenderPass16rhiCounterBuffer',
        self._addressOf(value),
    )

  @readbackImage.SET
  def _setReadbackImage(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * OITRenderPass::readbackImage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('readbackImage', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * OITRenderPass::readbackImage
    self.uglySide.call(
        'ritual_set_13OITRenderPass13readbackImage', self._addressOf(value),
    )

  @rhiDepthTexture.SET
  def _setRhiDepthTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    OITRenderPass::rhiDepthTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiDepthTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      OITRenderPass::rhiDepthTexture
    self.uglySide.call(
        'ritual_set_13OITRenderPass15rhiDepthTexture',
        self._addressOf(value),
    )

  @renderTarget.SET
  def _setRenderTarget(self, value: QRhiTextureRenderTarget) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    OITRenderPass::renderTarget'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException(
          'renderTarget', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      OITRenderPass::renderTarget
    self.uglySide.call(
        'ritual_set_13OITRenderPass12renderTarget', self._addressOf(value),
    )

  @reportedNodeCount.SET
  def _setReportedNodeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 OITRenderPass::reportedNodeCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reportedNodeCount', value, int)
    #  writes the data member quint32 OITRenderPass::reportedNodeCount
    self.uglySide.call(
        'ritual_set_13OITRenderPass17reportedNodeCount', value,
    )

  @currentNodeCount.SET
  def _setCurrentNodeCount(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 OITRenderPass::currentNodeCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentNodeCount', value, int)
    #  writes the data member quint32 OITRenderPass::currentNodeCount
    self.uglySide.call('ritual_set_13OITRenderPass16currentNodeCount', value)

  @results.SET
  def _setResults(self, value: QList[QRhiReadbackResult]) -> None:
    """
    Writes Qt's data member 'QList<QRhiReadbackResult *>
    OITRenderPass::results'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QRhiReadbackResult
    if isinstance(value, (list, tuple)):
      value = QList[QRhiReadbackResult](value)
    if not isinstance(value, QList[QRhiReadbackResult]):
      raise TypeException('results', value, QList[QRhiReadbackResult])
    #  writes the data member QList<QRhiReadbackResult *>
    #      OITRenderPass::results
    self.uglySide.call(
        'ritual_set_13OITRenderPass7results', self._valueOf(value),
    )

  @rub.SET
  def _setRub(self, value: QRhiResourceUpdateBatch) -> None:
    """
    Writes Qt's data member 'QRhiResourceUpdateBatch * OITRenderPass::rub'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiResourceUpdateBatch
    if not isinstance(value, (QRhiResourceUpdateBatch, NoneType)):
      raise TypeException('rub', value, QRhiResourceUpdateBatch, NoneType)
    #  writes the data member QRhiResourceUpdateBatch * OITRenderPass::rub
    self.uglySide.call(
        'ritual_set_13OITRenderPass3rub', self._addressOf(value),
    )

  @overload(QSSGRenderLayer.OITMethod)
  def setMethod(self, m: QSSGRenderLayer.OITMethod) -> None:
    """
    Calls Qt's 'void OITRenderPass::setMethod(QSSGRenderLayer::OITMethod m)'.

    Qt's own words: https://doc.qt.io/qt-6/oitrenderpass.html#setMethod

    Parameters
    ----------

    m : QSSGRenderLayer.OITMethod
      Passed on as its number.
    """
    #  void OITRenderPass::setMethod(QSSGRenderLayer::OITMethod m)
    self.uglySide.call(
        'ritual_ZN13OITRenderPass9setMethodEN15QSSGRenderLayer9OITMethodE',
        m.value,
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
    - Qt's 'OITRenderPass::OITRenderPass()': leans on
      'OITRenderPass::renderPass(QSSGRenderer&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'OITRenderPass::OITRenderPass(const OITRenderPass &other)': leans
      on 'OITRenderPass::renderPass(QSSGRenderer&)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'OITRenderPass.__init__' has no cute function yet. Qt's "
        "'OITRenderPass::OITRenderPass()': leans on "
        "'OITRenderPass::renderPass(QSSGRenderer&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'OITRenderPass::OITRenderPass(const OITRenderPass "
        "&other)': leans on 'OITRenderPass::renderPass(QSSGRenderer&)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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
    Calls Qt's 'void OITRenderPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/oitrenderpass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void OITRenderPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN13OITRenderPass10renderPrepER12QSSGRendererR19QSSGLayerRe'
        'nderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void OITRenderPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/oitrenderpass.html#resetForFrame
    """
    #  void OITRenderPass::resetForFrame()
    self.uglySide.call('ritual_ZN13OITRenderPass13resetForFrameEv')

  @overload(QSize)
  def linkedListRequiresResize(self, dim: QSize) -> bool:
    """
    Calls Qt's 'bool OITRenderPass::linkedListRequiresResize(QSize dim)'.

    Qt's own words:
    https://doc.qt.io/qt-6/oitrenderpass.html#linkedListRequiresResize

    Parameters
    ----------

    dim : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  bool OITRenderPass::linkedListRequiresResize(QSize dim)
    return self.uglySide.call(
        'ritual_ZN13OITRenderPass24linkedListRequiresResizeE5QSize',
        self._valueOf(dim),
    )
