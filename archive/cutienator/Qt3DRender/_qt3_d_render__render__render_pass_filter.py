"""
Qt3DRender::Render::RenderPassFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderpassfilternode_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::RenderPassFilter to be private: it declares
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


class RenderPassFilter(Qt3DRender.Render.FrameGraphNode):
  """
  The cute side of Qt's Qt3DRender::Render::RenderPassFilter: a plain Python
  object standing in front of one C++ Qt3DRender::Render::RenderPassFilter.

  It is built on the cute 'Qt3DRender::Render::FrameGraphNode', as Qt's
  Qt3DRender::Render::RenderPassFilter is built on Qt's
  Qt3DRender::Render::FrameGraphNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::RenderPassFilter that has a
  ritual and that Python can call so far, 5 names in all: 'filters',
  'parameters', 'appendFilter', 'removeFilter', 'syncFromFrontEnd'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::RenderPassFilter that Python can read are attributes, 2
  in all: 'm_filters', 'm_parameterPack'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::RenderPassFilter is created at the first use,
    not by 'Qt3DRender::Render::RenderPassFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::RenderPassFilter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::RenderPassFilter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::RenderPassFilter, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_filters = Field()
  m_parameterPack = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filters.GET
  def _getM_filters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPassFilter::m_filters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::RenderPassFilter. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPassFilter::m_filters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16RenderPassFilter9m_filters',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_parameterPack.GET
  def _getM_parameterPack(self) -> Qt3DRender.Render.ParameterPack:
    """
    Reads Qt's data member 'Qt3DRender::Render::ParameterPack
    Qt3DRender::Render::RenderPassFilter::m_parameterPack' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::Render::RenderPassFilter. It keeps this object alive
    while it is held.
    """
    #  reads the data member ParameterPack
    #      Qt3DRender::Render::RenderPassFilter::m_parameterPack
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render16RenderPassFilter15m_parameterPack',
    )
    return Qt3DRender.Render.ParameterPack._cuteInside(address, self)

  def filters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPassFilter::filters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassfilter.html#filters

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPassFilter::filters() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16RenderPassFilter7filtersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  def parameters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Calls Qt's 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPassFilter::parameters() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassfilter.html#parameters

    Returns
    -------

    QList[Qt3DCore.QNodeId]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPassFilter::parameters() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render16RenderPassFilter10parametersEv',
    )
    return QList[Qt3DCore.QNodeId]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filters.SET
  def _setM_filters(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Render::RenderPassFilter::m_filters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_filters', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Render::RenderPassFilter::m_filters
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16RenderPassFilter9m_filters',
        self._valueOf(value),
    )

  @m_parameterPack.SET
  def _setM_parameterPack(
      self,
      value: Qt3DRender.Render.ParameterPack,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::ParameterPack
    Qt3DRender::Render::RenderPassFilter::m_parameterPack'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Render.ParameterPack):
      raise TypeException(
          'm_parameterPack', value, Qt3DRender.Render.ParameterPack)
    #  writes the data member ParameterPack
    #      Qt3DRender::Render::RenderPassFilter::m_parameterPack
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render16RenderPassFilter15m_parameterPack',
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
    'Qt3DRender::Render::RenderPassFilter::RenderPassFilter()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassfilter.html
    """
    #  Qt3DRender::Render::RenderPassFilter::RenderPassFilter()
    self._noteCreation(RenderPassFilter, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render16RenderPassFilterC1Ev',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def appendFilter(self, criterionId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPassFilter::appendFilter(Qt3DCore::QNodeId
    criterionId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassfilter.html

    Parameters
    ----------

    criterionId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderPassFilter::appendFilter(Qt3DCore::
    #      QNodeId criterionId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16RenderPassFilter12appendFilterEN8Qt3'
        'DCore7QNodeIdE',
        self._valueOf(criterionId),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def removeFilter(self, criterionId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPassFilter::removeFilter(Qt3DCore::QNodeId
    criterionId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassfilter.html

    Parameters
    ----------

    criterionId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DRender::Render::RenderPassFilter::removeFilter(Qt3DCore::
    #      QNodeId criterionId)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render16RenderPassFilter12removeFilterEN8Qt3'
        'DCore7QNodeIdE',
        self._valueOf(criterionId),
    )

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::RenderPassFilter::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-renderpassfilter.html

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::RenderPassFilter::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render16RenderPassFilter16syncFromFrontEndEP'
        'KN8Qt3DCore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render16RenderPassFilter16syncFromFron'
          'tEndEPKN8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)
