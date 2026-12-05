"""
QRhiSwapChainProxyData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRhiSwapChainProxyData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiSwapChainProxyData: a plain Python object
  standing in front of one C++ QRhiSwapChainProxyData.

  C++ hands a QRhiSwapChainProxyData around as a copy, so every C++
  QRhiSwapChainProxyData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiSwapChainProxyData yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiSwapChainProxyData::~QRhiSwapChainProxyData()': the destructor:
    Python removes its C++ QRhiSwapChainProxyData by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QRhiSwapChainProxyData is created at the first use, not by
    'QRhiSwapChainProxyData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiSwapChainProxyData back gives a copy the ritual
    made for Python, in a new cute QRhiSwapChainProxyData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiSwapChainProxyData'

  #  Qt's '~QRhiSwapChainProxyData()'. Naming it makes this a value class:
  #  Python owns every C++ QRhiSwapChainProxyData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QRhiSwapChainProxyDataD1Ev'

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

  def __copy__(self) -> QRhiSwapChainProxyData:
    """
    Gives a new QRhiSwapChainProxyData made by Qt's copy constructor: a C++
    QRhiSwapChainProxyData of its own, which Python owns, holding what this
    one holds.
    """
    return QRhiSwapChainProxyData(self)

  def __deepcopy__(self, memo: dict) -> QRhiSwapChainProxyData:
    """As '__copy__': C++ copies a QRhiSwapChainProxyData whole."""
    return QRhiSwapChainProxyData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiSwapChainProxyData::QRhiSwapChainProxyData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiswapchainproxydata.html#QRhiSwapChainProxyData
    """
    #  QRhiSwapChainProxyData::QRhiSwapChainProxyData()
    self._noteCreation(QRhiSwapChainProxyData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiSwapChainProxyDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiSwapChainProxyData) -> None:
    """
    Notes what was given, for Qt's
    'QRhiSwapChainProxyData::QRhiSwapChainProxyData(const
    QRhiSwapChainProxyData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhiswapchainproxydata.html#QRhiSwapChainProxyData

    Parameters
    ----------

    other : QRhiSwapChainProxyData
      Passed on as a value: Qt reads the C++ QRhiSwapChainProxyData, which
      stays Python's own.
    """
    #  QRhiSwapChainProxyData::QRhiSwapChainProxyData(const
    #      QRhiSwapChainProxyData &other)
    self._noteCreation(QRhiSwapChainProxyData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN22QRhiSwapChainProxyDataC1ERKS_',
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
