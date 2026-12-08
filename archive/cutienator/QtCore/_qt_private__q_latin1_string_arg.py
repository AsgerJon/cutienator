"""
QtPrivate::QLatin1StringArg binding of the Qt C++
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

from ..cute import WAIT
from ..occult import Rituals
from . import QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLatin1String = WAIT['QLatin1String']


class QLatin1StringArg(QtPrivate.ArgBase):
  """
  The cute side of Qt's QtPrivate::QLatin1StringArg: a plain Python object
  standing in front of one C++ QtPrivate::QLatin1StringArg.

  It is built on the cute 'QtPrivate::ArgBase', as Qt's
  QtPrivate::QLatin1StringArg is built on Qt's QtPrivate::ArgBase, and has
  everything that class has.

  C++ hands a QtPrivate::QLatin1StringArg around as a copy, so every C++
  QtPrivate::QLatin1StringArg behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QtPrivate::QLatin1StringArg yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QtPrivate::QLatin1StringArg that Python can read are attributes, 1 in all:
  'string'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtPrivate::QLatin1StringArg::~QLatin1StringArg()': the destructor:
    Python removes its C++ QtPrivate::QLatin1StringArg by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QtPrivate::QLatin1StringArg is created at the first use, not by
    'QtPrivate::QLatin1StringArg(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtPrivate::QLatin1StringArg back gives a copy the
    ritual made for Python, in a new cute QtPrivate::QLatin1StringArg.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtPrivate::QLatin1StringArg'

  #  Qt's '~QtPrivate::QLatin1StringArg()'. Naming it makes this a value
  #  class: Python owns every C++ QtPrivate::QLatin1StringArg behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QtPrivate16QLatin1StringArgD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtPrivate::QLatin1StringArg, each read and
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
  def _getString(self) -> QLatin1String:
    """
    Reads Qt's data member 'QLatin1StringView
    QtPrivate::QLatin1StringArg::string' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QtPrivate::QLatin1StringArg. It keeps this object alive while it is held.
    """
    #  reads the data member QLatin1StringView
    #      QtPrivate::QLatin1StringArg::string
    address = self.uglySide.call(
        'ritual_get_9QtPrivate16QLatin1StringArg6string',
    )
    from . import QLatin1String
    return QLatin1String._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @string.SET
  def _setString(self, value: QLatin1String) -> None:
    """
    Writes Qt's data member 'QLatin1StringView
    QtPrivate::QLatin1StringArg::string'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QLatin1String
    if not isinstance(value, QLatin1String):
      raise TypeException('string', value, QLatin1String)
    #  writes the data member QLatin1StringView
    #      QtPrivate::QLatin1StringArg::string
    self.uglySide.call(
        'ritual_set_9QtPrivate16QLatin1StringArg6string',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLatin1StringArg:
    """
    Gives a new QtPrivate::QLatin1StringArg made by Qt's copy constructor: a
    C++ QtPrivate::QLatin1StringArg of its own, which Python owns, holding
    what this one holds.
    """
    return QLatin1StringArg(self)

  def __deepcopy__(self, memo: dict) -> QLatin1StringArg:
    """As '__copy__': C++ copies a QtPrivate::QLatin1StringArg whole."""
    return QLatin1StringArg(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QLatin1StringArg::QLatin1StringArg()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qlatin1stringarg.html#QLatin1StringArg
    """
    #  QtPrivate::QLatin1StringArg::QLatin1StringArg()
    self._noteCreation(QLatin1StringArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16QLatin1StringArgC1Ev',
    ))

  @overload(QLatin1String)
  def __init__(self, v: QLatin1String) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QLatin1StringArg::QLatin1StringArg(QLatin1StringView v)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qlatin1stringarg.html#QLatin1StringArg

    Parameters
    ----------

    v : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QtPrivate::QLatin1StringArg::QLatin1StringArg(QLatin1StringView v)
    self._noteCreation(QLatin1StringArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16QLatin1StringArgC1E13QLatin1String',
        self._valueOf(v),
    ))

  @overload(THIS)
  def __init__(self, other: QLatin1StringArg) -> None:
    """
    Notes what was given, for Qt's
    'QtPrivate::QLatin1StringArg::QLatin1StringArg(const
    QtPrivate::QLatin1StringArg &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtprivate-qlatin1stringarg.html#QLatin1StringArg

    Parameters
    ----------

    other : QLatin1StringArg
      Passed on as a value: Qt reads the C++ QtPrivate::QLatin1StringArg,
      which stays Python's own.
    """
    #  QtPrivate::QLatin1StringArg::QLatin1StringArg(const
    #      QtPrivate::QLatin1StringArg &other)
    self._noteCreation(QLatin1StringArg, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QtPrivate16QLatin1StringArgC1ERKS0_',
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
