"""
QRhiNullNativeHandles binding of the Qt C++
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
from . import QRhiNativeHandles


class QRhiNullNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiNullNativeHandles: a plain Python object standing
  in front of one C++ QRhiNullNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's QRhiNullNativeHandles
  is built on Qt's QRhiNativeHandles, and has everything that class has.

  C++ hands a QRhiNullNativeHandles around as a copy, so every C++
  QRhiNullNativeHandles behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiNullNativeHandles yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiNullNativeHandles::~QRhiNullNativeHandles()': the destructor:
    Python removes its C++ QRhiNullNativeHandles by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiNullNativeHandles is created at the first use, not by
    'QRhiNullNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiNullNativeHandles back gives a copy the ritual
    made for Python, in a new cute QRhiNullNativeHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiNullNativeHandles'

  #  Qt's '~QRhiNullNativeHandles()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiNullNativeHandles behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QRhiNullNativeHandlesD1Ev'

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

  def __copy__(self) -> QRhiNullNativeHandles:
    """
    Gives a new QRhiNullNativeHandles made by Qt's copy constructor: a C++
    QRhiNullNativeHandles of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiNullNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiNullNativeHandles:
    """As '__copy__': C++ copies a QRhiNullNativeHandles whole."""
    return QRhiNullNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiNullNativeHandles::QRhiNullNativeHandles()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhinullnativehandles.html#QRhiNullNativeHandles
    """
    #  QRhiNullNativeHandles::QRhiNullNativeHandles()
    self._noteCreation(QRhiNullNativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QRhiNullNativeHandlesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiNullNativeHandles) -> None:
    """
    Notes what was given, for Qt's
    'QRhiNullNativeHandles::QRhiNullNativeHandles(const QRhiNullNativeHandles
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhinullnativehandles.html#QRhiNullNativeHandles

    Parameters
    ----------

    other : QRhiNullNativeHandles
      Passed on as a value: Qt reads the C++ QRhiNullNativeHandles, which
      stays Python's own.
    """
    #  QRhiNullNativeHandles::QRhiNullNativeHandles(const
    #      QRhiNullNativeHandles &other)
    self._noteCreation(QRhiNullNativeHandles, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QRhiNullNativeHandlesC1ERKS_',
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
