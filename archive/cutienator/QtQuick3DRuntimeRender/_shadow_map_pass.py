"""
ShadowMapPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ShadowMapPass to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList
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


class ShadowMapPass(QSSGRenderPass):
  """
  The cute side of Qt's ShadowMapPass: a plain Python object standing in
  front of one C++ ShadowMapPass.

  It is built on the cute 'QSSGRenderPass', as Qt's ShadowMapPass is built on
  Qt's QSSGRenderPass, and has everything that class has.

  What exists
  -----------

  Every function of Qt's ShadowMapPass that has a ritual and that Python can
  call so far, 3 names in all: 'renderPrep', 'passType', 'resetForFrame'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's ShadowMapPass that Python can
  read are attributes, 7 in all: 'shadowMapManager', 'shadowPassObjects',
  'camera', 'ps', 'castingObjectsBox', 'receivingObjectsBox', 'enabled'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member std::shared_ptr<QSSGRenderShadowMap>
    ShadowMapPass::shadowMapManager': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'ShadowMapPass.

  What to expect
  --------------

  - The C++ ShadowMapPass is created at the first use, not by
    'ShadowMapPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ ShadowMapPass.
  - Each name of Qt's ShadowMapPass that has no cute function yet,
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
  __qt_class__ = 'ShadowMapPass'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's ShadowMapPass, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  shadowMapManager = Field()
  shadowPassObjects = Field()
  camera = Field()
  ps = Field()
  castingObjectsBox = Field()
  receivingObjectsBox = Field()
  enabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shadowMapManager.GET
  def _getShadowMapManager(self) -> Optional[QSSGRenderShadowMap]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGRenderShadowMap>
    ShadowMapPass::shadowMapManager'.
    """
    #  reads the data member std::shared_ptr<QSSGRenderShadowMap>
    #      ShadowMapPass::shadowMapManager
    address = self.uglySide.call(
        'ritual_get_13ShadowMapPass16shadowMapManager',
    )
    from . import QSSGRenderShadowMap
    return QSSGRenderShadowMap._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'ShadowMapPass__ssp_QSSGRenderShadowMap')

  @shadowPassObjects.GET
  def _getShadowPassObjects(self) -> QList[QSSGRenderableObjectHandle]:
    """
    Reads Qt's data member 'QSSGRenderableObjectList
    ShadowMapPass::shadowPassObjects' in place: what it gives stands for the
    member itself, and a change made through it changes this ShadowMapPass.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderableObjectList
    #      ShadowMapPass::shadowPassObjects
    address = self.uglySide.call(
        'ritual_get_13ShadowMapPass17shadowPassObjects',
    )
    from . import QSSGRenderableObjectHandle
    return QList[QSSGRenderableObjectHandle]._cuteInside(address, self)

  @camera.GET
  def _getCamera(self) -> Optional[QSSGRenderCamera]:
    """
    Reads Qt's data member 'QSSGRenderCamera * ShadowMapPass::camera'.
    """
    #  reads the data member QSSGRenderCamera * ShadowMapPass::camera
    address = self.uglySide.call('ritual_get_13ShadowMapPass6camera')
    from . import QSSGRenderCamera
    return QSSGRenderCamera._cuteAt(address)

  @ps.GET
  def _getPs(self) -> QSSGRhiGraphicsPipelineState:
    """
    Reads Qt's data member 'QSSGRhiGraphicsPipelineState ShadowMapPass::ps'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ShadowMapPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGRhiGraphicsPipelineState ShadowMapPass::ps
    address = self.uglySide.call('ritual_get_13ShadowMapPass2ps')
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteInside(address, self)

  @castingObjectsBox.GET
  def _getCastingObjectsBox(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 ShadowMapPass::castingObjectsBox' in
    place: what it gives stands for the member itself, and a change made
    through it changes this ShadowMapPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGBounds3 ShadowMapPass::castingObjectsBox
    address = self.uglySide.call(
        'ritual_get_13ShadowMapPass17castingObjectsBox',
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @receivingObjectsBox.GET
  def _getReceivingObjectsBox(self) -> QSSGBounds3:
    """
    Reads Qt's data member 'QSSGBounds3 ShadowMapPass::receivingObjectsBox'
    in place: what it gives stands for the member itself, and a change made
    through it changes this ShadowMapPass. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSSGBounds3 ShadowMapPass::receivingObjectsBox
    address = self.uglySide.call(
        'ritual_get_13ShadowMapPass19receivingObjectsBox',
    )
    from ..QtQuick3DUtils import QSSGBounds3
    return QSSGBounds3._cuteInside(address, self)

  @enabled.GET
  def _getEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool ShadowMapPass::enabled'.
    """
    #  reads the data member bool ShadowMapPass::enabled
    return self.uglySide.call('ritual_get_13ShadowMapPass7enabled')

  def passType(self) -> QSSGRenderPass.Type:
    """
    Calls Qt's 'Type ShadowMapPass::passType() const'.

    Qt's own words: https://doc.qt.io/qt-6/shadowmappass.html#passType

    Returns
    -------

    QSSGRenderPass.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderPass.Type(number)' gives.
    """
    #  Type ShadowMapPass::passType() const
    return QSSGRenderPass.Type(self.uglySide.call(
        'ritual_ZNK13ShadowMapPass8passTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @shadowPassObjects.SET
  def _setShadowPassObjects(
      self,
      value: QList[QSSGRenderableObjectHandle],
  ) -> None:
    """
    Writes Qt's data member 'QSSGRenderableObjectList
    ShadowMapPass::shadowPassObjects'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderableObjectHandle
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderableObjectHandle](value)
    if not isinstance(value, QList[QSSGRenderableObjectHandle]):
      raise TypeException(
          'shadowPassObjects', value, QList[QSSGRenderableObjectHandle])
    #  writes the data member QSSGRenderableObjectList
    #      ShadowMapPass::shadowPassObjects
    self.uglySide.call(
        'ritual_set_13ShadowMapPass17shadowPassObjects',
        self._valueOf(value),
    )

  @camera.SET
  def _setCamera(self, value: QSSGRenderCamera) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera * ShadowMapPass::camera'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderCamera
    if not isinstance(value, (QSSGRenderCamera, NoneType)):
      raise TypeException('camera', value, QSSGRenderCamera, NoneType)
    #  writes the data member QSSGRenderCamera * ShadowMapPass::camera
    self.uglySide.call(
        'ritual_set_13ShadowMapPass6camera', self._addressOf(value),
    )

  @ps.SET
  def _setPs(self, value: QSSGRhiGraphicsPipelineState) -> None:
    """
    Writes Qt's data member 'QSSGRhiGraphicsPipelineState ShadowMapPass::ps'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiGraphicsPipelineState
    if not isinstance(value, QSSGRhiGraphicsPipelineState):
      raise TypeException('ps', value, QSSGRhiGraphicsPipelineState)
    #  writes the data member QSSGRhiGraphicsPipelineState ShadowMapPass::ps
    self.uglySide.call('ritual_set_13ShadowMapPass2ps', self._valueOf(value))

  @castingObjectsBox.SET
  def _setCastingObjectsBox(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 ShadowMapPass::castingObjectsBox'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('castingObjectsBox', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 ShadowMapPass::castingObjectsBox
    self.uglySide.call(
        'ritual_set_13ShadowMapPass17castingObjectsBox',
        self._valueOf(value),
    )

  @receivingObjectsBox.SET
  def _setReceivingObjectsBox(self, value: QSSGBounds3) -> None:
    """
    Writes Qt's data member 'QSSGBounds3 ShadowMapPass::receivingObjectsBox'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DUtils import QSSGBounds3
    if not isinstance(value, QSSGBounds3):
      raise TypeException('receivingObjectsBox', value, QSSGBounds3)
    #  writes the data member QSSGBounds3 ShadowMapPass::receivingObjectsBox
    self.uglySide.call(
        'ritual_set_13ShadowMapPass19receivingObjectsBox',
        self._valueOf(value),
    )

  @enabled.SET
  def _setEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool ShadowMapPass::enabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled', value, bool)
    #  writes the data member bool ShadowMapPass::enabled
    self.uglySide.call('ritual_set_13ShadowMapPass7enabled', value)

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
    Qt's 'ShadowMapPass::ShadowMapPass()': leans on
    'ShadowMapPass::renderPass(QSSGRenderer&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'ShadowMapPass.__init__' has no cute function yet. Qt's "
        "'ShadowMapPass::ShadowMapPass()': leans on "
        "'ShadowMapPass::renderPass(QSSGRenderer&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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
    Calls Qt's 'void ShadowMapPass::renderPrep(QSSGRenderer &renderer,
    QSSGLayerRenderData &data)'.

    Qt's own words: https://doc.qt.io/qt-6/shadowmappass.html#renderPrep

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void ShadowMapPass::renderPrep(QSSGRenderer &renderer,
    #      QSSGLayerRenderData &data)
    self.uglySide.call(
        'ritual_ZN13ShadowMapPass10renderPrepER12QSSGRendererR19QSSGLayerRe'
        'nderData',
        self._addressOf(renderer), self._addressOf(data),
    )

  def resetForFrame(self) -> None:
    """
    Calls Qt's 'void ShadowMapPass::resetForFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/shadowmappass.html#resetForFrame
    """
    #  void ShadowMapPass::resetForFrame()
    self.uglySide.call('ritual_ZN13ShadowMapPass13resetForFrameEv')
