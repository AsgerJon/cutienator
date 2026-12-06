"""
OITCompositePass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means OITCompositePass to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGRenderLayer, QSSGRenderPass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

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


class OITCompositePass(QSSGRenderPass):
  """
  The cute side of Qt's OITCompositePass: a plain Python object standing in
  front of one C++ OITCompositePass.

  It is built on the cute 'QSSGRenderPass', as Qt's OITCompositePass is built
  on Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a OITCompositePass around as a copy, so every C++
  OITCompositePass behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's OITCompositePass that has a ritual and that Python
  can call so far, 5 names in all: 'renderPrep', 'renderPass', 'passType',
  'resetForFrame', 'setMethod'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's OITCompositePass that Python can read
  are attributes, 5 in all: 'method', 'compositeSrb', 'ps', 'shaderFeatures',
  'compositeShaderPipeline'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'OITCompositePass::~OITCompositePass()': the destructor: Python
    removes its C++ OITCompositePass by it, and has no other use for it.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    OITCompositePass::compositeShaderPipeline': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ OITCompositePass is created at the first use, not by
    'OITCompositePass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a OITCompositePass back gives a copy the ritual made
    for Python, in a new cute OITCompositePass.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'OITCompositePass'

  #  Qt's '~OITCompositePass()'. Naming it makes this a value class: Python
  #  owns every C++ OITCompositePass behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16OITCompositePassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's OITCompositePass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  method = Field()
  compositeSrb = Field()
  ps = Field()
  shaderFeatures = Field()
  compositeShaderPipeline = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.GET
  def _getMethod(self) -> QSSGRenderLayer.OITMethod:
    """
    Reads Qt's data member 'QSSGRenderLayer::OITMethod
    OITCompositePass::method'.
    """
    #  reads the data member QSSGRenderLayer::OITMethod
    #      OITCompositePass::method
    return QSSGRenderLayer.OITMethod(self.uglySide.call(
        'ritual_get_16OITCompositePass6method',
    ))

  @compositeSrb.GET
  def _getCompositeSrb(self) -> Optional[QRhiShaderResourceBindings]:
    """
    Reads Qt's data member 'QRhiShaderResourceBindings *
    OITCompositePass::compositeSrb'.
    """
    #  reads the data member QRhiShaderResourceBindings *
    #      OITCompositePass::compositeSrb
    address = self.uglySide.call(
        'ritual_get_16OITCompositePass12compositeSrb',
    )
    from ..QtGui import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState
    OITCompositePass::ps' in place: what it gives stands for the member
    itself, and a change made through it changes this OITCompositePass. It
    keeps this object alive while it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState
    #      OITCompositePass::ps
    address = self.uglySide.call('ritual_get_16OITCompositePass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @shaderFeatures.GET
  def _getShaderFeatures(self) -> QSSGShaderFeatures:
    """
    Reads Qt's data member 'QSSGShaderFeatures
    OITCompositePass::shaderFeatures' in place: what it gives stands for the
    member itself, and a change made through it changes this
    OITCompositePass. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGShaderFeatures
    #      OITCompositePass::shaderFeatures
    address = self.uglySide.call(
        'ritual_get_16OITCompositePass14shaderFeatures',
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteInside(address, self)

  @compositeShaderPipeline.GET
  def _getCompositeShaderPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    OITCompositePass::compositeShaderPipeline'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      OITCompositePass::compositeShaderPipeline
    address = self.uglySide.call(
        'ritual_get_16OITCompositePass23compositeShaderPipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'OITCompositePass__ssp_QSSGRhiShaderPipeline')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type OITCompositePass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/oitcompositepass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type OITCompositePass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK16OITCompositePass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.SET
  def _setMethod(self, value: QSSGRenderLayer.OITMethod) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::OITMethod
    OITCompositePass::method'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.OITMethod):
      raise TypeException('method', value, QSSGRenderLayer.OITMethod)
    #  writes the data member QSSGRenderLayer::OITMethod
    #      OITCompositePass::method
    self.uglySide.call('ritual_set_16OITCompositePass6method', value.value)

  @compositeSrb.SET
  def _setCompositeSrb(self, value: QRhiShaderResourceBindings) -> None:
    """
    Writes Qt's data member 'QRhiShaderResourceBindings *
    OITCompositePass::compositeSrb'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QRhiShaderResourceBindings
    if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
      raise TypeException(
          'compositeSrb', value, QRhiShaderResourceBindings, NoneType)
    #  writes the data member QRhiShaderResourceBindings *
    #      OITCompositePass::compositeSrb
    self.uglySide.call(
        'ritual_set_16OITCompositePass12compositeSrb',
        self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState
    OITCompositePass::ps'. Anything but what the member holds is refused with
    'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState
    #      OITCompositePass::ps
    self.uglySide.call(
        'ritual_set_16OITCompositePass2ps', self._valueOf(value),
    )

  @shaderFeatures.SET
  def _setShaderFeatures(self, value: QSSGShaderFeatures) -> None:
    """
    Writes Qt's data member 'QSSGShaderFeatures
    OITCompositePass::shaderFeatures'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGShaderFeatures
    if not isinstance(value, QSSGShaderFeatures):
      raise TypeException('shaderFeatures', value, QSSGShaderFeatures)
    #  writes the data member QSSGShaderFeatures
    #      OITCompositePass::shaderFeatures
    self.uglySide.call(
        'ritual_set_16OITCompositePass14shaderFeatures',
        self._valueOf(value),
    )

  @overload(QSSGRenderLayer.OITMethod)
  def setMethod(self, m: QSSGRenderLayer.OITMethod) -> None:
    """
    Calls Qt's 'void OITCompositePass::setMethod(QSSGRenderLayer::OITMethod
    m)'.

    Qt's own words: https://doc.qt.io/qt-6/oitcompositepass.html#setMethod

    Parameters
    ----------

    m : QSSGRenderLayer.OITMethod
      Passed on as its number.
    """
    #  void OITCompositePass::setMethod(QSSGRenderLayer::OITMethod m)
    self.uglySide.call(
        'ritual_ZN16OITCompositePass9setMethodEN15QSSGRenderLayer9OITMethod'
        'E',
        m.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> OITCompositePass:
    """
    Gives a new OITCompositePass made by Qt's copy constructor: a C++
    OITCompositePass of its own, which Python owns, holding what this one
    holds.
    """
    return OITCompositePass(self)

  def __deepcopy__(self, memo: dict) -> OITCompositePass:
    """As '__copy__': C++ copies a OITCompositePass whole."""
    return OITCompositePass(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'OITCompositePass::OITCompositePass()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/oitcompositepass.html#OITCompositePass
    """
    #  OITCompositePass::OITCompositePass()
    self._noteCreation(OITCompositePass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16OITCompositePassC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: OITCompositePass) -> None:
    """
    Notes what was given, for Qt's 'OITCompositePass::OITCompositePass(const
    OITCompositePass &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/oitcompositepass.html#OITCompositePass

    Parameters
    ----------

    other : OITCompositePass
      Passed on as a value: Qt reads the C++ OITCompositePass, which stays
      Python's own.
    """
    #  OITCompositePass::OITCompositePass(const OITCompositePass &other)
    self._noteCreation(OITCompositePass, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN16OITCompositePassC1ERKS_',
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

  @overload(QSSGRenderer, QSSGLayerRenderData)
  def renderPrep(
      self,
      renderer: QSSGRenderer,
      data: QSSGLayerRenderData,
  ) -> None:
    """
    Calls Qt's 'void OITCompositePass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/oitcompositepass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void OITCompositePass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN16OITCompositePass10renderPrepER12QSSGRendererR19QSSGLaye'
        'rRenderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  @overload(QSSGRenderer)
  def renderPass(self, renderer: QSSGRenderer) -> None:
    """
    Calls Qt's 'void OITCompositePass::renderPass(QSSGRenderer &renderer)'.

    Qt's own words: https://doc.qt.io/qt-6/oitcompositepass.html#renderPass

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void OITCompositePass::renderPass(QSSGRenderer &renderer)
    self.uglySide.call(
        'ritual_ZN16OITCompositePass10renderPassER12QSSGRenderer',
        self._addressOf(renderer),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void OITCompositePass::resetForFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/oitcompositepass.html#resetForFrame
    """
    #  void OITCompositePass::resetForFrame()
    self.uglySide.call('ritual_ZN16OITCompositePass13resetForFrameEv')
