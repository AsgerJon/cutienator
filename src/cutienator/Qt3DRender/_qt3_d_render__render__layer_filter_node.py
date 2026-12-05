"""
Qt3DRender::Render::LayerFilterNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/layerfilternode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::LayerFilterNode to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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


class LayerFilterNode(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::LayerFilterNode: a plain Python
  object standing in front of one C++ Qt3DRender::Render::LayerFilterNode.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::LayerFilterNode is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::LayerFilterNode that has a
  ritual and that Python can call so far, 4 names in all: 'syncFromFrontEnd',
  'layerIds', 'setLayerIds', 'filterMode'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::LayerFilterNode that Python can read are attributes, 2
  in all: 'm_layerIds', 'm_filterMode'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::LayerFilterNode is created at the first use,
    not by 'Qt3DRender::Render::LayerFilterNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::LayerFilterNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::LayerFilterNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::LayerFilterNode, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_layerIds = Field()
  m_filterMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layerIds.GET
  def _getM_layerIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::LayerFilterNode::m_layerIds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::LayerFilterNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::LayerFilterNode::m_layerIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15LayerFilterNode10m_layerIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_filterMode.GET
  def _getM_filterMode(self) -> Qt3DRender.QLayerFilter.FilterMode:
    """
    Reads Qt's data member 'Qt3DRender::QLayerFilter::FilterMode
    Qt3DRender::Render::LayerFilterNode::m_filterMode'.
    """
    #  reads the data member QLayerFilter::FilterMode
    #      Qt3DRender::Render::LayerFilterNode::m_filterMode
    return Qt3DRender.QLayerFilter.FilterMode(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render15LayerFilterNode12m_filterMode',
    ))

  def layerIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::LayerFilterNode::layerIds() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-layerfilternode.html#layerIds

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::LayerFilterNode::layerIds() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15LayerFilterNode8layerIdsEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def filterMode(self) -> Qt3DRender.QLayerFilter.FilterMode:
    """
    Calls Qt's 'QLayerFilter::FilterMode
    Qt3DRender::Render::LayerFilterNode::filterMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-layerfilternode.html#filterMode

    Returns
    -------

    Qt3DRender.QLayerFilter.FilterMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DRender.QLayerFilter.FilterMode(number)' gives.
    """
    #  QLayerFilter::FilterMode
    #      Qt3DRender::Render::LayerFilterNode::filterMode() const
    return Qt3DRender.QLayerFilter.FilterMode(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render15LayerFilterNode10filterModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layerIds.SET
  def _setM_layerIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::LayerFilterNode::m_layerIds'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_layerIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::LayerFilterNode::m_layerIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15LayerFilterNode10m_layerIds',
        self._valueOf(value),
    )

  @m_filterMode.SET
  def _setM_filterMode(
      self,
      value: Qt3DRender.QLayerFilter.FilterMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLayerFilter::FilterMode
    Qt3DRender::Render::LayerFilterNode::m_filterMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLayerFilter.FilterMode):
      raise TypeException(
          'm_filterMode', value, Qt3DRender.QLayerFilter.FilterMode)
    #  writes the data member QLayerFilter::FilterMode
    #      Qt3DRender::Render::LayerFilterNode::m_filterMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render15LayerFilterNode12m_filterMode',
        value.value,
    )

  @overload(QList[WAIT['Qt3DCore.QNodeId']])
  def setLayerIds(self, list: QList[Qt3DCore.QNodeId]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::LayerFilterNode::setLayerIds(const
    Qt3DCore::QNodeIdVector &list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-layerfilternode.html#setLayerIds

    Parameters
    ----------

    list : QList[Qt3DCore.QNodeId]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Render::LayerFilterNode::setLayerIds(const
    #      Qt3DCore::QNodeIdVector &list)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render15LayerFilterNode11setLayerIdsERK5QLis'
        'tIN8Qt3DCore7QNodeIdEE',
        self._valueOf(list),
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
    'Qt3DRender::Render::LayerFilterNode::LayerFilterNode()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-layerfilternode.html
    """
    #  Qt3DRender::Render::LayerFilterNode::LayerFilterNode()
    self._noteCreation(LayerFilterNode, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render15LayerFilterNodeC1Ev',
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
    Qt3DRender::Render::LayerFilterNode::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-layerfilternode.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::LayerFilterNode::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render15LayerFilterNode16syncFromFrontEndEPK'
        'N8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render15LayerFilterNode16syncFromFront'
          'EndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
