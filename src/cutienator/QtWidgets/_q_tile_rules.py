"""
QTileRules binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qdrawutil.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt


class QTileRules(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTileRules: a plain Python object standing in front
  of one C++ QTileRules.

  C++ hands a QTileRules around as a copy, so every C++ QTileRules behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QTileRules yet. It can be made from Python, in 3 ways;
  see '__init__'. The data members of Qt's QTileRules that Python can read
  are attributes, 2 in all: 'horizontal', 'vertical'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTileRules::~QTileRules()': the destructor: Python removes its C++
    QTileRules by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTileRules is created by 'QTileRules(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTileRules back gives a copy the ritual made for
    Python, in a new cute QTileRules.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTileRules'

  #  What C++ makes a QTileRules of, unasked, where a QTileRules is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QTileRules is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt.TileRule',)

  #  Qt's '~QTileRules()'. Naming it makes this a value class: Python owns
  #  every C++ QTileRules behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QTileRulesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTileRules, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  horizontal = Field()
  vertical = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @horizontal.GET
  def _getHorizontal(self) -> Qt.TileRule:
    """
    Reads Qt's data member 'Qt::TileRule QTileRules::horizontal'.
    """
    #  reads the data member Qt::TileRule QTileRules::horizontal
    return Qt.TileRule(self.uglySide.call(
        'ritual_get_10QTileRules10horizontal',
    ))

  @vertical.GET
  def _getVertical(self) -> Qt.TileRule:
    """
    Reads Qt's data member 'Qt::TileRule QTileRules::vertical'.
    """
    #  reads the data member Qt::TileRule QTileRules::vertical
    return Qt.TileRule(self.uglySide.call(
        'ritual_get_10QTileRules8vertical',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @horizontal.SET
  def _setHorizontal(self, value: Qt.TileRule) -> None:
    """
    Writes Qt's data member 'Qt::TileRule QTileRules::horizontal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TileRule):
      raise TypeException('horizontal', value, Qt.TileRule)
    #  writes the data member Qt::TileRule QTileRules::horizontal
    self.uglySide.call('ritual_set_10QTileRules10horizontal', value.value)

  @vertical.SET
  def _setVertical(self, value: Qt.TileRule) -> None:
    """
    Writes Qt's data member 'Qt::TileRule QTileRules::vertical'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TileRule):
      raise TypeException('vertical', value, Qt.TileRule)
    #  writes the data member Qt::TileRule QTileRules::vertical
    self.uglySide.call('ritual_set_10QTileRules8vertical', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTileRules:
    """
    Gives a new QTileRules made by Qt's copy constructor: a C++ QTileRules of
    its own, which Python owns, holding what this one holds.
    """
    return QTileRules(self)

  def __deepcopy__(self, memo: dict) -> QTileRules:
    """As '__copy__': C++ copies a QTileRules whole."""
    return QTileRules(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.TileRule, Qt.TileRule)
  def __init__(
      self,
      horizontalRule: Qt.TileRule,
      verticalRule: Qt.TileRule,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTileRules::QTileRules(Qt::TileRule
    horizontalRule, Qt::TileRule verticalRule)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qtilerules.html#QTileRules

    Parameters
    ----------

    horizontalRule : Qt.TileRule
      Passed on as its number.

    verticalRule : Qt.TileRule
      Passed on as its number.
    """
    #  QTileRules::QTileRules(Qt::TileRule horizontalRule, Qt::TileRule
    #      verticalRule)
    self._noteCreation(QTileRules, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN10QTileRulesC1EN2Qt8TileRuleES1_',
        horizontalRule.value, verticalRule.value,
    ))

  @overload()
  @overload(Qt.TileRule)
  def __init__(self, rule: Qt.TileRule = Qt.TileRule.StretchTile) -> None:
    """
    Notes what was given, for Qt's 'QTileRules::QTileRules(Qt::TileRule
    rule)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtilerules.html#QTileRules

    Parameters
    ----------

    rule : Qt.TileRule
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TileRule.StretchTile.
    """
    #  QTileRules::QTileRules(Qt::TileRule rule)
    self._noteCreation(QTileRules, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN10QTileRulesC1EN2Qt8TileRuleE', rule.value,
    ))

  @overload(THIS)
  def __init__(self, other: QTileRules) -> None:
    """
    Calls Qt's 'QTileRules::QTileRules(const QTileRules &other)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtilerules.html#QTileRules

    Parameters
    ----------

    other : QTileRules
      Passed on as a value: Qt reads the C++ QTileRules, which stays Python's
      own.
    """
    #  QTileRules::QTileRules(const QTileRules &other)
    self._noteCreation(QTileRules, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN10QTileRulesC1ERKS_', self._valueOf(other),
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
