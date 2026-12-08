"""
QPlaceContactDetailPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacecontactdetail_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlaceContactDetailPrivate to be private: it declares the class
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
from ..QtCore import QSharedData


class QPlaceContactDetailPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceContactDetailPrivate: a plain Python object
  standing in front of one C++ QPlaceContactDetailPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceContactDetailPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceContactDetailPrivate around as a copy, so every C++
  QPlaceContactDetailPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QPlaceContactDetailPrivate that has a ritual and
  that Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceContactDetailPrivate that Python can read are attributes, 2 in all:
  'label', 'value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceContactDetailPrivate::~QPlaceContactDetailPrivate()': the
    destructor: Python removes its C++ QPlaceContactDetailPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceContactDetailPrivate is created at the first use, not by
    'QPlaceContactDetailPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceContactDetailPrivate back gives a copy the
    ritual made for Python, in a new cute QPlaceContactDetailPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceContactDetailPrivate'

  #  Qt's '~QPlaceContactDetailPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QPlaceContactDetailPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QPlaceContactDetailPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceContactDetailPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  label = Field()
  value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @label.GET
  def _getLabel(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceContactDetailPrivate::label'.
    """
    #  reads the data member QString QPlaceContactDetailPrivate::label
    return self.uglySide.call(
        'ritual_get_26QPlaceContactDetailPrivate5label',
    )

  @value.GET
  def _getValue(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceContactDetailPrivate::value'.
    """
    #  reads the data member QString QPlaceContactDetailPrivate::value
    return self.uglySide.call(
        'ritual_get_26QPlaceContactDetailPrivate5value',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @label.SET
  def _setLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceContactDetailPrivate::label'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('label', value, str)
    #  writes the data member QString QPlaceContactDetailPrivate::label
    self.uglySide.call(
        'ritual_set_26QPlaceContactDetailPrivate5label', value,
    )

  @value.SET
  def _setValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceContactDetailPrivate::value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('value', value, str)
    #  writes the data member QString QPlaceContactDetailPrivate::value
    self.uglySide.call(
        'ritual_set_26QPlaceContactDetailPrivate5value', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceContactDetailPrivate:
    """
    Gives a new QPlaceContactDetailPrivate made by Qt's copy constructor: a
    C++ QPlaceContactDetailPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QPlaceContactDetailPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceContactDetailPrivate:
    """As '__copy__': C++ copies a QPlaceContactDetailPrivate whole."""
    return QPlaceContactDetailPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceContactDetailPrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceContactDetailPrivate::operator==(const
    QPlaceContactDetailPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontactdetailprivate.html#operator==

    Parameters
    ----------

    other : QPlaceContactDetailPrivate
      Passed on as a value: Qt reads the C++ QPlaceContactDetailPrivate,
      which stays Python's own.
    """
    #  bool QPlaceContactDetailPrivate::operator==(const
    #      QPlaceContactDetailPrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK26QPlaceContactDetailPrivateeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceContactDetailPrivate::QPlaceContactDetailPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontactdetailprivate.html
    """
    #  QPlaceContactDetailPrivate::QPlaceContactDetailPrivate()
    self._noteCreation(QPlaceContactDetailPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QPlaceContactDetailPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceContactDetailPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceContactDetailPrivate::QPlaceContactDetailPrivate(const
    QPlaceContactDetailPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecontactdetailprivate.html

    Parameters
    ----------

    other : QPlaceContactDetailPrivate
      Passed on as a value: Qt reads the C++ QPlaceContactDetailPrivate,
      which stays Python's own.
    """
    #  QPlaceContactDetailPrivate::QPlaceContactDetailPrivate(const
    #      QPlaceContactDetailPrivate &other)
    self._noteCreation(QPlaceContactDetailPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN26QPlaceContactDetailPrivateC1ERKS_',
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
