"""
Qt3DRender::Render::RenderSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/rendersettings_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::RenderSettings to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RenderSettings(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::RenderSettings: a plain Python
  object standing in front of one C++ Qt3DRender::Render::RenderSettings.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::RenderSettings is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderSettings that has a ritual
  and that Python can call so far, 9 names in all: 'syncFromFrontEnd',
  'activeFrameGraphID', 'renderPolicy', 'pickMethod', 'pickResultMode',
  'faceOrientationPickingMode', 'pickWorldSpaceTolerance', 'capabilities',
  'setActiveFrameGraphId'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::Render::RenderSettings
  that Python can read are attributes, 7 in all: 'm_renderPolicy',
  'm_pickMethod', 'm_pickResultMode', 'm_faceOrientationPickingMode',
  'm_pickWorldSpaceTolerance', 'm_activeFrameGraph', 'm_capabilities'; see
  the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderSettings is created at the first use,
    not by 'Qt3DRender::Render::RenderSettings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RenderSettings.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderSettings'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderSettings, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderPolicy = Field()
  m_pickMethod = Field()
  m_pickResultMode = Field()
  m_faceOrientationPickingMode = Field()
  m_pickWorldSpaceTolerance = Field()
  m_activeFrameGraph = Field()
  m_capabilities = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderPolicy.GET
  def _getM_renderPolicy(self) -> Qt3DRender.QRenderSettings.RenderPolicy:
    """
    Reads Qt's data member 'Qt3DRender::QRenderSettings::RenderPolicy
    Qt3DRender::Render::RenderSettings::m_renderPolicy'.
    """
    #  reads the data member QRenderSettings::RenderPolicy
    #      Qt3DRender::Render::RenderSettings::m_renderPolicy
    return Qt3DRender.QRenderSettings.RenderPolicy(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14RenderSettings14m_renderPolicy',
    ))

  @m_pickMethod.GET
  def _getM_pickMethod(self) -> Qt3DRender.QPickingSettings.PickMethod:
    """
    Reads Qt's data member 'Qt3DRender::QPickingSettings::PickMethod
    Qt3DRender::Render::RenderSettings::m_pickMethod'.
    """
    #  reads the data member QPickingSettings::PickMethod
    #      Qt3DRender::Render::RenderSettings::m_pickMethod
    return Qt3DRender.QPickingSettings.PickMethod(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14RenderSettings12m_pickMethod',
    ))

  @m_pickResultMode.GET
  def _getM_pickResultMode(
      self,
  ) -> Qt3DRender.QPickingSettings.PickResultMode:
    """
    Reads Qt's data member 'Qt3DRender::QPickingSettings::PickResultMode
    Qt3DRender::Render::RenderSettings::m_pickResultMode'.
    """
    #  reads the data member QPickingSettings::PickResultMode
    #      Qt3DRender::Render::RenderSettings::m_pickResultMode
    return Qt3DRender.QPickingSettings.PickResultMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14RenderSettings16m_pickResultMode',
    ))

  @m_faceOrientationPickingMode.GET
  def _getM_faceOrientationPickingMode(
      self,
  ) -> Qt3DRender.QPickingSettings.FaceOrientationPickingMode:
    """
    Reads Qt's data member
    'Qt3DRender::QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::Render::RenderSettings::m_faceOrientationPickingMode'.
    """
    #  reads the data member QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::Render::RenderSettings::m_faceOrientationPickingMode
    return Qt3DRender.QPickingSettings.FaceOrientationPickingMode(
        self.uglySide.call(
            'ritual_get_10Qt3DRender6Render14RenderSettings28m_faceOrientat'
            'ionPickingMode',
        ))

  @m_pickWorldSpaceTolerance.GET
  def _getM_pickWorldSpaceTolerance(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::RenderSettings::m_pickWorldSpaceTolerance'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::RenderSettings::m_pickWorldSpaceTolerance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14RenderSettings25m_pickWorldSpaceTo'
        'lerance',
    )

  @m_activeFrameGraph.GET
  def _getM_activeFrameGraph(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::RenderSettings::m_activeFrameGraph' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::RenderSettings. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::RenderSettings::m_activeFrameGraph
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14RenderSettings18m_activeFrameGraph',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_capabilities.GET
  def _getM_capabilities(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::Render::RenderSettings::m_capabilities'.
    """
    #  reads the data member QString
    #      Qt3DRender::Render::RenderSettings::m_capabilities
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render14RenderSettings14m_capabilities',
    )

  def activeFrameGraphID(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::RenderSettings::activeFrameGraphID() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DRender::Render::RenderSettings::activeFrameGraphID() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14RenderSettings18activeFrameGraphIDE'
        'v',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def renderPolicy(self) -> Qt3DRender.QRenderSettings.RenderPolicy:
    """
    Calls Qt's 'QRenderSettings::RenderPolicy
    Qt3DRender::Render::RenderSettings::renderPolicy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html#renderPolicy

    Returns
    -------

    Qt3DRender.QRenderSettings.RenderPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QRenderSettings.RenderPolicy(number)' gives.
    """
    #  QRenderSettings::RenderPolicy
    #      Qt3DRender::Render::RenderSettings::renderPolicy() const
    return Qt3DRender.QRenderSettings.RenderPolicy(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14RenderSettings12renderPolicyEv',
    ))

  def pickMethod(self) -> Qt3DRender.QPickingSettings.PickMethod:
    """
    Calls Qt's 'QPickingSettings::PickMethod
    Qt3DRender::Render::RenderSettings::pickMethod() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html#pickMethod

    Returns
    -------

    Qt3DRender.QPickingSettings.PickMethod
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QPickingSettings.PickMethod(number)' gives.
    """
    #  QPickingSettings::PickMethod
    #      Qt3DRender::Render::RenderSettings::pickMethod() const
    return Qt3DRender.QPickingSettings.PickMethod(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14RenderSettings10pickMethodEv',
    ))

  def pickResultMode(self) -> Qt3DRender.QPickingSettings.PickResultMode:
    """
    Calls Qt's 'QPickingSettings::PickResultMode
    Qt3DRender::Render::RenderSettings::pickResultMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html

    Returns
    -------

    Qt3DRender.QPickingSettings.PickResultMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QPickingSettings.PickResultMode(number)' gives.
    """
    #  QPickingSettings::PickResultMode
    #      Qt3DRender::Render::RenderSettings::pickResultMode() const
    return Qt3DRender.QPickingSettings.PickResultMode(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14RenderSettings14pickResultModeEv',
    ))

  def faceOrientationPickingMode(
      self,
  ) -> Qt3DRender.QPickingSettings.FaceOrientationPickingMode:
    """
    Calls Qt's 'QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::Render::RenderSettings::faceOrientationPickingMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html

    Returns
    -------

    Qt3DRender.QPickingSettings.FaceOrientationPickingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QPickingSettings.FaceOrientationPickingMode(number)' gives.
    """
    #  QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::Render::RenderSettings::faceOrientationPickingMode()
    #      const
    return Qt3DRender.QPickingSettings.FaceOrientationPickingMode(
        self.uglySide.call(
            'ritual_ZNK10Qt3DRender6Render14RenderSettings26faceOrientation'
            'PickingModeEv',
        ))

  def pickWorldSpaceTolerance(self) -> float:
    """
    Calls Qt's 'float
    Qt3DRender::Render::RenderSettings::pickWorldSpaceTolerance() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html
    """
    #  float Qt3DRender::Render::RenderSettings::pickWorldSpaceTolerance()
    #      const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14RenderSettings23pickWorldSpaceToler'
        'anceEv',
    )

  def capabilities(self) -> str:
    """
    Calls Qt's 'QString Qt3DRender::Render::RenderSettings::capabilities()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html#capabilities

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DRender::Render::RenderSettings::capabilities() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render14RenderSettings12capabilitiesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderPolicy.SET
  def _setM_renderPolicy(
      self,
      value: Qt3DRender.QRenderSettings.RenderPolicy,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderSettings::RenderPolicy
    Qt3DRender::Render::RenderSettings::m_renderPolicy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderSettings.RenderPolicy):
      raise TypeException(
          'm_renderPolicy', value, Qt3DRender.QRenderSettings.RenderPolicy)
    #  writes the data member QRenderSettings::RenderPolicy
    #      Qt3DRender::Render::RenderSettings::m_renderPolicy
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings14m_renderPolicy',
        value.value,
    )

  @m_pickMethod.SET
  def _setM_pickMethod(
      self,
      value: Qt3DRender.QPickingSettings.PickMethod,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickingSettings::PickMethod
    Qt3DRender::Render::RenderSettings::m_pickMethod'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.PickMethod):
      raise TypeException(
          'm_pickMethod', value, Qt3DRender.QPickingSettings.PickMethod)
    #  writes the data member QPickingSettings::PickMethod
    #      Qt3DRender::Render::RenderSettings::m_pickMethod
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings12m_pickMethod',
        value.value,
    )

  @m_pickResultMode.SET
  def _setM_pickResultMode(
      self,
      value: Qt3DRender.QPickingSettings.PickResultMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickingSettings::PickResultMode
    Qt3DRender::Render::RenderSettings::m_pickResultMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.PickResultMode):
      raise TypeException(
          'm_pickResultMode', value, Qt3DRender.QPickingSettings.PickResultMode)
    #  writes the data member QPickingSettings::PickResultMode
    #      Qt3DRender::Render::RenderSettings::m_pickResultMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings16m_pickResultMode',
        value.value,
    )

  @m_faceOrientationPickingMode.SET
  def _setM_faceOrientationPickingMode(
      self,
      value: Qt3DRender.QPickingSettings.FaceOrientationPickingMode,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::Render::RenderSettings::m_faceOrientationPickingMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.FaceOrientationPickingMode):
      raise TypeException(
          'm_faceOrientationPickingMode', value, Qt3DRender.QPickingSettings.FaceOrientationPickingMode)
    #  writes the data member QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::Render::RenderSettings::m_faceOrientationPickingMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings28m_faceOrientationP'
        'ickingMode',
        value.value,
    )

  @m_pickWorldSpaceTolerance.SET
  def _setM_pickWorldSpaceTolerance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::RenderSettings::m_pickWorldSpaceTolerance'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_pickWorldSpaceTolerance', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::RenderSettings::m_pickWorldSpaceTolerance
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings25m_pickWorldSpaceTo'
        'lerance',
        value,
    )

  @m_activeFrameGraph.SET
  def _setM_activeFrameGraph(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::RenderSettings::m_activeFrameGraph'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_activeFrameGraph', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::RenderSettings::m_activeFrameGraph
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings18m_activeFrameGraph',
        self._valueOf(value),
    )

  @m_capabilities.SET
  def _setM_capabilities(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::Render::RenderSettings::m_capabilities'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_capabilities', value, str)
    #  writes the data member QString
    #      Qt3DRender::Render::RenderSettings::m_capabilities
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render14RenderSettings14m_capabilities',
        value,
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setActiveFrameGraphId(
      self,
      frameGraphNodeId: Qt3DCore.QNodeId,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderSettings::setActiveFrameGraphId(Qt3DCore::
    QNodeId frameGraphNodeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html

    Parameters
    ----------

    frameGraphNodeId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderSettings::setActiveFrameGraphId(
    #      Qt3DCore::QNodeId frameGraphNodeId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render14RenderSettings21setActiveFrameGraphI'
        'dEN8Qt3DCore7QNodeIdE',
        self._valueOf(frameGraphNodeId),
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
    Notes what was given, for Qt's
    'Qt3DRender::Render::RenderSettings::RenderSettings()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html
    """
    #  Qt3DRender::Render::RenderSettings::RenderSettings()
    self._noteCreation(RenderSettings, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render14RenderSettingsC1Ev',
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

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderSettings::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-rendersettings.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RenderSettings::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render14RenderSettings16syncFromFrontEndEPKN'
        '8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render14RenderSettings16syncFromFrontE'
          'ndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
