"""
QGraphsThemePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qgraphstheme_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGraphsThemePrivate to be private: it declares the class in a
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
from ..QtCore import QList, QMetaObject, QObjectPrivate
from . import QGraphsTheme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphsThemePrivate(QObjectPrivate):
  """
  The cute side of Qt's QGraphsThemePrivate: a plain Python object standing
  in front of one C++ QGraphsThemePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGraphsThemePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphsThemePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphsThemePrivate that Python can read are attributes, 51 in all:
  'm_dirtyBits', 'm_customBits', 'm_autoColorConnection', 'm_themeDirty',
  'm_colorScheme', 'm_theme', 'm_colorStyle', 'm_themeChildren',
  'm_plotAreaBackgroundColor', 'm_plotAreaBackgroundThemeColor',
  'm_backgroundVisibility', 'm_gridVisibility', 'm_backgroundColor',
  'm_backgroundThemeColor', 'm_plotAreaBackgroundVisibility',
  'm_labelsVisibility', 'm_labelBackgroundColor',
  'm_labelBackgroundThemeColor', 'm_labelTextColor', 'm_labelTextThemeColor',
  'm_labelBackgroundVisibility', 'm_labelBorderVisibility',
  'm_singleHighlightColor', 'm_singleHighlightThemeColor',
  'm_multiHighlightColor', 'm_multiHighlightThemeColor',
  'm_multiHighlightGradient', 'm_multiHighlightThemeGradient',
  'm_singleHighlightGradient', 'm_singleHighlightThemeGradient',
  'm_labelFont', 'm_seriesColors', 'm_seriesThemeColors', 'm_borderColors',
  'm_borderThemeColors', 'm_borderWidth', 'm_seriesGradients',
  'm_seriesThemeGradients', 'm_colors', 'm_gradients',
  'm_singleHLQuickGradient', 'm_multiHLQuickGradient', 'm_axisXLabelFont',
  'm_axisYLabelFont', 'm_axisZLabelFont', 'm_grid', 'm_axisX', 'm_axisY',
  'm_axisZ', 'm_dummyColors', 'm_componentComplete'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphsThemePrivate::~QGraphsThemePrivate()': the destructor:
    Python never removes a C++ QGraphsThemePrivate.
  - Qt's 'const QGraphsTheme *QGraphsThemePrivate::q_func() const': takes in
    Python what 'QGraphsTheme *QGraphsThemePrivate::q_func()' takes.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QGraphsThemePrivate is created at the first use, not by
    'QGraphsThemePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphsThemePrivate.
  """

  #  The classes Qt writes inside QGraphsThemePrivate, each a class in here
  #  as in C++.

  class QGraphsCustomBitField(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphsThemePrivate::QGraphsCustomBitField: a plain
    Python object standing in front of one C++
    QGraphsThemePrivate::QGraphsCustomBitField.

    C++ hands a QGraphsThemePrivate::QGraphsCustomBitField around as a copy,
    so every C++ QGraphsThemePrivate::QGraphsCustomBitField behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QGraphsThemePrivate::QGraphsCustomBitField yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QGraphsThemePrivate::QGraphsCustomBitField that Python can read are
    attributes, 14 in all: 'plotAreaBackgroundColorCustom',
    'seriesColorsCustom', 'borderColorsCustom', 'seriesGradientCustom',
    'labelBackgroundColorCustom', 'labelTextColorCustom',
    'multiHighlightColorCustom', 'multiHighlightGradientCustom',
    'singleHighlightColorCustom', 'singleHighlightGradientCustom',
    'backgroundColorCustom', 'axisXLabelFontCustom', 'axisYLabelFontCustom',
    'axisZLabelFontCustom'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QGraphsThemePrivate::QGraphsCustomBitField::~QGraphsCustomBitField()':
      the destructor: Python removes its C++
      QGraphsThemePrivate::QGraphsCustomBitField by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QGraphsThemePrivate::QGraphsCustomBitField is created at the
      first use, not by 'QGraphsThemePrivate::QGraphsCustomBitField(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphsThemePrivate::QGraphsCustomBitField back
      gives a copy the ritual made for Python, in a new cute
      QGraphsThemePrivate::QGraphsCustomBitField.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphsThemePrivate::QGraphsCustomBitField'

    #  Qt's '~QGraphsThemePrivate::QGraphsCustomBitField()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QGraphsThemePrivate::QGraphsCustomBitField behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QGraphsThemePrivate21QGraphsCustomBitFieldD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphsThemePrivate::QGraphsCustomBitField,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    plotAreaBackgroundColorCustom = Field()
    seriesColorsCustom = Field()
    borderColorsCustom = Field()
    seriesGradientCustom = Field()
    labelBackgroundColorCustom = Field()
    labelTextColorCustom = Field()
    multiHighlightColorCustom = Field()
    multiHighlightGradientCustom = Field()
    singleHighlightColorCustom = Field()
    singleHighlightGradientCustom = Field()
    backgroundColorCustom = Field()
    axisXLabelFontCustom = Field()
    axisYLabelFontCustom = Field()
    axisZLabelFontCustom = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @plotAreaBackgroundColorCustom.GET
    def _getPlotAreaBackgroundColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::plotAreaBackgroundColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      plotAreaBackgroundColorCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField29plotAre'
          'aBackgroundColorCustom',
      )

    @seriesColorsCustom.GET
    def _getSeriesColorsCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::seriesColorsCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::seriesColorsCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField18seriesC'
          'olorsCustom',
      )

    @borderColorsCustom.GET
    def _getBorderColorsCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::borderColorsCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::borderColorsCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField18borderC'
          'olorsCustom',
      )

    @seriesGradientCustom.GET
    def _getSeriesGradientCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::seriesGradientCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::seriesGradientCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField20seriesG'
          'radientCustom',
      )

    @labelBackgroundColorCustom.GET
    def _getLabelBackgroundColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::labelBackgroundColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      labelBackgroundColorCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField26labelBa'
          'ckgroundColorCustom',
      )

    @labelTextColorCustom.GET
    def _getLabelTextColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::labelTextColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::labelTextColorCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField20labelTe'
          'xtColorCustom',
      )

    @multiHighlightColorCustom.GET
    def _getMultiHighlightColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::multiHighlightColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      multiHighlightColorCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField25multiHi'
          'ghlightColorCustom',
      )

    @multiHighlightGradientCustom.GET
    def _getMultiHighlightGradientCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::multiHighlightGradientCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      multiHighlightGradientCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField28multiHi'
          'ghlightGradientCustom',
      )

    @singleHighlightColorCustom.GET
    def _getSingleHighlightColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::singleHighlightColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      singleHighlightColorCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField26singleH'
          'ighlightColorCustom',
      )

    @singleHighlightGradientCustom.GET
    def _getSingleHighlightGradientCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::singleHighlightGradientCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      singleHighlightGradientCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField29singleH'
          'ighlightGradientCustom',
      )

    @backgroundColorCustom.GET
    def _getBackgroundColorCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::backgroundColorCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      backgroundColorCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField21backgro'
          'undColorCustom',
      )

    @axisXLabelFontCustom.GET
    def _getAxisXLabelFontCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::axisXLabelFontCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::axisXLabelFontCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField20axisXLa'
          'belFontCustom',
      )

    @axisYLabelFontCustom.GET
    def _getAxisYLabelFontCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::axisYLabelFontCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::axisYLabelFontCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField20axisYLa'
          'belFontCustom',
      )

    @axisZLabelFontCustom.GET
    def _getAxisZLabelFontCustom(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::axisZLabelFontCustom'.
      """
      #  reads the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::axisZLabelFontCustom
      return self.uglySide.call(
          'ritual_get_19QGraphsThemePrivate21QGraphsCustomBitField20axisZLa'
          'belFontCustom',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @plotAreaBackgroundColorCustom.SET
    def _setPlotAreaBackgroundColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::plotAreaBackgroundColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('plotAreaBackgroundColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      plotAreaBackgroundColorCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField29plotAre'
          'aBackgroundColorCustom',
          value,
      )

    @seriesColorsCustom.SET
    def _setSeriesColorsCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::seriesColorsCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('seriesColorsCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::seriesColorsCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField18seriesC'
          'olorsCustom',
          value,
      )

    @borderColorsCustom.SET
    def _setBorderColorsCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::borderColorsCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('borderColorsCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::borderColorsCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField18borderC'
          'olorsCustom',
          value,
      )

    @seriesGradientCustom.SET
    def _setSeriesGradientCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::seriesGradientCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('seriesGradientCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::seriesGradientCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField20seriesG'
          'radientCustom',
          value,
      )

    @labelBackgroundColorCustom.SET
    def _setLabelBackgroundColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::labelBackgroundColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('labelBackgroundColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      labelBackgroundColorCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField26labelBa'
          'ckgroundColorCustom',
          value,
      )

    @labelTextColorCustom.SET
    def _setLabelTextColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::labelTextColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('labelTextColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::labelTextColorCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField20labelTe'
          'xtColorCustom',
          value,
      )

    @multiHighlightColorCustom.SET
    def _setMultiHighlightColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::multiHighlightColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('multiHighlightColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      multiHighlightColorCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField25multiHi'
          'ghlightColorCustom',
          value,
      )

    @multiHighlightGradientCustom.SET
    def _setMultiHighlightGradientCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::multiHighlightGradientCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('multiHighlightGradientCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      multiHighlightGradientCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField28multiHi'
          'ghlightGradientCustom',
          value,
      )

    @singleHighlightColorCustom.SET
    def _setSingleHighlightColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::singleHighlightColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('singleHighlightColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      singleHighlightColorCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField26singleH'
          'ighlightColorCustom',
          value,
      )

    @singleHighlightGradientCustom.SET
    def _setSingleHighlightGradientCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::singleHighlightGradientCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('singleHighlightGradientCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      singleHighlightGradientCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField29singleH'
          'ighlightGradientCustom',
          value,
      )

    @backgroundColorCustom.SET
    def _setBackgroundColorCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::backgroundColorCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('backgroundColorCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::
      #      backgroundColorCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField21backgro'
          'undColorCustom',
          value,
      )

    @axisXLabelFontCustom.SET
    def _setAxisXLabelFontCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::axisXLabelFontCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('axisXLabelFontCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::axisXLabelFontCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField20axisXLa'
          'belFontCustom',
          value,
      )

    @axisYLabelFontCustom.SET
    def _setAxisYLabelFontCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::axisYLabelFontCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('axisYLabelFontCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::axisYLabelFontCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField20axisYLa'
          'belFontCustom',
          value,
      )

    @axisZLabelFontCustom.SET
    def _setAxisZLabelFontCustom(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphsThemePrivate::QGraphsCustomBitField::axisZLabelFontCustom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('axisZLabelFontCustom', value, bool)
      #  writes the data member bool
      #      QGraphsThemePrivate::QGraphsCustomBitField::axisZLabelFontCustom
      self.uglySide.call(
          'ritual_set_19QGraphsThemePrivate21QGraphsCustomBitField20axisZLa'
          'belFontCustom',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QGraphsCustomBitField:
      """
      Gives a new QGraphsThemePrivate::QGraphsCustomBitField made by Qt's
      copy constructor: a C++ QGraphsThemePrivate::QGraphsCustomBitField of
      its own, which Python owns, holding what this one holds.
      """
      return QGraphsThemePrivate.QGraphsCustomBitField(self)

    def __deepcopy__(self, memo: dict) -> QGraphsCustomBitField:
      """As '__copy__': C++ copies a QGraphsThemePrivate::QGraphsCustomBitField whole."""
      return QGraphsThemePrivate.QGraphsCustomBitField(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphsThemePrivate::QGraphsCustomBitField::QGraphsCustomBitField()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphsthemeprivate-qgraphscustombitfield.html
      """
      #  QGraphsThemePrivate::QGraphsCustomBitField::QGraphsCustomBitField()
      self._noteCreation(
          QGraphsThemePrivate.QGraphsCustomBitField,
          lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QGraphsThemePrivate21QGraphsCustomBitFieldC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QGraphsThemePrivate.QGraphsCustomBitField,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGraphsThemePrivate::QGraphsCustomBitField::QGraphsCustomBitField(
      const QGraphsThemePrivate::QGraphsCustomBitField &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphsthemeprivate-qgraphscustombitfield.html

      Parameters
      ----------

      other : QGraphsThemePrivate.QGraphsCustomBitField
        Passed on as a value: Qt reads the C++
        QGraphsThemePrivate::QGraphsCustomBitField, which stays Python's own.
      """
      #  QGraphsThemePrivate::QGraphsCustomBitField::
      #      QGraphsCustomBitField(const
      #      QGraphsThemePrivate::QGraphsCustomBitField &other)
      self._noteCreation(
          QGraphsThemePrivate.QGraphsCustomBitField,
          lambda: Rituals.callFrom(
              'QtGraphs',
              'ritual_ZN19QGraphsThemePrivate21QGraphsCustomBitFieldC1ERKS0'
              '_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphsThemePrivate'

  #  A C++ QGraphsThemePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphsThemePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphsThemePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_dirtyBits = Field()
  m_customBits = Field()
  m_autoColorConnection = Field()
  m_themeDirty = Field()
  m_colorScheme = Field()
  m_theme = Field()
  m_colorStyle = Field()
  m_themeChildren = Field()
  m_plotAreaBackgroundColor = Field()
  m_plotAreaBackgroundThemeColor = Field()
  m_backgroundVisibility = Field()
  m_gridVisibility = Field()
  m_backgroundColor = Field()
  m_backgroundThemeColor = Field()
  m_plotAreaBackgroundVisibility = Field()
  m_labelsVisibility = Field()
  m_labelBackgroundColor = Field()
  m_labelBackgroundThemeColor = Field()
  m_labelTextColor = Field()
  m_labelTextThemeColor = Field()
  m_labelBackgroundVisibility = Field()
  m_labelBorderVisibility = Field()
  m_singleHighlightColor = Field()
  m_singleHighlightThemeColor = Field()
  m_multiHighlightColor = Field()
  m_multiHighlightThemeColor = Field()
  m_multiHighlightGradient = Field()
  m_multiHighlightThemeGradient = Field()
  m_singleHighlightGradient = Field()
  m_singleHighlightThemeGradient = Field()
  m_labelFont = Field()
  m_seriesColors = Field()
  m_seriesThemeColors = Field()
  m_borderColors = Field()
  m_borderThemeColors = Field()
  m_borderWidth = Field()
  m_seriesGradients = Field()
  m_seriesThemeGradients = Field()
  m_colors = Field()
  m_gradients = Field()
  m_singleHLQuickGradient = Field()
  m_multiHLQuickGradient = Field()
  m_axisXLabelFont = Field()
  m_axisYLabelFont = Field()
  m_axisZLabelFont = Field()
  m_grid = Field()
  m_axisX = Field()
  m_axisY = Field()
  m_axisZ = Field()
  m_dummyColors = Field()
  m_componentComplete = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyBits.GET
  def _getM_dirtyBits(self) -> QGraphsThemeDirtyBitField:
    """
    Reads Qt's data member 'QGraphsThemeDirtyBitField
    QGraphsThemePrivate::m_dirtyBits' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGraphsThemeDirtyBitField
    #      QGraphsThemePrivate::m_dirtyBits
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate11m_dirtyBits',
    )
    from . import QGraphsThemeDirtyBitField
    return QGraphsThemeDirtyBitField._cuteInside(address, self)

  @m_customBits.GET
  def _getM_customBits(self) -> QGraphsCustomBitField:
    """
    Reads Qt's data member 'QGraphsThemePrivate::QGraphsCustomBitField
    QGraphsThemePrivate::m_customBits' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGraphsCustomBitField
    #      QGraphsThemePrivate::m_customBits
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate12m_customBits',
    )
    return QGraphsThemePrivate.QGraphsCustomBitField._cuteInside(address, self)

  @m_autoColorConnection.GET
  def _getM_autoColorConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QGraphsThemePrivate::m_autoColorConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QGraphsThemePrivate::m_autoColorConnection
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate21m_autoColorConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_themeDirty.GET
  def _getM_themeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemePrivate::m_themeDirty'.
    """
    #  reads the data member bool QGraphsThemePrivate::m_themeDirty
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate12m_themeDirty',
    )

  @m_colorScheme.GET
  def _getM_colorScheme(self) -> QGraphsTheme.ColorScheme:
    """
    Reads Qt's data member 'QGraphsTheme::ColorScheme
    QGraphsThemePrivate::m_colorScheme'.
    """
    #  reads the data member QGraphsTheme::ColorScheme
    #      QGraphsThemePrivate::m_colorScheme
    return QGraphsTheme.ColorScheme(self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate13m_colorScheme',
    ))

  @m_theme.GET
  def _getM_theme(self) -> QGraphsTheme.Theme:
    """
    Reads Qt's data member 'QGraphsTheme::Theme
    QGraphsThemePrivate::m_theme'.
    """
    #  reads the data member QGraphsTheme::Theme QGraphsThemePrivate::m_theme
    return QGraphsTheme.Theme(self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate7m_theme',
    ))

  @m_colorStyle.GET
  def _getM_colorStyle(self) -> QGraphsTheme.ColorStyle:
    """
    Reads Qt's data member 'QGraphsTheme::ColorStyle
    QGraphsThemePrivate::m_colorStyle'.
    """
    #  reads the data member QGraphsTheme::ColorStyle
    #      QGraphsThemePrivate::m_colorStyle
    return QGraphsTheme.ColorStyle(self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate12m_colorStyle',
    ))

  @m_themeChildren.GET
  def _getM_themeChildren(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *>
    QGraphsThemePrivate::m_themeChildren' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QObject *>
    #      QGraphsThemePrivate::m_themeChildren
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate15m_themeChildren',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @m_plotAreaBackgroundColor.GET
  def _getM_plotAreaBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_plotAreaBackgroundColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_plotAreaBackgroundColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate25m_plotAreaBackgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_plotAreaBackgroundThemeColor.GET
  def _getM_plotAreaBackgroundThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_plotAreaBackgroundThemeColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_plotAreaBackgroundThemeColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate30m_plotAreaBackgroundThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_backgroundVisibility.GET
  def _getM_backgroundVisibility(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemePrivate::m_backgroundVisibility'.
    """
    #  reads the data member bool QGraphsThemePrivate::m_backgroundVisibility
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate22m_backgroundVisibility',
    )

  @m_gridVisibility.GET
  def _getM_gridVisibility(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemePrivate::m_gridVisibility'.
    """
    #  reads the data member bool QGraphsThemePrivate::m_gridVisibility
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate16m_gridVisibility',
    )

  @m_backgroundColor.GET
  def _getM_backgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsThemePrivate::m_backgroundColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QGraphsThemePrivate::m_backgroundColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate17m_backgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_backgroundThemeColor.GET
  def _getM_backgroundThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_backgroundThemeColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_backgroundThemeColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate22m_backgroundThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_plotAreaBackgroundVisibility.GET
  def _getM_plotAreaBackgroundVisibility(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemePrivate::m_plotAreaBackgroundVisibility'.
    """
    #  reads the data member bool
    #      QGraphsThemePrivate::m_plotAreaBackgroundVisibility
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate30m_plotAreaBackgroundVisibility',
    )

  @m_labelsVisibility.GET
  def _getM_labelsVisibility(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemePrivate::m_labelsVisibility'.
    """
    #  reads the data member bool QGraphsThemePrivate::m_labelsVisibility
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate18m_labelsVisibility',
    )

  @m_labelBackgroundColor.GET
  def _getM_labelBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_labelBackgroundColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_labelBackgroundColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate22m_labelBackgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelBackgroundThemeColor.GET
  def _getM_labelBackgroundThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_labelBackgroundThemeColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_labelBackgroundThemeColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate27m_labelBackgroundThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelTextColor.GET
  def _getM_labelTextColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QGraphsThemePrivate::m_labelTextColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QColor QGraphsThemePrivate::m_labelTextColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate16m_labelTextColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelTextThemeColor.GET
  def _getM_labelTextThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_labelTextThemeColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_labelTextThemeColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate21m_labelTextThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_labelBackgroundVisibility.GET
  def _getM_labelBackgroundVisibility(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemePrivate::m_labelBackgroundVisibility'.
    """
    #  reads the data member bool
    #      QGraphsThemePrivate::m_labelBackgroundVisibility
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate27m_labelBackgroundVisibility',
    )

  @m_labelBorderVisibility.GET
  def _getM_labelBorderVisibility(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGraphsThemePrivate::m_labelBorderVisibility'.
    """
    #  reads the data member bool
    #      QGraphsThemePrivate::m_labelBorderVisibility
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate23m_labelBorderVisibility',
    )

  @m_singleHighlightColor.GET
  def _getM_singleHighlightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_singleHighlightColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_singleHighlightColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate22m_singleHighlightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_singleHighlightThemeColor.GET
  def _getM_singleHighlightThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_singleHighlightThemeColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_singleHighlightThemeColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate27m_singleHighlightThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_multiHighlightColor.GET
  def _getM_multiHighlightColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_multiHighlightColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_multiHighlightColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate21m_multiHighlightColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_multiHighlightThemeColor.GET
  def _getM_multiHighlightThemeColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QGraphsThemePrivate::m_multiHighlightThemeColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QGraphsThemePrivate::m_multiHighlightThemeColor
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate26m_multiHighlightThemeColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_multiHighlightGradient.GET
  def _getM_multiHighlightGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_multiHighlightGradient' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      QGraphsThemePrivate::m_multiHighlightGradient
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate24m_multiHighlightGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_multiHighlightThemeGradient.GET
  def _getM_multiHighlightThemeGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_multiHighlightThemeGradient' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      QGraphsThemePrivate::m_multiHighlightThemeGradient
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate29m_multiHighlightThemeGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_singleHighlightGradient.GET
  def _getM_singleHighlightGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_singleHighlightGradient' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      QGraphsThemePrivate::m_singleHighlightGradient
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate25m_singleHighlightGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_singleHighlightThemeGradient.GET
  def _getM_singleHighlightThemeGradient(self) -> QLinearGradient:
    """
    Reads Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_singleHighlightThemeGradient' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QLinearGradient
    #      QGraphsThemePrivate::m_singleHighlightThemeGradient
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate30m_singleHighlightThemeGradient',
    )
    from ..QtGui import QLinearGradient
    return QLinearGradient._cuteInside(address, self)

  @m_labelFont.GET
  def _getM_labelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGraphsThemePrivate::m_labelFont' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphsThemePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QGraphsThemePrivate::m_labelFont
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate11m_labelFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_seriesColors.GET
  def _getM_seriesColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_seriesColors' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QColor>
    #      QGraphsThemePrivate::m_seriesColors
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate14m_seriesColors',
    )
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @m_seriesThemeColors.GET
  def _getM_seriesThemeColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_seriesThemeColors' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QColor>
    #      QGraphsThemePrivate::m_seriesThemeColors
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate19m_seriesThemeColors',
    )
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @m_borderColors.GET
  def _getM_borderColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_borderColors' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QColor>
    #      QGraphsThemePrivate::m_borderColors
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate14m_borderColors',
    )
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @m_borderThemeColors.GET
  def _getM_borderThemeColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_borderThemeColors' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QColor>
    #      QGraphsThemePrivate::m_borderThemeColors
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate19m_borderThemeColors',
    )
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @m_borderWidth.GET
  def _getM_borderWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphsThemePrivate::m_borderWidth'.
    """
    #  reads the data member qreal QGraphsThemePrivate::m_borderWidth
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate13m_borderWidth',
    )

  @m_seriesGradients.GET
  def _getM_seriesGradients(self) -> QList[QLinearGradient]:
    """
    Reads Qt's data member 'QList<QLinearGradient>
    QGraphsThemePrivate::m_seriesGradients' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QLinearGradient>
    #      QGraphsThemePrivate::m_seriesGradients
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate17m_seriesGradients',
    )
    from ..QtGui import QLinearGradient
    return QList[QLinearGradient]._cuteInside(address, self)

  @m_seriesThemeGradients.GET
  def _getM_seriesThemeGradients(self) -> QList[QLinearGradient]:
    """
    Reads Qt's data member 'QList<QLinearGradient>
    QGraphsThemePrivate::m_seriesThemeGradients' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QLinearGradient>
    #      QGraphsThemePrivate::m_seriesThemeGradients
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate22m_seriesThemeGradients',
    )
    from ..QtGui import QLinearGradient
    return QList[QLinearGradient]._cuteInside(address, self)

  @m_colors.GET
  def _getM_colors(self) -> QList[QQuickGraphsColor]:
    """
    Reads Qt's data member 'QList<QQuickGraphsColor *>
    QGraphsThemePrivate::m_colors' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickGraphsColor *>
    #      QGraphsThemePrivate::m_colors
    address = self.uglySide.call('ritual_get_19QGraphsThemePrivate8m_colors')
    from . import QQuickGraphsColor
    return QList[QQuickGraphsColor]._cuteInside(address, self)

  @m_gradients.GET
  def _getM_gradients(self) -> QList[QQuickGradient]:
    """
    Reads Qt's data member 'QList<QQuickGradient *>
    QGraphsThemePrivate::m_gradients' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphsThemePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickGradient *>
    #      QGraphsThemePrivate::m_gradients
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate11m_gradients',
    )
    from ..QtQuick import QQuickGradient
    return QList[QQuickGradient]._cuteInside(address, self)

  @m_singleHLQuickGradient.GET
  def _getM_singleHLQuickGradient(self) -> Optional[QQuickGradient]:
    """
    Reads Qt's data member 'QQuickGradient *
    QGraphsThemePrivate::m_singleHLQuickGradient'.
    """
    #  reads the data member QQuickGradient *
    #      QGraphsThemePrivate::m_singleHLQuickGradient
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate23m_singleHLQuickGradient',
    )
    from ..QtQuick import QQuickGradient
    return QQuickGradient._cuteAt(address)

  @m_multiHLQuickGradient.GET
  def _getM_multiHLQuickGradient(self) -> Optional[QQuickGradient]:
    """
    Reads Qt's data member 'QQuickGradient *
    QGraphsThemePrivate::m_multiHLQuickGradient'.
    """
    #  reads the data member QQuickGradient *
    #      QGraphsThemePrivate::m_multiHLQuickGradient
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate22m_multiHLQuickGradient',
    )
    from ..QtQuick import QQuickGradient
    return QQuickGradient._cuteAt(address)

  @m_axisXLabelFont.GET
  def _getM_axisXLabelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGraphsThemePrivate::m_axisXLabelFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QGraphsThemePrivate::m_axisXLabelFont
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate16m_axisXLabelFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_axisYLabelFont.GET
  def _getM_axisYLabelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGraphsThemePrivate::m_axisYLabelFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QGraphsThemePrivate::m_axisYLabelFont
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate16m_axisYLabelFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_axisZLabelFont.GET
  def _getM_axisZLabelFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QGraphsThemePrivate::m_axisZLabelFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QGraphsThemePrivate::m_axisZLabelFont
    address = self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate16m_axisZLabelFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_grid.GET
  def _getM_grid(self) -> QGraphsLine:
    """
    Reads Qt's data member 'QGraphsLine QGraphsThemePrivate::m_grid' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGraphsLine QGraphsThemePrivate::m_grid
    address = self.uglySide.call('ritual_get_19QGraphsThemePrivate6m_grid')
    from . import QGraphsLine
    return QGraphsLine._cuteInside(address, self)

  @m_axisX.GET
  def _getM_axisX(self) -> QGraphsLine:
    """
    Reads Qt's data member 'QGraphsLine QGraphsThemePrivate::m_axisX' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGraphsLine QGraphsThemePrivate::m_axisX
    address = self.uglySide.call('ritual_get_19QGraphsThemePrivate7m_axisX')
    from . import QGraphsLine
    return QGraphsLine._cuteInside(address, self)

  @m_axisY.GET
  def _getM_axisY(self) -> QGraphsLine:
    """
    Reads Qt's data member 'QGraphsLine QGraphsThemePrivate::m_axisY' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGraphsLine QGraphsThemePrivate::m_axisY
    address = self.uglySide.call('ritual_get_19QGraphsThemePrivate7m_axisY')
    from . import QGraphsLine
    return QGraphsLine._cuteInside(address, self)

  @m_axisZ.GET
  def _getM_axisZ(self) -> QGraphsLine:
    """
    Reads Qt's data member 'QGraphsLine QGraphsThemePrivate::m_axisZ' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphsThemePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGraphsLine QGraphsThemePrivate::m_axisZ
    address = self.uglySide.call('ritual_get_19QGraphsThemePrivate7m_axisZ')
    from . import QGraphsLine
    return QGraphsLine._cuteInside(address, self)

  @m_dummyColors.GET
  def _getM_dummyColors(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemePrivate::m_dummyColors'.
    """
    #  reads the data member bool QGraphsThemePrivate::m_dummyColors
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate13m_dummyColors',
    )

  @m_componentComplete.GET
  def _getM_componentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphsThemePrivate::m_componentComplete'.
    """
    #  reads the data member bool QGraphsThemePrivate::m_componentComplete
    return self.uglySide.call(
        'ritual_get_19QGraphsThemePrivate19m_componentComplete',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dirtyBits.SET
  def _setM_dirtyBits(self, value: QGraphsThemeDirtyBitField) -> None:
    """
    Writes Qt's data member 'QGraphsThemeDirtyBitField
    QGraphsThemePrivate::m_dirtyBits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGraphsThemeDirtyBitField
    if not isinstance(value, QGraphsThemeDirtyBitField):
      raise TypeException('m_dirtyBits', value, QGraphsThemeDirtyBitField)
    #  writes the data member QGraphsThemeDirtyBitField
    #      QGraphsThemePrivate::m_dirtyBits
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate11m_dirtyBits',
        self._valueOf(value),
    )

  @m_customBits.SET
  def _setM_customBits(self, value: QGraphsCustomBitField) -> None:
    """
    Writes Qt's data member 'QGraphsThemePrivate::QGraphsCustomBitField
    QGraphsThemePrivate::m_customBits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGraphsThemePrivate.QGraphsCustomBitField):
      raise TypeException(
          'm_customBits', value, QGraphsThemePrivate.QGraphsCustomBitField)
    #  writes the data member QGraphsCustomBitField
    #      QGraphsThemePrivate::m_customBits
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate12m_customBits',
        self._valueOf(value),
    )

  @m_autoColorConnection.SET
  def _setM_autoColorConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QGraphsThemePrivate::m_autoColorConnection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_autoColorConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QGraphsThemePrivate::m_autoColorConnection
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate21m_autoColorConnection',
        self._valueOf(value),
    )

  @m_themeDirty.SET
  def _setM_themeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemePrivate::m_themeDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_themeDirty', value, bool)
    #  writes the data member bool QGraphsThemePrivate::m_themeDirty
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate12m_themeDirty', value,
    )

  @m_colorScheme.SET
  def _setM_colorScheme(self, value: QGraphsTheme.ColorScheme) -> None:
    """
    Writes Qt's data member 'QGraphsTheme::ColorScheme
    QGraphsThemePrivate::m_colorScheme'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphsTheme.ColorScheme):
      raise TypeException('m_colorScheme', value, QGraphsTheme.ColorScheme)
    #  writes the data member QGraphsTheme::ColorScheme
    #      QGraphsThemePrivate::m_colorScheme
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate13m_colorScheme', value.value,
    )

  @m_theme.SET
  def _setM_theme(self, value: QGraphsTheme.Theme) -> None:
    """
    Writes Qt's data member 'QGraphsTheme::Theme
    QGraphsThemePrivate::m_theme'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGraphsTheme.Theme):
      raise TypeException('m_theme', value, QGraphsTheme.Theme)
    #  writes the data member QGraphsTheme::Theme
    #      QGraphsThemePrivate::m_theme
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate7m_theme', value.value,
    )

  @m_colorStyle.SET
  def _setM_colorStyle(self, value: QGraphsTheme.ColorStyle) -> None:
    """
    Writes Qt's data member 'QGraphsTheme::ColorStyle
    QGraphsThemePrivate::m_colorStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGraphsTheme.ColorStyle):
      raise TypeException('m_colorStyle', value, QGraphsTheme.ColorStyle)
    #  writes the data member QGraphsTheme::ColorStyle
    #      QGraphsThemePrivate::m_colorStyle
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate12m_colorStyle', value.value,
    )

  @m_themeChildren.SET
  def _setM_themeChildren(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QGraphsThemePrivate::m_themeChildren'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_themeChildren', value, QList[QObject])
    #  writes the data member QList<QObject *>
    #      QGraphsThemePrivate::m_themeChildren
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate15m_themeChildren',
        self._valueOf(value),
    )

  @m_plotAreaBackgroundColor.SET
  def _setM_plotAreaBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_plotAreaBackgroundColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_plotAreaBackgroundColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_plotAreaBackgroundColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate25m_plotAreaBackgroundColor',
        self._valueOf(value),
    )

  @m_plotAreaBackgroundThemeColor.SET
  def _setM_plotAreaBackgroundThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_plotAreaBackgroundThemeColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_plotAreaBackgroundThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_plotAreaBackgroundThemeColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate30m_plotAreaBackgroundThemeColor',
        self._valueOf(value),
    )

  @m_backgroundVisibility.SET
  def _setM_backgroundVisibility(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemePrivate::m_backgroundVisibility'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_backgroundVisibility', value, bool)
    #  writes the data member bool
    #      QGraphsThemePrivate::m_backgroundVisibility
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate22m_backgroundVisibility', value,
    )

  @m_gridVisibility.SET
  def _setM_gridVisibility(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemePrivate::m_gridVisibility'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridVisibility', value, bool)
    #  writes the data member bool QGraphsThemePrivate::m_gridVisibility
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate16m_gridVisibility', value,
    )

  @m_backgroundColor.SET
  def _setM_backgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsThemePrivate::m_backgroundColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_backgroundColor', value, QColor)
    #  writes the data member QColor QGraphsThemePrivate::m_backgroundColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate17m_backgroundColor',
        self._valueOf(value),
    )

  @m_backgroundThemeColor.SET
  def _setM_backgroundThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_backgroundThemeColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_backgroundThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_backgroundThemeColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate22m_backgroundThemeColor',
        self._valueOf(value),
    )

  @m_plotAreaBackgroundVisibility.SET
  def _setM_plotAreaBackgroundVisibility(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemePrivate::m_plotAreaBackgroundVisibility'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_plotAreaBackgroundVisibility', value, bool)
    #  writes the data member bool
    #      QGraphsThemePrivate::m_plotAreaBackgroundVisibility
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate30m_plotAreaBackgroundVisibility',
        value,
    )

  @m_labelsVisibility.SET
  def _setM_labelsVisibility(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemePrivate::m_labelsVisibility'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelsVisibility', value, bool)
    #  writes the data member bool QGraphsThemePrivate::m_labelsVisibility
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate18m_labelsVisibility', value,
    )

  @m_labelBackgroundColor.SET
  def _setM_labelBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_labelBackgroundColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelBackgroundColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_labelBackgroundColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate22m_labelBackgroundColor',
        self._valueOf(value),
    )

  @m_labelBackgroundThemeColor.SET
  def _setM_labelBackgroundThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_labelBackgroundThemeColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelBackgroundThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_labelBackgroundThemeColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate27m_labelBackgroundThemeColor',
        self._valueOf(value),
    )

  @m_labelTextColor.SET
  def _setM_labelTextColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QGraphsThemePrivate::m_labelTextColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelTextColor', value, QColor)
    #  writes the data member QColor QGraphsThemePrivate::m_labelTextColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate16m_labelTextColor',
        self._valueOf(value),
    )

  @m_labelTextThemeColor.SET
  def _setM_labelTextThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_labelTextThemeColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_labelTextThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_labelTextThemeColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate21m_labelTextThemeColor',
        self._valueOf(value),
    )

  @m_labelBackgroundVisibility.SET
  def _setM_labelBackgroundVisibility(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemePrivate::m_labelBackgroundVisibility'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelBackgroundVisibility', value, bool)
    #  writes the data member bool
    #      QGraphsThemePrivate::m_labelBackgroundVisibility
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate27m_labelBackgroundVisibility',
        value,
    )

  @m_labelBorderVisibility.SET
  def _setM_labelBorderVisibility(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGraphsThemePrivate::m_labelBorderVisibility'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_labelBorderVisibility', value, bool)
    #  writes the data member bool
    #      QGraphsThemePrivate::m_labelBorderVisibility
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate23m_labelBorderVisibility', value,
    )

  @m_singleHighlightColor.SET
  def _setM_singleHighlightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_singleHighlightColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_singleHighlightColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_singleHighlightColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate22m_singleHighlightColor',
        self._valueOf(value),
    )

  @m_singleHighlightThemeColor.SET
  def _setM_singleHighlightThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_singleHighlightThemeColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_singleHighlightThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_singleHighlightThemeColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate27m_singleHighlightThemeColor',
        self._valueOf(value),
    )

  @m_multiHighlightColor.SET
  def _setM_multiHighlightColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_multiHighlightColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_multiHighlightColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_multiHighlightColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate21m_multiHighlightColor',
        self._valueOf(value),
    )

  @m_multiHighlightThemeColor.SET
  def _setM_multiHighlightThemeColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QGraphsThemePrivate::m_multiHighlightThemeColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_multiHighlightThemeColor', value, QColor)
    #  writes the data member QColor
    #      QGraphsThemePrivate::m_multiHighlightThemeColor
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate26m_multiHighlightThemeColor',
        self._valueOf(value),
    )

  @m_multiHighlightGradient.SET
  def _setM_multiHighlightGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_multiHighlightGradient'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException('m_multiHighlightGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QGraphsThemePrivate::m_multiHighlightGradient
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate24m_multiHighlightGradient',
        self._valueOf(value),
    )

  @m_multiHighlightThemeGradient.SET
  def _setM_multiHighlightThemeGradient(
      self,
      value: QLinearGradient,
  ) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_multiHighlightThemeGradient'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException(
          'm_multiHighlightThemeGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QGraphsThemePrivate::m_multiHighlightThemeGradient
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate29m_multiHighlightThemeGradient',
        self._valueOf(value),
    )

  @m_singleHighlightGradient.SET
  def _setM_singleHighlightGradient(self, value: QLinearGradient) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_singleHighlightGradient'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException(
          'm_singleHighlightGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QGraphsThemePrivate::m_singleHighlightGradient
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate25m_singleHighlightGradient',
        self._valueOf(value),
    )

  @m_singleHighlightThemeGradient.SET
  def _setM_singleHighlightThemeGradient(
      self,
      value: QLinearGradient,
  ) -> None:
    """
    Writes Qt's data member 'QLinearGradient
    QGraphsThemePrivate::m_singleHighlightThemeGradient'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if not isinstance(value, QLinearGradient):
      raise TypeException(
          'm_singleHighlightThemeGradient', value, QLinearGradient)
    #  writes the data member QLinearGradient
    #      QGraphsThemePrivate::m_singleHighlightThemeGradient
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate30m_singleHighlightThemeGradient',
        self._valueOf(value),
    )

  @m_labelFont.SET
  def _setM_labelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGraphsThemePrivate::m_labelFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_labelFont', value, QFont)
    #  writes the data member QFont QGraphsThemePrivate::m_labelFont
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate11m_labelFont',
        self._valueOf(value),
    )

  @m_seriesColors.SET
  def _setM_seriesColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_seriesColors'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('m_seriesColors', value, QList[QColor])
    #  writes the data member QList<QColor>
    #      QGraphsThemePrivate::m_seriesColors
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate14m_seriesColors',
        self._valueOf(value),
    )

  @m_seriesThemeColors.SET
  def _setM_seriesThemeColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_seriesThemeColors'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('m_seriesThemeColors', value, QList[QColor])
    #  writes the data member QList<QColor>
    #      QGraphsThemePrivate::m_seriesThemeColors
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate19m_seriesThemeColors',
        self._valueOf(value),
    )

  @m_borderColors.SET
  def _setM_borderColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_borderColors'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('m_borderColors', value, QList[QColor])
    #  writes the data member QList<QColor>
    #      QGraphsThemePrivate::m_borderColors
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate14m_borderColors',
        self._valueOf(value),
    )

  @m_borderThemeColors.SET
  def _setM_borderThemeColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor>
    QGraphsThemePrivate::m_borderThemeColors'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('m_borderThemeColors', value, QList[QColor])
    #  writes the data member QList<QColor>
    #      QGraphsThemePrivate::m_borderThemeColors
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate19m_borderThemeColors',
        self._valueOf(value),
    )

  @m_borderWidth.SET
  def _setM_borderWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphsThemePrivate::m_borderWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_borderWidth', value, int, float)
    #  writes the data member qreal QGraphsThemePrivate::m_borderWidth
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate13m_borderWidth', value,
    )

  @m_seriesGradients.SET
  def _setM_seriesGradients(self, value: QList[QLinearGradient]) -> None:
    """
    Writes Qt's data member 'QList<QLinearGradient>
    QGraphsThemePrivate::m_seriesGradients'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if isinstance(value, (list, tuple)):
      value = QList[QLinearGradient](value)
    if not isinstance(value, QList[QLinearGradient]):
      raise TypeException('m_seriesGradients', value, QList[QLinearGradient])
    #  writes the data member QList<QLinearGradient>
    #      QGraphsThemePrivate::m_seriesGradients
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate17m_seriesGradients',
        self._valueOf(value),
    )

  @m_seriesThemeGradients.SET
  def _setM_seriesThemeGradients(
      self,
      value: QList[QLinearGradient],
  ) -> None:
    """
    Writes Qt's data member 'QList<QLinearGradient>
    QGraphsThemePrivate::m_seriesThemeGradients'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLinearGradient
    if isinstance(value, (list, tuple)):
      value = QList[QLinearGradient](value)
    if not isinstance(value, QList[QLinearGradient]):
      raise TypeException(
          'm_seriesThemeGradients', value, QList[QLinearGradient])
    #  writes the data member QList<QLinearGradient>
    #      QGraphsThemePrivate::m_seriesThemeGradients
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate22m_seriesThemeGradients',
        self._valueOf(value),
    )

  @m_colors.SET
  def _setM_colors(self, value: QList[QQuickGraphsColor]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGraphsColor *>
    QGraphsThemePrivate::m_colors'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickGraphsColor
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGraphsColor](value)
    if not isinstance(value, QList[QQuickGraphsColor]):
      raise TypeException('m_colors', value, QList[QQuickGraphsColor])
    #  writes the data member QList<QQuickGraphsColor *>
    #      QGraphsThemePrivate::m_colors
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate8m_colors', self._valueOf(value),
    )

  @m_gradients.SET
  def _setM_gradients(self, value: QList[QQuickGradient]) -> None:
    """
    Writes Qt's data member 'QList<QQuickGradient *>
    QGraphsThemePrivate::m_gradients'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickGradient
    if isinstance(value, (list, tuple)):
      value = QList[QQuickGradient](value)
    if not isinstance(value, QList[QQuickGradient]):
      raise TypeException('m_gradients', value, QList[QQuickGradient])
    #  writes the data member QList<QQuickGradient *>
    #      QGraphsThemePrivate::m_gradients
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate11m_gradients',
        self._valueOf(value),
    )

  @m_singleHLQuickGradient.SET
  def _setM_singleHLQuickGradient(self, value: QQuickGradient) -> None:
    """
    Writes Qt's data member 'QQuickGradient *
    QGraphsThemePrivate::m_singleHLQuickGradient'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickGradient
    if not isinstance(value, (QQuickGradient, NoneType)):
      raise TypeException(
          'm_singleHLQuickGradient', value, QQuickGradient, NoneType)
    #  writes the data member QQuickGradient *
    #      QGraphsThemePrivate::m_singleHLQuickGradient
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate23m_singleHLQuickGradient',
        self._addressOf(value),
    )

  @m_multiHLQuickGradient.SET
  def _setM_multiHLQuickGradient(self, value: QQuickGradient) -> None:
    """
    Writes Qt's data member 'QQuickGradient *
    QGraphsThemePrivate::m_multiHLQuickGradient'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickGradient
    if not isinstance(value, (QQuickGradient, NoneType)):
      raise TypeException(
          'm_multiHLQuickGradient', value, QQuickGradient, NoneType)
    #  writes the data member QQuickGradient *
    #      QGraphsThemePrivate::m_multiHLQuickGradient
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate22m_multiHLQuickGradient',
        self._addressOf(value),
    )

  @m_axisXLabelFont.SET
  def _setM_axisXLabelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGraphsThemePrivate::m_axisXLabelFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_axisXLabelFont', value, QFont)
    #  writes the data member QFont QGraphsThemePrivate::m_axisXLabelFont
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate16m_axisXLabelFont',
        self._valueOf(value),
    )

  @m_axisYLabelFont.SET
  def _setM_axisYLabelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGraphsThemePrivate::m_axisYLabelFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_axisYLabelFont', value, QFont)
    #  writes the data member QFont QGraphsThemePrivate::m_axisYLabelFont
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate16m_axisYLabelFont',
        self._valueOf(value),
    )

  @m_axisZLabelFont.SET
  def _setM_axisZLabelFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QGraphsThemePrivate::m_axisZLabelFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_axisZLabelFont', value, QFont)
    #  writes the data member QFont QGraphsThemePrivate::m_axisZLabelFont
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate16m_axisZLabelFont',
        self._valueOf(value),
    )

  @m_grid.SET
  def _setM_grid(self, value: QGraphsLine) -> None:
    """
    Writes Qt's data member 'QGraphsLine QGraphsThemePrivate::m_grid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsLine
    if not isinstance(value, QGraphsLine):
      raise TypeException('m_grid', value, QGraphsLine)
    #  writes the data member QGraphsLine QGraphsThemePrivate::m_grid
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate6m_grid', self._valueOf(value),
    )

  @m_axisX.SET
  def _setM_axisX(self, value: QGraphsLine) -> None:
    """
    Writes Qt's data member 'QGraphsLine QGraphsThemePrivate::m_axisX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsLine
    if not isinstance(value, QGraphsLine):
      raise TypeException('m_axisX', value, QGraphsLine)
    #  writes the data member QGraphsLine QGraphsThemePrivate::m_axisX
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate7m_axisX', self._valueOf(value),
    )

  @m_axisY.SET
  def _setM_axisY(self, value: QGraphsLine) -> None:
    """
    Writes Qt's data member 'QGraphsLine QGraphsThemePrivate::m_axisY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsLine
    if not isinstance(value, QGraphsLine):
      raise TypeException('m_axisY', value, QGraphsLine)
    #  writes the data member QGraphsLine QGraphsThemePrivate::m_axisY
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate7m_axisY', self._valueOf(value),
    )

  @m_axisZ.SET
  def _setM_axisZ(self, value: QGraphsLine) -> None:
    """
    Writes Qt's data member 'QGraphsLine QGraphsThemePrivate::m_axisZ'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphsLine
    if not isinstance(value, QGraphsLine):
      raise TypeException('m_axisZ', value, QGraphsLine)
    #  writes the data member QGraphsLine QGraphsThemePrivate::m_axisZ
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate7m_axisZ', self._valueOf(value),
    )

  @m_dummyColors.SET
  def _setM_dummyColors(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemePrivate::m_dummyColors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dummyColors', value, bool)
    #  writes the data member bool QGraphsThemePrivate::m_dummyColors
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate13m_dummyColors', value,
    )

  @m_componentComplete.SET
  def _setM_componentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphsThemePrivate::m_componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_componentComplete', value, bool)
    #  writes the data member bool QGraphsThemePrivate::m_componentComplete
    self.uglySide.call(
        'ritual_set_19QGraphsThemePrivate19m_componentComplete', value,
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
    'QGraphsThemePrivate::QGraphsThemePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphsthemeprivate.html#QGraphsThemePrivate
    """
    #  QGraphsThemePrivate::QGraphsThemePrivate()
    self._noteCreation(QGraphsThemePrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN19QGraphsThemePrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphsTheme]:
    """
    Calls Qt's 'QGraphsTheme *QGraphsThemePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphsthemeprivate.html#q_func

    Returns
    -------

    Optional[QGraphsTheme]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphsTheme *QGraphsThemePrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QGraphsThemePrivate6q_funcEv')
    return QGraphsTheme._cuteAt(address)
