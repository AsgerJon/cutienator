"""
Qt3DRender::Render::PickingUtils::PickConfiguration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::PickingUtils::PickConfiguration to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PickConfiguration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::PickingUtils::PickConfiguration:
  a plain Python object standing in front of one C++
  Qt3DRender::Render::PickingUtils::PickConfiguration.

  C++ hands a Qt3DRender::Render::PickingUtils::PickConfiguration around as a
  copy, so every C++ Qt3DRender::Render::PickingUtils::PickConfiguration
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::Render::PickingUtils::PickConfiguration
  yet. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DRender::Render::PickingUtils::PickConfiguration that
  Python can read are attributes, 7 in all: 'trianglePickingRequested',
  'edgePickingRequested', 'pointPickingRequested',
  'primitivePickingRequested', 'frontFaceRequested', 'backFaceRequested',
  'pickWorldSpaceTolerance'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::Render::PickingUtils::PickConfiguration::~PickConfiguration(
    )': the destructor: Python removes its C++
    Qt3DRender::Render::PickingUtils::PickConfiguration by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PickingUtils::PickConfiguration is created at
    the first use, not by
    'Qt3DRender::Render::PickingUtils::PickConfiguration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::PickingUtils::PickConfiguration
    back gives a copy the ritual made for Python, in a new cute
    Qt3DRender::Render::PickingUtils::PickConfiguration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::PickConfiguration'

  #  Qt's '~Qt3DRender::Render::PickingUtils::PickConfiguration()'. Naming it
  #  makes this a value class: Python owns every C++
  #  Qt3DRender::Render::PickingUtils::PickConfiguration behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render12PickingUtils17PickConfigurationD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::PickingUtils::PickConfiguration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  trianglePickingRequested = Field()
  edgePickingRequested = Field()
  pointPickingRequested = Field()
  primitivePickingRequested = Field()
  frontFaceRequested = Field()
  backFaceRequested = Field()
  pickWorldSpaceTolerance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @trianglePickingRequested.GET
  def _getTrianglePickingRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::trianglePickingRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      trianglePickingRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration24t'
        'rianglePickingRequested',
    )

  @edgePickingRequested.GET
  def _getEdgePickingRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::edgePickingRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      edgePickingRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration20e'
        'dgePickingRequested',
    )

  @pointPickingRequested.GET
  def _getPointPickingRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::pointPickingRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      pointPickingRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration21p'
        'ointPickingRequested',
    )

  @primitivePickingRequested.GET
  def _getPrimitivePickingRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::primitivePickingRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      primitivePickingRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration25p'
        'rimitivePickingRequested',
    )

  @frontFaceRequested.GET
  def _getFrontFaceRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::frontFaceRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      frontFaceRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration18f'
        'rontFaceRequested',
    )

  @backFaceRequested.GET
  def _getBackFaceRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::backFaceRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      backFaceRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration17b'
        'ackFaceRequested',
    )

  @pickWorldSpaceTolerance.GET
  def _getPickWorldSpaceTolerance(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::Render::PickingUtils::PickConfiguration::pickWorldSpaceTolerance'.
    """
    #  reads the data member float
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      pickWorldSpaceTolerance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils17PickConfiguration23p'
        'ickWorldSpaceTolerance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @trianglePickingRequested.SET
  def _setTrianglePickingRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::trianglePickingRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('trianglePickingRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      trianglePickingRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration24t'
        'rianglePickingRequested',
        value,
    )

  @edgePickingRequested.SET
  def _setEdgePickingRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::edgePickingRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('edgePickingRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      edgePickingRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration20e'
        'dgePickingRequested',
        value,
    )

  @pointPickingRequested.SET
  def _setPointPickingRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::pointPickingRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pointPickingRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      pointPickingRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration21p'
        'ointPickingRequested',
        value,
    )

  @primitivePickingRequested.SET
  def _setPrimitivePickingRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::primitivePickingRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('primitivePickingRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      primitivePickingRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration25p'
        'rimitivePickingRequested',
        value,
    )

  @frontFaceRequested.SET
  def _setFrontFaceRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::frontFaceRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frontFaceRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      frontFaceRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration18f'
        'rontFaceRequested',
        value,
    )

  @backFaceRequested.SET
  def _setBackFaceRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::PickingUtils::PickConfiguration::backFaceRequested'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backFaceRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      backFaceRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration17b'
        'ackFaceRequested',
        value,
    )

  @pickWorldSpaceTolerance.SET
  def _setPickWorldSpaceTolerance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::Render::PickingUtils::PickConfiguration::pickWorldSpaceTolerance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('pickWorldSpaceTolerance', value, int, float)
    #  writes the data member float
    #      Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      pickWorldSpaceTolerance
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils17PickConfiguration23p'
        'ickWorldSpaceTolerance',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PickConfiguration:
    """
    Gives a new Qt3DRender::Render::PickingUtils::PickConfiguration made by
    Qt's copy constructor: a C++
    Qt3DRender::Render::PickingUtils::PickConfiguration of its own, which
    Python owns, holding what this one holds.
    """
    return PickConfiguration(self)

  def __deepcopy__(self, memo: dict) -> PickConfiguration:
    """As '__copy__': C++ copies a Qt3DRender::Render::PickingUtils::PickConfiguration whole."""
    return PickConfiguration(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DRender.Render.FrameGraphNode'],
      WAIT['Qt3DRender.Render.RenderSettings'],
  )
  @overload(WAIT['Qt3DRender.Render.FrameGraphNode'], NoneType)
  @overload(NoneType, WAIT['Qt3DRender.Render.RenderSettings'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      frameGraphRoot: Optional[Qt3DRender.Render.FrameGraphNode],
      renderSettings: Optional[Qt3DRender.Render.RenderSettings],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::PickConfiguration::PickConfiguration(
    FrameGraphNode *frameGraphRoot, RenderSettings *renderSettings)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-pickconfiguration.html

    Parameters
    ----------

    frameGraphRoot : Optional[Qt3DRender.Render.FrameGraphNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderSettings : Optional[Qt3DRender.Render.RenderSettings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      PickConfiguration(FrameGraphNode *frameGraphRoot, RenderSettings
    #      *renderSettings)
    self._noteCreation(PickConfiguration, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12PickingUtils17PickConfigurationC1EPN'
        'S0_14FrameGraphNodeEPNS0_14RenderSettingsE',
        self._addressOf(frameGraphRoot), self._addressOf(renderSettings),
    ))

  @overload(THIS)
  def __init__(self, other: PickConfiguration) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::PickConfiguration::PickConfiguration(
    const Qt3DRender::Render::PickingUtils::PickConfiguration &other)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-pickconfiguration.html

    Parameters
    ----------

    other : PickConfiguration
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::PickConfiguration, which stays
      Python's own.
    """
    #  Qt3DRender::Render::PickingUtils::PickConfiguration::
    #      PickConfiguration(const
    #      Qt3DRender::Render::PickingUtils::PickConfiguration &other)
    self._noteCreation(PickConfiguration, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12PickingUtils17PickConfigurationC1ERK'
        'S2_',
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
