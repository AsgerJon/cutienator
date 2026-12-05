"""
QBluetoothHostInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothhostinfo_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBluetoothHostInfoPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QBluetoothHostInfoPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBluetoothHostInfoPrivate: a plain Python object
  standing in front of one C++ QBluetoothHostInfoPrivate.

  C++ hands a QBluetoothHostInfoPrivate around as a copy, so every C++
  QBluetoothHostInfoPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QBluetoothHostInfoPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QBluetoothHostInfoPrivate that Python can read are attributes, 2 in all:
  'm_address', 'm_name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBluetoothHostInfoPrivate::~QBluetoothHostInfoPrivate()': the
    destructor: Python removes its C++ QBluetoothHostInfoPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QBluetoothHostInfoPrivate is created at the first use, not by
    'QBluetoothHostInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBluetoothHostInfoPrivate back gives a copy the
    ritual made for Python, in a new cute QBluetoothHostInfoPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBluetoothHostInfoPrivate'

  #  Qt's '~QBluetoothHostInfoPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QBluetoothHostInfoPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QBluetoothHostInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBluetoothHostInfoPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_address = Field()
  m_name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_address.GET
  def _getM_address(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QBluetoothHostInfoPrivate::m_address' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QBluetoothHostInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBluetoothAddress
    #      QBluetoothHostInfoPrivate::m_address
    address = self.uglySide.call(
        'ritual_get_25QBluetoothHostInfoPrivate9m_address',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString QBluetoothHostInfoPrivate::m_name'.
    """
    #  reads the data member QString QBluetoothHostInfoPrivate::m_name
    return self.uglySide.call(
        'ritual_get_25QBluetoothHostInfoPrivate6m_name',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_address.SET
  def _setM_address(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QBluetoothHostInfoPrivate::m_address'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('m_address', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QBluetoothHostInfoPrivate::m_address
    self.uglySide.call(
        'ritual_set_25QBluetoothHostInfoPrivate9m_address',
        self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBluetoothHostInfoPrivate::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString QBluetoothHostInfoPrivate::m_name
    self.uglySide.call(
        'ritual_set_25QBluetoothHostInfoPrivate6m_name', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBluetoothHostInfoPrivate:
    """
    Gives a new QBluetoothHostInfoPrivate made by Qt's copy constructor: a
    C++ QBluetoothHostInfoPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QBluetoothHostInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QBluetoothHostInfoPrivate:
    """As '__copy__': C++ copies a QBluetoothHostInfoPrivate whole."""
    return QBluetoothHostInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothHostInfoPrivate::QBluetoothHostInfoPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothhostinfoprivate.html
    """
    #  QBluetoothHostInfoPrivate::QBluetoothHostInfoPrivate()
    self._noteCreation(QBluetoothHostInfoPrivate, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN25QBluetoothHostInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBluetoothHostInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothHostInfoPrivate::QBluetoothHostInfoPrivate(const
    QBluetoothHostInfoPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothhostinfoprivate.html

    Parameters
    ----------

    other : QBluetoothHostInfoPrivate
      Passed on as a value: Qt reads the C++ QBluetoothHostInfoPrivate, which
      stays Python's own.
    """
    #  QBluetoothHostInfoPrivate::QBluetoothHostInfoPrivate(const
    #      QBluetoothHostInfoPrivate &other)
    self._noteCreation(QBluetoothHostInfoPrivate, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN25QBluetoothHostInfoPrivateC1ERKS_',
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
