"""
Qt3DRender::QRenderSettingsData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendersettings_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderSettingsData to be private: it declares the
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
from . import Qt3DRender


class QRenderSettingsData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QRenderSettingsData: a plain Python
  object standing in front of one C++ Qt3DRender::QRenderSettingsData.

  C++ hands a Qt3DRender::QRenderSettingsData around as a copy, so every C++
  Qt3DRender::QRenderSettingsData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QRenderSettingsData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderSettingsData that Python can read are attributes, 6 in
  all: 'activeFrameGraphId', 'renderPolicy', 'pickMethod', 'pickResultMode',
  'faceOrientationPickingMode', 'pickWorldSpaceTolerance'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QRenderSettingsData::~QRenderSettingsData()': the
    destructor: Python removes its C++ Qt3DRender::QRenderSettingsData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderSettingsData is created at the first use, not
    by 'Qt3DRender::QRenderSettingsData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QRenderSettingsData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QRenderSettingsData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderSettingsData'

  #  Qt's '~Qt3DRender::QRenderSettingsData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QRenderSettingsData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender19QRenderSettingsDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderSettingsData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  activeFrameGraphId = Field()
  renderPolicy = Field()
  pickMethod = Field()
  pickResultMode = Field()
  faceOrientationPickingMode = Field()
  pickWorldSpaceTolerance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeFrameGraphId.GET
  def _getActiveFrameGraphId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QRenderSettingsData::activeFrameGraphId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderSettingsData. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QRenderSettingsData::activeFrameGraphId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender19QRenderSettingsData18activeFrameGraphId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @renderPolicy.GET
  def _getRenderPolicy(self) -> Qt3DRender.QRenderSettings.RenderPolicy:
    """
    Reads Qt's data member 'Qt3DRender::QRenderSettings::RenderPolicy
    Qt3DRender::QRenderSettingsData::renderPolicy'.
    """
    #  reads the data member QRenderSettings::RenderPolicy
    #      Qt3DRender::QRenderSettingsData::renderPolicy
    return Qt3DRender.QRenderSettings.RenderPolicy(self.uglySide.call(
        'ritual_get_10Qt3DRender19QRenderSettingsData12renderPolicy',
    ))

  @pickMethod.GET
  def _getPickMethod(self) -> Qt3DRender.QPickingSettings.PickMethod:
    """
    Reads Qt's data member 'Qt3DRender::QPickingSettings::PickMethod
    Qt3DRender::QRenderSettingsData::pickMethod'.
    """
    #  reads the data member QPickingSettings::PickMethod
    #      Qt3DRender::QRenderSettingsData::pickMethod
    return Qt3DRender.QPickingSettings.PickMethod(self.uglySide.call(
        'ritual_get_10Qt3DRender19QRenderSettingsData10pickMethod',
    ))

  @pickResultMode.GET
  def _getPickResultMode(self) -> Qt3DRender.QPickingSettings.PickResultMode:
    """
    Reads Qt's data member 'Qt3DRender::QPickingSettings::PickResultMode
    Qt3DRender::QRenderSettingsData::pickResultMode'.
    """
    #  reads the data member QPickingSettings::PickResultMode
    #      Qt3DRender::QRenderSettingsData::pickResultMode
    return Qt3DRender.QPickingSettings.PickResultMode(self.uglySide.call(
        'ritual_get_10Qt3DRender19QRenderSettingsData14pickResultMode',
    ))

  @faceOrientationPickingMode.GET
  def _getFaceOrientationPickingMode(
      self,
  ) -> Qt3DRender.QPickingSettings.FaceOrientationPickingMode:
    """
    Reads Qt's data member
    'Qt3DRender::QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::QRenderSettingsData::faceOrientationPickingMode'.
    """
    #  reads the data member QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::QRenderSettingsData::faceOrientationPickingMode
    return Qt3DRender.QPickingSettings.FaceOrientationPickingMode(
        self.uglySide.call(
            'ritual_get_10Qt3DRender19QRenderSettingsData26faceOrientationP'
            'ickingMode',
        ))

  @pickWorldSpaceTolerance.GET
  def _getPickWorldSpaceTolerance(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QRenderSettingsData::pickWorldSpaceTolerance'.
    """
    #  reads the data member float
    #      Qt3DRender::QRenderSettingsData::pickWorldSpaceTolerance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QRenderSettingsData23pickWorldSpaceTolera'
        'nce',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeFrameGraphId.SET
  def _setActiveFrameGraphId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QRenderSettingsData::activeFrameGraphId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('activeFrameGraphId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QRenderSettingsData::activeFrameGraphId
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QRenderSettingsData18activeFrameGraphId',
        self._valueOf(value),
    )

  @renderPolicy.SET
  def _setRenderPolicy(
      self,
      value: Qt3DRender.QRenderSettings.RenderPolicy,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderSettings::RenderPolicy
    Qt3DRender::QRenderSettingsData::renderPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRenderSettings.RenderPolicy):
      raise TypeException(
          'renderPolicy', value, Qt3DRender.QRenderSettings.RenderPolicy)
    #  writes the data member QRenderSettings::RenderPolicy
    #      Qt3DRender::QRenderSettingsData::renderPolicy
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QRenderSettingsData12renderPolicy',
        value.value,
    )

  @pickMethod.SET
  def _setPickMethod(
      self,
      value: Qt3DRender.QPickingSettings.PickMethod,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickingSettings::PickMethod
    Qt3DRender::QRenderSettingsData::pickMethod'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.PickMethod):
      raise TypeException(
          'pickMethod', value, Qt3DRender.QPickingSettings.PickMethod)
    #  writes the data member QPickingSettings::PickMethod
    #      Qt3DRender::QRenderSettingsData::pickMethod
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QRenderSettingsData10pickMethod',
        value.value,
    )

  @pickResultMode.SET
  def _setPickResultMode(
      self,
      value: Qt3DRender.QPickingSettings.PickResultMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPickingSettings::PickResultMode
    Qt3DRender::QRenderSettingsData::pickResultMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.PickResultMode):
      raise TypeException(
          'pickResultMode', value, Qt3DRender.QPickingSettings.PickResultMode)
    #  writes the data member QPickingSettings::PickResultMode
    #      Qt3DRender::QRenderSettingsData::pickResultMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QRenderSettingsData14pickResultMode',
        value.value,
    )

  @faceOrientationPickingMode.SET
  def _setFaceOrientationPickingMode(
      self,
      value: Qt3DRender.QPickingSettings.FaceOrientationPickingMode,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QPickingSettings::FaceOrientationPickingMode
    Qt3DRender::QRenderSettingsData::faceOrientationPickingMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPickingSettings.FaceOrientationPickingMode):
      raise TypeException(
          'faceOrientationPickingMode', value, Qt3DRender.QPickingSettings.FaceOrientationPickingMode)
    #  writes the data member QPickingSettings::FaceOrientationPickingMode
    #      Qt3DRender::QRenderSettingsData::faceOrientationPickingMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QRenderSettingsData26faceOrientationPicki'
        'ngMode',
        value.value,
    )

  @pickWorldSpaceTolerance.SET
  def _setPickWorldSpaceTolerance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QRenderSettingsData::pickWorldSpaceTolerance'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pickWorldSpaceTolerance', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QRenderSettingsData::pickWorldSpaceTolerance
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QRenderSettingsData23pickWorldSpaceTolera'
        'nce',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRenderSettingsData:
    """
    Gives a new Qt3DRender::QRenderSettingsData made by Qt's copy
    constructor: a C++ Qt3DRender::QRenderSettingsData of its own, which
    Python owns, holding what this one holds.
    """
    return QRenderSettingsData(self)

  def __deepcopy__(self, memo: dict) -> QRenderSettingsData:
    """As '__copy__': C++ copies a Qt3DRender::QRenderSettingsData whole."""
    return QRenderSettingsData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderSettingsData::QRenderSettingsData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendersettingsdata.html
    """
    #  Qt3DRender::QRenderSettingsData::QRenderSettingsData()
    self._noteCreation(QRenderSettingsData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QRenderSettingsDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRenderSettingsData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderSettingsData::QRenderSettingsData(const
    Qt3DRender::QRenderSettingsData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendersettingsdata.html

    Parameters
    ----------

    other : QRenderSettingsData
      Passed on as a value: Qt reads the C++ Qt3DRender::QRenderSettingsData,
      which stays Python's own.
    """
    #  Qt3DRender::QRenderSettingsData::QRenderSettingsData(const
    #      Qt3DRender::QRenderSettingsData &other)
    self._noteCreation(QRenderSettingsData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QRenderSettingsDataC1ERKS0_',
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
