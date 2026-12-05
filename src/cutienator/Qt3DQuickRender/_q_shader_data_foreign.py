"""
QShaderDataForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QShaderDataForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QShaderDataForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QShaderDataForeign: a plain Python object standing in
  front of one C++ QShaderDataForeign.

  C++ hands a QShaderDataForeign around as a copy, so every C++
  QShaderDataForeign behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QShaderDataForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QShaderDataForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'void QShaderDataForeign::qt_qmlMarker_uncreatable()': one of Qt's
    own inner workings.
  - Qt's 'QShaderDataForeign::~QShaderDataForeign()': the destructor: Python
    removes its C++ QShaderDataForeign by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QShaderDataForeign is created at the first use, not by
    'QShaderDataForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShaderDataForeign back gives a copy the ritual made
    for Python, in a new cute QShaderDataForeign.
  """

  #  The enums Qt writes inside QShaderDataForeign, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QShaderDataForeign::QmlIsUncreatable' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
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
  __qt_class__ = 'QShaderDataForeign'

  #  Qt's '~QShaderDataForeign()'. Naming it makes this a value class: Python
  #  owns every C++ QShaderDataForeign behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QShaderDataForeignD1Ev'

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

  def __copy__(self) -> QShaderDataForeign:
    """
    Gives a new QShaderDataForeign made by Qt's copy constructor: a C++
    QShaderDataForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QShaderDataForeign(self)

  def __deepcopy__(self, memo: dict) -> QShaderDataForeign:
    """As '__copy__': C++ copies a QShaderDataForeign whole."""
    return QShaderDataForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QShaderDataForeign::QShaderDataForeign()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdataforeign.html#QShaderDataForeign
    """
    #  QShaderDataForeign::QShaderDataForeign()
    self._noteCreation(QShaderDataForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN18QShaderDataForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QShaderDataForeign) -> None:
    """
    Notes what was given, for Qt's
    'QShaderDataForeign::QShaderDataForeign(const QShaderDataForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qshaderdataforeign.html#QShaderDataForeign

    Parameters
    ----------

    other : QShaderDataForeign
      Passed on as a value: Qt reads the C++ QShaderDataForeign, which stays
      Python's own.
    """
    #  QShaderDataForeign::QShaderDataForeign(const QShaderDataForeign
    #      &other)
    self._noteCreation(QShaderDataForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN18QShaderDataForeignC1ERKS_',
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
