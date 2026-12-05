"""
QSSGRenderCameraConfiguration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderCameraConfiguration to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class QSSGRenderCameraConfiguration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderCameraConfiguration: a plain Python object
  standing in front of one C++ QSSGRenderCameraConfiguration.

  C++ hands a QSSGRenderCameraConfiguration around as a copy, so every C++
  QSSGRenderCameraConfiguration behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGRenderCameraConfiguration yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderCameraConfiguration that Python can read are attributes, 2 in
  all: 'dpr', 'ssaaMultiplier'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderCameraConfiguration::~QSSGRenderCameraConfiguration()':
    the destructor: Python removes its C++ QSSGRenderCameraConfiguration by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGRenderCameraConfiguration is created at the first use, not by
    'QSSGRenderCameraConfiguration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderCameraConfiguration back gives a copy the
    ritual made for Python, in a new cute QSSGRenderCameraConfiguration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderCameraConfiguration'

  #  Qt's '~QSSGRenderCameraConfiguration()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderCameraConfiguration behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QSSGRenderCameraConfigurationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderCameraConfiguration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  dpr = Field()
  ssaaMultiplier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderCameraConfiguration::dpr'.
    """
    #  reads the data member float QSSGRenderCameraConfiguration::dpr
    return self.uglySide.call(
        'ritual_get_29QSSGRenderCameraConfiguration3dpr',
    )

  @ssaaMultiplier.GET
  def _getSsaaMultiplier(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderCameraConfiguration::ssaaMultiplier'.
    """
    #  reads the data member float
    #      QSSGRenderCameraConfiguration::ssaaMultiplier
    return self.uglySide.call(
        'ritual_get_29QSSGRenderCameraConfiguration14ssaaMultiplier',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderCameraConfiguration::dpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member float QSSGRenderCameraConfiguration::dpr
    self.uglySide.call(
        'ritual_set_29QSSGRenderCameraConfiguration3dpr', value,
    )

  @ssaaMultiplier.SET
  def _setSsaaMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderCameraConfiguration::ssaaMultiplier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('ssaaMultiplier', value, int, float)
    #  writes the data member float
    #      QSSGRenderCameraConfiguration::ssaaMultiplier
    self.uglySide.call(
        'ritual_set_29QSSGRenderCameraConfiguration14ssaaMultiplier', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderCameraConfiguration:
    """
    Gives a new QSSGRenderCameraConfiguration made by Qt's copy constructor:
    a C++ QSSGRenderCameraConfiguration of its own, which Python owns,
    holding what this one holds.
    """
    return QSSGRenderCameraConfiguration(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderCameraConfiguration:
    """As '__copy__': C++ copies a QSSGRenderCameraConfiguration whole."""
    return QSSGRenderCameraConfiguration(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderCameraConfiguration::QSSGRenderCameraConfiguration()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercameraconfiguration.html
    """
    #  QSSGRenderCameraConfiguration::QSSGRenderCameraConfiguration()
    self._noteCreation(
        QSSGRenderCameraConfiguration, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN29QSSGRenderCameraConfigurationC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderCameraConfiguration) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderCameraConfiguration::QSSGRenderCameraConfiguration(const
    QSSGRenderCameraConfiguration &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercameraconfiguration.html

    Parameters
    ----------

    other : QSSGRenderCameraConfiguration
      Passed on as a value: Qt reads the C++ QSSGRenderCameraConfiguration,
      which stays Python's own.
    """
    #  QSSGRenderCameraConfiguration::QSSGRenderCameraConfiguration(const
    #      QSSGRenderCameraConfiguration &other)
    self._noteCreation(
        QSSGRenderCameraConfiguration, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN29QSSGRenderCameraConfigurationC1ERKS_',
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
