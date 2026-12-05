"""
QQmlJS::AST::BoundNames binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::BoundNames to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class BoundNames(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJS::AST::BoundNames: a plain Python object
  standing in front of one C++ QQmlJS::AST::BoundNames.

  C++ hands a QQmlJS::AST::BoundNames around as a copy, so every C++
  QQmlJS::AST::BoundNames behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::BoundNames that has a ritual and that
  Python can call so far, 2 names in all: 'indexOf', 'contains'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJS::AST::BoundNames::~BoundNames()': the destructor: Python
    removes its C++ QQmlJS::AST::BoundNames by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QQmlJS::AST::BoundNames is created at the first use, not by
    'QQmlJS::AST::BoundNames(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJS::AST::BoundNames back gives a copy the ritual
    made for Python, in a new cute QQmlJS::AST::BoundNames.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::BoundNames'

  #  Qt's '~QQmlJS::AST::BoundNames()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlJS::AST::BoundNames behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlJS3AST10BoundNamesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(str, int)
  def indexOf(self, name: str, from_: int = 0) -> int:
    """
    Calls Qt's 'int QQmlJS::AST::BoundNames::indexOf(const QString &name, int
    from) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-boundnames.html#indexOf

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QQmlJS::AST::BoundNames::indexOf(const QString &name, int from)
    #      const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST10BoundNames7indexOfERK7QStringi', name, from_,
    )

  @overload(str)
  def contains(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::BoundNames::contains(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundnames.html#contains

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlJS::AST::BoundNames::contains(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST10BoundNames8containsERK7QString', name,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BoundNames:
    """
    Gives a new QQmlJS::AST::BoundNames made by Qt's copy constructor: a C++
    QQmlJS::AST::BoundNames of its own, which Python owns, holding what this
    one holds.
    """
    return BoundNames(self)

  def __deepcopy__(self, memo: dict) -> BoundNames:
    """As '__copy__': C++ copies a QQmlJS::AST::BoundNames whole."""
    return BoundNames(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::BoundNames::BoundNames()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundnames.html#BoundNames
    """
    #  QQmlJS::AST::BoundNames::BoundNames()
    self._noteCreation(BoundNames, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST10BoundNamesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BoundNames) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::BoundNames::BoundNames(const
    QQmlJS::AST::BoundNames &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-boundnames.html#BoundNames

    Parameters
    ----------

    other : BoundNames
      Passed on as a value: Qt reads the C++ QQmlJS::AST::BoundNames, which
      stays Python's own.
    """
    #  QQmlJS::AST::BoundNames::BoundNames(const QQmlJS::AST::BoundNames
    #      &other)
    self._noteCreation(BoundNames, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST10BoundNamesC1ERKS1_',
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
