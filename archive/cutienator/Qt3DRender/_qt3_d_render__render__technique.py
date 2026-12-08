"""
Qt3DRender::Render::Technique binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/technique_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::Technique to be private: it declares the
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
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Technique(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Technique: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Technique.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Technique is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Technique that has a ritual and
  that Python can call so far, 15 names in all: 'cleanup',
  'syncFromFrontEnd', 'parameters', 'appendRenderPass', 'removeRenderPass',
  'appendFilterKey', 'removeFilterKey', 'filterKeys', 'renderPasses',
  'graphicsApiFilter', 'isCompatibleWithRenderer',
  'setCompatibleWithRenderer', 'isCompatibleWithFilters', 'setNodeManager',
  'nodeManager'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DRender::Render::Technique that Python can read are
  attributes, 6 in all: 'm_graphicsApiFilterData', 'm_parameterPack',
  'm_filterKeyList', 'm_renderPasses', 'm_isCompatibleWithRenderer',
  'm_nodeManager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::Technique::~Technique()': the destructor:
    Python never removes a C++ Qt3DRender::Render::Technique.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Technique is created at the first use, not by
    'Qt3DRender::Render::Technique(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Technique.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Technique'

  #  A C++ Qt3DRender::Render::Technique Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_Technique'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Technique, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_graphicsApiFilterData = Field()
  m_parameterPack = Field()
  m_filterKeyList = Field()
  m_renderPasses = Field()
  m_isCompatibleWithRenderer = Field()
  m_nodeManager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graphicsApiFilterData.GET
  def _getM_graphicsApiFilterData(self) -> Qt3DRender.GraphicsApiFilterData:
    """
    Reads Qt's data member 'Qt3DRender::GraphicsApiFilterData
    Qt3DRender::Render::Technique::m_graphicsApiFilterData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::Technique. It keeps this object alive while it
    is held.
    """
    #  reads the data member GraphicsApiFilterData
    #      Qt3DRender::Render::Technique::m_graphicsApiFilterData
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Technique23m_graphicsApiFilterData',
    )
    return Qt3DRender.GraphicsApiFilterData._cuteInside(address, self)

  @m_parameterPack.GET
  def _getM_parameterPack(self) -> Qt3DRender.Render.ParameterPack:
    """
    Reads Qt's data member 'Qt3DRender::Render::ParameterPack
    Qt3DRender::Render::Technique::m_parameterPack' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Technique. It keeps this object alive while it is
    held.
    """
    #  reads the data member ParameterPack
    #      Qt3DRender::Render::Technique::m_parameterPack
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Technique15m_parameterPack',
    )
    return Qt3DRender.Render.ParameterPack._cuteInside(address, self)

  @m_filterKeyList.GET
  def _getM_filterKeyList(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::m_filterKeyList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Technique. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Technique::m_filterKeyList
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Technique15m_filterKeyList',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_renderPasses.GET
  def _getM_renderPasses(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::m_renderPasses' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Technique. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Technique::m_renderPasses
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Technique14m_renderPasses',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_isCompatibleWithRenderer.GET
  def _getM_isCompatibleWithRenderer(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Technique::m_isCompatibleWithRenderer'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Technique::m_isCompatibleWithRenderer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Technique26m_isCompatibleWithRender'
        'er',
    )

  @m_nodeManager.GET
  def _getM_nodeManager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::Technique::m_nodeManager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::Technique::m_nodeManager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Technique13m_nodeManager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  def parameters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::parameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#parameters

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DRender::Render::Technique::parameters()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Technique10parametersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def filterKeys(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::filterKeys() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#filterKeys

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DRender::Render::Technique::filterKeys()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Technique10filterKeysEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def renderPasses(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::renderPasses() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#renderPasses

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DRender::Render::Technique::renderPasses()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Technique12renderPassesEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def graphicsApiFilter(self) -> Optional[Qt3DRender.GraphicsApiFilterData]:
    """
    Calls Qt's 'const GraphicsApiFilterData
    *Qt3DRender::Render::Technique::graphicsApiFilter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#graphicsApiFilter

    Returns
    -------

    Optional[Qt3DRender.GraphicsApiFilterData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const GraphicsApiFilterData
    #      *Qt3DRender::Render::Technique::graphicsApiFilter() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Technique17graphicsApiFilterEv',
    )
    return Qt3DRender.GraphicsApiFilterData._cuteAt(address)

  def isCompatibleWithRenderer(self) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::Technique::isCompatibleWithRenderer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html
    """
    #  bool Qt3DRender::Render::Technique::isCompatibleWithRenderer() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Technique24isCompatibleWithRendererE'
        'v',
    )

  def nodeManager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Calls Qt's 'NodeManagers *Qt3DRender::Render::Technique::nodeManager()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#nodeManager

    Returns
    -------

    Optional[Qt3DRender.Render.NodeManagers]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  NodeManagers *Qt3DRender::Render::Technique::nodeManager() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Technique11nodeManagerEv',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_graphicsApiFilterData.SET
  def _setM_graphicsApiFilterData(
      self,
      value: Qt3DRender.GraphicsApiFilterData,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::GraphicsApiFilterData
    Qt3DRender::Render::Technique::m_graphicsApiFilterData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.GraphicsApiFilterData):
      raise TypeException(
          'm_graphicsApiFilterData', value, Qt3DRender.GraphicsApiFilterData)
    #  writes the data member GraphicsApiFilterData
    #      Qt3DRender::Render::Technique::m_graphicsApiFilterData
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Technique23m_graphicsApiFilterData',
        self._valueOf(value),
    )

  @m_parameterPack.SET
  def _setM_parameterPack(
      self,
      value: Qt3DRender.Render.ParameterPack,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ParameterPack
    Qt3DRender::Render::Technique::m_parameterPack'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.ParameterPack):
      raise TypeException(
          'm_parameterPack', value, Qt3DRender.Render.ParameterPack)
    #  writes the data member ParameterPack
    #      Qt3DRender::Render::Technique::m_parameterPack
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Technique15m_parameterPack',
        self._valueOf(value),
    )

  @m_filterKeyList.SET
  def _setM_filterKeyList(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::m_filterKeyList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_filterKeyList', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Technique::m_filterKeyList
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Technique15m_filterKeyList',
        self._valueOf(value),
    )

  @m_renderPasses.SET
  def _setM_renderPasses(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::Technique::m_renderPasses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_renderPasses', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::Technique::m_renderPasses
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Technique14m_renderPasses',
        self._valueOf(value),
    )

  @m_isCompatibleWithRenderer.SET
  def _setM_isCompatibleWithRenderer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Technique::m_isCompatibleWithRenderer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isCompatibleWithRenderer', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Technique::m_isCompatibleWithRenderer
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Technique26m_isCompatibleWithRender'
        'er',
        value,
    )

  @m_nodeManager.SET
  def _setM_nodeManager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::Technique::m_nodeManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_nodeManager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::Technique::m_nodeManager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Technique13m_nodeManager',
        self._addressOf(value),
    )

  @overload(bool)
  def setCompatibleWithRenderer(self, compatible: bool) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Technique::setCompatibleWithRenderer(bool
    compatible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html

    Parameters
    ----------

    compatible : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Technique::setCompatibleWithRenderer(bool
    #      compatible)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique25setCompatibleWithRendererE'
        'b',
        compatible,
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setNodeManager(
      self,
      nodeManager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Technique::setNodeManager(NodeManagers
    *nodeManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#setNodeManager

    Parameters
    ----------

    nodeManager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::Technique::setNodeManager(NodeManagers
    #      *nodeManager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique14setNodeManagerEPNS0_12Node'
        'ManagersE',
        self._addressOf(nodeManager),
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
    'Qt3DRender::Render::Technique::Technique()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#Technique
    """
    #  Qt3DRender::Render::Technique::Technique()
    self._noteCreation(Technique, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9TechniqueC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Technique::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#cleanup
    """
    #  void Qt3DRender::Render::Technique::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render9Technique7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Technique::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Technique::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render9Technique16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render9Technique16syncFromFrontEndEPKN'
          '8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def appendRenderPass(self, renderPassId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Technique::appendRenderPass(Qt3DCore::QNodeId
    renderPassId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#appendRenderPass

    Parameters
    ----------

    renderPassId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Technique::appendRenderPass(Qt3DCore::QNodeId
    #      renderPassId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique16appendRenderPassEN8Qt3DCor'
        'e7QNodeIdE',
        self._valueOf(renderPassId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeRenderPass(self, renderPassId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Technique::removeRenderPass(Qt3DCore::QNodeId
    renderPassId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#removeRenderPass

    Parameters
    ----------

    renderPassId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Technique::removeRenderPass(Qt3DCore::QNodeId
    #      renderPassId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique16removeRenderPassEN8Qt3DCor'
        'e7QNodeIdE',
        self._valueOf(renderPassId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def appendFilterKey(self, criterionId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Technique::appendFilterKey(Qt3DCore::QNodeId
    criterionId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#appendFilterKey

    Parameters
    ----------

    criterionId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Technique::appendFilterKey(Qt3DCore::QNodeId
    #      criterionId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique15appendFilterKeyEN8Qt3DCore'
        '7QNodeIdE',
        self._valueOf(criterionId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeFilterKey(self, criterionId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::Technique::removeFilterKey(Qt3DCore::QNodeId
    criterionId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html#removeFilterKey

    Parameters
    ----------

    criterionId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::Technique::removeFilterKey(Qt3DCore::QNodeId
    #      criterionId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique15removeFilterKeyEN8Qt3DCore'
        '7QNodeIdE',
        self._valueOf(criterionId),
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def isCompatibleWithFilters(
      self,
      filterKeyIds: QList[Qt3DCore.QNodeId],
  ) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::Render::Technique::isCompatibleWithFilters(const
    Qt3DCore::QNodeIdVector &filterKeyIds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-technique.html

    Parameters
    ----------

    filterKeyIds : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool Qt3DRender::Render::Technique::isCompatibleWithFilters(const
    #      Qt3DCore::QNodeIdVector &filterKeyIds)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Technique23isCompatibleWithFiltersERK'
        '5QListIN8Qt3DCore7QNodeIdEE',
        self._valueOf(filterKeyIds),
    )
