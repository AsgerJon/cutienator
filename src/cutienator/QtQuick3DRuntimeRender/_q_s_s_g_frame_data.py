"""
QSSGFrameData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGCameraId, QSSGResourceId

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGLayerRenderData, QSSGRenderContextInterface
  from . import QSSGRhiGraphicsPipelineState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGFrameData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGFrameData: a plain Python object standing in
  front of one C++ QSSGFrameData.

  C++ hands a QSSGFrameData around as a copy, so every C++ QSSGFrameData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGFrameData that has a ritual and that Python can
  call so far, 8 names in all: 'scheduleRenderResults', 'getRenderResult',
  'getAttachmentCount', 'getPipelineState', 'activeCamera',
  'contextInterface', 'clear', 'getCurrent'. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QSSGFrameData that Python
  can read are attributes, 1 in all: 'm_ctx'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32 layerMask,
    TypeMask typeMask) const': gives a list of the enum 'QSSGNodeId', which
    no class declares, so no class has the rituals of its list.
  - Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId cameraId,
    TypeMask typeMask) const': gives a list of the enum 'QSSGNodeId', which
    no class declares, so no class has the rituals of its list.
  - Qt's 'QSSGFrameData::~QSSGFrameData()': the destructor: Python removes
    its C++ QSSGFrameData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGFrameData is created at the first use, not by
    'QSSGFrameData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGFrameData back gives a copy the ritual made for
    Python, in a new cute QSSGFrameData.
  - Each name of Qt's QSSGFrameData that has no cute function yet,
    'getLayerNodes', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QSSGFrameData, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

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

  class RenderResult(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QSSGFrameData::RenderResult' of Qt, with the 5 names Qt
    gives in it. Qt names the type of its combinations
    'QSSGFrameData::RenderResults'. C++ keeps these names inside the enum, so
    the class that holds the enum does not have them.
    """

    AoTexture = 0x0
    DepthTexture = 0x1
    ScreenTexture = 0x2
    NormalTexture = 0x3
    MotionVectorTexture = 0x4

  RenderResults = RenderResult

  #  The classes Qt writes inside QSSGFrameData, each a class in here as in
  #  C++.

  class Result(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGFrameData::Result: a plain Python object
    standing in front of one C++ QSSGFrameData::Result.

    C++ hands a QSSGFrameData::Result around as a copy, so every C++
    QSSGFrameData::Result behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGFrameData::Result yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGFrameData::Result that Python can read are attributes, 2 in all:
    'texture', 'buffer'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGFrameData::Result::~Result()': the destructor: Python removes
      its C++ QSSGFrameData::Result by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGFrameData::Result is created at the first use, not by
      'QSSGFrameData::Result(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGFrameData::Result back gives a copy the ritual
      made for Python, in a new cute QSSGFrameData::Result.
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

    #  Qt's '~QSSGFrameData::Result()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGFrameData::Result behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGFrameData6ResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGFrameData::Result, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    texture = Field()
    buffer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.GET
    def _getTexture(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture * QSSGFrameData::Result::texture'.
      """
      #  reads the data member QRhiTexture * QSSGFrameData::Result::texture
      address = self.uglySide.call(
          'ritual_get_13QSSGFrameData6Result7texture',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @buffer.GET
    def _getBuffer(self) -> Optional[QRhiRenderBuffer]:
      """
      Reads Qt's data member 'QRhiRenderBuffer *
      QSSGFrameData::Result::buffer'.
      """
      #  reads the data member QRhiRenderBuffer *
      #      QSSGFrameData::Result::buffer
      address = self.uglySide.call(
          'ritual_get_13QSSGFrameData6Result6buffer',
      )
      from ..QtGui import QRhiRenderBuffer
      return QRhiRenderBuffer._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @texture.SET
    def _setTexture(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture * QSSGFrameData::Result::texture'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('texture', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture * QSSGFrameData::Result::texture
      self.uglySide.call(
          'ritual_set_13QSSGFrameData6Result7texture',
          self._addressOf(value),
      )

    @buffer.SET
    def _setBuffer(self, value: QRhiRenderBuffer) -> None:
      """
      Writes Qt's data member 'QRhiRenderBuffer *
      QSSGFrameData::Result::buffer'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from ..QtGui import QRhiRenderBuffer
      if not isinstance(value, (QRhiRenderBuffer, NoneType)):
        raise TypeException('buffer', value, QRhiRenderBuffer, NoneType)
      #  writes the data member QRhiRenderBuffer *
      #      QSSGFrameData::Result::buffer
      self.uglySide.call(
          'ritual_set_13QSSGFrameData6Result6buffer', self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Result:
      """
      Gives a new QSSGFrameData::Result made by Qt's copy constructor: a C++
      QSSGFrameData::Result of its own, which Python owns, holding what this
      one holds.
      """
      return QSSGFrameData.Result(self)

    def __deepcopy__(self, memo: dict) -> Result:
      """As '__copy__': C++ copies a QSSGFrameData::Result whole."""
      return QSSGFrameData.Result(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGFrameData::Result::Result()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgframedata-result.html#Result
      """
      #  QSSGFrameData::Result::Result()
      self._noteCreation(QSSGFrameData.Result, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGFrameData6ResultC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGFrameData.Result) -> None:
      """
      Notes what was given, for Qt's 'QSSGFrameData::Result::Result(const
      QSSGFrameData::Result &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qssgframedata-result.html#Result

      Parameters
      ----------

      other : QSSGFrameData.Result
        Passed on as a value: Qt reads the C++ QSSGFrameData::Result, which
        stays Python's own.
      """
      #  QSSGFrameData::Result::Result(const QSSGFrameData::Result &other)
      self._noteCreation(QSSGFrameData.Result, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN13QSSGFrameData6ResultC1ERKS0_',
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
  __qt_class__ = 'QSSGFrameData'

  #  Qt's '~QSSGFrameData()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGFrameData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGFrameDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGFrameData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_ctx = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ctx.GET
  def _getM_ctx(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'QSSGRenderContextInterface *
    QSSGFrameData::m_ctx'.
    """
    #  reads the data member QSSGRenderContextInterface *
    #      QSSGFrameData::m_ctx
    address = self.uglySide.call('ritual_get_13QSSGFrameData5m_ctx')
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  @overload(RenderResult)
  def getRenderResult(self, id: RenderResult) -> Result:
    """
    Calls Qt's 'Result QSSGFrameData::getRenderResult(RenderResult id)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#getRenderResult

    Parameters
    ----------

    id : RenderResult
      Passed on as its number.

    Returns
    -------

    Result
      A new cute QSSGFrameData::Result around the copy Qt gave back. Python
      owns it.
    """
    #  Result QSSGFrameData::getRenderResult(RenderResult id) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGFrameData15getRenderResultENS_12RenderResultE',
        id.value,
    )
    return QSSGFrameData.Result._cuteOwning(address)

  @overload(QSSGResourceId, AttachmentSelector)
  def getRenderResult(
      self,
      userPassId: QSSGResourceId,
      attachment: AttachmentSelector,
  ) -> Result:
    """
    Calls Qt's 'Result QSSGFrameData::getRenderResult(QSSGResourceId
    userPassId, AttachmentSelector attachment) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#getRenderResult

    Parameters
    ----------

    userPassId : QSSGResourceId
      Passed on as its number.

    attachment : AttachmentSelector
      Passed on as its number.

    Returns
    -------

    Result
      A new cute QSSGFrameData::Result around the copy Qt gave back. Python
      owns it.
    """
    #  Result QSSGFrameData::getRenderResult(QSSGResourceId userPassId,
    #      AttachmentSelector attachment) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGFrameData15getRenderResultE14QSSGResourceIdNS_18At'
        'tachmentSelectorE',
        userPassId.value, attachment.value,
    )
    return QSSGFrameData.Result._cuteOwning(address)

  @overload(QSSGResourceId)
  def getAttachmentCount(self, userPassId: QSSGResourceId) -> int:
    """
    Calls Qt's 'qsizetype QSSGFrameData::getAttachmentCount(QSSGResourceId
    userPassId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getAttachmentCount

    Parameters
    ----------

    userPassId : QSSGResourceId
      Passed on as its number.
    """
    #  qsizetype QSSGFrameData::getAttachmentCount(QSSGResourceId userPassId)
    #      const
    return self.uglySide.call(
        'ritual_ZNK13QSSGFrameData18getAttachmentCountE14QSSGResourceId',
        userPassId.value,
    )

  def getPipelineState(self) -> QSSGRhiGraphicsPipelineState:
    """
    Calls Qt's 'QSSGRhiGraphicsPipelineState
    QSSGFrameData::getPipelineState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#getPipelineState

    Returns
    -------

    QSSGRhiGraphicsPipelineState
      A new cute QSSGRhiGraphicsPipelineState around the copy Qt gave back.
      Python owns it.
    """
    #  QSSGRhiGraphicsPipelineState QSSGFrameData::getPipelineState() const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGFrameData16getPipelineStateEv',
    )
    from . import QSSGRhiGraphicsPipelineState
    return QSSGRhiGraphicsPipelineState._cuteOwning(address)

  def activeCamera(self) -> QSSGCameraId:
    """
    Calls Qt's 'QSSGCameraId QSSGFrameData::activeCamera() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#activeCamera

    Returns
    -------

    QSSGCameraId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QSSGCameraId(number)'
      gives.
    """
    #  QSSGCameraId QSSGFrameData::activeCamera() const
    return QSSGCameraId(self.uglySide.call(
        'ritual_ZNK13QSSGFrameData12activeCameraEv',
    ))

  def contextInterface(self) -> Optional[QSSGRenderContextInterface]:
    """
    Calls Qt's 'QSSGRenderContextInterface *QSSGFrameData::contextInterface()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#contextInterface

    Returns
    -------

    Optional[QSSGRenderContextInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderContextInterface *QSSGFrameData::contextInterface() const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGFrameData16contextInterfaceEv',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  def getCurrent(self) -> Optional[QSSGLayerRenderData]:
    """
    Calls Qt's 'QSSGLayerRenderData *QSSGFrameData::getCurrent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#getCurrent

    Returns
    -------

    Optional[QSSGLayerRenderData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGLayerRenderData *QSSGFrameData::getCurrent() const
    address = self.uglySide.call('ritual_ZNK13QSSGFrameData10getCurrentEv')
    from . import QSSGLayerRenderData
    return QSSGLayerRenderData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_ctx.SET
  def _setM_ctx(self, value: QSSGRenderContextInterface) -> None:
    """
    Writes Qt's data member 'QSSGRenderContextInterface *
    QSSGFrameData::m_ctx'. Anything but what the member holds is refused with
    'TypeException'.
    """
    from . import QSSGRenderContextInterface
    if not isinstance(value, (QSSGRenderContextInterface, NoneType)):
      raise TypeException(
          'm_ctx', value, QSSGRenderContextInterface, NoneType)
    #  writes the data member QSSGRenderContextInterface *
    #      QSSGFrameData::m_ctx
    self.uglySide.call(
        'ritual_set_13QSSGFrameData5m_ctx', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGFrameData:
    """
    Gives a new QSSGFrameData made by Qt's copy constructor: a C++
    QSSGFrameData of its own, which Python owns, holding what this one holds.
    """
    return QSSGFrameData(self)

  def __deepcopy__(self, memo: dict) -> QSSGFrameData:
    """As '__copy__': C++ copies a QSSGFrameData whole."""
    return QSSGFrameData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGFrameData::QSSGFrameData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#QSSGFrameData
    """
    #  QSSGFrameData::QSSGFrameData()
    self._noteCreation(QSSGFrameData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGFrameDataC1Ev',
    ))

  @overload(QSSGRenderContextInterface)
  @overload(NoneType)
  def __init__(self, ctx: Optional[QSSGRenderContextInterface]) -> None:
    """
    Notes what was given, for Qt's
    'QSSGFrameData::QSSGFrameData(QSSGRenderContextInterface *ctx)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#QSSGFrameData

    Parameters
    ----------

    ctx : Optional[QSSGRenderContextInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSSGFrameData::QSSGFrameData(QSSGRenderContextInterface *ctx)
    self._noteCreation(QSSGFrameData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGFrameDataC1EP26QSSGRenderContextInterface',
        self._addressOf(ctx),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGFrameData) -> None:
    """
    Notes what was given, for Qt's 'QSSGFrameData::QSSGFrameData(const
    QSSGFrameData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#QSSGFrameData

    Parameters
    ----------

    other : QSSGFrameData
      Passed on as a value: Qt reads the C++ QSSGFrameData, which stays
      Python's own.
    """
    #  QSSGFrameData::QSSGFrameData(const QSSGFrameData &other)
    self._noteCreation(QSSGFrameData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGFrameDataC1ERKS_',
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

  @overload(RenderResults)
  def scheduleRenderResults(self, results: RenderResults) -> None:
    """
    Calls Qt's 'void QSSGFrameData::scheduleRenderResults(RenderResults
    results) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#scheduleRenderResults

    Parameters
    ----------

    results : RenderResults
      Passed on as its number.
    """
    #  void QSSGFrameData::scheduleRenderResults(RenderResults results) const
    self.uglySide.call(
        'ritual_ZNK13QSSGFrameData21scheduleRenderResultsE6QFlagsINS_12Rend'
        'erResultEE',
        results.value,
    )

  @overload(QSSGResourceId)
  def scheduleRenderResults(self, userPassId: QSSGResourceId) -> None:
    """
    Calls Qt's 'void QSSGFrameData::scheduleRenderResults(QSSGResourceId
    userPassId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgframedata.html#scheduleRenderResults

    Parameters
    ----------

    userPassId : QSSGResourceId
      Passed on as its number.
    """
    #  void QSSGFrameData::scheduleRenderResults(QSSGResourceId userPassId)
    #      const
    self.uglySide.call(
        'ritual_ZNK13QSSGFrameData21scheduleRenderResultsE14QSSGResourceId',
        userPassId.value,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QSSGFrameData::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#clear
    """
    #  void QSSGFrameData::clear()
    self.uglySide.call('ritual_ZN13QSSGFrameData5clearEv')

  @staticmethod
  def getLayerNodes(*__, **_) -> Never:
    """
    - Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32 layerMask,
      TypeMask typeMask) const': gives a list of the enum 'QSSGNodeId', which
      no class declares, so no class has the rituals of its list.
    - Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId
      cameraId, TypeMask typeMask) const': gives a list of the enum
      'QSSGNodeId', which no class declares, so no class has the rituals of
      its list.
    """
    raise NotImplementedError(
        "'QSSGFrameData.getLayerNodes' has no cute function yet. Qt's "
        "'QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32 layerMask, "
        "TypeMask typeMask) const': gives a list of the enum 'QSSGNodeId', "
        "which no class declares, so no class has the rituals of its list. "
        "Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId "
        "cameraId, TypeMask typeMask) const': gives a list of the enum "
        "'QSSGNodeId', which no class declares, so no class has the rituals "
        "of its list.")
