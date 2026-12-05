"""
QQmlV4ExecutionEnginePtrForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlV4ExecutionEnginePtrForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQmlV4ExecutionEnginePtrForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlV4ExecutionEnginePtrForeign: a plain Python
  object standing in front of one C++ QQmlV4ExecutionEnginePtrForeign.

  C++ hands a QQmlV4ExecutionEnginePtrForeign around as a copy, so every C++
  QQmlV4ExecutionEnginePtrForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlV4ExecutionEnginePtrForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlV4ExecutionEnginePtrForeign::qt_qmlMarker_anonymous()':
    one of Qt's own inner workings.
  - Qt's 'void QQmlV4ExecutionEnginePtrForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'void QQmlV4ExecutionEnginePtrForeign::qt_qmlMarker_extended()': one
    of Qt's own inner workings.
  - Qt's
    'QQmlV4ExecutionEnginePtrForeign::~QQmlV4ExecutionEnginePtrForeign()':
    the destructor: Python removes its C++ QQmlV4ExecutionEnginePtrForeign by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlV4ExecutionEnginePtrForeign is created at the first use, not
    by 'QQmlV4ExecutionEnginePtrForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlV4ExecutionEnginePtrForeign back gives a copy the
    ritual made for Python, in a new cute QQmlV4ExecutionEnginePtrForeign.
  """

  #  The enums Qt writes inside QQmlV4ExecutionEnginePtrForeign, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlV4ExecutionEnginePtrForeign::QmlIsAnonymous' of Qt, with
    the 1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlV4ExecutionEnginePtrForeign'

  #  Qt's '~QQmlV4ExecutionEnginePtrForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlV4ExecutionEnginePtrForeign behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QQmlV4ExecutionEnginePtrForeignD1Ev'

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

  def __copy__(self) -> QQmlV4ExecutionEnginePtrForeign:
    """
    Gives a new QQmlV4ExecutionEnginePtrForeign made by Qt's copy
    constructor: a C++ QQmlV4ExecutionEnginePtrForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlV4ExecutionEnginePtrForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlV4ExecutionEnginePtrForeign:
    """As '__copy__': C++ copies a QQmlV4ExecutionEnginePtrForeign whole."""
    return QQmlV4ExecutionEnginePtrForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlV4ExecutionEnginePtrForeign::QQmlV4ExecutionEnginePtrForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlv4executionengineptrforeign.html
    """
    #  QQmlV4ExecutionEnginePtrForeign::QQmlV4ExecutionEnginePtrForeign()
    self._noteCreation(
        QQmlV4ExecutionEnginePtrForeign, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN31QQmlV4ExecutionEnginePtrForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlV4ExecutionEnginePtrForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlV4ExecutionEnginePtrForeign::QQmlV4ExecutionEnginePtrForeign(const
    QQmlV4ExecutionEnginePtrForeign &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlv4executionengineptrforeign.html

    Parameters
    ----------

    other : QQmlV4ExecutionEnginePtrForeign
      Passed on as a value: Qt reads the C++ QQmlV4ExecutionEnginePtrForeign,
      which stays Python's own.
    """
    #  QQmlV4ExecutionEnginePtrForeign::QQmlV4ExecutionEnginePtrForeign(const
    #      QQmlV4ExecutionEnginePtrForeign &other)
    self._noteCreation(
        QQmlV4ExecutionEnginePtrForeign, lambda: Rituals.callFrom(
            'QtQml', 'ritual_ZN31QQmlV4ExecutionEnginePtrForeignC1ERKS_',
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
