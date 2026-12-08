"""
LessHostAddress binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qabstracthttpserver_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means LessHostAddress to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtNetwork import QHostAddress
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']


class LessHostAddress(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's LessHostAddress: a plain Python object standing in
  front of one C++ LessHostAddress.

  C++ hands a LessHostAddress around as a copy, so every C++ LessHostAddress
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's LessHostAddress that has a ritual and that Python
  can call so far, 1 name in all: '__call__'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'LessHostAddress::~LessHostAddress()': the destructor: Python
    removes its C++ LessHostAddress by it, and has no other use for it.

  What to expect
  --------------

  - The C++ LessHostAddress is created at the first use, not by
    'LessHostAddress(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a LessHostAddress back gives a copy the ritual made for
    Python, in a new cute LessHostAddress.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LessHostAddress'

  #  Qt's '~LessHostAddress()'. Naming it makes this a value class: Python
  #  owns every C++ LessHostAddress behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15LessHostAddressD1Ev'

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

  def __copy__(self) -> LessHostAddress:
    """
    Gives a new LessHostAddress made by Qt's copy constructor: a C++
    LessHostAddress of its own, which Python owns, holding what this one
    holds.
    """
    return LessHostAddress(self)

  def __deepcopy__(self, memo: dict) -> LessHostAddress:
    """As '__copy__': C++ copies a LessHostAddress whole."""
    return LessHostAddress(self)

  @overload(QHostAddress, QHostAddress)
  def __call__(self, lhs: QHostAddress, rhs: QHostAddress) -> bool:
    """
    Calls Qt's 'bool LessHostAddress::operator()(const QHostAddress &lhs,
    const QHostAddress &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/lesshostaddress.html#operator()

    Parameters
    ----------

    lhs : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    rhs : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.
    """
    #  bool LessHostAddress::operator()(const QHostAddress &lhs, const
    #      QHostAddress &rhs) const
    return self.uglySide.call(
        'ritual_ZNK15LessHostAddressclERK12QHostAddressS2_',
        self._valueOf(lhs), self._valueOf(rhs),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'LessHostAddress::LessHostAddress()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/lesshostaddress.html#LessHostAddress
    """
    #  LessHostAddress::LessHostAddress()
    self._noteCreation(LessHostAddress, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN15LessHostAddressC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: LessHostAddress) -> None:
    """
    Notes what was given, for Qt's 'LessHostAddress::LessHostAddress(const
    LessHostAddress &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/lesshostaddress.html#LessHostAddress

    Parameters
    ----------

    other : LessHostAddress
      Passed on as a value: Qt reads the C++ LessHostAddress, which stays
      Python's own.
    """
    #  LessHostAddress::LessHostAddress(const LessHostAddress &other)
    self._noteCreation(LessHostAddress, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN15LessHostAddressC1ERKS_',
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
