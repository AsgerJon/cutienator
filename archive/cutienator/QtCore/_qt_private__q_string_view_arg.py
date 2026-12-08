"""
QtPrivate::QStringViewArg binding of the Qt C++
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


class QStringViewArg(QtPrivate.ArgBase):
  """
  The cute side of Qt's QtPrivate::QStringViewArg: a plain Python object
  standing in front of one C++ QtPrivate::QStringViewArg.

  It is built on the cute 'QtPrivate::ArgBase', as Qt's
  QtPrivate::QStringViewArg is built on Qt's QtPrivate::ArgBase, and has
  everything that class has.

  C++ hands a QtPrivate::QStringViewArg around as a copy, so every C++
  QtPrivate::QStringViewArg behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QStringViewArg yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QtPrivate::QStringViewArg that Python can read are attributes, 1 in all:
  'string'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QStringViewArg::~QStringViewArg()': the destructor:
    Python removes its C++ QtPrivate::QStringViewArg by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QStringViewArg is created at the first use, not by
    'QtPrivate::QStringViewArg(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QStringViewArg back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QStringViewArg.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QStringViewArg'

  #  Qt's '~QtPrivate::QStringViewArg()'. Naming it makes this a value class:
  #  Python owns every C++ QtPrivate::QStringViewArg behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate14QStringViewArgD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QStringViewArg, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  string = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @string.GET
  def _getString(self) -> str:
    """
    Reads Qt's data member 'QStringView QtPrivate::QStringViewArg::string'.
    """
    #  reads the data member QStringView QtPrivate::QStringViewArg::string
    return self.uglySide.call('ritual_get_9QtPrivate14QStringViewArg6string')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @string.SET
  def _setString(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QtPrivate::QStringViewArg::string'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('string', value, str)
    #  writes the data member QStringView QtPrivate::QStringViewArg::string
    self.uglySide.call('ritual_set_9QtPrivate14QStringViewArg6string', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStringViewArg:
    """
    Gives a new QtPrivate::QStringViewArg made by Qt's copy constructor: a
    C++ QtPrivate::QStringViewArg of its own, which Python owns, holding what
    this one holds.
    """
    return QStringViewArg(self)

  def __deepcopy__(self, memo: dict) -> QStringViewArg:
    """As '__copy__': C++ copies a QtPrivate::QStringViewArg whole."""
    return QStringViewArg(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QStringViewArg::QStringViewArg()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qstringviewarg.html#QStringViewArg
    """
    #  QtPrivate::QStringViewArg::QStringViewArg()
    self._noteCreation(QStringViewArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14QStringViewArgC1Ev',
    ))

  @overload(str)
  def __init__(self, v: str) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QStringViewArg::QStringViewArg(QStringView v)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qstringviewarg.html#QStringViewArg

    Parameters
    ----------

    v : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QtPrivate::QStringViewArg::QStringViewArg(QStringView v)
    self._noteCreation(QStringViewArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14QStringViewArgC1E11QStringView', v,
    ))

  @overload(THIS)
  def __init__(self, other: QStringViewArg) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QStringViewArg::QStringViewArg(const
    QtPrivate::QStringViewArg &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qstringviewarg.html#QStringViewArg

    Parameters
    ----------

    other : QStringViewArg
      Passed on as a value: Qt reads the C++ QtPrivate::QStringViewArg, which
      stays Python's own.
    """
    #  QtPrivate::QStringViewArg::QStringViewArg(const
    #      QtPrivate::QStringViewArg &other)
    self._noteCreation(QStringViewArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate14QStringViewArgC1ERKS0_',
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
