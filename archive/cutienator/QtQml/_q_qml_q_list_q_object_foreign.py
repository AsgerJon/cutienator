"""
QQmlQListQObjectForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlQListQObjectForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlQListQObjectForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlQListQObjectForeign: a plain Python object
  standing in front of one C++ QQmlQListQObjectForeign.

  C++ hands a QQmlQListQObjectForeign around as a copy, so every C++
  QQmlQListQObjectForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlQListQObjectForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlQListQObjectForeign::qt_qmlMarker_foreign()': one of Qt's
    own inner workings.
  - Qt's 'QQmlQListQObjectForeign::~QQmlQListQObjectForeign()': the
    destructor: Python removes its C++ QQmlQListQObjectForeign by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlQListQObjectForeign is created at the first use, not by
    'QQmlQListQObjectForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlQListQObjectForeign back gives a copy the ritual
    made for Python, in a new cute QQmlQListQObjectForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlQListQObjectForeign'

  #  Qt's '~QQmlQListQObjectForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlQListQObjectForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQmlQListQObjectForeignD1Ev'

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

  def __copy__(self) -> QQmlQListQObjectForeign:
    """
    Gives a new QQmlQListQObjectForeign made by Qt's copy constructor: a C++
    QQmlQListQObjectForeign of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlQListQObjectForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlQListQObjectForeign:
    """As '__copy__': C++ copies a QQmlQListQObjectForeign whole."""
    return QQmlQListQObjectForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlQListQObjectForeign::QQmlQListQObjectForeign()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlqlistqobjectforeign.html
    """
    #  QQmlQListQObjectForeign::QQmlQListQObjectForeign()
    self._noteCreation(QQmlQListQObjectForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlQListQObjectForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlQListQObjectForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlQListQObjectForeign::QQmlQListQObjectForeign(const
    QQmlQListQObjectForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlqlistqobjectforeign.html

    Parameters
    ----------

    other : QQmlQListQObjectForeign
      Passed on as a value: Qt reads the C++ QQmlQListQObjectForeign, which
      stays Python's own.
    """
    #  QQmlQListQObjectForeign::QQmlQListQObjectForeign(const
    #      QQmlQListQObjectForeign &other)
    self._noteCreation(QQmlQListQObjectForeign, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN23QQmlQListQObjectForeignC1ERKS_',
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
