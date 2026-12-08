"""
QFormBuilderStrings binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/formbuilderextra_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QFormBuilderStrings to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QFormBuilderStrings(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFormBuilderStrings: a plain Python object standing
  in front of one C++ QFormBuilderStrings.

  C++ hands a QFormBuilderStrings around as a copy, so every C++
  QFormBuilderStrings behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFormBuilderStrings that has a ritual and that
  Python can call so far, 1 name in all: 'instance'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFormBuilderStrings::~QFormBuilderStrings()': the destructor:
    Python removes its C++ QFormBuilderStrings by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QFormBuilderStrings is created at the first use, not by
    'QFormBuilderStrings(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFormBuilderStrings back gives a copy the ritual made
    for Python, in a new cute QFormBuilderStrings.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> QFormBuilderStrings:
    """
    Calls Qt's 'const QFormBuilderStrings &QFormBuilderStrings::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qformbuilderstrings.html#instance

    Returns
    -------

    QFormBuilderStrings
      A new cute QFormBuilderStrings around the copy Qt gave back. Python
      owns it.
    """
    #  const QFormBuilderStrings &QFormBuilderStrings::instance()
    address = Rituals.callFrom(
        'QtDesigner', 'ritual_ZN19QFormBuilderStrings8instanceEv',
    )
    return QFormBuilderStrings._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFormBuilderStrings'

  #  Qt's '~QFormBuilderStrings()'. Naming it makes this a value class:
  #  Python owns every C++ QFormBuilderStrings behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QFormBuilderStringsD1Ev'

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

  def __copy__(self) -> QFormBuilderStrings:
    """
    Gives a new QFormBuilderStrings made by Qt's copy constructor: a C++
    QFormBuilderStrings of its own, which Python owns, holding what this one
    holds.
    """
    return QFormBuilderStrings(self)

  def __deepcopy__(self, memo: dict) -> QFormBuilderStrings:
    """As '__copy__': C++ copies a QFormBuilderStrings whole."""
    return QFormBuilderStrings(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFormBuilderStrings::QFormBuilderStrings()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderstrings.html#QFormBuilderStrings
    """
    #  QFormBuilderStrings::QFormBuilderStrings()
    self._noteCreation(QFormBuilderStrings, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN19QFormBuilderStringsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFormBuilderStrings) -> None:
    """
    Notes what was given, for Qt's
    'QFormBuilderStrings::QFormBuilderStrings(const QFormBuilderStrings
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qformbuilderstrings.html#QFormBuilderStrings

    Parameters
    ----------

    other : QFormBuilderStrings
      Passed on as a value: Qt reads the C++ QFormBuilderStrings, which stays
      Python's own.
    """
    #  QFormBuilderStrings::QFormBuilderStrings(const QFormBuilderStrings
    #      &other)
    self._noteCreation(QFormBuilderStrings, lambda: Rituals.callFrom(
        'QtDesigner', 'ritual_ZN19QFormBuilderStringsC1ERKS_',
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
