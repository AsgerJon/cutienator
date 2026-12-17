"""
QOperatingSystemVersionUnexported binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qoperatingsystemversion.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QOperatingSystemVersionBase


class QOperatingSystemVersionUnexported(QOperatingSystemVersionBase):
  """
  The cute side of Qt's QOperatingSystemVersionUnexported: a plain Python
  object standing in front of one C++ QOperatingSystemVersionUnexported.

  It is built on the cute 'QOperatingSystemVersionBase', as Qt's
  QOperatingSystemVersionUnexported is built on Qt's
  QOperatingSystemVersionBase, and has everything that class has.

  C++ hands a QOperatingSystemVersionUnexported around as a copy, so every
  C++ QOperatingSystemVersionUnexported behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QOperatingSystemVersionUnexported yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOperatingSystemVersionUnexported::~QOperatingSystemVersionUnexported(
    )': the destructor: Python removes its C++
    QOperatingSystemVersionUnexported by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOperatingSystemVersionUnexported is created by
    'QOperatingSystemVersionUnexported(...)' at once, as C++ creates it: Qt
    reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOperatingSystemVersionUnexported back gives a copy
    the ritual made for Python, in a new cute
    QOperatingSystemVersionUnexported.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOperatingSystemVersionUnexported'

  #  What C++ makes a QOperatingSystemVersionUnexported of, unasked, where a
  #  QOperatingSystemVersionUnexported is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QOperatingSystemVersionUnexported is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QOperatingSystemVersionBase',)

  #  Qt's '~QOperatingSystemVersionUnexported()'. Naming it makes this a
  #  value class: Python owns every C++ QOperatingSystemVersionUnexported
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QOperatingSystemVersionUnexportedD1Ev'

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

  def __copy__(self) -> QOperatingSystemVersionUnexported:
    """
    Gives a new QOperatingSystemVersionUnexported made by Qt's copy
    constructor: a C++ QOperatingSystemVersionUnexported of its own, which
    Python owns, holding what this one holds.
    """
    return QOperatingSystemVersionUnexported(self)

  def __deepcopy__(self, memo: dict) -> QOperatingSystemVersionUnexported:
    """As '__copy__': C++ copies a QOperatingSystemVersionUnexported whole."""
    return QOperatingSystemVersionUnexported(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOperatingSystemVersionUnexported) -> None:
    """
    Calls Qt's
    'QOperatingSystemVersionUnexported::QOperatingSystemVersionUnexported(
    const QOperatingSystemVersionUnexported &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionunexported.html

    Parameters
    ----------

    other : QOperatingSystemVersionUnexported
      Passed on as a value: Qt reads the C++
      QOperatingSystemVersionUnexported, which stays Python's own.
    """
    #  QOperatingSystemVersionUnexported::
    #      QOperatingSystemVersionUnexported(const
    #      QOperatingSystemVersionUnexported &other)
    self._noteCreation(
        QOperatingSystemVersionUnexported, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN33QOperatingSystemVersionUnexportedC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

  @overload(QOperatingSystemVersionBase)
  def __init__(self, other: QOperatingSystemVersionBase) -> None:
    """
    Calls Qt's
    'QOperatingSystemVersionUnexported::QOperatingSystemVersionUnexported(
    QOperatingSystemVersionBase other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qoperatingsystemversionunexported.html

    Parameters
    ----------

    other : QOperatingSystemVersionBase
      Passed on as a value: Qt reads the C++ QOperatingSystemVersionBase,
      which stays Python's own.
    """
    #  QOperatingSystemVersionUnexported::
    #      QOperatingSystemVersionUnexported(QOperatingSystemVersionBase
    #      other)
    self._noteCreation(
        QOperatingSystemVersionUnexported, lambda: Rituals.callFrom(
            'QtCore',
            'ritual_ZN33QOperatingSystemVersionUnexportedC1E27QOperatingSys'
            'temVersionBase',
            self._valueOf(other),
        ))
    self._getUglySide()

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


#  The versions Qt names in this class, as 'static constexpr
#  QOperatingSystemVersionBase MacOSSequoia'. Written by hand on 2026-12-17;
#  the C++ object of each is made at its first use.
for _name, _system, *_numbers in (
    ('MacOSSonoma', 'MacOS', 14), ('MacOSSequoia', 'MacOS', 15),
    ('MacOSTahoe', 'MacOS', 26), ('MacOSGoldenGate', 'MacOS', 27),
    ('Android14', 'Android', 14, 0),
    ('Windows11_23H2', 'Windows', 10, 0, 22631),
    ('Windows11_24H2', 'Windows', 10, 0, 26100),
    ('Windows11_25H2', 'Windows', 10, 0, 26200)):
  _version = QOperatingSystemVersionBase(
      QOperatingSystemVersionBase.OSType(_system), *_numbers)
  setattr(QOperatingSystemVersionUnexported, _name, _version)
del _name, _system, _numbers, _version
