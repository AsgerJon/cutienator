"""
Qt3DRender::Render::RenderPass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderpass_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::RenderPass to be private: it declares the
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


class RenderPass(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::RenderPass: a plain Python object
  standing in front of one C++ Qt3DRender::Render::RenderPass.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::RenderPass is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderPass that has a ritual and
  that Python can call so far, 11 names in all: 'cleanup',
  'syncFromFrontEnd', 'shaderProgram', 'filterKeys', 'parameters',
  'renderStates', 'hasRenderStates', 'appendFilterKey', 'removeFilterKey',
  'addRenderState', 'removeRenderState'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::RenderPass that Python can read are attributes, 4 in
  all: 'm_shaderUuid', 'm_filterKeyList', 'm_parameterPack',
  'm_renderStates'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::RenderPass::~RenderPass()': the destructor:
    Python never removes a C++ Qt3DRender::Render::RenderPass.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderPass is created at the first use, not
    by 'Qt3DRender::Render::RenderPass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RenderPass.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderPass'

  #  A C++ Qt3DRender::Render::RenderPass Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_RenderPass'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderPass, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shaderUuid = Field()
  m_filterKeyList = Field()
  m_parameterPack = Field()
  m_renderStates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderUuid.GET
  def _getM_shaderUuid(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::RenderPass::m_shaderUuid' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RenderPass. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::RenderPass::m_shaderUuid
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10RenderPass12m_shaderUuid',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_filterKeyList.GET
  def _getM_filterKeyList(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::m_filterKeyList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RenderPass. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPass::m_filterKeyList
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10RenderPass15m_filterKeyList',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_parameterPack.GET
  def _getM_parameterPack(self) -> Qt3DRender.Render.ParameterPack:
    """
    Reads Qt's data member 'Qt3DRender::Render::ParameterPack
    Qt3DRender::Render::RenderPass::m_parameterPack' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RenderPass. It keeps this object alive while it is
    held.
    """
    #  reads the data member ParameterPack
    #      Qt3DRender::Render::RenderPass::m_parameterPack
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10RenderPass15m_parameterPack',
    )
    return Qt3DRender.Render.ParameterPack._cuteInside(address, self)

  @m_renderStates.GET
  def _getM_renderStates(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::m_renderStates' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RenderPass. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPass::m_renderStates
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render10RenderPass14m_renderStates',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  def shaderProgram(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DRender::Render::RenderPass::shaderProgram() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#shaderProgram

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::RenderPass::shaderProgram()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10RenderPass13shaderProgramEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def filterKeys(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::filterKeys() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#filterKeys

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DRender::Render::RenderPass::filterKeys()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10RenderPass10filterKeysEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def parameters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::parameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#parameters

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId> Qt3DRender::Render::RenderPass::parameters()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10RenderPass10parametersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def renderStates(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::renderStates() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#renderStates

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPass::renderStates() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10RenderPass12renderStatesEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def hasRenderStates(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::RenderPass::hasRenderStates()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#hasRenderStates
    """
    #  bool Qt3DRender::Render::RenderPass::hasRenderStates() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render10RenderPass15hasRenderStatesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderUuid.SET
  def _setM_shaderUuid(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::RenderPass::m_shaderUuid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_shaderUuid', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::RenderPass::m_shaderUuid
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10RenderPass12m_shaderUuid',
        self._valueOf(value),
    )

  @m_filterKeyList.SET
  def _setM_filterKeyList(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::m_filterKeyList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_filterKeyList', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPass::m_filterKeyList
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10RenderPass15m_filterKeyList',
        self._valueOf(value),
    )

  @m_parameterPack.SET
  def _setM_parameterPack(
      self,
      value: Qt3DRender.Render.ParameterPack,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ParameterPack
    Qt3DRender::Render::RenderPass::m_parameterPack'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.ParameterPack):
      raise TypeException(
          'm_parameterPack', value, Qt3DRender.Render.ParameterPack)
    #  writes the data member ParameterPack
    #      Qt3DRender::Render::RenderPass::m_parameterPack
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10RenderPass15m_parameterPack',
        self._valueOf(value),
    )

  @m_renderStates.SET
  def _setM_renderStates(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPass::m_renderStates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_renderStates', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPass::m_renderStates
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render10RenderPass14m_renderStates',
        self._valueOf(value),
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
    'Qt3DRender::Render::RenderPass::RenderPass()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#RenderPass
    """
    #  Qt3DRender::Render::RenderPass::RenderPass()
    self._noteCreation(RenderPass, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render10RenderPassC1Ev',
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
    Calls Qt's 'void Qt3DRender::Render::RenderPass::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#cleanup
    """
    #  void Qt3DRender::Render::RenderPass::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render10RenderPass7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::RenderPass::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RenderPass::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render10RenderPass16syncFromFrontEndEPKN8Qt3'
        'DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render10RenderPass16syncFromFrontEndEP'
          'KN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def appendFilterKey(self, filterKeyId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPass::appendFilterKey(Qt3DCore::QNodeId
    filterKeyId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#appendFilterKey

    Parameters
    ----------

    filterKeyId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderPass::appendFilterKey(Qt3DCore::QNodeId
    #      filterKeyId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10RenderPass15appendFilterKeyEN8Qt3DCo'
        're7QNodeIdE',
        self._valueOf(filterKeyId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeFilterKey(self, filterKeyId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPass::removeFilterKey(Qt3DCore::QNodeId
    filterKeyId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#removeFilterKey

    Parameters
    ----------

    filterKeyId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderPass::removeFilterKey(Qt3DCore::QNodeId
    #      filterKeyId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10RenderPass15removeFilterKeyEN8Qt3DCo'
        're7QNodeIdE',
        self._valueOf(filterKeyId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def addRenderState(self, renderStateId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPass::addRenderState(Qt3DCore::QNodeId
    renderStateId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html#addRenderState

    Parameters
    ----------

    renderStateId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderPass::addRenderState(Qt3DCore::QNodeId
    #      renderStateId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10RenderPass14addRenderStateEN8Qt3DCor'
        'e7QNodeIdE',
        self._valueOf(renderStateId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeRenderState(self, renderStateId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPass::removeRenderState(Qt3DCore::QNodeId
    renderStateId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpass.html

    Parameters
    ----------

    renderStateId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderPass::removeRenderState(Qt3DCore::
    #      QNodeId renderStateId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render10RenderPass17removeRenderStateEN8Qt3D'
        'Core7QNodeIdE',
        self._valueOf(renderStateId),
    )
