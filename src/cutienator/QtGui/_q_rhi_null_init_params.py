"""
QRhiNullInitParams binding of the Qt C++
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


class QRhiNullInitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiNullInitParams: a plain Python object standing in
  front of one C++ QRhiNullInitParams.

  It is built on the cute 'QRhiInitParams', as Qt's QRhiNullInitParams is
  built on Qt's QRhiInitParams, and has everything that class has.

  C++ hands a QRhiNullInitParams around as a copy, so every C++
  QRhiNullInitParams behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiNullInitParams yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiNullInitParams::~QRhiNullInitParams()': the destructor: Python
    removes its C++ QRhiNullInitParams by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRhiNullInitParams is created at the first use, not by
    'QRhiNullInitParams(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiNullInitParams back gives a copy the ritual made
    for Python, in a new cute QRhiNullInitParams.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiNullInitParams'

  #  Qt's '~QRhiNullInitParams()'. Naming it makes this a value class: Python
  #  owns every C++ QRhiNullInitParams behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QRhiNullInitParamsD1Ev'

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

  def __copy__(self) -> QRhiNullInitParams:
    """
    Gives a new QRhiNullInitParams made by Qt's copy constructor: a C++
    QRhiNullInitParams of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiNullInitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiNullInitParams:
    """As '__copy__': C++ copies a QRhiNullInitParams whole."""
    return QRhiNullInitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiNullInitParams::QRhiNullInitParams()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhinullinitparams.html#QRhiNullInitParams
    """
    #  QRhiNullInitParams::QRhiNullInitParams()
    self._noteCreation(QRhiNullInitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QRhiNullInitParamsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiNullInitParams) -> None:
    """
    Notes what was given, for Qt's
    'QRhiNullInitParams::QRhiNullInitParams(const QRhiNullInitParams
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhinullinitparams.html#QRhiNullInitParams

    Parameters
    ----------

    other : QRhiNullInitParams
      Passed on as a value: Qt reads the C++ QRhiNullInitParams, which stays
      Python's own.
    """
    #  QRhiNullInitParams::QRhiNullInitParams(const QRhiNullInitParams
    #      &other)
    self._noteCreation(QRhiNullInitParams, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QRhiNullInitParamsC1ERKS_',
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
