"""
Abstract3DChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Abstract3DChangeBitField to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class Abstract3DChangeBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Abstract3DChangeBitField: a plain Python object
  standing in front of one C++ Abstract3DChangeBitField.

  C++ hands a Abstract3DChangeBitField around as a copy, so every C++
  Abstract3DChangeBitField behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Abstract3DChangeBitField yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Abstract3DChangeBitField that Python can read are attributes, 76 in all:
  'themeChanged', 'shadowQualityChanged', 'selectionModeChanged',
  'optimizationHintChanged', 'axisXTypeChanged', 'axisYTypeChanged',
  'axisZTypeChanged', 'axisXTitleChanged', 'axisYTitleChanged',
  'axisZTitleChanged', 'axisXLabelsChanged', 'axisYLabelsChanged',
  'axisZLabelsChanged', 'axisXRangeChanged', 'axisYRangeChanged',
  'axisZRangeChanged', 'axisXSegmentCountChanged',
  'axisYSegmentCountChanged', 'axisZSegmentCountChanged',
  'axisXSubSegmentCountChanged', 'axisYSubSegmentCountChanged',
  'axisZSubSegmentCountChanged', 'axisXLabelFormatChanged',
  'axisYLabelFormatChanged', 'axisZLabelFormatChanged',
  'axisXReversedChanged', 'axisYReversedChanged', 'axisZReversedChanged',
  'axisXFormatterChanged', 'axisYFormatterChanged', 'axisZFormatterChanged',
  'projectionChanged', 'axisXLabelAutoRotationChanged',
  'axisYLabelAutoRotationChanged', 'axisZLabelAutoRotationChanged',
  'axisXScaleLabelsByCountChanged', 'axisYScaleLabelsByCountChanged',
  'axisZScaleLabelsByCountChanged', 'axisXLabelSizeChanged',
  'axisYLabelSizeChanged', 'axisZLabelSizeChanged', 'aspectRatioChanged',
  'horizontalAspectRatioChanged', 'axisXTitleVisibilityChanged',
  'axisYTitleVisibilityChanged', 'axisZTitleVisibilityChanged',
  'axisXLabelVisibilityChanged', 'axisYLabelVisibilityChanged',
  'axisZLabelVisibilityChanged', 'axisXTitleFixedChanged',
  'axisYTitleFixedChanged', 'axisZTitleFixedChanged',
  'axisXTitleOffsetChanged', 'axisYTitleOffsetChanged',
  'axisZTitleOffsetChanged', 'multiAxisChanged', 'polarChanged',
  'labelMarginChanged', 'radialLabelOffsetChanged', 'marginChanged',
  'cameraChanged', 'themeBackgroundColorChanged',
  'themeBackgroundVisibilityChanged', 'themeAxisXChanged',
  'themeAxisYChanged', 'themeAxisZChanged', 'themeGridChanged',
  'themeGridVisibilityChanged', 'themeLabelBackgroundColorChanged',
  'themeLabelBackgroundVisibilityChanged',
  'themeLabelBorderVisibilityChanged', 'themeLabelFontChanged',
  'themeLabelTextColorChanged', 'themeLabelsVisibilityChanged',
  'themePlotAreaBackgroundColorChanged',
  'themePlotAreaBackgroundVisibilityChanged'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Abstract3DChangeBitField::~Abstract3DChangeBitField()': the
    destructor: Python removes its C++ Abstract3DChangeBitField by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ Abstract3DChangeBitField is created at the first use, not by
    'Abstract3DChangeBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Abstract3DChangeBitField back gives a copy the ritual
    made for Python, in a new cute Abstract3DChangeBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Abstract3DChangeBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  Qt's '~Abstract3DChangeBitField()'. Naming it makes this a value class:
  #  Python owns every C++ Abstract3DChangeBitField behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24Abstract3DChangeBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Abstract3DChangeBitField, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  themeChanged = Field()
  shadowQualityChanged = Field()
  selectionModeChanged = Field()
  optimizationHintChanged = Field()
  axisXTypeChanged = Field()
  axisYTypeChanged = Field()
  axisZTypeChanged = Field()
  axisXTitleChanged = Field()
  axisYTitleChanged = Field()
  axisZTitleChanged = Field()
  axisXLabelsChanged = Field()
  axisYLabelsChanged = Field()
  axisZLabelsChanged = Field()
  axisXRangeChanged = Field()
  axisYRangeChanged = Field()
  axisZRangeChanged = Field()
  axisXSegmentCountChanged = Field()
  axisYSegmentCountChanged = Field()
  axisZSegmentCountChanged = Field()
  axisXSubSegmentCountChanged = Field()
  axisYSubSegmentCountChanged = Field()
  axisZSubSegmentCountChanged = Field()
  axisXLabelFormatChanged = Field()
  axisYLabelFormatChanged = Field()
  axisZLabelFormatChanged = Field()
  axisXReversedChanged = Field()
  axisYReversedChanged = Field()
  axisZReversedChanged = Field()
  axisXFormatterChanged = Field()
  axisYFormatterChanged = Field()
  axisZFormatterChanged = Field()
  projectionChanged = Field()
  axisXLabelAutoRotationChanged = Field()
  axisYLabelAutoRotationChanged = Field()
  axisZLabelAutoRotationChanged = Field()
  axisXScaleLabelsByCountChanged = Field()
  axisYScaleLabelsByCountChanged = Field()
  axisZScaleLabelsByCountChanged = Field()
  axisXLabelSizeChanged = Field()
  axisYLabelSizeChanged = Field()
  axisZLabelSizeChanged = Field()
  aspectRatioChanged = Field()
  horizontalAspectRatioChanged = Field()
  axisXTitleVisibilityChanged = Field()
  axisYTitleVisibilityChanged = Field()
  axisZTitleVisibilityChanged = Field()
  axisXLabelVisibilityChanged = Field()
  axisYLabelVisibilityChanged = Field()
  axisZLabelVisibilityChanged = Field()
  axisXTitleFixedChanged = Field()
  axisYTitleFixedChanged = Field()
  axisZTitleFixedChanged = Field()
  axisXTitleOffsetChanged = Field()
  axisYTitleOffsetChanged = Field()
  axisZTitleOffsetChanged = Field()
  multiAxisChanged = Field()
  polarChanged = Field()
  labelMarginChanged = Field()
  radialLabelOffsetChanged = Field()
  marginChanged = Field()
  cameraChanged = Field()
  themeBackgroundColorChanged = Field()
  themeBackgroundVisibilityChanged = Field()
  themeAxisXChanged = Field()
  themeAxisYChanged = Field()
  themeAxisZChanged = Field()
  themeGridChanged = Field()
  themeGridVisibilityChanged = Field()
  themeLabelBackgroundColorChanged = Field()
  themeLabelBackgroundVisibilityChanged = Field()
  themeLabelBorderVisibilityChanged = Field()
  themeLabelFontChanged = Field()
  themeLabelTextColorChanged = Field()
  themeLabelsVisibilityChanged = Field()
  themePlotAreaBackgroundColorChanged = Field()
  themePlotAreaBackgroundVisibilityChanged = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @themeChanged.GET
  def _getThemeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::themeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::themeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField12themeChanged',
    )

  @shadowQualityChanged.GET
  def _getShadowQualityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::shadowQualityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::shadowQualityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField20shadowQualityChanged',
    )

  @selectionModeChanged.GET
  def _getSelectionModeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::selectionModeChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::selectionModeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField20selectionModeChanged',
    )

  @optimizationHintChanged.GET
  def _getOptimizationHintChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::optimizationHintChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::optimizationHintChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23optimizationHintChanged',
    )

  @axisXTypeChanged.GET
  def _getAxisXTypeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::axisXTypeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisXTypeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField16axisXTypeChanged',
    )

  @axisYTypeChanged.GET
  def _getAxisYTypeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::axisYTypeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisYTypeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField16axisYTypeChanged',
    )

  @axisZTypeChanged.GET
  def _getAxisZTypeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::axisZTypeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisZTypeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField16axisZTypeChanged',
    )

  @axisXTitleChanged.GET
  def _getAxisXTitleChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisXTitleChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17axisXTitleChanged',
    )

  @axisYTitleChanged.GET
  def _getAxisYTitleChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisYTitleChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17axisYTitleChanged',
    )

  @axisZTitleChanged.GET
  def _getAxisZTitleChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisZTitleChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17axisZTitleChanged',
    )

  @axisXLabelsChanged.GET
  def _getAxisXLabelsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelsChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXLabelsChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField18axisXLabelsChanged',
    )

  @axisYLabelsChanged.GET
  def _getAxisYLabelsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelsChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYLabelsChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField18axisYLabelsChanged',
    )

  @axisZLabelsChanged.GET
  def _getAxisZLabelsChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelsChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZLabelsChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField18axisZLabelsChanged',
    )

  @axisXRangeChanged.GET
  def _getAxisXRangeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXRangeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisXRangeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17axisXRangeChanged',
    )

  @axisYRangeChanged.GET
  def _getAxisYRangeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYRangeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisYRangeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17axisYRangeChanged',
    )

  @axisZRangeChanged.GET
  def _getAxisZRangeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZRangeChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::axisZRangeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17axisZRangeChanged',
    )

  @axisXSegmentCountChanged.GET
  def _getAxisXSegmentCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXSegmentCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXSegmentCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField24axisXSegmentCountChanged',
    )

  @axisYSegmentCountChanged.GET
  def _getAxisYSegmentCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYSegmentCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYSegmentCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField24axisYSegmentCountChanged',
    )

  @axisZSegmentCountChanged.GET
  def _getAxisZSegmentCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZSegmentCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZSegmentCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField24axisZSegmentCountChanged',
    )

  @axisXSubSegmentCountChanged.GET
  def _getAxisXSubSegmentCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXSubSegmentCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXSubSegmentCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisXSubSegmentCountChanged',
    )

  @axisYSubSegmentCountChanged.GET
  def _getAxisYSubSegmentCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYSubSegmentCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYSubSegmentCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisYSubSegmentCountChanged',
    )

  @axisZSubSegmentCountChanged.GET
  def _getAxisZSubSegmentCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZSubSegmentCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZSubSegmentCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisZSubSegmentCountChanged',
    )

  @axisXLabelFormatChanged.GET
  def _getAxisXLabelFormatChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelFormatChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXLabelFormatChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23axisXLabelFormatChanged',
    )

  @axisYLabelFormatChanged.GET
  def _getAxisYLabelFormatChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelFormatChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYLabelFormatChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23axisYLabelFormatChanged',
    )

  @axisZLabelFormatChanged.GET
  def _getAxisZLabelFormatChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelFormatChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZLabelFormatChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23axisZLabelFormatChanged',
    )

  @axisXReversedChanged.GET
  def _getAxisXReversedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXReversedChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXReversedChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField20axisXReversedChanged',
    )

  @axisYReversedChanged.GET
  def _getAxisYReversedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYReversedChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYReversedChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField20axisYReversedChanged',
    )

  @axisZReversedChanged.GET
  def _getAxisZReversedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZReversedChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZReversedChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField20axisZReversedChanged',
    )

  @axisXFormatterChanged.GET
  def _getAxisXFormatterChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXFormatterChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXFormatterChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21axisXFormatterChanged',
    )

  @axisYFormatterChanged.GET
  def _getAxisYFormatterChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYFormatterChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYFormatterChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21axisYFormatterChanged',
    )

  @axisZFormatterChanged.GET
  def _getAxisZFormatterChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZFormatterChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZFormatterChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21axisZFormatterChanged',
    )

  @projectionChanged.GET
  def _getProjectionChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::projectionChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::projectionChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17projectionChanged',
    )

  @axisXLabelAutoRotationChanged.GET
  def _getAxisXLabelAutoRotationChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelAutoRotationChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXLabelAutoRotationChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField29axisXLabelAutoRotationChang'
        'ed',
    )

  @axisYLabelAutoRotationChanged.GET
  def _getAxisYLabelAutoRotationChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelAutoRotationChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYLabelAutoRotationChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField29axisYLabelAutoRotationChang'
        'ed',
    )

  @axisZLabelAutoRotationChanged.GET
  def _getAxisZLabelAutoRotationChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelAutoRotationChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZLabelAutoRotationChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField29axisZLabelAutoRotationChang'
        'ed',
    )

  @axisXScaleLabelsByCountChanged.GET
  def _getAxisXScaleLabelsByCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXScaleLabelsByCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXScaleLabelsByCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField30axisXScaleLabelsByCountChan'
        'ged',
    )

  @axisYScaleLabelsByCountChanged.GET
  def _getAxisYScaleLabelsByCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYScaleLabelsByCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYScaleLabelsByCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField30axisYScaleLabelsByCountChan'
        'ged',
    )

  @axisZScaleLabelsByCountChanged.GET
  def _getAxisZScaleLabelsByCountChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZScaleLabelsByCountChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZScaleLabelsByCountChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField30axisZScaleLabelsByCountChan'
        'ged',
    )

  @axisXLabelSizeChanged.GET
  def _getAxisXLabelSizeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelSizeChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXLabelSizeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21axisXLabelSizeChanged',
    )

  @axisYLabelSizeChanged.GET
  def _getAxisYLabelSizeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelSizeChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYLabelSizeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21axisYLabelSizeChanged',
    )

  @axisZLabelSizeChanged.GET
  def _getAxisZLabelSizeChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelSizeChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZLabelSizeChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21axisZLabelSizeChanged',
    )

  @aspectRatioChanged.GET
  def _getAspectRatioChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::aspectRatioChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::aspectRatioChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField18aspectRatioChanged',
    )

  @horizontalAspectRatioChanged.GET
  def _getHorizontalAspectRatioChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::horizontalAspectRatioChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::horizontalAspectRatioChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField28horizontalAspectRatioChange'
        'd',
    )

  @axisXTitleVisibilityChanged.GET
  def _getAxisXTitleVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXTitleVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisXTitleVisibilityChanged',
    )

  @axisYTitleVisibilityChanged.GET
  def _getAxisYTitleVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYTitleVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisYTitleVisibilityChanged',
    )

  @axisZTitleVisibilityChanged.GET
  def _getAxisZTitleVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZTitleVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisZTitleVisibilityChanged',
    )

  @axisXLabelVisibilityChanged.GET
  def _getAxisXLabelVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXLabelVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisXLabelVisibilityChanged',
    )

  @axisYLabelVisibilityChanged.GET
  def _getAxisYLabelVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYLabelVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisYLabelVisibilityChanged',
    )

  @axisZLabelVisibilityChanged.GET
  def _getAxisZLabelVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZLabelVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27axisZLabelVisibilityChanged',
    )

  @axisXTitleFixedChanged.GET
  def _getAxisXTitleFixedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleFixedChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXTitleFixedChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField22axisXTitleFixedChanged',
    )

  @axisYTitleFixedChanged.GET
  def _getAxisYTitleFixedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleFixedChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYTitleFixedChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField22axisYTitleFixedChanged',
    )

  @axisZTitleFixedChanged.GET
  def _getAxisZTitleFixedChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleFixedChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZTitleFixedChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField22axisZTitleFixedChanged',
    )

  @axisXTitleOffsetChanged.GET
  def _getAxisXTitleOffsetChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleOffsetChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisXTitleOffsetChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23axisXTitleOffsetChanged',
    )

  @axisYTitleOffsetChanged.GET
  def _getAxisYTitleOffsetChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleOffsetChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisYTitleOffsetChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23axisYTitleOffsetChanged',
    )

  @axisZTitleOffsetChanged.GET
  def _getAxisZTitleOffsetChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleOffsetChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::axisZTitleOffsetChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField23axisZTitleOffsetChanged',
    )

  @multiAxisChanged.GET
  def _getMultiAxisChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::multiAxisChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::multiAxisChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField16multiAxisChanged',
    )

  @polarChanged.GET
  def _getPolarChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::polarChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::polarChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField12polarChanged',
    )

  @labelMarginChanged.GET
  def _getLabelMarginChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::labelMarginChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::labelMarginChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField18labelMarginChanged',
    )

  @radialLabelOffsetChanged.GET
  def _getRadialLabelOffsetChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::radialLabelOffsetChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::radialLabelOffsetChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField24radialLabelOffsetChanged',
    )

  @marginChanged.GET
  def _getMarginChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::marginChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::marginChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField13marginChanged',
    )

  @cameraChanged.GET
  def _getCameraChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::cameraChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::cameraChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField13cameraChanged',
    )

  @themeBackgroundColorChanged.GET
  def _getThemeBackgroundColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeBackgroundColorChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeBackgroundColorChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField27themeBackgroundColorChanged',
    )

  @themeBackgroundVisibilityChanged.GET
  def _getThemeBackgroundVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeBackgroundVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeBackgroundVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField32themeBackgroundVisibilityCh'
        'anged',
    )

  @themeAxisXChanged.GET
  def _getThemeAxisXChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeAxisXChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::themeAxisXChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17themeAxisXChanged',
    )

  @themeAxisYChanged.GET
  def _getThemeAxisYChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeAxisYChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::themeAxisYChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17themeAxisYChanged',
    )

  @themeAxisZChanged.GET
  def _getThemeAxisZChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeAxisZChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::themeAxisZChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17themeAxisZChanged',
    )

  @themeGridChanged.GET
  def _getThemeGridChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::themeGridChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::themeGridChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField16themeGridChanged',
    )

  @themeGridVisibilityChanged.GET
  def _getThemeGridVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeGridVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeGridVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField26themeGridVisibilityChanged',
    )

  @themeLabelBackgroundColorChanged.GET
  def _getThemeLabelBackgroundColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelBackgroundColorChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeLabelBackgroundColorChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField32themeLabelBackgroundColorCh'
        'anged',
    )

  @themeLabelBackgroundVisibilityChanged.GET
  def _getThemeLabelBackgroundVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelBackgroundVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeLabelBackgroundVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField37themeLabelBackgroundVisibil'
        'ityChanged',
    )

  @themeLabelBorderVisibilityChanged.GET
  def _getThemeLabelBorderVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelBorderVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeLabelBorderVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField33themeLabelBorderVisibilityC'
        'hanged',
    )

  @themeLabelFontChanged.GET
  def _getThemeLabelFontChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelFontChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeLabelFontChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField21themeLabelFontChanged',
    )

  @themeLabelTextColorChanged.GET
  def _getThemeLabelTextColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelTextColorChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeLabelTextColorChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField26themeLabelTextColorChanged',
    )

  @themeLabelsVisibilityChanged.GET
  def _getThemeLabelsVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelsVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themeLabelsVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField28themeLabelsVisibilityChange'
        'd',
    )

  @themePlotAreaBackgroundColorChanged.GET
  def _getThemePlotAreaBackgroundColorChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themePlotAreaBackgroundColorChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themePlotAreaBackgroundColorChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField35themePlotAreaBackgroundColo'
        'rChanged',
    )

  @themePlotAreaBackgroundVisibilityChanged.GET
  def _getThemePlotAreaBackgroundVisibilityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::themePlotAreaBackgroundVisibilityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::themePlotAreaBackgroundVisibilityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField40themePlotAreaBackgroundVisi'
        'bilityChanged',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @themeChanged.SET
  def _setThemeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DChangeBitField::themeChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::themeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField12themeChanged', value,
    )

  @shadowQualityChanged.SET
  def _setShadowQualityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::shadowQualityChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('shadowQualityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::shadowQualityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField20shadowQualityChanged', value,
    )

  @selectionModeChanged.SET
  def _setSelectionModeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::selectionModeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('selectionModeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::selectionModeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField20selectionModeChanged', value,
    )

  @optimizationHintChanged.SET
  def _setOptimizationHintChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::optimizationHintChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('optimizationHintChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::optimizationHintChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23optimizationHintChanged',
        value,
    )

  @axisXTypeChanged.SET
  def _setAxisXTypeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXTypeChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXTypeChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::axisXTypeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField16axisXTypeChanged', value,
    )

  @axisYTypeChanged.SET
  def _setAxisYTypeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYTypeChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYTypeChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::axisYTypeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField16axisYTypeChanged', value,
    )

  @axisZTypeChanged.SET
  def _setAxisZTypeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZTypeChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZTypeChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::axisZTypeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField16axisZTypeChanged', value,
    )

  @axisXTitleChanged.SET
  def _setAxisXTitleChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXTitleChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXTitleChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17axisXTitleChanged', value,
    )

  @axisYTitleChanged.SET
  def _setAxisYTitleChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYTitleChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYTitleChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17axisYTitleChanged', value,
    )

  @axisZTitleChanged.SET
  def _setAxisZTitleChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZTitleChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZTitleChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17axisZTitleChanged', value,
    )

  @axisXLabelsChanged.SET
  def _setAxisXLabelsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelsChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXLabelsChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXLabelsChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField18axisXLabelsChanged', value,
    )

  @axisYLabelsChanged.SET
  def _setAxisYLabelsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelsChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYLabelsChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYLabelsChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField18axisYLabelsChanged', value,
    )

  @axisZLabelsChanged.SET
  def _setAxisZLabelsChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelsChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZLabelsChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZLabelsChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField18axisZLabelsChanged', value,
    )

  @axisXRangeChanged.SET
  def _setAxisXRangeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXRangeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXRangeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXRangeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17axisXRangeChanged', value,
    )

  @axisYRangeChanged.SET
  def _setAxisYRangeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYRangeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYRangeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYRangeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17axisYRangeChanged', value,
    )

  @axisZRangeChanged.SET
  def _setAxisZRangeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZRangeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZRangeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZRangeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17axisZRangeChanged', value,
    )

  @axisXSegmentCountChanged.SET
  def _setAxisXSegmentCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXSegmentCountChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXSegmentCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXSegmentCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField24axisXSegmentCountChanged',
        value,
    )

  @axisYSegmentCountChanged.SET
  def _setAxisYSegmentCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYSegmentCountChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYSegmentCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYSegmentCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField24axisYSegmentCountChanged',
        value,
    )

  @axisZSegmentCountChanged.SET
  def _setAxisZSegmentCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZSegmentCountChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZSegmentCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZSegmentCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField24axisZSegmentCountChanged',
        value,
    )

  @axisXSubSegmentCountChanged.SET
  def _setAxisXSubSegmentCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXSubSegmentCountChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXSubSegmentCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXSubSegmentCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisXSubSegmentCountChanged',
        value,
    )

  @axisYSubSegmentCountChanged.SET
  def _setAxisYSubSegmentCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYSubSegmentCountChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYSubSegmentCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYSubSegmentCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisYSubSegmentCountChanged',
        value,
    )

  @axisZSubSegmentCountChanged.SET
  def _setAxisZSubSegmentCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZSubSegmentCountChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZSubSegmentCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZSubSegmentCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisZSubSegmentCountChanged',
        value,
    )

  @axisXLabelFormatChanged.SET
  def _setAxisXLabelFormatChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelFormatChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXLabelFormatChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXLabelFormatChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23axisXLabelFormatChanged',
        value,
    )

  @axisYLabelFormatChanged.SET
  def _setAxisYLabelFormatChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelFormatChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYLabelFormatChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYLabelFormatChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23axisYLabelFormatChanged',
        value,
    )

  @axisZLabelFormatChanged.SET
  def _setAxisZLabelFormatChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelFormatChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZLabelFormatChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZLabelFormatChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23axisZLabelFormatChanged',
        value,
    )

  @axisXReversedChanged.SET
  def _setAxisXReversedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXReversedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXReversedChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXReversedChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField20axisXReversedChanged', value,
    )

  @axisYReversedChanged.SET
  def _setAxisYReversedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYReversedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYReversedChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYReversedChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField20axisYReversedChanged', value,
    )

  @axisZReversedChanged.SET
  def _setAxisZReversedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZReversedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZReversedChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZReversedChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField20axisZReversedChanged', value,
    )

  @axisXFormatterChanged.SET
  def _setAxisXFormatterChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXFormatterChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXFormatterChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXFormatterChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21axisXFormatterChanged',
        value,
    )

  @axisYFormatterChanged.SET
  def _setAxisYFormatterChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYFormatterChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYFormatterChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYFormatterChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21axisYFormatterChanged',
        value,
    )

  @axisZFormatterChanged.SET
  def _setAxisZFormatterChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZFormatterChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZFormatterChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZFormatterChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21axisZFormatterChanged',
        value,
    )

  @projectionChanged.SET
  def _setProjectionChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::projectionChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('projectionChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::projectionChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17projectionChanged', value,
    )

  @axisXLabelAutoRotationChanged.SET
  def _setAxisXLabelAutoRotationChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelAutoRotationChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXLabelAutoRotationChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXLabelAutoRotationChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField29axisXLabelAutoRotationChang'
        'ed',
        value,
    )

  @axisYLabelAutoRotationChanged.SET
  def _setAxisYLabelAutoRotationChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelAutoRotationChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYLabelAutoRotationChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYLabelAutoRotationChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField29axisYLabelAutoRotationChang'
        'ed',
        value,
    )

  @axisZLabelAutoRotationChanged.SET
  def _setAxisZLabelAutoRotationChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelAutoRotationChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZLabelAutoRotationChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZLabelAutoRotationChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField29axisZLabelAutoRotationChang'
        'ed',
        value,
    )

  @axisXScaleLabelsByCountChanged.SET
  def _setAxisXScaleLabelsByCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXScaleLabelsByCountChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXScaleLabelsByCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXScaleLabelsByCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField30axisXScaleLabelsByCountChan'
        'ged',
        value,
    )

  @axisYScaleLabelsByCountChanged.SET
  def _setAxisYScaleLabelsByCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYScaleLabelsByCountChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYScaleLabelsByCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYScaleLabelsByCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField30axisYScaleLabelsByCountChan'
        'ged',
        value,
    )

  @axisZScaleLabelsByCountChanged.SET
  def _setAxisZScaleLabelsByCountChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZScaleLabelsByCountChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZScaleLabelsByCountChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZScaleLabelsByCountChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField30axisZScaleLabelsByCountChan'
        'ged',
        value,
    )

  @axisXLabelSizeChanged.SET
  def _setAxisXLabelSizeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelSizeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXLabelSizeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXLabelSizeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21axisXLabelSizeChanged',
        value,
    )

  @axisYLabelSizeChanged.SET
  def _setAxisYLabelSizeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelSizeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYLabelSizeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYLabelSizeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21axisYLabelSizeChanged',
        value,
    )

  @axisZLabelSizeChanged.SET
  def _setAxisZLabelSizeChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelSizeChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZLabelSizeChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZLabelSizeChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21axisZLabelSizeChanged',
        value,
    )

  @aspectRatioChanged.SET
  def _setAspectRatioChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::aspectRatioChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('aspectRatioChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::aspectRatioChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField18aspectRatioChanged', value,
    )

  @horizontalAspectRatioChanged.SET
  def _setHorizontalAspectRatioChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::horizontalAspectRatioChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('horizontalAspectRatioChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::horizontalAspectRatioChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField28horizontalAspectRatioChange'
        'd',
        value,
    )

  @axisXTitleVisibilityChanged.SET
  def _setAxisXTitleVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXTitleVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXTitleVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisXTitleVisibilityChanged',
        value,
    )

  @axisYTitleVisibilityChanged.SET
  def _setAxisYTitleVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYTitleVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYTitleVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisYTitleVisibilityChanged',
        value,
    )

  @axisZTitleVisibilityChanged.SET
  def _setAxisZTitleVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZTitleVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZTitleVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisZTitleVisibilityChanged',
        value,
    )

  @axisXLabelVisibilityChanged.SET
  def _setAxisXLabelVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXLabelVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXLabelVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXLabelVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisXLabelVisibilityChanged',
        value,
    )

  @axisYLabelVisibilityChanged.SET
  def _setAxisYLabelVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYLabelVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYLabelVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYLabelVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisYLabelVisibilityChanged',
        value,
    )

  @axisZLabelVisibilityChanged.SET
  def _setAxisZLabelVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZLabelVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZLabelVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZLabelVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27axisZLabelVisibilityChanged',
        value,
    )

  @axisXTitleFixedChanged.SET
  def _setAxisXTitleFixedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleFixedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXTitleFixedChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXTitleFixedChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField22axisXTitleFixedChanged',
        value,
    )

  @axisYTitleFixedChanged.SET
  def _setAxisYTitleFixedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleFixedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYTitleFixedChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYTitleFixedChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField22axisYTitleFixedChanged',
        value,
    )

  @axisZTitleFixedChanged.SET
  def _setAxisZTitleFixedChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleFixedChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZTitleFixedChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZTitleFixedChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField22axisZTitleFixedChanged',
        value,
    )

  @axisXTitleOffsetChanged.SET
  def _setAxisXTitleOffsetChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisXTitleOffsetChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisXTitleOffsetChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisXTitleOffsetChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23axisXTitleOffsetChanged',
        value,
    )

  @axisYTitleOffsetChanged.SET
  def _setAxisYTitleOffsetChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisYTitleOffsetChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisYTitleOffsetChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisYTitleOffsetChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23axisYTitleOffsetChanged',
        value,
    )

  @axisZTitleOffsetChanged.SET
  def _setAxisZTitleOffsetChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::axisZTitleOffsetChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('axisZTitleOffsetChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::axisZTitleOffsetChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField23axisZTitleOffsetChanged',
        value,
    )

  @multiAxisChanged.SET
  def _setMultiAxisChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::multiAxisChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiAxisChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::multiAxisChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField16multiAxisChanged', value,
    )

  @polarChanged.SET
  def _setPolarChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DChangeBitField::polarChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('polarChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::polarChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField12polarChanged', value,
    )

  @labelMarginChanged.SET
  def _setLabelMarginChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::labelMarginChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('labelMarginChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::labelMarginChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField18labelMarginChanged', value,
    )

  @radialLabelOffsetChanged.SET
  def _setRadialLabelOffsetChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::radialLabelOffsetChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('radialLabelOffsetChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::radialLabelOffsetChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField24radialLabelOffsetChanged',
        value,
    )

  @marginChanged.SET
  def _setMarginChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DChangeBitField::marginChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('marginChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::marginChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField13marginChanged', value,
    )

  @cameraChanged.SET
  def _setCameraChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Abstract3DChangeBitField::cameraChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cameraChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::cameraChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField13cameraChanged', value,
    )

  @themeBackgroundColorChanged.SET
  def _setThemeBackgroundColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeBackgroundColorChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeBackgroundColorChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeBackgroundColorChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField27themeBackgroundColorChanged',
        value,
    )

  @themeBackgroundVisibilityChanged.SET
  def _setThemeBackgroundVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeBackgroundVisibilityChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeBackgroundVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeBackgroundVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField32themeBackgroundVisibilityCh'
        'anged',
        value,
    )

  @themeAxisXChanged.SET
  def _setThemeAxisXChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeAxisXChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeAxisXChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeAxisXChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17themeAxisXChanged', value,
    )

  @themeAxisYChanged.SET
  def _setThemeAxisYChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeAxisYChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeAxisYChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeAxisYChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17themeAxisYChanged', value,
    )

  @themeAxisZChanged.SET
  def _setThemeAxisZChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeAxisZChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeAxisZChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeAxisZChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17themeAxisZChanged', value,
    )

  @themeGridChanged.SET
  def _setThemeGridChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeGridChanged'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeGridChanged', value, bool)
    #  writes the data member bool Abstract3DChangeBitField::themeGridChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField16themeGridChanged', value,
    )

  @themeGridVisibilityChanged.SET
  def _setThemeGridVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeGridVisibilityChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeGridVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeGridVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField26themeGridVisibilityChanged',
        value,
    )

  @themeLabelBackgroundColorChanged.SET
  def _setThemeLabelBackgroundColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelBackgroundColorChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeLabelBackgroundColorChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeLabelBackgroundColorChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField32themeLabelBackgroundColorCh'
        'anged',
        value,
    )

  @themeLabelBackgroundVisibilityChanged.SET
  def _setThemeLabelBackgroundVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelBackgroundVisibilityChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'themeLabelBackgroundVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeLabelBackgroundVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField37themeLabelBackgroundVisibil'
        'ityChanged',
        value,
    )

  @themeLabelBorderVisibilityChanged.SET
  def _setThemeLabelBorderVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelBorderVisibilityChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeLabelBorderVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeLabelBorderVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField33themeLabelBorderVisibilityC'
        'hanged',
        value,
    )

  @themeLabelFontChanged.SET
  def _setThemeLabelFontChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelFontChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeLabelFontChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeLabelFontChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField21themeLabelFontChanged',
        value,
    )

  @themeLabelTextColorChanged.SET
  def _setThemeLabelTextColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelTextColorChanged'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeLabelTextColorChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeLabelTextColorChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField26themeLabelTextColorChanged',
        value,
    )

  @themeLabelsVisibilityChanged.SET
  def _setThemeLabelsVisibilityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themeLabelsVisibilityChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themeLabelsVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themeLabelsVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField28themeLabelsVisibilityChange'
        'd',
        value,
    )

  @themePlotAreaBackgroundColorChanged.SET
  def _setThemePlotAreaBackgroundColorChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themePlotAreaBackgroundColorChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('themePlotAreaBackgroundColorChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themePlotAreaBackgroundColorChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField35themePlotAreaBackgroundColo'
        'rChanged',
        value,
    )

  @themePlotAreaBackgroundVisibilityChanged.SET
  def _setThemePlotAreaBackgroundVisibilityChanged(
      self,
      value: bool,
  ) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::themePlotAreaBackgroundVisibilityChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'themePlotAreaBackgroundVisibilityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::themePlotAreaBackgroundVisibilityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField40themePlotAreaBackgroundVisi'
        'bilityChanged',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Abstract3DChangeBitField:
    """
    Gives a new Abstract3DChangeBitField made by Qt's copy constructor: a C++
    Abstract3DChangeBitField of its own, which Python owns, holding what this
    one holds.
    """
    return Abstract3DChangeBitField(self)

  def __deepcopy__(self, memo: dict) -> Abstract3DChangeBitField:
    """As '__copy__': C++ copies a Abstract3DChangeBitField whole."""
    return Abstract3DChangeBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Abstract3DChangeBitField::Abstract3DChangeBitField()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dchangebitfield.html
    """
    #  Abstract3DChangeBitField::Abstract3DChangeBitField()
    self._noteCreation(Abstract3DChangeBitField, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN24Abstract3DChangeBitFieldC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Abstract3DChangeBitField) -> None:
    """
    Notes what was given, for Qt's
    'Abstract3DChangeBitField::Abstract3DChangeBitField(const
    Abstract3DChangeBitField &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/abstract3dchangebitfield.html

    Parameters
    ----------

    other : Abstract3DChangeBitField
      Passed on as a value: Qt reads the C++ Abstract3DChangeBitField, which
      stays Python's own.
    """
    #  Abstract3DChangeBitField::Abstract3DChangeBitField(const
    #      Abstract3DChangeBitField &other)
    self._noteCreation(Abstract3DChangeBitField, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN24Abstract3DChangeBitFieldC1ERKS_',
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
