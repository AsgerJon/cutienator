"""
Q3DThemeDirtyBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dtheme_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DThemeDirtyBitField to be private: it declares the class in a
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


class Q3DThemeDirtyBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Q3DThemeDirtyBitField: a plain Python object standing
  in front of one C++ Q3DThemeDirtyBitField.

  C++ hands a Q3DThemeDirtyBitField around as a copy, so every C++
  Q3DThemeDirtyBitField behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Q3DThemeDirtyBitField yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's Q3DThemeDirtyBitField
  that Python can read are attributes, 22 in all: 'baseColorDirty',
  'backgroundColorDirty', 'windowColorDirty', 'labelTextColorDirty',
  'labelBackgroundColorDirty', 'gridLineColorDirty',
  'singleHighlightColorDirty', 'multiHighlightColorDirty', 'lightColorDirty',
  'baseGradientDirty', 'singleHighlightGradientDirty',
  'multiHighlightGradientDirty', 'lightStrengthDirty',
  'ambientLightStrengthDirty', 'highlightLightStrengthDirty',
  'labelBorderEnabledDirty', 'colorStyleDirty', 'fontDirty',
  'backgroundEnabledDirty', 'gridEnabledDirty',
  'labelBackgroundEnabledDirty', 'themeIdDirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Q3DThemeDirtyBitField::~Q3DThemeDirtyBitField()': the destructor:
    Python removes its C++ Q3DThemeDirtyBitField by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ Q3DThemeDirtyBitField is created at the first use, not by
    'Q3DThemeDirtyBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Q3DThemeDirtyBitField back gives a copy the ritual
    made for Python, in a new cute Q3DThemeDirtyBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DThemeDirtyBitField'

  #  Qt's '~Q3DThemeDirtyBitField()'. Naming it makes this a value class:
  #  Python owns every C++ Q3DThemeDirtyBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21Q3DThemeDirtyBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DThemeDirtyBitField, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  baseColorDirty = Field()
  backgroundColorDirty = Field()
  windowColorDirty = Field()
  labelTextColorDirty = Field()
  labelBackgroundColorDirty = Field()
  gridLineColorDirty = Field()
  singleHighlightColorDirty = Field()
  multiHighlightColorDirty = Field()
  lightColorDirty = Field()
  baseGradientDirty = Field()
  singleHighlightGradientDirty = Field()
  multiHighlightGradientDirty = Field()
  lightStrengthDirty = Field()
  ambientLightStrengthDirty = Field()
  highlightLightStrengthDirty = Field()
  labelBorderEnabledDirty = Field()
  colorStyleDirty = Field()
  fontDirty = Field()
  backgroundEnabledDirty = Field()
  gridEnabledDirty = Field()
  labelBackgroundEnabledDirty = Field()
  themeIdDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseColorDirty.GET
  def _getBaseColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::baseColorDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::baseColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField14baseColorDirty',
    )

  @backgroundColorDirty.GET
  def _getBackgroundColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::backgroundColorDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::backgroundColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField20backgroundColorDirty',
    )

  @windowColorDirty.GET
  def _getWindowColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::windowColorDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::windowColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField16windowColorDirty',
    )

  @labelTextColorDirty.GET
  def _getLabelTextColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::labelTextColorDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::labelTextColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField19labelTextColorDirty',
    )

  @labelBackgroundColorDirty.GET
  def _getLabelBackgroundColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::labelBackgroundColorDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::labelBackgroundColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField25labelBackgroundColorDirty',
    )

  @gridLineColorDirty.GET
  def _getGridLineColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::gridLineColorDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::gridLineColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField18gridLineColorDirty',
    )

  @singleHighlightColorDirty.GET
  def _getSingleHighlightColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::singleHighlightColorDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::singleHighlightColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField25singleHighlightColorDirty',
    )

  @multiHighlightColorDirty.GET
  def _getMultiHighlightColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::multiHighlightColorDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::multiHighlightColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField24multiHighlightColorDirty',
    )

  @lightColorDirty.GET
  def _getLightColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::lightColorDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::lightColorDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField15lightColorDirty',
    )

  @baseGradientDirty.GET
  def _getBaseGradientDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::baseGradientDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::baseGradientDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField17baseGradientDirty',
    )

  @singleHighlightGradientDirty.GET
  def _getSingleHighlightGradientDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::singleHighlightGradientDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::singleHighlightGradientDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField28singleHighlightGradientDirty',
    )

  @multiHighlightGradientDirty.GET
  def _getMultiHighlightGradientDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::multiHighlightGradientDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::multiHighlightGradientDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField27multiHighlightGradientDirty',
    )

  @lightStrengthDirty.GET
  def _getLightStrengthDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::lightStrengthDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::lightStrengthDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField18lightStrengthDirty',
    )

  @ambientLightStrengthDirty.GET
  def _getAmbientLightStrengthDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::ambientLightStrengthDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::ambientLightStrengthDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField25ambientLightStrengthDirty',
    )

  @highlightLightStrengthDirty.GET
  def _getHighlightLightStrengthDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::highlightLightStrengthDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::highlightLightStrengthDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField27highlightLightStrengthDirty',
    )

  @labelBorderEnabledDirty.GET
  def _getLabelBorderEnabledDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::labelBorderEnabledDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::labelBorderEnabledDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField23labelBorderEnabledDirty',
    )

  @colorStyleDirty.GET
  def _getColorStyleDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::colorStyleDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::colorStyleDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField15colorStyleDirty',
    )

  @fontDirty.GET
  def _getFontDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::fontDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::fontDirty
    return self.uglySide.call('ritual_get_21Q3DThemeDirtyBitField9fontDirty')

  @backgroundEnabledDirty.GET
  def _getBackgroundEnabledDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::backgroundEnabledDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::backgroundEnabledDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField22backgroundEnabledDirty',
    )

  @gridEnabledDirty.GET
  def _getGridEnabledDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::gridEnabledDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::gridEnabledDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField16gridEnabledDirty',
    )

  @labelBackgroundEnabledDirty.GET
  def _getLabelBackgroundEnabledDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DThemeDirtyBitField::labelBackgroundEnabledDirty'.
    """
    #  reads the data member bool
    #      Q3DThemeDirtyBitField::labelBackgroundEnabledDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField27labelBackgroundEnabledDirty',
    )

  @themeIdDirty.GET
  def _getThemeIdDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DThemeDirtyBitField::themeIdDirty'.
    """
    #  reads the data member bool Q3DThemeDirtyBitField::themeIdDirty
    return self.uglySide.call(
        'ritual_get_21Q3DThemeDirtyBitField12themeIdDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseColorDirty.SET
  def _setBaseColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::baseColorDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseColorDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::baseColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField14baseColorDirty', value,
    )

  @backgroundColorDirty.SET
  def _setBackgroundColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::backgroundColorDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backgroundColorDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::backgroundColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField20backgroundColorDirty', value,
    )

  @windowColorDirty.SET
  def _setWindowColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::windowColorDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('windowColorDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::windowColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField16windowColorDirty', value,
    )

  @labelTextColorDirty.SET
  def _setLabelTextColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::labelTextColorDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelTextColorDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::labelTextColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField19labelTextColorDirty', value,
    )

  @labelBackgroundColorDirty.SET
  def _setLabelBackgroundColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::labelBackgroundColorDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelBackgroundColorDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::labelBackgroundColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField25labelBackgroundColorDirty',
        value,
    )

  @gridLineColorDirty.SET
  def _setGridLineColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::gridLineColorDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('gridLineColorDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::gridLineColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField18gridLineColorDirty', value,
    )

  @singleHighlightColorDirty.SET
  def _setSingleHighlightColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::singleHighlightColorDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightColorDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::singleHighlightColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField25singleHighlightColorDirty',
        value,
    )

  @multiHighlightColorDirty.SET
  def _setMultiHighlightColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::multiHighlightColorDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightColorDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::multiHighlightColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField24multiHighlightColorDirty',
        value,
    )

  @lightColorDirty.SET
  def _setLightColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::lightColorDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lightColorDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::lightColorDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField15lightColorDirty', value,
    )

  @baseGradientDirty.SET
  def _setBaseGradientDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::baseGradientDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseGradientDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::baseGradientDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField17baseGradientDirty', value,
    )

  @singleHighlightGradientDirty.SET
  def _setSingleHighlightGradientDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::singleHighlightGradientDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightGradientDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::singleHighlightGradientDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField28singleHighlightGradientDirty',
        value,
    )

  @multiHighlightGradientDirty.SET
  def _setMultiHighlightGradientDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::multiHighlightGradientDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightGradientDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::multiHighlightGradientDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField27multiHighlightGradientDirty',
        value,
    )

  @lightStrengthDirty.SET
  def _setLightStrengthDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::lightStrengthDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lightStrengthDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::lightStrengthDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField18lightStrengthDirty', value,
    )

  @ambientLightStrengthDirty.SET
  def _setAmbientLightStrengthDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::ambientLightStrengthDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ambientLightStrengthDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::ambientLightStrengthDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField25ambientLightStrengthDirty',
        value,
    )

  @highlightLightStrengthDirty.SET
  def _setHighlightLightStrengthDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::highlightLightStrengthDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('highlightLightStrengthDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::highlightLightStrengthDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField27highlightLightStrengthDirty',
        value,
    )

  @labelBorderEnabledDirty.SET
  def _setLabelBorderEnabledDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::labelBorderEnabledDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelBorderEnabledDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::labelBorderEnabledDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField23labelBorderEnabledDirty', value,
    )

  @colorStyleDirty.SET
  def _setColorStyleDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::colorStyleDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorStyleDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::colorStyleDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField15colorStyleDirty', value,
    )

  @fontDirty.SET
  def _setFontDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::fontDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fontDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::fontDirty
    self.uglySide.call('ritual_set_21Q3DThemeDirtyBitField9fontDirty', value)

  @backgroundEnabledDirty.SET
  def _setBackgroundEnabledDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::backgroundEnabledDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backgroundEnabledDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::backgroundEnabledDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField22backgroundEnabledDirty', value,
    )

  @gridEnabledDirty.SET
  def _setGridEnabledDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::gridEnabledDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('gridEnabledDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::gridEnabledDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField16gridEnabledDirty', value,
    )

  @labelBackgroundEnabledDirty.SET
  def _setLabelBackgroundEnabledDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DThemeDirtyBitField::labelBackgroundEnabledDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelBackgroundEnabledDirty', value, bool)
    #  writes the data member bool
    #      Q3DThemeDirtyBitField::labelBackgroundEnabledDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField27labelBackgroundEnabledDirty',
        value,
    )

  @themeIdDirty.SET
  def _setThemeIdDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DThemeDirtyBitField::themeIdDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeIdDirty', value, bool)
    #  writes the data member bool Q3DThemeDirtyBitField::themeIdDirty
    self.uglySide.call(
        'ritual_set_21Q3DThemeDirtyBitField12themeIdDirty', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Q3DThemeDirtyBitField:
    """
    Gives a new Q3DThemeDirtyBitField made by Qt's copy constructor: a C++
    Q3DThemeDirtyBitField of its own, which Python owns, holding what this
    one holds.
    """
    return Q3DThemeDirtyBitField(self)

  def __deepcopy__(self, memo: dict) -> Q3DThemeDirtyBitField:
    """As '__copy__': C++ copies a Q3DThemeDirtyBitField whole."""
    return Q3DThemeDirtyBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Q3DThemeDirtyBitField::Q3DThemeDirtyBitField()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemedirtybitfield.html#Q3DThemeDirtyBitField
    """
    #  Q3DThemeDirtyBitField::Q3DThemeDirtyBitField()
    self._noteCreation(Q3DThemeDirtyBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN21Q3DThemeDirtyBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Q3DThemeDirtyBitField) -> None:
    """
    Notes what was given, for Qt's
    'Q3DThemeDirtyBitField::Q3DThemeDirtyBitField(const Q3DThemeDirtyBitField
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dthemedirtybitfield.html#Q3DThemeDirtyBitField

    Parameters
    ----------

    other : Q3DThemeDirtyBitField
      Passed on as a value: Qt reads the C++ Q3DThemeDirtyBitField, which
      stays Python's own.
    """
    #  Q3DThemeDirtyBitField::Q3DThemeDirtyBitField(const
    #      Q3DThemeDirtyBitField &other)
    self._noteCreation(Q3DThemeDirtyBitField, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN21Q3DThemeDirtyBitFieldC1ERKS_',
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
