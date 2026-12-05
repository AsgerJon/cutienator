"""
QQmlDelegateChoiceForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmldelegatechooser_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlDelegateChoiceForeign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlDelegateChoiceForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlDelegateChoiceForeign: a plain Python object
  standing in front of one C++ QQmlDelegateChoiceForeign.

  C++ hands a QQmlDelegateChoiceForeign around as a copy, so every C++
  QQmlDelegateChoiceForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlDelegateChoiceForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlDelegateChoiceForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QQmlDelegateChoiceForeign::~QQmlDelegateChoiceForeign()': the
    destructor: Python removes its C++ QQmlDelegateChoiceForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlDelegateChoiceForeign is created at the first use, not by
    'QQmlDelegateChoiceForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDelegateChoiceForeign back gives a copy the
    ritual made for Python, in a new cute QQmlDelegateChoiceForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDelegateChoiceForeign'

  #  Qt's '~QQmlDelegateChoiceForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlDelegateChoiceForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlDelegateChoiceForeignD1Ev'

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

  def __copy__(self) -> QQmlDelegateChoiceForeign:
    """
    Gives a new QQmlDelegateChoiceForeign made by Qt's copy constructor: a
    C++ QQmlDelegateChoiceForeign of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlDelegateChoiceForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlDelegateChoiceForeign:
    """As '__copy__': C++ copies a QQmlDelegateChoiceForeign whole."""
    return QQmlDelegateChoiceForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDelegateChoiceForeign::QQmlDelegateChoiceForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatechoiceforeign.html
    """
    #  QQmlDelegateChoiceForeign::QQmlDelegateChoiceForeign()
    self._noteCreation(QQmlDelegateChoiceForeign, lambda: Rituals.callFrom(
        'QtLabsQmlModels', 'ritual_ZN25QQmlDelegateChoiceForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlDelegateChoiceForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlDelegateChoiceForeign::QQmlDelegateChoiceForeign(const
    QQmlDelegateChoiceForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldelegatechoiceforeign.html

    Parameters
    ----------

    other : QQmlDelegateChoiceForeign
      Passed on as a value: Qt reads the C++ QQmlDelegateChoiceForeign, which
      stays Python's own.
    """
    #  QQmlDelegateChoiceForeign::QQmlDelegateChoiceForeign(const
    #      QQmlDelegateChoiceForeign &other)
    self._noteCreation(QQmlDelegateChoiceForeign, lambda: Rituals.callFrom(
        'QtLabsQmlModels', 'ritual_ZN25QQmlDelegateChoiceForeignC1ERKS_',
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
