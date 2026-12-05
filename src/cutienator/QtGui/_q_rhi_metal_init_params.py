"""
QRhiMetalInitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRhiInitParams


class QRhiMetalInitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiMetalInitParams: a plain Python object standing
  in front of one C++ QRhiMetalInitParams.

  It is built on the cute 'QRhiInitParams', as Qt's QRhiMetalInitParams is
  built on Qt's QRhiInitParams, and has everything that class has.

  C++ hands a QRhiMetalInitParams around as a copy, so every C++
  QRhiMetalInitParams behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiMetalInitParams yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiMetalInitParams::~QRhiMetalInitParams()': the destructor:
    Python removes its C++ QRhiMetalInitParams by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiMetalInitParams is created at the first use, not by
    'QRhiMetalInitParams(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiMetalInitParams back gives a copy the ritual made
    for Python, in a new cute QRhiMetalInitParams.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiMetalInitParams'

  #  Qt's '~QRhiMetalInitParams()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiMetalInitParams behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QRhiMetalInitParamsD1Ev'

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

  def __copy__(self) -> QRhiMetalInitParams:
    """
    Gives a new QRhiMetalInitParams made by Qt's copy constructor: a C++
    QRhiMetalInitParams of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiMetalInitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalInitParams:
    """As '__copy__': C++ copies a QRhiMetalInitParams whole."""
    return QRhiMetalInitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiMetalInitParams::QRhiMetalInitParams()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalinitparams.html#QRhiMetalInitParams
    """
    #  QRhiMetalInitParams::QRhiMetalInitParams()
    self._noteCreation(QRhiMetalInitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiMetalInitParamsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiMetalInitParams) -> None:
    """
    Notes what was given, for Qt's
    'QRhiMetalInitParams::QRhiMetalInitParams(const QRhiMetalInitParams
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalinitparams.html#QRhiMetalInitParams

    Parameters
    ----------

    other : QRhiMetalInitParams
      Passed on as a value: Qt reads the C++ QRhiMetalInitParams, which stays
      Python's own.
    """
    #  QRhiMetalInitParams::QRhiMetalInitParams(const QRhiMetalInitParams
    #      &other)
    self._noteCreation(QRhiMetalInitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QRhiMetalInitParamsC1ERKS_',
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
