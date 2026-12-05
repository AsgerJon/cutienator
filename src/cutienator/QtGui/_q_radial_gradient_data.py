"""
QRadialGradientData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QRadialGradientData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRadialGradientData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRadialGradientData: a plain Python object standing
  in front of one C++ QRadialGradientData.

  C++ hands a QRadialGradientData around as a copy, so every C++
  QRadialGradientData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRadialGradientData yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRadialGradientData::~QRadialGradientData()': the destructor:
    Python removes its C++ QRadialGradientData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRadialGradientData is created at the first use, not by
    'QRadialGradientData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRadialGradientData back gives a copy the ritual made
    for Python, in a new cute QRadialGradientData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRadialGradientData'

  #  Qt's '~QRadialGradientData()'. Naming it makes this a value class:
  #  Python owns every C++ QRadialGradientData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QRadialGradientDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRadialGradientData:
    """
    Gives a new QRadialGradientData made by Qt's copy constructor: a C++
    QRadialGradientData of its own, which Python owns, holding what this one
    holds.
    """
    return QRadialGradientData(self)

  def __deepcopy__(self, memo: dict) -> QRadialGradientData:
    """As '__copy__': C++ copies a QRadialGradientData whole."""
    return QRadialGradientData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRadialGradientData::QRadialGradientData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qradialgradientdata.html#QRadialGradientData
    """
    #  QRadialGradientData::QRadialGradientData()
    self._noteCreation(QRadialGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRadialGradientDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRadialGradientData) -> None:
    """
    Notes what was given, for Qt's
    'QRadialGradientData::QRadialGradientData(const QRadialGradientData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qradialgradientdata.html#QRadialGradientData

    Parameters
    ----------

    other : QRadialGradientData
      Passed on as a value: Qt reads the C++ QRadialGradientData, which stays
      Python's own.
    """
    #  QRadialGradientData::QRadialGradientData(const QRadialGradientData
    #      &other)
    self._noteCreation(QRadialGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRadialGradientDataC1ERKS_',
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
