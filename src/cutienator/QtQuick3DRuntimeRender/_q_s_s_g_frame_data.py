"""
QSSGFrameData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGFrameData in
#  'ssg/qssgrenderextensions.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteJoin, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3DUtils import QSSGCameraId, QSSGNodeId, QSSGResourceId
from . import QSSGRenderGraphObject
from ._scene_ids import CAMERA, PART, RESOURCE, dataAddress, sceneNumber

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Union

  from ..QtGui import QRhiRenderBuffer, QRhiTexture
  from . import QSSGRenderContextInterface, QSSGRhiGraphicsPipelineState


class QSSGFrameData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGFrameData: what a QSSGRenderExtension is handed
  in every frame, and draws with.

  An eldritch class: a program cannot make one. Qt hands one to
  'prepareData', 'prepareRender' and 'render' of an extension, for that call
  alone. After the call every use of it raises 'RuntimeError', as does every
  use of what it gave that is Qt's own for the frame: the context, the
  command buffer, a texture. So ask for those anew in each call.

  What exists
  -----------

  'scheduleRenderResults', 'getRenderResult', 'getAttachmentCount',
  'getPipelineState', 'activeCamera', 'contextInterface' and
  'getLayerNodes'. That is everything Qt declares for a program.
  """

  class RenderResult(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QSSGFrameData::RenderResult' of Qt, with the 5 names Qt
    gives in it. Qt names the type of its combinations
    'QSSGFrameData::RenderResults'. Qt counts them 0, 1, 2, 3, 4 and joins
    them as bits all the same, so 'DepthTexture | ScreenTexture' is
    'NormalTexture', in C++ as here.
    """

    AoTexture = 0x0
    DepthTexture = 0x1
    ScreenTexture = 0x2
    NormalTexture = 0x3
    MotionVectorTexture = 0x4

  RenderResults = RenderResult

  class AttachmentSelector(CuteNum, scoped=True):
    """
    The enum 'QSSGFrameData::AttachmentSelector' of Qt, with the 4 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Attachment0 = Kee[int](0)
    Attachment1 = Kee[int](1)
    Attachment2 = Kee[int](2)
    Attachment3 = Kee[int](3)

  class Result(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGFrameData::Result: the texture a pass of Qt
    Quick 3D draws into, and the buffer it keeps depth and stencil in. Each
    is None where there is none.

    'QSSGFrameData.getRenderResult' gives one, good for the call the frame
    data is good for. C++ copies one whole, so every C++ object behind a
    cute one is Python's own.

    What exists
    -----------

    The attributes 'texture' and 'buffer'. It can be made from Python, in 2
    ways; see '__init__'. One a program fills gives back the very objects it
    was handed, and a texture Qt lent is good for its call there too.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGFrameData::Result'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_frame_result_drop'

    #  Fallback Variables

    #  Private Variables
    #  The frame data Qt gave this for; None for one a program made.
    __frame_data__ = None

    #  Public Variables
    texture = Field()
    buffer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def _giveInside(
        self, name: str, wanted: type, address: Optional[int]) -> Any:
      """Gives the cute object of an address held here: the very one a
      program put there, or one that ends with the call of the frame
      data."""
      handed = self.__handed_in__ or {}
      if address is None or name in handed:
        return handed.get(name, None)
      return wanted._cuteInside(address, self.__frame_data__)

    @texture.GET
    def _getTexture(self) -> Optional[QRhiTexture]:
      """Reads Qt's data member 'QRhiTexture
      *QSSGFrameData::Result::texture'."""
      from ..QtGui import QRhiTexture
      #  reads the data member QRhiTexture *QSSGFrameData::Result::texture
      return self._giveInside('texture', QRhiTexture, self.uglySide.call(
          'ritual_cute_frame_result_texture'))

    @buffer.GET
    def _getBuffer(self) -> Optional[QRhiRenderBuffer]:
      """Reads Qt's data member 'QRhiRenderBuffer
      *QSSGFrameData::Result::buffer'."""
      from ..QtGui import QRhiRenderBuffer
      #  reads the data member QRhiRenderBuffer
      #      *QSSGFrameData::Result::buffer
      return self._giveInside(
          'buffer', QRhiRenderBuffer, self.uglySide.call(
              'ritual_cute_frame_result_buffer'))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def _handIn(self, name: str, ritualName: str, value: Any) -> None:
      """Has Qt keep the address of the texture or the buffer a program puts
      here, and holds the cute object in the place of the one before. Python
      removes neither: the program says when one it had made goes."""
      self.uglySide.call(ritualName, self._lentAddressOf(value))
      self._noteHanded(**{name: value})

    @texture.SET
    def _setTexture(self, value: Optional[QRhiTexture]) -> None:
      """Writes Qt's data member 'QRhiTexture
      *QSSGFrameData::Result::texture'. Anything but a QRhiTexture or None is
      refused with 'TypeException'."""
      from ..QtGui import QRhiTexture
      if value is not None and not isinstance(value, QRhiTexture):
        raise TypeException('texture', value, QRhiTexture, type(None))
      #  writes the data member QRhiTexture *QSSGFrameData::Result::texture
      self._handIn('texture', 'ritual_cute_frame_result_set_texture', value)

    @buffer.SET
    def _setBuffer(self, value: Optional[QRhiRenderBuffer]) -> None:
      """Writes Qt's data member 'QRhiRenderBuffer
      *QSSGFrameData::Result::buffer'. Anything but a QRhiRenderBuffer or
      None is refused with 'TypeException'."""
      from ..QtGui import QRhiRenderBuffer
      if value is not None and not isinstance(value, QRhiRenderBuffer):
        raise TypeException('buffer', value, QRhiRenderBuffer, type(None))
      #  writes the data member QRhiRenderBuffer
      #      *QSSGFrameData::Result::buffer
      self._handIn('buffer', 'ritual_cute_frame_result_set_buffer', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QSSGFrameData.Result:
      """Gives a new Result made by C++'s copy constructor, good for as long
      as this one is."""
      return QSSGFrameData.Result(self)

    def __deepcopy__(self, memo: dict) -> QSSGFrameData.Result:
      """As '__copy__': the texture and the buffer are named by their
      addresses, and copied by nobody."""
      return self.__copy__()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """Makes a Result of no texture and no buffer at the first use, as
      C++'s 'Result()'."""
      #  QSSGFrameData::Result::Result()
      self._noteCreation(QSSGFrameData.Result, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_cute_frame_result_make'))

    @overload(THIS)
    def __init__(self, other: QSSGFrameData.Result) -> None:
      """Makes a Result naming the texture and the buffer another one names
      now, good for as long as that one is."""
      #  QSSGFrameData::Result::Result(const Result &other)
      self._noteCreation(QSSGFrameData.Result, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_cute_frame_result_copy',
          self._valueOf(other)))
      self._getUglySide()
      self.__handed_in__ = other.__handed_in__
      if other.__frame_data__ is not None:
        other.__frame_data__._noteResult(self)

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
  __qt_class__ = 'QSSGFrameData'

  #  A program may use a QSSGFrameData and may not make one: Qt declares its
  #  constructors private. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  Qt's 'QSSGFrameData::NodeMask', the type mask of every node.
  NodeMask = QSSGRenderGraphObject.BaseType.Node

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _callHere(self, ritualName: str, *args: Any) -> Any:
    """Runs a ritual with the C++ object, where Qt is in the call it was
    handed for; see 'dataAddress'."""
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender', ritualName, dataAddress(self), *args)

  def _noteResult(self, result: Result) -> None:
    """Notes a Result that ends with the call this is handed for."""
    result.__frame_data__ = self
    if self.__members_read__ is not None:
      self.__members_read__.append(weakref.ref(result))

  @overload(RenderResult)
  def getRenderResult(self, id: RenderResult) -> Result:
    """
    Calls Qt's 'Result QSSGFrameData::getRenderResult(RenderResult id)
    const': a texture Qt Quick 3D draws the scene into beside the picture
    itself, once 'scheduleRenderResults' has asked for it.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getRenderResult

    Returns
    -------

    Result
      The texture and its buffer, good for this call. Both are None where Qt
      draws no such texture in this frame.

    Raises
    ------

    ValueError
      'id' joins several results, or none Qt names.
    """
    if id.name is None:
      infoSpec = """QSSGFrameData.getRenderResult gives one result at a
      time, and was asked for %s."""
      raise ValueError(' '.join((infoSpec % id).split()))
    #  Result QSSGFrameData::getRenderResult(RenderResult id) const
    out = QSSGFrameData.Result._cuteOwning(self._callHere(
        'ritual_cute_frame_data_get_render_result', id.value))
    self._noteResult(out)
    return out

  @overload(QSSGResourceId, AttachmentSelector)
  def getRenderResult(
      self,
      userPassId: QSSGResourceId,
      attachment: AttachmentSelector,
  ) -> Result:
    """
    Calls Qt's 'Result QSSGFrameData::getRenderResult(QSSGResourceId
    userPassId, AttachmentSelector attachment) const': a texture a
    'RenderPass' of the program draws into.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getRenderResult

    Parameters
    ----------

    userPassId : QSSGResourceId
      The id of the pass, from 'QQuick3DExtensionHelpers.getResourceId'.

    attachment : AttachmentSelector
      Which of the textures of the pass.

    Returns
    -------

    Result
      The texture and its buffer, good for this call. Both are None where the
      pass has drawn none.

    Raises
    ------

    ValueError
      No 'RenderPass' in the scene has the id, or 'attachment' has no name
      in Qt.
    """
    if attachment.value not in (0, 1, 2, 3):
      infoSpec = """Qt names 4 attachments, from 0 to 3, and none is %d."""
      raise ValueError(infoSpec % attachment.value)
    #  Result QSSGFrameData::getRenderResult(QSSGResourceId userPassId,
    #      AttachmentSelector attachment) const
    number = self._passNumber('getRenderResult', userPassId)
    out = QSSGFrameData.Result._cuteOwning(self._callHere(
        'ritual_cute_frame_data_get_pass_result', number, attachment.value))
    self._noteResult(out)
    return out

  @staticmethod
  def _passNumber(name: str, userPassId: QSSGResourceId) -> int:
    """Gives the number of the id of a pass, once it is known to be there.
    Qt reads the object of the id 'Invalid' too, so that one is refused, and
    so is that of another resource, for which Qt answers nothing."""
    if not userPassId.value:
      infoSpec = """QSSGFrameData.%s takes the id of a 'RenderPass', and
      'QSSGResourceId.Invalid' stands for none."""
      raise ValueError(' '.join((infoSpec % name).split()))
    number = sceneNumber('QSSGFrameData.%s' % name, userPassId, RESOURCE)
    found = Rituals.callFrom(PART, 'ritual_cute_render_id_type', number)
    if found != QSSGRenderGraphObject.Type.RenderPass.value:
      infoSpec = """QSSGFrameData.%s takes the id of a 'RenderPass', and the
      QSSGResourceId it was handed is that of another resource."""
      raise ValueError(' '.join((infoSpec % name).split()))
    return number

  @overload(QSSGResourceId)
  def getAttachmentCount(self, userPassId: QSSGResourceId) -> int:
    """
    Calls Qt's 'qsizetype QSSGFrameData::getAttachmentCount(QSSGResourceId
    userPassId) const': how many textures a 'RenderPass' of the program draws
    into. 0 for a pass that has drawn nothing yet, where C++ reads through
    nothing.

    Raises
    ------

    ValueError
      No 'RenderPass' in the scene has the id.
    """
    #  qsizetype QSSGFrameData::getAttachmentCount(QSSGResourceId
    #      userPassId) const
    number = self._passNumber('getAttachmentCount', userPassId)
    return self._callHere(
        'ritual_cute_frame_data_get_attachment_count', number)

  def getPipelineState(self) -> QSSGRhiGraphicsPipelineState:
    """
    Calls Qt's 'QSSGRhiGraphicsPipelineState
    QSSGFrameData::getPipelineState() const': how Qt Quick 3D draws this
    frame, with the viewport of the scene.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getPipelineState

    Returns
    -------

    QSSGRhiGraphicsPipelineState
      A copy, which Python owns. A change of it changes nothing of Qt's.
    """
    #  QSSGRhiGraphicsPipelineState QSSGFrameData::getPipelineState() const
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteOwning(self._callHere(
        'ritual_cute_frame_data_get_pipeline_state'))

  def activeCamera(self) -> QSSGCameraId:
    """
    Calls Qt's 'QSSGCameraId QSSGFrameData::activeCamera() const': the camera
    the scene is drawn with, or 'QSSGCameraId.Invalid' where it has none.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#activeCamera
    """
    #  QSSGCameraId QSSGFrameData::activeCamera() const
    return QSSGCameraId(self._callHere(
        'ritual_cute_frame_data_active_camera'))

  def contextInterface(self) -> Optional[QSSGRenderContextInterface]:
    """
    Calls Qt's 'QSSGRenderContextInterface *QSSGFrameData::contextInterface()
    const': the way to the QRhi and the command buffer, by its
    'rhiContext()'.

    Returns
    -------

    Optional[QSSGRenderContextInterface]
      The context, good for this call.
    """
    #  QSSGRenderContextInterface *QSSGFrameData::contextInterface() const
    address = self._callHere('ritual_cute_frame_data_context_interface')
    if address is None:
      return None
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteInside(address, self)

  @staticmethod
  def _maskNumber(typeMask: Any) -> int:
    """Gives the number of a mask of types: of a member of
    'QSSGRenderGraphObject.BaseType', of a join of members, or as it is."""
    return typeMask if isinstance(typeMask, int) else typeMask.value

  @overload(int)
  @overload(int, QSSGRenderGraphObject.BaseType)
  @overload(int, CuteJoin)
  @overload(int, int)
  def getLayerNodes(
      self,
      layerMask: int,
      typeMask: Union[QSSGRenderGraphObject.BaseType, CuteJoin, int] = (
          QSSGRenderGraphObject.BaseType.Node),
  ) -> QList[QSSGNodeId]:
    """
    Calls Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32
    layerMask, TypeMask typeMask) const': the nodes of the scene.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getLayerNodes

    Parameters
    ----------

    layerMask : int
      The layers, each a bit, of which a node has to be in one; see 'layers'
      of 'Node' in QML. 1 is the layer every node is in at first.

    typeMask : Union[QSSGRenderGraphObject.BaseType, CuteJoin, int]
      What a node has to be, all of it: 'BaseType.Camera', or
      'BaseType.Renderable | BaseType.Node'. May be left out, as in Qt: it is
      then 'BaseType.Node', every node.

    Returns
    -------

    QList[QSSGNodeId]
      The ids, in a list Python owns.
    """
    #  QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32 layerMask,
    #      TypeMask typeMask) const
    return QList[QSSGNodeId]._cuteOwning(self._callHere(
        'ritual_cute_frame_data_get_layer_nodes',
        layerMask, self._maskNumber(typeMask)))

  @overload(QSSGCameraId)
  @overload(QSSGCameraId, QSSGRenderGraphObject.BaseType)
  @overload(QSSGCameraId, CuteJoin)
  @overload(QSSGCameraId, int)
  def getLayerNodes(
      self,
      cameraId: QSSGCameraId,
      typeMask: Union[QSSGRenderGraphObject.BaseType, CuteJoin, int] = (
          QSSGRenderGraphObject.BaseType.Node),
  ) -> QList[QSSGNodeId]:
    """
    Calls Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId
    cameraId, TypeMask typeMask) const': the nodes a camera sees by its
    layers. None for 'QSSGCameraId.Invalid'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getLayerNodes

    Raises
    ------

    ValueError
      No camera in the scene has the id.
    """
    #  QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId cameraId,
    #      TypeMask typeMask) const
    number = sceneNumber('QSSGFrameData.getLayerNodes', cameraId, CAMERA)
    return QList[QSSGNodeId]._cuteOwning(self._callHere(
        'ritual_cute_frame_data_get_camera_nodes',
        number, self._maskNumber(typeMask)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(RenderResults)
  def scheduleRenderResults(self, results: RenderResults) -> None:
    """
    Calls Qt's 'void QSSGFrameData::scheduleRenderResults(RenderResults
    results) const': asks for textures Qt Quick 3D is to draw in this frame,
    as the depth of the scene. Qt takes it in 'prepareData' alone, and warns
    elsewhere.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#scheduleRenderResults
    """
    #  void QSSGFrameData::scheduleRenderResults(RenderResults results)
    #      const
    self._callHere(
        'ritual_cute_frame_data_schedule_render_results',
        self._namedNumber('results', results))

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
