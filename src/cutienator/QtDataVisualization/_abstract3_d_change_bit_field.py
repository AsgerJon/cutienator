"""
Abstract3DChangeBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/abstract3dcontroller_p.h,
#  Qt 6.12.0. Changes made here are lost.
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
  Abstract3DChangeBitField that Python can read are attributes, 48 in all:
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
  'aspectRatioChanged', 'horizontalAspectRatioChanged',
  'axisXTitleVisibilityChanged', 'axisYTitleVisibilityChanged',
  'axisZTitleVisibilityChanged', 'axisXTitleFixedChanged',
  'axisYTitleFixedChanged', 'axisZTitleFixedChanged', 'polarChanged',
  'radialLabelOffsetChanged', 'reflectionChanged', 'reflectivityChanged',
  'marginChanged'; see the section 'NAMESPACE'.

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
  __qt_part__ = 'QtDataVisualization'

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
  aspectRatioChanged = Field()
  horizontalAspectRatioChanged = Field()
  axisXTitleVisibilityChanged = Field()
  axisYTitleVisibilityChanged = Field()
  axisZTitleVisibilityChanged = Field()
  axisXTitleFixedChanged = Field()
  axisYTitleFixedChanged = Field()
  axisZTitleFixedChanged = Field()
  polarChanged = Field()
  radialLabelOffsetChanged = Field()
  reflectionChanged = Field()
  reflectivityChanged = Field()
  marginChanged = Field()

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

  @polarChanged.GET
  def _getPolarChanged(self) -> bool:
    """
    Reads Qt's data member 'bool Abstract3DChangeBitField::polarChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::polarChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField12polarChanged',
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

  @reflectionChanged.GET
  def _getReflectionChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::reflectionChanged'.
    """
    #  reads the data member bool Abstract3DChangeBitField::reflectionChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField17reflectionChanged',
    )

  @reflectivityChanged.GET
  def _getReflectivityChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    Abstract3DChangeBitField::reflectivityChanged'.
    """
    #  reads the data member bool
    #      Abstract3DChangeBitField::reflectivityChanged
    return self.uglySide.call(
        'ritual_get_24Abstract3DChangeBitField19reflectivityChanged',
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

  @reflectionChanged.SET
  def _setReflectionChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::reflectionChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reflectionChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::reflectionChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField17reflectionChanged', value,
    )

  @reflectivityChanged.SET
  def _setReflectivityChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Abstract3DChangeBitField::reflectivityChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reflectivityChanged', value, bool)
    #  writes the data member bool
    #      Abstract3DChangeBitField::reflectivityChanged
    self.uglySide.call(
        'ritual_set_24Abstract3DChangeBitField19reflectivityChanged', value,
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
        'QtDataVisualization', 'ritual_ZN24Abstract3DChangeBitFieldC1Ev',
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
        'QtDataVisualization', 'ritual_ZN24Abstract3DChangeBitFieldC1ERKS_',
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
