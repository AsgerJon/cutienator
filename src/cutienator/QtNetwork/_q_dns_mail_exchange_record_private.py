"""
QDnsMailExchangeRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsMailExchangeRecordPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QDnsRecordPrivate


class QDnsMailExchangeRecordPrivate(QDnsRecordPrivate):
  """
  The cute side of Qt's QDnsMailExchangeRecordPrivate: a plain Python object
  standing in front of one C++ QDnsMailExchangeRecordPrivate.

  It is built on the cute 'QDnsRecordPrivate', as Qt's
  QDnsMailExchangeRecordPrivate is built on Qt's QDnsRecordPrivate, and has
  everything that class has.

  C++ hands a QDnsMailExchangeRecordPrivate around as a copy, so every C++
  QDnsMailExchangeRecordPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QDnsMailExchangeRecordPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QDnsMailExchangeRecordPrivate that Python can read are attributes, 2 in
  all: 'exchange', 'preference'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDnsMailExchangeRecordPrivate::~QDnsMailExchangeRecordPrivate()':
    the destructor: Python removes its C++ QDnsMailExchangeRecordPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDnsMailExchangeRecordPrivate is created at the first use, not by
    'QDnsMailExchangeRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsMailExchangeRecordPrivate back gives a copy the
    ritual made for Python, in a new cute QDnsMailExchangeRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsMailExchangeRecordPrivate'

  #  Qt's '~QDnsMailExchangeRecordPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QDnsMailExchangeRecordPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QDnsMailExchangeRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsMailExchangeRecordPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  exchange = Field()
  preference = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exchange.GET
  def _getExchange(self) -> str:
    """
    Reads Qt's data member 'QString QDnsMailExchangeRecordPrivate::exchange'.
    """
    #  reads the data member QString QDnsMailExchangeRecordPrivate::exchange
    return self.uglySide.call(
        'ritual_get_29QDnsMailExchangeRecordPrivate8exchange',
    )

  @preference.GET
  def _getPreference(self) -> int:
    """
    Reads Qt's data member 'quint16
    QDnsMailExchangeRecordPrivate::preference'.
    """
    #  reads the data member quint16
    #      QDnsMailExchangeRecordPrivate::preference
    return self.uglySide.call(
        'ritual_get_29QDnsMailExchangeRecordPrivate10preference',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @exchange.SET
  def _setExchange(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QDnsMailExchangeRecordPrivate::exchange'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('exchange', value, str)
    #  writes the data member QString QDnsMailExchangeRecordPrivate::exchange
    self.uglySide.call(
        'ritual_set_29QDnsMailExchangeRecordPrivate8exchange', value,
    )

  @preference.SET
  def _setPreference(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QDnsMailExchangeRecordPrivate::preference'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preference', value, int)
    #  writes the data member quint16
    #      QDnsMailExchangeRecordPrivate::preference
    self.uglySide.call(
        'ritual_set_29QDnsMailExchangeRecordPrivate10preference', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsMailExchangeRecordPrivate:
    """
    Gives a new QDnsMailExchangeRecordPrivate made by Qt's copy constructor:
    a C++ QDnsMailExchangeRecordPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QDnsMailExchangeRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsMailExchangeRecordPrivate:
    """As '__copy__': C++ copies a QDnsMailExchangeRecordPrivate whole."""
    return QDnsMailExchangeRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDnsMailExchangeRecordPrivate::QDnsMailExchangeRecordPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsmailexchangerecordprivate.html
    """
    #  QDnsMailExchangeRecordPrivate::QDnsMailExchangeRecordPrivate()
    self._noteCreation(
        QDnsMailExchangeRecordPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN29QDnsMailExchangeRecordPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QDnsMailExchangeRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsMailExchangeRecordPrivate::QDnsMailExchangeRecordPrivate(const
    QDnsMailExchangeRecordPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsmailexchangerecordprivate.html

    Parameters
    ----------

    other : QDnsMailExchangeRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsMailExchangeRecordPrivate,
      which stays Python's own.
    """
    #  QDnsMailExchangeRecordPrivate::QDnsMailExchangeRecordPrivate(const
    #      QDnsMailExchangeRecordPrivate &other)
    self._noteCreation(
        QDnsMailExchangeRecordPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN29QDnsMailExchangeRecordPrivateC1ERKS_',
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
