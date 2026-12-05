"""
QSSGAmbientOcclusionSettings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgaosettings_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSSGAmbientOcclusionSettings to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGAmbientOcclusionSettings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGAmbientOcclusionSettings: a plain Python object
  standing in front of one C++ QSSGAmbientOcclusionSettings.

  C++ hands a QSSGAmbientOcclusionSettings around as a copy, so every C++
  QSSGAmbientOcclusionSettings behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGAmbientOcclusionSettings yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGAmbientOcclusionSettings that Python can read are attributes, 6 in all:
  'aoStrength', 'aoDistance', 'aoSoftness', 'aoBias', 'aoSamplerate',
  'aoDither'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGAmbientOcclusionSettings::~QSSGAmbientOcclusionSettings()': the
    destructor: Python removes its C++ QSSGAmbientOcclusionSettings by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGAmbientOcclusionSettings is created at the first use, not by
    'QSSGAmbientOcclusionSettings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGAmbientOcclusionSettings back gives a copy the
    ritual made for Python, in a new cute QSSGAmbientOcclusionSettings.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGAmbientOcclusionSettings'

  #  Qt's '~QSSGAmbientOcclusionSettings()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGAmbientOcclusionSettings behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QSSGAmbientOcclusionSettingsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGAmbientOcclusionSettings, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  aoStrength = Field()
  aoDistance = Field()
  aoSoftness = Field()
  aoBias = Field()
  aoSamplerate = Field()
  aoDither = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @aoStrength.GET
  def _getAoStrength(self) -> float:
    """
    Reads Qt's data member 'float QSSGAmbientOcclusionSettings::aoStrength'.
    """
    #  reads the data member float QSSGAmbientOcclusionSettings::aoStrength
    return self.uglySide.call(
        'ritual_get_28QSSGAmbientOcclusionSettings10aoStrength',
    )

  @aoDistance.GET
  def _getAoDistance(self) -> float:
    """
    Reads Qt's data member 'float QSSGAmbientOcclusionSettings::aoDistance'.
    """
    #  reads the data member float QSSGAmbientOcclusionSettings::aoDistance
    return self.uglySide.call(
        'ritual_get_28QSSGAmbientOcclusionSettings10aoDistance',
    )

  @aoSoftness.GET
  def _getAoSoftness(self) -> float:
    """
    Reads Qt's data member 'float QSSGAmbientOcclusionSettings::aoSoftness'.
    """
    #  reads the data member float QSSGAmbientOcclusionSettings::aoSoftness
    return self.uglySide.call(
        'ritual_get_28QSSGAmbientOcclusionSettings10aoSoftness',
    )

  @aoBias.GET
  def _getAoBias(self) -> float:
    """
    Reads Qt's data member 'float QSSGAmbientOcclusionSettings::aoBias'.
    """
    #  reads the data member float QSSGAmbientOcclusionSettings::aoBias
    return self.uglySide.call(
        'ritual_get_28QSSGAmbientOcclusionSettings6aoBias',
    )

  @aoSamplerate.GET
  def _getAoSamplerate(self) -> int:
    """
    Reads Qt's data member 'qint32
    QSSGAmbientOcclusionSettings::aoSamplerate'.
    """
    #  reads the data member qint32
    #      QSSGAmbientOcclusionSettings::aoSamplerate
    return self.uglySide.call(
        'ritual_get_28QSSGAmbientOcclusionSettings12aoSamplerate',
    )

  @aoDither.GET
  def _getAoDither(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGAmbientOcclusionSettings::aoDither'.
    """
    #  reads the data member bool QSSGAmbientOcclusionSettings::aoDither
    return self.uglySide.call(
        'ritual_get_28QSSGAmbientOcclusionSettings8aoDither',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @aoStrength.SET
  def _setAoStrength(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGAmbientOcclusionSettings::aoStrength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoStrength', value, int, float)
    #  writes the data member float QSSGAmbientOcclusionSettings::aoStrength
    self.uglySide.call(
        'ritual_set_28QSSGAmbientOcclusionSettings10aoStrength', value,
    )

  @aoDistance.SET
  def _setAoDistance(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGAmbientOcclusionSettings::aoDistance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoDistance', value, int, float)
    #  writes the data member float QSSGAmbientOcclusionSettings::aoDistance
    self.uglySide.call(
        'ritual_set_28QSSGAmbientOcclusionSettings10aoDistance', value,
    )

  @aoSoftness.SET
  def _setAoSoftness(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGAmbientOcclusionSettings::aoSoftness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoSoftness', value, int, float)
    #  writes the data member float QSSGAmbientOcclusionSettings::aoSoftness
    self.uglySide.call(
        'ritual_set_28QSSGAmbientOcclusionSettings10aoSoftness', value,
    )

  @aoBias.SET
  def _setAoBias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGAmbientOcclusionSettings::aoBias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('aoBias', value, int, float)
    #  writes the data member float QSSGAmbientOcclusionSettings::aoBias
    self.uglySide.call(
        'ritual_set_28QSSGAmbientOcclusionSettings6aoBias', value,
    )

  @aoSamplerate.SET
  def _setAoSamplerate(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QSSGAmbientOcclusionSettings::aoSamplerate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('aoSamplerate', value, int)
    #  writes the data member qint32
    #      QSSGAmbientOcclusionSettings::aoSamplerate
    self.uglySide.call(
        'ritual_set_28QSSGAmbientOcclusionSettings12aoSamplerate', value,
    )

  @aoDither.SET
  def _setAoDither(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGAmbientOcclusionSettings::aoDither'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('aoDither', value, bool)
    #  writes the data member bool QSSGAmbientOcclusionSettings::aoDither
    self.uglySide.call(
        'ritual_set_28QSSGAmbientOcclusionSettings8aoDither', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGAmbientOcclusionSettings:
    """
    Gives a new QSSGAmbientOcclusionSettings made by Qt's copy constructor: a
    C++ QSSGAmbientOcclusionSettings of its own, which Python owns, holding
    what this one holds.
    """
    return QSSGAmbientOcclusionSettings(self)

  def __deepcopy__(self, memo: dict) -> QSSGAmbientOcclusionSettings:
    """As '__copy__': C++ copies a QSSGAmbientOcclusionSettings whole."""
    return QSSGAmbientOcclusionSettings(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAmbientOcclusionSettings::QSSGAmbientOcclusionSettings()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgambientocclusionsettings.html
    """
    #  QSSGAmbientOcclusionSettings::QSSGAmbientOcclusionSettings()
    self._noteCreation(
        QSSGAmbientOcclusionSettings, lambda: Rituals.callFrom(
            'QtQuick3DUtils', 'ritual_ZN28QSSGAmbientOcclusionSettingsC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGAmbientOcclusionSettings) -> None:
    """
    Notes what was given, for Qt's
    'QSSGAmbientOcclusionSettings::QSSGAmbientOcclusionSettings(const
    QSSGAmbientOcclusionSettings &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgambientocclusionsettings.html

    Parameters
    ----------

    other : QSSGAmbientOcclusionSettings
      Passed on as a value: Qt reads the C++ QSSGAmbientOcclusionSettings,
      which stays Python's own.
    """
    #  QSSGAmbientOcclusionSettings::QSSGAmbientOcclusionSettings(const
    #      QSSGAmbientOcclusionSettings &other)
    self._noteCreation(
        QSSGAmbientOcclusionSettings, lambda: Rituals.callFrom(
            'QtQuick3DUtils',
            'ritual_ZN28QSSGAmbientOcclusionSettingsC1ERKS_',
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
