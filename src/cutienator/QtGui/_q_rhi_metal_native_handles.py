"""
QRhiMetalNativeHandles binding of the Qt C++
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


class QRhiMetalNativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiMetalNativeHandles: a plain Python object
  standing in front of one C++ QRhiMetalNativeHandles.

  It is built on the cute 'QRhiNativeHandles', as Qt's QRhiMetalNativeHandles
  is built on Qt's QRhiNativeHandles, and has everything that class has.

  C++ hands a QRhiMetalNativeHandles around as a copy, so every C++
  QRhiMetalNativeHandles behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiMetalNativeHandles yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiMetalNativeHandles::~QRhiMetalNativeHandles()': the destructor:
    Python removes its C++ QRhiMetalNativeHandles by it, and has no other use
    for it.
  - Qt's 'reads the data member MTLDevice * QRhiMetalNativeHandles::dev':
    gives 'MTLDevice', which has no cute class yet.
  - Qt's 'reads the data member MTLCommandQueue *
    QRhiMetalNativeHandles::cmdQueue': gives 'MTLCommandQueue', which has no
    cute class yet.

  What to expect
  --------------

  - The C++ QRhiMetalNativeHandles is created at the first use, not by
    'QRhiMetalNativeHandles(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiMetalNativeHandles back gives a copy the ritual
    made for Python, in a new cute QRhiMetalNativeHandles.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiMetalNativeHandles'

  #  Qt's '~QRhiMetalNativeHandles()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiMetalNativeHandles behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QRhiMetalNativeHandlesD1Ev'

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

  def __copy__(self) -> QRhiMetalNativeHandles:
    """
    Gives a new QRhiMetalNativeHandles made by Qt's copy constructor: a C++
    QRhiMetalNativeHandles of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiMetalNativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalNativeHandles:
    """As '__copy__': C++ copies a QRhiMetalNativeHandles whole."""
    return QRhiMetalNativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiMetalNativeHandles::QRhiMetalNativeHandles()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalnativehandles.html#QRhiMetalNativeHandles
    """
    #  QRhiMetalNativeHandles::QRhiMetalNativeHandles()
    self._noteCreation(QRhiMetalNativeHandles, lambda: Rituals.call(
        'ritual_ZN22QRhiMetalNativeHandlesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiMetalNativeHandles) -> None:
    """
    Notes what was given, for Qt's
    'QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
    QRhiMetalNativeHandles &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhimetalnativehandles.html#QRhiMetalNativeHandles

    Parameters
    ----------

    other : QRhiMetalNativeHandles
      Passed on as a value: Qt reads the C++ QRhiMetalNativeHandles, which
      stays Python's own.
    """
    #  QRhiMetalNativeHandles::QRhiMetalNativeHandles(const
    #      QRhiMetalNativeHandles &other)
    self._noteCreation(QRhiMetalNativeHandles, lambda: Rituals.call(
        'ritual_ZN22QRhiMetalNativeHandlesC1ERKS_', self._valueOf(other),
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
