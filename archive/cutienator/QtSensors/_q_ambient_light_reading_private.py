"""
QAmbientLightReadingPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/6.12.0/QtSensors/private/qambientlightsensor_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAmbientLightReadingPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAmbientLightReadingPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAmbientLightReadingPrivate: a plain Python object
  standing in front of one C++ QAmbientLightReadingPrivate.

  C++ hands a QAmbientLightReadingPrivate around as a copy, so every C++
  QAmbientLightReadingPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QAmbientLightReadingPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QAmbientLightReadingPrivate that Python can read are attributes, 1 in all:
  'lightLevel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAmbientLightReadingPrivate::~QAmbientLightReadingPrivate()': the
    destructor: Python removes its C++ QAmbientLightReadingPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QAmbientLightReadingPrivate is created at the first use, not by
    'QAmbientLightReadingPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAmbientLightReadingPrivate back gives a copy the
    ritual made for Python, in a new cute QAmbientLightReadingPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAmbientLightReadingPrivate'

  #  Qt's '~QAmbientLightReadingPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QAmbientLightReadingPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QAmbientLightReadingPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAmbientLightReadingPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lightLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lightLevel.GET
  def _getLightLevel(self) -> int:
    """
    Reads Qt's data member 'int QAmbientLightReadingPrivate::lightLevel'.
    """
    #  reads the data member int QAmbientLightReadingPrivate::lightLevel
    return self.uglySide.call(
        'ritual_get_27QAmbientLightReadingPrivate10lightLevel',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lightLevel.SET
  def _setLightLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAmbientLightReadingPrivate::lightLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lightLevel', value, int)
    #  writes the data member int QAmbientLightReadingPrivate::lightLevel
    self.uglySide.call(
        'ritual_set_27QAmbientLightReadingPrivate10lightLevel', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAmbientLightReadingPrivate:
    """
    Gives a new QAmbientLightReadingPrivate made by Qt's copy constructor: a
    C++ QAmbientLightReadingPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QAmbientLightReadingPrivate(self)

  def __deepcopy__(self, memo: dict) -> QAmbientLightReadingPrivate:
    """As '__copy__': C++ copies a QAmbientLightReadingPrivate whole."""
    return QAmbientLightReadingPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAmbientLightReadingPrivate::QAmbientLightReadingPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qambientlightreadingprivate.html
    """
    #  QAmbientLightReadingPrivate::QAmbientLightReadingPrivate()
    self._noteCreation(QAmbientLightReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN27QAmbientLightReadingPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAmbientLightReadingPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAmbientLightReadingPrivate::QAmbientLightReadingPrivate(const
    QAmbientLightReadingPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qambientlightreadingprivate.html

    Parameters
    ----------

    other : QAmbientLightReadingPrivate
      Passed on as a value: Qt reads the C++ QAmbientLightReadingPrivate,
      which stays Python's own.
    """
    #  QAmbientLightReadingPrivate::QAmbientLightReadingPrivate(const
    #      QAmbientLightReadingPrivate &other)
    self._noteCreation(QAmbientLightReadingPrivate, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN27QAmbientLightReadingPrivateC1ERKS_',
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
