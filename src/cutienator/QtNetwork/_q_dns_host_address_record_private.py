"""
QDnsHostAddressRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsHostAddressRecordPrivate to be private: it declares the class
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


class QDnsHostAddressRecordPrivate(QDnsRecordPrivate):
  """
  The cute side of Qt's QDnsHostAddressRecordPrivate: a plain Python object
  standing in front of one C++ QDnsHostAddressRecordPrivate.

  It is built on the cute 'QDnsRecordPrivate', as Qt's
  QDnsHostAddressRecordPrivate is built on Qt's QDnsRecordPrivate, and has
  everything that class has.

  C++ hands a QDnsHostAddressRecordPrivate around as a copy, so every C++
  QDnsHostAddressRecordPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QDnsHostAddressRecordPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QDnsHostAddressRecordPrivate that Python can read are attributes, 1 in all:
  'value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDnsHostAddressRecordPrivate::~QDnsHostAddressRecordPrivate()': the
    destructor: Python removes its C++ QDnsHostAddressRecordPrivate by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QDnsHostAddressRecordPrivate is created at the first use, not by
    'QDnsHostAddressRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsHostAddressRecordPrivate back gives a copy the
    ritual made for Python, in a new cute QDnsHostAddressRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsHostAddressRecordPrivate'

  #  Qt's '~QDnsHostAddressRecordPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QDnsHostAddressRecordPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QDnsHostAddressRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsHostAddressRecordPrivate, each read and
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
  def _getValue(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QDnsHostAddressRecordPrivate::value'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QDnsHostAddressRecordPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QHostAddress QDnsHostAddressRecordPrivate::value
    address = self.uglySide.call(
        'ritual_get_28QDnsHostAddressRecordPrivate5value',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QDnsHostAddressRecordPrivate::value'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('value', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QDnsHostAddressRecordPrivate::value
    self.uglySide.call(
        'ritual_set_28QDnsHostAddressRecordPrivate5value',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsHostAddressRecordPrivate:
    """
    Gives a new QDnsHostAddressRecordPrivate made by Qt's copy constructor: a
    C++ QDnsHostAddressRecordPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QDnsHostAddressRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsHostAddressRecordPrivate:
    """As '__copy__': C++ copies a QDnsHostAddressRecordPrivate whole."""
    return QDnsHostAddressRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDnsHostAddressRecordPrivate::QDnsHostAddressRecordPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnshostaddressrecordprivate.html
    """
    #  QDnsHostAddressRecordPrivate::QDnsHostAddressRecordPrivate()
    self._noteCreation(
        QDnsHostAddressRecordPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN28QDnsHostAddressRecordPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QDnsHostAddressRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsHostAddressRecordPrivate::QDnsHostAddressRecordPrivate(const
    QDnsHostAddressRecordPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnshostaddressrecordprivate.html

    Parameters
    ----------

    other : QDnsHostAddressRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsHostAddressRecordPrivate,
      which stays Python's own.
    """
    #  QDnsHostAddressRecordPrivate::QDnsHostAddressRecordPrivate(const
    #      QDnsHostAddressRecordPrivate &other)
    self._noteCreation(
        QDnsHostAddressRecordPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN28QDnsHostAddressRecordPrivateC1ERKS_',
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
