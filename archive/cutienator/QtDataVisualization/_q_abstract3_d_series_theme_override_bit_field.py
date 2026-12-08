"""
QAbstract3DSeriesThemeOverrideBitField binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qabstract3dseries_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstract3DSeriesThemeOverrideBitField to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAbstract3DSeriesThemeOverrideBitField(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstract3DSeriesThemeOverrideBitField: a plain
  Python object standing in front of one C++
  QAbstract3DSeriesThemeOverrideBitField.

  C++ hands a QAbstract3DSeriesThemeOverrideBitField around as a copy, so
  every C++ QAbstract3DSeriesThemeOverrideBitField behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QAbstract3DSeriesThemeOverrideBitField yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QAbstract3DSeriesThemeOverrideBitField that Python can read are attributes,
  7 in all: 'colorStyleOverride', 'baseColorOverride',
  'baseGradientOverride', 'singleHighlightColorOverride',
  'singleHighlightGradientOverride', 'multiHighlightColorOverride',
  'multiHighlightGradientOverride'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstract3DSeriesThemeOverrideBitField::
    ~QAbstract3DSeriesThemeOverrideBitField()': the destructor: Python
    removes its C++ QAbstract3DSeriesThemeOverrideBitField by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QAbstract3DSeriesThemeOverrideBitField is created at the first
    use, not by 'QAbstract3DSeriesThemeOverrideBitField(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstract3DSeriesThemeOverrideBitField back gives a
    copy the ritual made for Python, in a new cute
    QAbstract3DSeriesThemeOverrideBitField.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstract3DSeriesThemeOverrideBitField'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'

  #  Qt's '~QAbstract3DSeriesThemeOverrideBitField()'. Naming it makes this a
  #  value class: Python owns every C++
  #  QAbstract3DSeriesThemeOverrideBitField behind a cute one, and removes it
  #  by this ritual.
  __delete_ritual__ = 'ritual_ZN38QAbstract3DSeriesThemeOverrideBitFieldD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstract3DSeriesThemeOverrideBitField, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  colorStyleOverride = Field()
  baseColorOverride = Field()
  baseGradientOverride = Field()
  singleHighlightColorOverride = Field()
  singleHighlightGradientOverride = Field()
  multiHighlightColorOverride = Field()
  multiHighlightGradientOverride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @colorStyleOverride.GET
  def _getColorStyleOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::colorStyleOverride'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesThemeOverrideBitField::colorStyleOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField18colorStyleOve'
        'rride',
    )

  @baseColorOverride.GET
  def _getBaseColorOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::baseColorOverride'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesThemeOverrideBitField::baseColorOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField17baseColorOver'
        'ride',
    )

  @baseGradientOverride.GET
  def _getBaseGradientOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::baseGradientOverride'.
    """
    #  reads the data member bool
    #      QAbstract3DSeriesThemeOverrideBitField::baseGradientOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField20baseGradientO'
        'verride',
    )

  @singleHighlightColorOverride.GET
  def _getSingleHighlightColorOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::singleHighlightColorOverride'.
    """
    #  reads the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      singleHighlightColorOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField28singleHighlig'
        'htColorOverride',
    )

  @singleHighlightGradientOverride.GET
  def _getSingleHighlightGradientOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::singleHighlightGradientOverride'.
    """
    #  reads the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      singleHighlightGradientOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField31singleHighlig'
        'htGradientOverride',
    )

  @multiHighlightColorOverride.GET
  def _getMultiHighlightColorOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::multiHighlightColorOverride'.
    """
    #  reads the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      multiHighlightColorOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField27multiHighligh'
        'tColorOverride',
    )

  @multiHighlightGradientOverride.GET
  def _getMultiHighlightGradientOverride(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::multiHighlightGradientOverride'.
    """
    #  reads the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      multiHighlightGradientOverride
    return self.uglySide.call(
        'ritual_get_38QAbstract3DSeriesThemeOverrideBitField30multiHighligh'
        'tGradientOverride',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @colorStyleOverride.SET
  def _setColorStyleOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::colorStyleOverride'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorStyleOverride', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesThemeOverrideBitField::colorStyleOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField18colorStyleOve'
        'rride',
        value,
    )

  @baseColorOverride.SET
  def _setBaseColorOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::baseColorOverride'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseColorOverride', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesThemeOverrideBitField::baseColorOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField17baseColorOver'
        'ride',
        value,
    )

  @baseGradientOverride.SET
  def _setBaseGradientOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::baseGradientOverride'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('baseGradientOverride', value, bool)
    #  writes the data member bool
    #      QAbstract3DSeriesThemeOverrideBitField::baseGradientOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField20baseGradientO'
        'verride',
        value,
    )

  @singleHighlightColorOverride.SET
  def _setSingleHighlightColorOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::singleHighlightColorOverride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightColorOverride', value, bool)
    #  writes the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      singleHighlightColorOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField28singleHighlig'
        'htColorOverride',
        value,
    )

  @singleHighlightGradientOverride.SET
  def _setSingleHighlightGradientOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::singleHighlightGradientOverride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('singleHighlightGradientOverride', value, bool)
    #  writes the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      singleHighlightGradientOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField31singleHighlig'
        'htGradientOverride',
        value,
    )

  @multiHighlightColorOverride.SET
  def _setMultiHighlightColorOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::multiHighlightColorOverride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightColorOverride', value, bool)
    #  writes the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      multiHighlightColorOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField27multiHighligh'
        'tColorOverride',
        value,
    )

  @multiHighlightGradientOverride.SET
  def _setMultiHighlightGradientOverride(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DSeriesThemeOverrideBitField::multiHighlightGradientOverride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multiHighlightGradientOverride', value, bool)
    #  writes the data member bool QAbstract3DSeriesThemeOverrideBitField::
    #      multiHighlightGradientOverride
    self.uglySide.call(
        'ritual_set_38QAbstract3DSeriesThemeOverrideBitField30multiHighligh'
        'tGradientOverride',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstract3DSeriesThemeOverrideBitField:
    """
    Gives a new QAbstract3DSeriesThemeOverrideBitField made by Qt's copy
    constructor: a C++ QAbstract3DSeriesThemeOverrideBitField of its own,
    which Python owns, holding what this one holds.
    """
    return QAbstract3DSeriesThemeOverrideBitField(self)

  def __deepcopy__(self, memo: dict) -> QAbstract3DSeriesThemeOverrideBitField:
    """As '__copy__': C++ copies a QAbstract3DSeriesThemeOverrideBitField whole."""
    return QAbstract3DSeriesThemeOverrideBitField(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QAbstract3DSeriesThemeOverrideBitField::
    QAbstract3DSeriesThemeOverrideBitField()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesthemeoverridebitfield.html
    """
    #  QAbstract3DSeriesThemeOverrideBitField::
    #      QAbstract3DSeriesThemeOverrideBitField()
    self._noteCreation(
        QAbstract3DSeriesThemeOverrideBitField, lambda: Rituals.callFrom(
            'QtDataVisualization',
            'ritual_ZN38QAbstract3DSeriesThemeOverrideBitFieldC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QAbstract3DSeriesThemeOverrideBitField) -> None:
    """
    Notes what was given, for Qt's 'QAbstract3DSeriesThemeOverrideBitField::
    QAbstract3DSeriesThemeOverrideBitField(const
    QAbstract3DSeriesThemeOverrideBitField &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dseriesthemeoverridebitfield.html

    Parameters
    ----------

    other : QAbstract3DSeriesThemeOverrideBitField
      Passed on as a value: Qt reads the C++
      QAbstract3DSeriesThemeOverrideBitField, which stays Python's own.
    """
    #  QAbstract3DSeriesThemeOverrideBitField::
    #      QAbstract3DSeriesThemeOverrideBitField(const
    #      QAbstract3DSeriesThemeOverrideBitField &other)
    self._noteCreation(
        QAbstract3DSeriesThemeOverrideBitField, lambda: Rituals.callFrom(
            'QtDataVisualization',
            'ritual_ZN38QAbstract3DSeriesThemeOverrideBitFieldC1ERKS_',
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
