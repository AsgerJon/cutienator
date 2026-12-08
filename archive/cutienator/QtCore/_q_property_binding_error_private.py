"""
QPropertyBindingErrorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QPropertyBindingErrorPrivate to be private: it declares the class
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
from . import QPropertyBindingError, QSharedData


class QPropertyBindingErrorPrivate(QSharedData):
  """
  The cute side of Qt's QPropertyBindingErrorPrivate: a plain Python object
  standing in front of one C++ QPropertyBindingErrorPrivate.

  It is built on the cute 'QSharedData', as Qt's QPropertyBindingErrorPrivate
  is built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPropertyBindingErrorPrivate around as a copy, so every C++
  QPropertyBindingErrorPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QPropertyBindingErrorPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPropertyBindingErrorPrivate that Python can read are attributes, 2 in all:
  'type', 'description'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPropertyBindingErrorPrivate::~QPropertyBindingErrorPrivate()': the
    destructor: Python removes its C++ QPropertyBindingErrorPrivate by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QPropertyBindingErrorPrivate is created at the first use, not by
    'QPropertyBindingErrorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPropertyBindingErrorPrivate back gives a copy the
    ritual made for Python, in a new cute QPropertyBindingErrorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPropertyBindingErrorPrivate'

  #  Qt's '~QPropertyBindingErrorPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QPropertyBindingErrorPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QPropertyBindingErrorPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPropertyBindingErrorPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  description = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QPropertyBindingError.Type:
    """
    Reads Qt's data member 'QPropertyBindingError::Type
    QPropertyBindingErrorPrivate::type'.
    """
    #  reads the data member QPropertyBindingError::Type
    #      QPropertyBindingErrorPrivate::type
    return QPropertyBindingError.Type(self.uglySide.call(
        'ritual_get_28QPropertyBindingErrorPrivate4type',
    ))

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString
    QPropertyBindingErrorPrivate::description'.
    """
    #  reads the data member QString
    #      QPropertyBindingErrorPrivate::description
    return self.uglySide.call(
        'ritual_get_28QPropertyBindingErrorPrivate11description',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QPropertyBindingError.Type) -> None:
    """
    Writes Qt's data member 'QPropertyBindingError::Type
    QPropertyBindingErrorPrivate::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QPropertyBindingError.Type):
      raise TypeException('type', value, QPropertyBindingError.Type)
    #  writes the data member QPropertyBindingError::Type
    #      QPropertyBindingErrorPrivate::type
    self.uglySide.call(
        'ritual_set_28QPropertyBindingErrorPrivate4type', value.value,
    )

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QPropertyBindingErrorPrivate::description'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString
    #      QPropertyBindingErrorPrivate::description
    self.uglySide.call(
        'ritual_set_28QPropertyBindingErrorPrivate11description', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPropertyBindingErrorPrivate:
    """
    Gives a new QPropertyBindingErrorPrivate made by Qt's copy constructor: a
    C++ QPropertyBindingErrorPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QPropertyBindingErrorPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPropertyBindingErrorPrivate:
    """As '__copy__': C++ copies a QPropertyBindingErrorPrivate whole."""
    return QPropertyBindingErrorPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingErrorPrivate::QPropertyBindingErrorPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingerrorprivate.html
    """
    #  QPropertyBindingErrorPrivate::QPropertyBindingErrorPrivate()
    self._noteCreation(
        QPropertyBindingErrorPrivate, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN28QPropertyBindingErrorPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QPropertyBindingErrorPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPropertyBindingErrorPrivate::QPropertyBindingErrorPrivate(const
    QPropertyBindingErrorPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpropertybindingerrorprivate.html

    Parameters
    ----------

    other : QPropertyBindingErrorPrivate
      Passed on as a value: Qt reads the C++ QPropertyBindingErrorPrivate,
      which stays Python's own.
    """
    #  QPropertyBindingErrorPrivate::QPropertyBindingErrorPrivate(const
    #      QPropertyBindingErrorPrivate &other)
    self._noteCreation(
        QPropertyBindingErrorPrivate, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN28QPropertyBindingErrorPrivateC1ERKS_',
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
