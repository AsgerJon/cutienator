"""
QLinearGradientData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdrawhelper_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QLinearGradientData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QLinearGradientData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLinearGradientData: a plain Python object standing
  in front of one C++ QLinearGradientData.

  C++ hands a QLinearGradientData around as a copy, so every C++
  QLinearGradientData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QLinearGradientData yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLinearGradientData::~QLinearGradientData()': the destructor:
    Python removes its C++ QLinearGradientData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QLinearGradientData is created at the first use, not by
    'QLinearGradientData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLinearGradientData back gives a copy the ritual made
    for Python, in a new cute QLinearGradientData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLinearGradientData'

  #  Qt's '~QLinearGradientData()'. Naming it makes this a value class:
  #  Python owns every C++ QLinearGradientData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QLinearGradientDataD1Ev'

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

  def __copy__(self) -> QLinearGradientData:
    """
    Gives a new QLinearGradientData made by Qt's copy constructor: a C++
    QLinearGradientData of its own, which Python owns, holding what this one
    holds.
    """
    return QLinearGradientData(self)

  def __deepcopy__(self, memo: dict) -> QLinearGradientData:
    """As '__copy__': C++ copies a QLinearGradientData whole."""
    return QLinearGradientData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QLinearGradientData::QLinearGradientData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineargradientdata.html#QLinearGradientData
    """
    #  QLinearGradientData::QLinearGradientData()
    self._noteCreation(QLinearGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QLinearGradientDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLinearGradientData) -> None:
    """
    Notes what was given, for Qt's
    'QLinearGradientData::QLinearGradientData(const QLinearGradientData
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineargradientdata.html#QLinearGradientData

    Parameters
    ----------

    other : QLinearGradientData
      Passed on as a value: Qt reads the C++ QLinearGradientData, which stays
      Python's own.
    """
    #  QLinearGradientData::QLinearGradientData(const QLinearGradientData
    #      &other)
    self._noteCreation(QLinearGradientData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QLinearGradientDataC1ERKS_',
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
