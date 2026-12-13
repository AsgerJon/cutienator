"""
QGraphsThemeDirtyBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/qgraphstheme.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGraphsThemeDirtyBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphsThemeDirtyBitField: a plain Python object
  standing in front of one C++ QGraphsThemeDirtyBitField.

  C++ hands a QGraphsThemeDirtyBitField around as a copy, so every C++
  QGraphsThemeDirtyBitField behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGraphsThemeDirtyBitField yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGraphsThemeDirtyBitField that Python can read are attributes, 24 in all:
  'plotAreaBackgroundColorDirty', 'plotAreaBackgroundVisibilityDirty',
  'seriesColorsDirty', 'seriesGradientDirty', 'colorSchemeDirty',
  'colorStyleDirty', 'labelFontDirty', 'gridVisibilityDirty', 'gridDirty',
  'labelBackgroundColorDirty', 'labelBackgroundVisibilityDirty',
  'labelBorderVisibilityDirty', 'labelTextColorDirty', 'axisXDirty',
  'axisYDirty', 'axisZDirty', 'labelsVisibilityDirty',
  'multiHighlightColorDirty', 'multiHighlightGradientDirty',
  'singleHighlightColorDirty', 'singleHighlightGradientDirty', 'themeDirty',
  'backgroundColorDirty', 'backgroundVisibilityDirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphsThemeDirtyBitField::~QGraphsThemeDirtyBitField()': the
    destructor: Python removes its C++ QGraphsThemeDirtyBitField by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QGraphsThemeDirtyBitField is created by
    'QGraphsThemeDirtyBitField(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphsThemeDirtyBitField back gives a copy the
    ritual made for Python, in a new cute QGraphsThemeDirtyBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphsThemeDirtyBitField'

  #  Qt's '~QGraphsThemeDirtyBitField()'. Naming it makes this a value class:
  #  Python owns every C++ QGraphsThemeDirtyBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QGraphsThemeDirtyBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphsThemeDirtyBitField, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  plotAreaBackgroundColorDirty = Field()
  plotAreaBackgroundVisibilityDirty = Field()
  seriesColorsDirty = Field()
  seriesGradientDirty = Field()
  colorSchemeDirty = Field()
  colorStyleDirty = Field()
  labelFontDirty = Field()
  gridVisibilityDirty = Field()
  gridDirty = Field()
  labelBackgroundColorDirty = Field()
  labelBackgroundVisibilityDirty = Field()
  labelBorderVisibilityDirty = Field()
  labelTextColorDirty = Field()
  axisXDirty = Field()
  axisYDirty = Field()
  axisZDirty = Field()
  labelsVisibilityDirty = Field()
  multiHighlightColorDirty = Field()
  multiHighlightGradientDirty = Field()
  singleHighlightColorDirty = Field()
  singleHighlightGradientDirty = Field()
  themeDirty = Field()
  backgroundColorDirty = Field()
  backgroundVisibilityDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @plotAreaBackgroundColorDirty.GET
  def _getPlotAreaBackgroundColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::plotAreaBackgroundColorDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::plotAreaBackgroundColorDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField28plotAreaBackgroundColorDir'
        'ty',
    )

  @plotAreaBackgroundVisibilityDirty.GET
  def _getPlotAreaBackgroundVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::plotAreaBackgroundVisibilityDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::plotAreaBackgroundVisibilityDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField33plotAreaBackgroundVisibili'
        'tyDirty',
    )

  @seriesColorsDirty.GET
  def _getSeriesColorsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::seriesColorsDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::seriesColorsDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField17seriesColorsDirty',
    )

  @seriesGradientDirty.GET
  def _getSeriesGradientDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::seriesGradientDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::seriesGradientDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField19seriesGradientDirty',
    )

  @colorSchemeDirty.GET
  def _getColorSchemeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::colorSchemeDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::colorSchemeDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField16colorSchemeDirty',
    )

  @colorStyleDirty.GET
  def _getColorStyleDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::colorStyleDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::colorStyleDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField15colorStyleDirty',
    )

  @labelFontDirty.GET
  def _getLabelFontDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::labelFontDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::labelFontDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField14labelFontDirty',
    )

  @gridVisibilityDirty.GET
  def _getGridVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::gridVisibilityDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::gridVisibilityDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField19gridVisibilityDirty',
    )

  @gridDirty.GET
  def _getGridDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::gridDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::gridDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField9gridDirty',
    )

  @labelBackgroundColorDirty.GET
  def _getLabelBackgroundColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelBackgroundColorDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::labelBackgroundColorDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField25labelBackgroundColorDirty',
    )

  @labelBackgroundVisibilityDirty.GET
  def _getLabelBackgroundVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelBackgroundVisibilityDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::labelBackgroundVisibilityDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField30labelBackgroundVisibilityD'
        'irty',
    )

  @labelBorderVisibilityDirty.GET
  def _getLabelBorderVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelBorderVisibilityDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::labelBorderVisibilityDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField26labelBorderVisibilityDirty',
    )

  @labelTextColorDirty.GET
  def _getLabelTextColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelTextColorDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::labelTextColorDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField19labelTextColorDirty',
    )

  @axisXDirty.GET
  def _getAxisXDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::axisXDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::axisXDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField10axisXDirty',
    )

  @axisYDirty.GET
  def _getAxisYDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::axisYDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::axisYDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField10axisYDirty',
    )

  @axisZDirty.GET
  def _getAxisZDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::axisZDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::axisZDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField10axisZDirty',
    )

  @labelsVisibilityDirty.GET
  def _getLabelsVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelsVisibilityDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::labelsVisibilityDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField21labelsVisibilityDirty',
    )

  @multiHighlightColorDirty.GET
  def _getMultiHighlightColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::multiHighlightColorDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::multiHighlightColorDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField24multiHighlightColorDirty',
    )

  @multiHighlightGradientDirty.GET
  def _getMultiHighlightGradientDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::multiHighlightGradientDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::multiHighlightGradientDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField27multiHighlightGradientDirt'
        'y',
    )

  @singleHighlightColorDirty.GET
  def _getSingleHighlightColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::singleHighlightColorDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::singleHighlightColorDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField25singleHighlightColorDirty',
    )

  @singleHighlightGradientDirty.GET
  def _getSingleHighlightGradientDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::singleHighlightGradientDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::singleHighlightGradientDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField28singleHighlightGradientDir'
        'ty',
    )

  @themeDirty.GET
  def _getThemeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemeDirtyBitField::themeDirty'.
    """
    #  reads the data member bool QGraphsThemeDirtyBitField::themeDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField10themeDirty',
    )

  @backgroundColorDirty.GET
  def _getBackgroundColorDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::backgroundColorDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::backgroundColorDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField20backgroundColorDirty',
    )

  @backgroundVisibilityDirty.GET
  def _getBackgroundVisibilityDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemeDirtyBitField::backgroundVisibilityDirty'.
    """
    #  reads the data member bool
    #      QGraphsThemeDirtyBitField::backgroundVisibilityDirty
    return self.uglySide.call(
        'ritual_get_25QGraphsThemeDirtyBitField25backgroundVisibilityDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @plotAreaBackgroundColorDirty.SET
  def _setPlotAreaBackgroundColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::plotAreaBackgroundColorDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('plotAreaBackgroundColorDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::plotAreaBackgroundColorDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField28plotAreaBackgroundColorDir'
        'ty',
        value,
    )

  @plotAreaBackgroundVisibilityDirty.SET
  def _setPlotAreaBackgroundVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::plotAreaBackgroundVisibilityDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('plotAreaBackgroundVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::plotAreaBackgroundVisibilityDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField33plotAreaBackgroundVisibili'
        'tyDirty',
        value,
    )

  @seriesColorsDirty.SET
  def _setSeriesColorsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::seriesColorsDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('seriesColorsDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::seriesColorsDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField17seriesColorsDirty', value,
    )

  @seriesGradientDirty.SET
  def _setSeriesGradientDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::seriesGradientDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('seriesGradientDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::seriesGradientDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField19seriesGradientDirty', value,
    )

  @colorSchemeDirty.SET
  def _setColorSchemeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::colorSchemeDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorSchemeDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::colorSchemeDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField16colorSchemeDirty', value,
    )

  @colorStyleDirty.SET
  def _setColorStyleDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::colorStyleDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorStyleDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::colorStyleDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField15colorStyleDirty', value,
    )

  @labelFontDirty.SET
  def _setLabelFontDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemeDirtyBitField::labelFontDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelFontDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::labelFontDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField14labelFontDirty', value,
    )

  @gridVisibilityDirty.SET
  def _setGridVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::gridVisibilityDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('gridVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::gridVisibilityDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField19gridVisibilityDirty', value,
    )

  @gridDirty.SET
  def _setGridDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemeDirtyBitField::gridDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('gridDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::gridDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField9gridDirty', value,
    )

  @labelBackgroundColorDirty.SET
  def _setLabelBackgroundColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelBackgroundColorDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelBackgroundColorDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::labelBackgroundColorDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField25labelBackgroundColorDirty',
        value,
    )

  @labelBackgroundVisibilityDirty.SET
  def _setLabelBackgroundVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelBackgroundVisibilityDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelBackgroundVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::labelBackgroundVisibilityDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField30labelBackgroundVisibilityD'
        'irty',
        value,
    )

  @labelBorderVisibilityDirty.SET
  def _setLabelBorderVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelBorderVisibilityDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelBorderVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::labelBorderVisibilityDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField26labelBorderVisibilityDirty',
        value,
    )

  @labelTextColorDirty.SET
  def _setLabelTextColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelTextColorDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelTextColorDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::labelTextColorDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField19labelTextColorDirty', value,
    )

  @axisXDirty.SET
  def _setAxisXDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemeDirtyBitField::axisXDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::axisXDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField10axisXDirty', value,
    )

  @axisYDirty.SET
  def _setAxisYDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemeDirtyBitField::axisYDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::axisYDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField10axisYDirty', value,
    )

  @axisZDirty.SET
  def _setAxisZDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemeDirtyBitField::axisZDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::axisZDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField10axisZDirty', value,
    )

  @labelsVisibilityDirty.SET
  def _setLabelsVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::labelsVisibilityDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelsVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::labelsVisibilityDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField21labelsVisibilityDirty',
        value,
    )

  @multiHighlightColorDirty.SET
  def _setMultiHighlightColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::multiHighlightColorDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightColorDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::multiHighlightColorDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField24multiHighlightColorDirty',
        value,
    )

  @multiHighlightGradientDirty.SET
  def _setMultiHighlightGradientDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::multiHighlightGradientDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightGradientDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::multiHighlightGradientDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField27multiHighlightGradientDirt'
        'y',
        value,
    )

  @singleHighlightColorDirty.SET
  def _setSingleHighlightColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::singleHighlightColorDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightColorDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::singleHighlightColorDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField25singleHighlightColorDirty',
        value,
    )

  @singleHighlightGradientDirty.SET
  def _setSingleHighlightGradientDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::singleHighlightGradientDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightGradientDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::singleHighlightGradientDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField28singleHighlightGradientDir'
        'ty',
        value,
    )

  @themeDirty.SET
  def _setThemeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemeDirtyBitField::themeDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeDirty', value, bool)
    #  writes the data member bool QGraphsThemeDirtyBitField::themeDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField10themeDirty', value,
    )

  @backgroundColorDirty.SET
  def _setBackgroundColorDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::backgroundColorDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backgroundColorDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::backgroundColorDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField20backgroundColorDirty',
        value,
    )

  @backgroundVisibilityDirty.SET
  def _setBackgroundVisibilityDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemeDirtyBitField::backgroundVisibilityDirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('backgroundVisibilityDirty', value, bool)
    #  writes the data member bool
    #      QGraphsThemeDirtyBitField::backgroundVisibilityDirty
    self.uglySide.call(
        'ritual_set_25QGraphsThemeDirtyBitField25backgroundVisibilityDirty',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphsThemeDirtyBitField:
    """
    Gives a new QGraphsThemeDirtyBitField made by Qt's copy constructor: a
    C++ QGraphsThemeDirtyBitField of its own, which Python owns, holding what
    this one holds.
    """
    return QGraphsThemeDirtyBitField(self)

  def __deepcopy__(self, memo: dict) -> QGraphsThemeDirtyBitField:
    """As '__copy__': C++ copies a QGraphsThemeDirtyBitField whole."""
    return QGraphsThemeDirtyBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphsThemeDirtyBitField::QGraphsThemeDirtyBitField()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphsthemedirtybitfield.html
    """
    #  QGraphsThemeDirtyBitField::QGraphsThemeDirtyBitField()
    self._noteCreation(QGraphsThemeDirtyBitField, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN25QGraphsThemeDirtyBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGraphsThemeDirtyBitField) -> None:
    """
    Calls Qt's 'QGraphsThemeDirtyBitField::QGraphsThemeDirtyBitField(const
    QGraphsThemeDirtyBitField &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphsthemedirtybitfield.html

    Parameters
    ----------

    other : QGraphsThemeDirtyBitField
      Passed on as a value: Qt reads the C++ QGraphsThemeDirtyBitField, which
      stays Python's own.
    """
    #  QGraphsThemeDirtyBitField::QGraphsThemeDirtyBitField(const
    #      QGraphsThemeDirtyBitField &other)
    self._noteCreation(QGraphsThemeDirtyBitField, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN25QGraphsThemeDirtyBitFieldC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
