"""
Qt3DRender::Quick::QScene2DData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/qscene2d_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Quick::QScene2DData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QScene2DData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Quick::QScene2DData: a plain Python
  object standing in front of one C++ Qt3DRender::Quick::QScene2DData.

  C++ hands a Qt3DRender::Quick::QScene2DData around as a copy, so every C++
  Qt3DRender::Quick::QScene2DData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Quick::QScene2DData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Quick::QScene2DData that Python can read are attributes, 5 in
  all: 'renderPolicy', 'sharedObject', 'output', 'entityIds', 'mouseEnabled';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Quick::QScene2DData::~QScene2DData()': the destructor:
    Python removes its C++ Qt3DRender::Quick::QScene2DData by it, and has no
    other use for it.
  - Qt's 'writes the data member Scene2DSharedObjectPtr
    Qt3DRender::Quick::QScene2DData::sharedObject': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Quick::QScene2DData is created at the first use, not
    by 'Qt3DRender::Quick::QScene2DData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Quick::QScene2DData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Quick::QScene2DData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Quick::QScene2DData'

  #  Qt's '~Qt3DRender::Quick::QScene2DData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Quick::QScene2DData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender5Quick12QScene2DDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Quick::QScene2DData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  renderPolicy = Field()
  sharedObject = Field()
  output = Field()
  entityIds = Field()
  mouseEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPolicy.GET
  def _getRenderPolicy(self) -> Qt3DRender.Quick.QScene2D.RenderPolicy:
    """
    Reads Qt's data member 'Qt3DRender::Quick::QScene2D::RenderPolicy
    Qt3DRender::Quick::QScene2DData::renderPolicy'.
    """
    #  reads the data member QScene2D::RenderPolicy
    #      Qt3DRender::Quick::QScene2DData::renderPolicy
    return Qt3DRender.Quick.QScene2D.RenderPolicy(self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick12QScene2DData12renderPolicy',
    ))

  @sharedObject.GET
  def _getSharedObject(
      self,
  ) -> Optional[Qt3DRender.Quick.Scene2DSharedObject]:
    """
    Reads Qt's data member 'Qt3DRender::Quick::Scene2DSharedObjectPtr
    Qt3DRender::Quick::QScene2DData::sharedObject'.
    """
    #  reads the data member Scene2DSharedObjectPtr
    #      Qt3DRender::Quick::QScene2DData::sharedObject
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick12QScene2DData12sharedObject',
    )
    return Qt3DRender.Quick.Scene2DSharedObject._cuteShared(
        address,
        'Qt3DQuickScene2D',
        (
            'Qt3DRender_Quick_QScene2DData__qsp_Qt3DRender_Quick_Scene2DSh'
            'aredObject'))

  @output.GET
  def _getOutput(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Quick::QScene2DData::output' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Quick::QScene2DData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Quick::QScene2DData::output
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick12QScene2DData6output',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @entityIds.GET
  def _getEntityIds(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Quick::QScene2DData::entityIds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Quick::QScene2DData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Quick::QScene2DData::entityIds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick12QScene2DData9entityIds',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @mouseEnabled.GET
  def _getMouseEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::QScene2DData::mouseEnabled'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::QScene2DData::mouseEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick12QScene2DData12mouseEnabled',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderPolicy.SET
  def _setRenderPolicy(
      self,
      value: Qt3DRender.Quick.QScene2D.RenderPolicy,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Quick::QScene2D::RenderPolicy
    Qt3DRender::Quick::QScene2DData::renderPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Quick.QScene2D.RenderPolicy):
      raise TypeException(
          'renderPolicy', value, Qt3DRender.Quick.QScene2D.RenderPolicy)
    #  writes the data member QScene2D::RenderPolicy
    #      Qt3DRender::Quick::QScene2DData::renderPolicy
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick12QScene2DData12renderPolicy',
        value.value,
    )

  @output.SET
  def _setOutput(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Quick::QScene2DData::output'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('output', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Quick::QScene2DData::output
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick12QScene2DData6output',
        self._valueOf(value),
    )

  @entityIds.SET
  def _setEntityIds(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DRender::Quick::QScene2DData::entityIds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('entityIds', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DRender::Quick::QScene2DData::entityIds
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick12QScene2DData9entityIds',
        self._valueOf(value),
    )

  @mouseEnabled.SET
  def _setMouseEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::QScene2DData::mouseEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mouseEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::QScene2DData::mouseEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick12QScene2DData12mouseEnabled', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QScene2DData:
    """
    Gives a new Qt3DRender::Quick::QScene2DData made by Qt's copy
    constructor: a C++ Qt3DRender::Quick::QScene2DData of its own, which
    Python owns, holding what this one holds.
    """
    return QScene2DData(self)

  def __deepcopy__(self, memo: dict) -> QScene2DData:
    """As '__copy__': C++ copies a Qt3DRender::Quick::QScene2DData whole."""
    return QScene2DData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Quick::QScene2DData::QScene2DData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-qscene2ddata.html#QScene2DData
    """
    #  Qt3DRender::Quick::QScene2DData::QScene2DData()
    self._noteCreation(QScene2DData, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D', 'ritual_ZN10Qt3DRender5Quick12QScene2DDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScene2DData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Quick::QScene2DData::QScene2DData(const
    Qt3DRender::Quick::QScene2DData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-qscene2ddata.html#QScene2DData

    Parameters
    ----------

    other : QScene2DData
      Passed on as a value: Qt reads the C++ Qt3DRender::Quick::QScene2DData,
      which stays Python's own.
    """
    #  Qt3DRender::Quick::QScene2DData::QScene2DData(const
    #      Qt3DRender::Quick::QScene2DData &other)
    self._noteCreation(QScene2DData, lambda: Rituals.callFrom(
        'Qt3DQuickScene2D',
        'ritual_ZN10Qt3DRender5Quick12QScene2DDataC1ERKS1_',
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
