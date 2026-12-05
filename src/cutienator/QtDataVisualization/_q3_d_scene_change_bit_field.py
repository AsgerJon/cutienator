"""
Q3DSceneChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dscene_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DSceneChangeBitField to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Q3DSceneChangeBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Q3DSceneChangeBitField: a plain Python object
  standing in front of one C++ Q3DSceneChangeBitField.

  C++ hands a Q3DSceneChangeBitField around as a copy, so every C++
  Q3DSceneChangeBitField behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Q3DSceneChangeBitField yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's Q3DSceneChangeBitField
  that Python can read are attributes, 11 in all: 'viewportChanged',
  'primarySubViewportChanged', 'secondarySubViewportChanged',
  'subViewportOrderChanged', 'cameraChanged', 'lightChanged',
  'slicingActivatedChanged', 'devicePixelRatioChanged',
  'selectionQueryPositionChanged', 'graphPositionQueryPositionChanged',
  'windowSizeChanged'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Q3DSceneChangeBitField::~Q3DSceneChangeBitField()': the destructor:
    Python removes its C++ Q3DSceneChangeBitField by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Q3DSceneChangeBitField is created at the first use, not by
    'Q3DSceneChangeBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Q3DSceneChangeBitField back gives a copy the ritual
    made for Python, in a new cute Q3DSceneChangeBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DSceneChangeBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  Qt's '~Q3DSceneChangeBitField()'. Naming it makes this a value class:
  #  Python owns every C++ Q3DSceneChangeBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22Q3DSceneChangeBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DSceneChangeBitField, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  viewportChanged = Field()
  primarySubViewportChanged = Field()
  secondarySubViewportChanged = Field()
  subViewportOrderChanged = Field()
  cameraChanged = Field()
  lightChanged = Field()
  slicingActivatedChanged = Field()
  devicePixelRatioChanged = Field()
  selectionQueryPositionChanged = Field()
  graphPositionQueryPositionChanged = Field()
  windowSizeChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewportChanged.GET
  def _getViewportChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DSceneChangeBitField::viewportChanged'.
    """
    #  reads the data member bool Q3DSceneChangeBitField::viewportChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField15viewportChanged',
    )

  @primarySubViewportChanged.GET
  def _getPrimarySubViewportChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::primarySubViewportChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::primarySubViewportChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField25primarySubViewportChanged',
    )

  @secondarySubViewportChanged.GET
  def _getSecondarySubViewportChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::secondarySubViewportChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::secondarySubViewportChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField27secondarySubViewportChanged',
    )

  @subViewportOrderChanged.GET
  def _getSubViewportOrderChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::subViewportOrderChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::subViewportOrderChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField23subViewportOrderChanged',
    )

  @cameraChanged.GET
  def _getCameraChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DSceneChangeBitField::cameraChanged'.
    """
    #  reads the data member bool Q3DSceneChangeBitField::cameraChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField13cameraChanged',
    )

  @lightChanged.GET
  def _getLightChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DSceneChangeBitField::lightChanged'.
    """
    #  reads the data member bool Q3DSceneChangeBitField::lightChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField12lightChanged',
    )

  @slicingActivatedChanged.GET
  def _getSlicingActivatedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::slicingActivatedChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::slicingActivatedChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField23slicingActivatedChanged',
    )

  @devicePixelRatioChanged.GET
  def _getDevicePixelRatioChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::devicePixelRatioChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::devicePixelRatioChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField23devicePixelRatioChanged',
    )

  @selectionQueryPositionChanged.GET
  def _getSelectionQueryPositionChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::selectionQueryPositionChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::selectionQueryPositionChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField29selectionQueryPositionChanged',
    )

  @graphPositionQueryPositionChanged.GET
  def _getGraphPositionQueryPositionChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DSceneChangeBitField::graphPositionQueryPositionChanged'.
    """
    #  reads the data member bool
    #      Q3DSceneChangeBitField::graphPositionQueryPositionChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField33graphPositionQueryPositionCha'
        'nged',
    )

  @windowSizeChanged.GET
  def _getWindowSizeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DSceneChangeBitField::windowSizeChanged'.
    """
    #  reads the data member bool Q3DSceneChangeBitField::windowSizeChanged
    return self.uglySide.call(
        'ritual_get_22Q3DSceneChangeBitField17windowSizeChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewportChanged.SET
  def _setViewportChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DSceneChangeBitField::viewportChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('viewportChanged', value, bool)
    #  writes the data member bool Q3DSceneChangeBitField::viewportChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField15viewportChanged', value,
    )

  @primarySubViewportChanged.SET
  def _setPrimarySubViewportChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::primarySubViewportChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('primarySubViewportChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::primarySubViewportChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField25primarySubViewportChanged',
        value,
    )

  @secondarySubViewportChanged.SET
  def _setSecondarySubViewportChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::secondarySubViewportChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('secondarySubViewportChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::secondarySubViewportChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField27secondarySubViewportChanged',
        value,
    )

  @subViewportOrderChanged.SET
  def _setSubViewportOrderChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::subViewportOrderChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('subViewportOrderChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::subViewportOrderChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField23subViewportOrderChanged',
        value,
    )

  @cameraChanged.SET
  def _setCameraChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DSceneChangeBitField::cameraChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cameraChanged', value, bool)
    #  writes the data member bool Q3DSceneChangeBitField::cameraChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField13cameraChanged', value,
    )

  @lightChanged.SET
  def _setLightChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DSceneChangeBitField::lightChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lightChanged', value, bool)
    #  writes the data member bool Q3DSceneChangeBitField::lightChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField12lightChanged', value,
    )

  @slicingActivatedChanged.SET
  def _setSlicingActivatedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::slicingActivatedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('slicingActivatedChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::slicingActivatedChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField23slicingActivatedChanged',
        value,
    )

  @devicePixelRatioChanged.SET
  def _setDevicePixelRatioChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::devicePixelRatioChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('devicePixelRatioChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::devicePixelRatioChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField23devicePixelRatioChanged',
        value,
    )

  @selectionQueryPositionChanged.SET
  def _setSelectionQueryPositionChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::selectionQueryPositionChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectionQueryPositionChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::selectionQueryPositionChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField29selectionQueryPositionChanged',
        value,
    )

  @graphPositionQueryPositionChanged.SET
  def _setGraphPositionQueryPositionChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DSceneChangeBitField::graphPositionQueryPositionChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('graphPositionQueryPositionChanged', value, bool)
    #  writes the data member bool
    #      Q3DSceneChangeBitField::graphPositionQueryPositionChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField33graphPositionQueryPositionCha'
        'nged',
        value,
    )

  @windowSizeChanged.SET
  def _setWindowSizeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DSceneChangeBitField::windowSizeChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('windowSizeChanged', value, bool)
    #  writes the data member bool Q3DSceneChangeBitField::windowSizeChanged
    self.uglySide.call(
        'ritual_set_22Q3DSceneChangeBitField17windowSizeChanged', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Q3DSceneChangeBitField:
    """
    Gives a new Q3DSceneChangeBitField made by Qt's copy constructor: a C++
    Q3DSceneChangeBitField of its own, which Python owns, holding what this
    one holds.
    """
    return Q3DSceneChangeBitField(self)

  def __deepcopy__(self, memo: dict) -> Q3DSceneChangeBitField:
    """As '__copy__': C++ copies a Q3DSceneChangeBitField whole."""
    return Q3DSceneChangeBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Q3DSceneChangeBitField::Q3DSceneChangeBitField()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dscenechangebitfield.html#Q3DSceneChangeBitField
    """
    #  Q3DSceneChangeBitField::Q3DSceneChangeBitField()
    self._noteCreation(Q3DSceneChangeBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN22Q3DSceneChangeBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Q3DSceneChangeBitField) -> None:
    """
    Notes what was given, for Qt's
    'Q3DSceneChangeBitField::Q3DSceneChangeBitField(const
    Q3DSceneChangeBitField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dscenechangebitfield.html#Q3DSceneChangeBitField

    Parameters
    ----------

    other : Q3DSceneChangeBitField
      Passed on as a value: Qt reads the C++ Q3DSceneChangeBitField, which
      stays Python's own.
    """
    #  Q3DSceneChangeBitField::Q3DSceneChangeBitField(const
    #      Q3DSceneChangeBitField &other)
    self._noteCreation(Q3DSceneChangeBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN22Q3DSceneChangeBitFieldC1ERKS_',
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
