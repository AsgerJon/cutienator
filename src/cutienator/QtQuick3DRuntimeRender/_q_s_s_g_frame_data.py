"""
QSSGFrameData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h,
#  Qt 6.12.0. Changes made here are lost, save '_createNodeIdList',
#  '_cuteLayerMask', '_cuteTypeMask', '_cuteNeedsContext',
#  'getLayerNodes', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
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
  from typing import Any, Never, Optional, Union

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
  call so far, 9 names in all: 'scheduleRenderResults', 'getRenderResult',
  'getAttachmentCount', 'getPipelineState', 'activeCamera',
  'contextInterface', 'getLayerNodes', 'clear', 'getCurrent'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGFrameData that Python can read are attributes, 1 in all: 'm_ctx'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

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
  - Qt's 'getLayerNodes' is written by hand: it gives a cute
    'QList[QSSGNodeId]', Qt's 'QSSGNodeIdList', whose rituals are written by
    hand in QtQuick3DUtils, since Qt declares the enum 'QSSGNodeId' in no
    class; see '_createNodeIdList'. Its 'TypeMask' takes a member of
    'QSSGRenderGraphObject.BaseType', a join of such members, or a whole
    number, as C++ does.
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
  def _createNodeIdList() -> type:
    """
    Completes and gives the class of Qt's 'QList<QSSGNodeId>', Qt's
    'QSSGNodeIdList', which 'QList[QSSGNodeId]' gives, on the rituals
    written by hand on 2026-12-07 in 'q_list_of_ids.cpp' of QtQuick3DUtils.
    Qt declares the enum 'QSSGNodeId' in no class, so no class file
    completes this list as the class files complete the lists of their own
    enums. Called at the end of this file, by 'getLayerNodes' and by
    'QSSGRenderHelpers.createRenderables'; completing it again changes
    nothing.
    """
    from ..QtCore import QList
    from ..QtQuick3DUtils import QSSGNodeId
    return QList.createSpecialization(
        QSSGNodeId, 'enum',
        make='ritual_cute_node_id_list_make',
        add='ritual_cute_node_id_list_add',
        size='ritual_cute_node_id_list_size',
        at='ritual_cute_node_id_list_at',
        drop='ritual_cute_node_id_list_drop',
    )

  @staticmethod
  def _cuteLayerMask(layerMask: int) -> int:
    """
    Gives the number Qt's 'quint32 layerMask' takes: a whole number in
    the 32 bits of a 'quint32'. Written by hand for 'getLayerNodes'.

    Raises
    ------

    TypeException
      'layerMask' is a 'bool', which is no mask of layers.

    OverflowError
      The number is below 0 or does not fit in 32 bits.
    """
    if isinstance(layerMask, bool):
      raise TypeException('layerMask', layerMask, int)
    if not 0 <= layerMask <= 0xFFFFFFFF:
      infoSpec = """Qt keeps a 'layerMask' in the 32 bits of a 'quint32',
      which do not hold the number %d."""
      raise OverflowError(' '.join((infoSpec % layerMask).split()))
    return layerMask

  @staticmethod
  def _cuteTypeMask(typeMask: Any) -> int:
    """
    Gives the number Qt's 'TypeMask' takes, 'QSSGRenderGraphObject::TypeT',
    the 32 bits that the members of 'QSSGRenderGraphObject::BaseType' are
    bits of: the number of a member of 'QSSGRenderGraphObject.BaseType', of
    a join of members, as 'BaseType.Node | BaseType.Light', or a whole
    number, as C++ takes each. Written by hand for 'getLayerNodes'.

    Raises
    ------

    TypeException
      'typeMask' is none of these, as a member of
      'QSSGRenderGraphObject.Type', which C++ does not take for a
      'TypeMask' either, or a 'bool'.

    OverflowError
      The number is below 0 or does not fit in 32 bits.
    """
    from ..cute import CuteJoin
    from . import QSSGRenderGraphObject
    baseType = QSSGRenderGraphObject.BaseType
    if isinstance(typeMask, (baseType, CuteJoin)):
      number = typeMask.value
    elif isinstance(typeMask, int) and not isinstance(typeMask, bool):
      number = typeMask
    else:
      raise TypeException('typeMask', typeMask, baseType, CuteJoin, int)
    if not 0 <= number <= 0xFFFFFFFF:
      infoSpec = """Qt keeps a 'TypeMask' in the 32 bits of a 'quint32',
      which do not hold the number %d."""
      raise OverflowError(' '.join((infoSpec % number).split()))
    return number

  def _cuteNeedsContext(self, taker: str) -> None:
    """
    Refuses, for the function of Qt named 'taker', a QSSGFrameData with no
    context or a context with no renderer. Qt's 'setModelMaterials' and
    'createRenderables' read 'frameData.contextInterface()->renderer()'
    with no check, so C++ would read through nothing and end the program.
    Written by hand on 2026-12-07 for 'QSSGModelHelpers.setModelMaterials'
    and 'QSSGRenderHelpers.createRenderables'.

    Raises
    ------

    ValueError
      This QSSGFrameData has no context, as 'QSSGFrameData()' has none, or
      its context has no renderer.
    """
    context = self.contextInterface()
    if context is not None and context.renderer() is not None:
      return
    infoSpec = """Qt's '%s' reads the renderer of the context of its
    QSSGFrameData, and this QSSGFrameData has none: give one Qt gave, as
    in 'QSSGRenderExtension.prepareData', or one made of a
    QSSGRenderContextInterface."""
    raise ValueError(' '.join((infoSpec % taker).split()))

  @overload(int)
  @overload(int, object)
  def getLayerNodes(
      self,
      layerMask: int,
      typeMask: Union[int, QSSGRenderGraphObject.BaseType, CuteJoin] = 4096,
  ) -> QList[QSSGNodeId]:
    """
    Calls Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32
    layerMask, TypeMask typeMask) const': the nodes of the current layer
    in the layers of 'layerMask' whose type has a bit of 'typeMask'.
    Written by hand: the list Qt gives has rituals written by hand; see
    '_createNodeIdList'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#getLayerNodes

    Parameters
    ----------

    layerMask : int
      The layers, a bit for each, passed on as a 'quint32'.

    typeMask : Union[int, QSSGRenderGraphObject.BaseType, CuteJoin]
      The types, as 'QSSGRenderGraphObject.BaseType.Renderable', a join of
      such members, or a whole number; passed on as its number. May be
      left out, as in Qt: it is then Qt's 'NodeMask',
      'QSSGRenderGraphObject.BaseType.Node', 0x1000.

    Returns
    -------

    QList[QSSGNodeId]
      A new cute list around the copy Qt gave back. Python owns it. Each
      element is the member of 'QSSGNodeId' of the number Qt gave: an id
      Qt gives no name is a member without a name. Empty where this
      QSSGFrameData has no context or the context no current layer.

    Raises
    ------

    TypeException
      'layerMask' is a 'bool', or 'typeMask' is no mask of types; see
      '_cuteTypeMask'.

    OverflowError
      A mask does not fit in the 32 bits of a 'quint32'.
    """
    specialization = QSSGFrameData._createNodeIdList()
    #  QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32 layerMask,
    #      TypeMask typeMask) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGFrameData13getLayerNodesEjj',
        QSSGFrameData._cuteLayerMask(layerMask),
        QSSGFrameData._cuteTypeMask(typeMask),
    )
    return specialization._cuteOwning(address)

  @overload(QSSGCameraId)
  @overload(QSSGCameraId, object)
  def getLayerNodes(
      self,
      cameraId: QSSGCameraId,
      typeMask: Union[int, QSSGRenderGraphObject.BaseType, CuteJoin] = 4096,
  ) -> QList[QSSGNodeId]:
    """
    Calls Qt's 'QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId
    cameraId, TypeMask typeMask) const': the nodes of the current layer in
    the layers the camera sees, whose type has a bit of 'typeMask'.
    Written by hand: the list Qt gives has rituals written by hand; see
    '_createNodeIdList'.

    Qt's own words: https://doc.qt.io/qt-6/qssgframedata.html#getLayerNodes

    Parameters
    ----------

    cameraId : QSSGCameraId
      Passed on as its number. Qt reads the camera at it, so it is an id
      Qt gave, as 'activeCamera()' gives, or 'QSSGCameraId.Invalid'.

    typeMask : Union[int, QSSGRenderGraphObject.BaseType, CuteJoin]
      The types, as for the other form; passed on as its number. May be
      left out, as in Qt: it is then Qt's 'NodeMask',
      'QSSGRenderGraphObject.BaseType.Node', 0x1000.

    Returns
    -------

    QList[QSSGNodeId]
      A new cute list around the copy Qt gave back. Python owns it. Empty
      for 'QSSGCameraId.Invalid' and for a camera that sees no layer.

    Raises
    ------

    TypeException
      'typeMask' is no mask of types; see '_cuteTypeMask'.

    OverflowError
      The id has a number the 64 bits of Qt's enum do not hold, or the mask
      does not fit in 32 bits.
    """
    if not 0 <= cameraId.value <= 0xFFFFFFFFFFFFFFFF:
      infoSpec = """Qt keeps a 'QSSGCameraId' in 64 bits, which do not hold
      the number %d."""
      raise OverflowError(' '.join((infoSpec % cameraId.value).split()))
    specialization = QSSGFrameData._createNodeIdList()
    #  QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId cameraId,
    #      TypeMask typeMask) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGFrameData13getLayerNodesE12QSSGCameraIdj',
        cameraId.value, QSSGFrameData._cuteTypeMask(typeMask),
    )
    return specialization._cuteOwning(address)


#  Qt's 'QList<QSSGNodeId>', its 'QSSGNodeIdList', which 'QList[QSSGNodeId]'
#  gives, completed here, beside the function giving it (by hand,
#  2026-12-07).
QSSGFrameData._createNodeIdList()
