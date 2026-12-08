"""
SSAOMapPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SSAOMapPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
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


class SSAOMapPass(QSSGRenderPass):
  """
  The cute side of Qt's SSAOMapPass: a plain Python object standing in front
  of one C++ SSAOMapPass.

  It is built on the cute 'QSSGRenderPass', as Qt's SSAOMapPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  C++ hands a SSAOMapPass around as a copy, so every C++ SSAOMapPass behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's SSAOMapPass that has a ritual and that Python can
  call so far, 3 names in all: 'renderPrep', 'passType', 'resetForFrame'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's SSAOMapPass that Python can
  read are attributes, 6 in all: 'rhiDepthTexture', 'camera', 'aoSettings',
  'ps', 'rhiAoTexture', 'ssaoShaderPipeline'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SSAOMapPass::~SSAOMapPass()': the destructor: Python removes its
    C++ SSAOMapPass by it, and has no other use for it.
  - Qt's 'writes the data member QSSGRhiShaderPipelinePtr
    SSAOMapPass::ssaoShaderPipeline': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 leans on 'SSAOMapPass; 1 Qt's library
  has no name for it, and its code in Qt's source does not compile apart from
  its file.

  What to expect
  --------------

  - The C++ SSAOMapPass is created at the first use, not by
    'SSAOMapPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SSAOMapPass back gives a copy the ritual made for
    Python, in a new cute SSAOMapPass.
  - Each name of Qt's SSAOMapPass that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SSAOMapPass'

  #  Qt's '~SSAOMapPass()'. Naming it makes this a value class: Python owns
  #  every C++ SSAOMapPass behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11SSAOMapPassD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SSAOMapPass, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rhiDepthTexture = Field()
  camera = Field()
  aoSettings = Field()
  ps = Field()
  rhiAoTexture = Field()
  ssaoShaderPipeline = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiDepthTexture.GET
  def _getRhiDepthTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'const QSSGRhiRenderableTexture *
    SSAOMapPass::rhiDepthTexture'.
    """
    #  reads the data member const QSSGRhiRenderableTexture *
    #      SSAOMapPass::rhiDepthTexture
    address = self.uglySide.call('ritual_get_11SSAOMapPass15rhiDepthTexture')
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @camera.GET
  def _getCamera(self) -> Optional[QSSGRenderCamera]:
    """
    Reads Qt's data member 'const QSSGRenderCamera * SSAOMapPass::camera'.
    """
    #  reads the data member const QSSGRenderCamera * SSAOMapPass::camera
    address = self.uglySide.call('ritual_get_11SSAOMapPass6camera')
    from . import QSSGRenderCamera
    return QSSGRenderCamera._cuteAt(address)

  @aoSettings.GET
  def _getAoSettings(self) -> QSSGAmbientOcclusionSettings:
    """
    Reads Qt's data member 'QSSGAmbientOcclusionSettings
    SSAOMapPass::aoSettings' in place: what it gives stands for the member
    itself, and a change made through it changes this SSAOMapPass. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSSGAmbientOcclusionSettings
    #      SSAOMapPass::aoSettings
    address = self.uglySide.call('ritual_get_11SSAOMapPass10aoSettings')
    from ..QtQuick3DUtils import QSSGAmbientOcclusionSettings
    return QSSGAmbientOcclusionSettings._cuteInside(address, self)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState SSAOMapPass::ps' in
    place: what it gives stands for the member itself, and a change made
    through it changes this SSAOMapPass. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState SSAOMapPass::ps
    address = self.uglySide.call('ritual_get_11SSAOMapPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @rhiAoTexture.GET
  def _getRhiAoTexture(self) -> Optional[QSSGRhiRenderableTexture]:
    """
    Reads Qt's data member 'QSSGRhiRenderableTexture *
    SSAOMapPass::rhiAoTexture'.
    """
    #  reads the data member QSSGRhiRenderableTexture *
    #      SSAOMapPass::rhiAoTexture
    address = self.uglySide.call('ritual_get_11SSAOMapPass12rhiAoTexture')
    from . import QSSGRhiRenderableTexture
    return QSSGRhiRenderableTexture._cuteAt(address)

  @ssaoShaderPipeline.GET
  def _getSsaoShaderPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
    """
    Reads Qt's data member 'QSSGRhiShaderPipelinePtr
    SSAOMapPass::ssaoShaderPipeline'.
    """
    #  reads the data member QSSGRhiShaderPipelinePtr
    #      SSAOMapPass::ssaoShaderPipeline
    address = self.uglySide.call(
        'ritual_get_11SSAOMapPass18ssaoShaderPipeline',
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'SSAOMapPass__ssp_QSSGRhiShaderPipeline')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type SSAOMapPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/ssaomappass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type SSAOMapPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK11SSAOMapPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiDepthTexture.SET
  def _setRhiDepthTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'const QSSGRhiRenderableTexture *
    SSAOMapPass::rhiDepthTexture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiDepthTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member const QSSGRhiRenderableTexture *
    #      SSAOMapPass::rhiDepthTexture
    self.uglySide.call(
        'ritual_set_11SSAOMapPass15rhiDepthTexture', self._addressOf(value),
    )

  @camera.SET
  def _setCamera(self, value: QSSGRenderCamera) -> None:
    """
    Writes Qt's data member 'const QSSGRenderCamera * SSAOMapPass::camera'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderCamera
    if not isinstance(value, (QSSGRenderCamera, NoneType)):
      raise TypeException('camera', value, QSSGRenderCamera, NoneType)
    #  writes the data member const QSSGRenderCamera * SSAOMapPass::camera
    self.uglySide.call(
        'ritual_set_11SSAOMapPass6camera', self._addressOf(value),
    )

  @aoSettings.SET
  def _setAoSettings(self, value: QSSGAmbientOcclusionSettings) -> None:
    """
    Writes Qt's data member 'QSSGAmbientOcclusionSettings
    SSAOMapPass::aoSettings'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGAmbientOcclusionSettings
    if not isinstance(value, QSSGAmbientOcclusionSettings):
      raise TypeException('aoSettings', value, QSSGAmbientOcclusionSettings)
    #  writes the data member QSSGAmbientOcclusionSettings
    #      SSAOMapPass::aoSettings
    self.uglySide.call(
        'ritual_set_11SSAOMapPass10aoSettings', self._valueOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState SSAOMapPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState SSAOMapPass::ps
    self.uglySide.call('ritual_set_11SSAOMapPass2ps', self._valueOf(value))

  @rhiAoTexture.SET
  def _setRhiAoTexture(self, value: QSSGRhiRenderableTexture) -> None:
    """
    Writes Qt's data member 'QSSGRhiRenderableTexture *
    SSAOMapPass::rhiAoTexture'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRhiRenderableTexture
    if not isinstance(value, (QSSGRhiRenderableTexture, NoneType)):
      raise TypeException(
          'rhiAoTexture', value, QSSGRhiRenderableTexture, NoneType)
    #  writes the data member QSSGRhiRenderableTexture *
    #      SSAOMapPass::rhiAoTexture
    self.uglySide.call(
        'ritual_set_11SSAOMapPass12rhiAoTexture', self._addressOf(value),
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
    - Qt's 'SSAOMapPass::SSAOMapPass()': leans on
      'SSAOMapPass::renderPass(QSSGRenderer&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    - Qt's 'SSAOMapPass::SSAOMapPass(const SSAOMapPass &other)': leans on
      'SSAOMapPass::renderPass(QSSGRenderer&)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'SSAOMapPass.__init__' has no cute function yet. Qt's "
        "'SSAOMapPass::SSAOMapPass()': leans on "
        "'SSAOMapPass::renderPass(QSSGRenderer&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'SSAOMapPass::SSAOMapPass(const SSAOMapPass &other)': "
        "leans on 'SSAOMapPass::renderPass(QSSGRenderer&)', which Qt's "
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
    Calls Qt's 'void SSAOMapPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/ssaomappass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void SSAOMapPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN11SSAOMapPass10renderPrepER12QSSGRendererR19QSSGLayerRend'
        'erData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void SSAOMapPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/ssaomappass.html#resetForFrame
    """
    #  void SSAOMapPass::resetForFrame()
    self.uglySide.call('ritual_ZN11SSAOMapPass13resetForFrameEv')
