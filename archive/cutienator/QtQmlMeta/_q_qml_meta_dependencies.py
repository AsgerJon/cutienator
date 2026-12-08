"""
QQmlMetaDependencies binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlMeta/6.12.0/QtQmlMeta/private/qqmlmetadependencies_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlMetaDependencies to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlMetaDependencies(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlMetaDependencies: a plain Python object standing
  in front of one C++ QQmlMetaDependencies.

  C++ hands a QQmlMetaDependencies around as a copy, so every C++
  QQmlMetaDependencies behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlMetaDependencies that has a ritual and that
  Python can call so far, 1 name in all: 'collect'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlMetaDependencies::~QQmlMetaDependencies()': the destructor:
    Python removes its C++ QQmlMetaDependencies by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlMetaDependencies is created at the first use, not by
    'QQmlMetaDependencies(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlMetaDependencies back gives a copy the ritual
    made for Python, in a new cute QQmlMetaDependencies.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def collect() -> bool:
    """
    Calls Qt's 'bool QQmlMetaDependencies::collect()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlmetadependencies.html#collect
    """
    #  bool QQmlMetaDependencies::collect()
    return Rituals.callFrom(
        'QtQmlMeta', 'ritual_ZN20QQmlMetaDependencies7collectEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlMetaDependencies'

  #  Qt's '~QQmlMetaDependencies()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlMetaDependencies behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QQmlMetaDependenciesD1Ev'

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

  def __copy__(self) -> QQmlMetaDependencies:
    """
    Gives a new QQmlMetaDependencies made by Qt's copy constructor: a C++
    QQmlMetaDependencies of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlMetaDependencies(self)

  def __deepcopy__(self, memo: dict) -> QQmlMetaDependencies:
    """As '__copy__': C++ copies a QQmlMetaDependencies whole."""
    return QQmlMetaDependencies(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlMetaDependencies::QQmlMetaDependencies()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetadependencies.html#QQmlMetaDependencies
    """
    #  QQmlMetaDependencies::QQmlMetaDependencies()
    self._noteCreation(QQmlMetaDependencies, lambda: Rituals.callFrom(
        'QtQmlMeta', 'ritual_ZN20QQmlMetaDependenciesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlMetaDependencies) -> None:
    """
    Notes what was given, for Qt's
    'QQmlMetaDependencies::QQmlMetaDependencies(const QQmlMetaDependencies
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmetadependencies.html#QQmlMetaDependencies

    Parameters
    ----------

    other : QQmlMetaDependencies
      Passed on as a value: Qt reads the C++ QQmlMetaDependencies, which
      stays Python's own.
    """
    #  QQmlMetaDependencies::QQmlMetaDependencies(const QQmlMetaDependencies
    #      &other)
    self._noteCreation(QQmlMetaDependencies, lambda: Rituals.callFrom(
        'QtQmlMeta', 'ritual_ZN20QQmlMetaDependenciesC1ERKS_',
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
