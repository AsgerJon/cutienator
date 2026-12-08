"""
QDnsDomainNameRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsDomainNameRecordPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QDnsRecordPrivate


class QDnsDomainNameRecordPrivate(QDnsRecordPrivate):
  """
  The cute side of Qt's QDnsDomainNameRecordPrivate: a plain Python object
  standing in front of one C++ QDnsDomainNameRecordPrivate.

  It is built on the cute 'QDnsRecordPrivate', as Qt's
  QDnsDomainNameRecordPrivate is built on Qt's QDnsRecordPrivate, and has
  everything that class has.

  C++ hands a QDnsDomainNameRecordPrivate around as a copy, so every C++
  QDnsDomainNameRecordPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QDnsDomainNameRecordPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QDnsDomainNameRecordPrivate that Python can read are attributes, 1 in all:
  'value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDnsDomainNameRecordPrivate::~QDnsDomainNameRecordPrivate()': the
    destructor: Python removes its C++ QDnsDomainNameRecordPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QDnsDomainNameRecordPrivate is created at the first use, not by
    'QDnsDomainNameRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsDomainNameRecordPrivate back gives a copy the
    ritual made for Python, in a new cute QDnsDomainNameRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsDomainNameRecordPrivate'

  #  Qt's '~QDnsDomainNameRecordPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QDnsDomainNameRecordPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QDnsDomainNameRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsDomainNameRecordPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> str:
    """
    Reads Qt's data member 'QString QDnsDomainNameRecordPrivate::value'.
    """
    #  reads the data member QString QDnsDomainNameRecordPrivate::value
    return self.uglySide.call(
        'ritual_get_27QDnsDomainNameRecordPrivate5value',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDnsDomainNameRecordPrivate::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('value', value, str)
    #  writes the data member QString QDnsDomainNameRecordPrivate::value
    self.uglySide.call(
        'ritual_set_27QDnsDomainNameRecordPrivate5value', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsDomainNameRecordPrivate:
    """
    Gives a new QDnsDomainNameRecordPrivate made by Qt's copy constructor: a
    C++ QDnsDomainNameRecordPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QDnsDomainNameRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsDomainNameRecordPrivate:
    """As '__copy__': C++ copies a QDnsDomainNameRecordPrivate whole."""
    return QDnsDomainNameRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDnsDomainNameRecordPrivate::QDnsDomainNameRecordPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsdomainnamerecordprivate.html
    """
    #  QDnsDomainNameRecordPrivate::QDnsDomainNameRecordPrivate()
    self._noteCreation(QDnsDomainNameRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN27QDnsDomainNameRecordPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDnsDomainNameRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsDomainNameRecordPrivate::QDnsDomainNameRecordPrivate(const
    QDnsDomainNameRecordPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsdomainnamerecordprivate.html

    Parameters
    ----------

    other : QDnsDomainNameRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsDomainNameRecordPrivate,
      which stays Python's own.
    """
    #  QDnsDomainNameRecordPrivate::QDnsDomainNameRecordPrivate(const
    #      QDnsDomainNameRecordPrivate &other)
    self._noteCreation(QDnsDomainNameRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN27QDnsDomainNameRecordPrivateC1ERKS_',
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
