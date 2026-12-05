"""
QRegularExpressionValidatorForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QRegularExpressionValidatorForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QRegularExpressionValidatorForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRegularExpressionValidatorForeign: a plain Python
  object standing in front of one C++ QRegularExpressionValidatorForeign.

  C++ hands a QRegularExpressionValidatorForeign around as a copy, so every
  C++ QRegularExpressionValidatorForeign behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QRegularExpressionValidatorForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QRegularExpressionValidatorForeign::qt_qmlMarker_foreign()':
    one of Qt's own inner workings.
  - Qt's
    'QRegularExpressionValidatorForeign::~QRegularExpressionValidatorForeign(
    )': the destructor: Python removes its C++
    QRegularExpressionValidatorForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QRegularExpressionValidatorForeign is created at the first use,
    not by 'QRegularExpressionValidatorForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRegularExpressionValidatorForeign back gives a copy
    the ritual made for Python, in a new cute
    QRegularExpressionValidatorForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRegularExpressionValidatorForeign'

  #  Qt's '~QRegularExpressionValidatorForeign()'. Naming it makes this a
  #  value class: Python owns every C++ QRegularExpressionValidatorForeign
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QRegularExpressionValidatorForeignD1Ev'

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

  def __copy__(self) -> QRegularExpressionValidatorForeign:
    """
    Gives a new QRegularExpressionValidatorForeign made by Qt's copy
    constructor: a C++ QRegularExpressionValidatorForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QRegularExpressionValidatorForeign(self)

  def __deepcopy__(self, memo: dict) -> QRegularExpressionValidatorForeign:
    """As '__copy__': C++ copies a QRegularExpressionValidatorForeign whole."""
    return QRegularExpressionValidatorForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRegularExpressionValidatorForeign::QRegularExpressionValidatorForeign(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionvalidatorforeign.html
    """
    #  QRegularExpressionValidatorForeign::
    #      QRegularExpressionValidatorForeign()
    self._noteCreation(
        QRegularExpressionValidatorForeign, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN34QRegularExpressionValidatorForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QRegularExpressionValidatorForeign) -> None:
    """
    Notes what was given, for Qt's
    'QRegularExpressionValidatorForeign::QRegularExpressionValidatorForeign(
    const QRegularExpressionValidatorForeign &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionvalidatorforeign.html

    Parameters
    ----------

    other : QRegularExpressionValidatorForeign
      Passed on as a value: Qt reads the C++
      QRegularExpressionValidatorForeign, which stays Python's own.
    """
    #  QRegularExpressionValidatorForeign::
    #      QRegularExpressionValidatorForeign(const
    #      QRegularExpressionValidatorForeign &other)
    self._noteCreation(
        QRegularExpressionValidatorForeign, lambda: Rituals.callFrom(
            'QtQuick',
            'ritual_ZN34QRegularExpressionValidatorForeignC1ERKS_',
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
