"""
QtPrivate::QAnyStringArg binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QtPrivate


class QAnyStringArg(QtPrivate.ArgBase):
  """
  The cute side of Qt's QtPrivate::QAnyStringArg: a plain Python object
  standing in front of one C++ QtPrivate::QAnyStringArg.

  It is built on the cute 'QtPrivate::ArgBase', as Qt's
  QtPrivate::QAnyStringArg is built on Qt's QtPrivate::ArgBase, and has
  everything that class has.

  C++ hands a QtPrivate::QAnyStringArg around as a copy, so every C++
  QtPrivate::QAnyStringArg behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QAnyStringArg yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QtPrivate::QAnyStringArg that Python can read are attributes, 1 in all:
  'string'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QAnyStringArg::~QAnyStringArg()': the destructor: Python
    removes its C++ QtPrivate::QAnyStringArg by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QtPrivate::QAnyStringArg is created at the first use, not by
    'QtPrivate::QAnyStringArg(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QAnyStringArg back gives a copy the ritual
    made for Python, in a new cute QtPrivate::QAnyStringArg.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QAnyStringArg'

  #  Qt's '~QtPrivate::QAnyStringArg()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::QAnyStringArg behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate13QAnyStringArgD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QAnyStringArg, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  string = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @string.GET
  def _getString(self) -> str:
    """
    Reads Qt's data member 'QAnyStringView QtPrivate::QAnyStringArg::string'.
    """
    #  reads the data member QAnyStringView QtPrivate::QAnyStringArg::string
    return self.uglySide.call('ritual_get_9QtPrivate13QAnyStringArg6string')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @string.SET
  def _setString(self, value: str) -> None:
    """
    Writes Qt's data member 'QAnyStringView
    QtPrivate::QAnyStringArg::string'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('string', value, str)
    #  writes the data member QAnyStringView QtPrivate::QAnyStringArg::string
    self.uglySide.call('ritual_set_9QtPrivate13QAnyStringArg6string', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAnyStringArg:
    """
    Gives a new QtPrivate::QAnyStringArg made by Qt's copy constructor: a C++
    QtPrivate::QAnyStringArg of its own, which Python owns, holding what this
    one holds.
    """
    return QAnyStringArg(self)

  def __deepcopy__(self, memo: dict) -> QAnyStringArg:
    """As '__copy__': C++ copies a QtPrivate::QAnyStringArg whole."""
    return QAnyStringArg(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QAnyStringArg::QAnyStringArg()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qanystringarg.html#QAnyStringArg
    """
    #  QtPrivate::QAnyStringArg::QAnyStringArg()
    self._noteCreation(QAnyStringArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate13QAnyStringArgC1Ev',
    ))

  @overload(str)
  def __init__(self, v: str) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QAnyStringArg::QAnyStringArg(QAnyStringView v)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qanystringarg.html#QAnyStringArg

    Parameters
    ----------

    v : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QtPrivate::QAnyStringArg::QAnyStringArg(QAnyStringView v)
    self._noteCreation(QAnyStringArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate13QAnyStringArgC1E14QAnyStringView', v,
    ))

  @overload(THIS)
  def __init__(self, other: QAnyStringArg) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QAnyStringArg::QAnyStringArg(const QtPrivate::QAnyStringArg
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qanystringarg.html#QAnyStringArg

    Parameters
    ----------

    other : QAnyStringArg
      Passed on as a value: Qt reads the C++ QtPrivate::QAnyStringArg, which
      stays Python's own.
    """
    #  QtPrivate::QAnyStringArg::QAnyStringArg(const QtPrivate::QAnyStringArg
    #      &other)
    self._noteCreation(QAnyStringArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate13QAnyStringArgC1ERKS0_',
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
