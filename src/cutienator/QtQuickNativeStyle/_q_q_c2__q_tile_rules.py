"""
QQC2::QTileRules binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qdrawutil_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QTileRules to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
  The cute side of Qt's QQC2::QTileRules: a plain Python object standing in
  front of one C++ QQC2::QTileRules.

  C++ hands a QQC2::QTileRules around as a copy, so every C++
  QQC2::QTileRules behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QTileRules yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QQC2::QTileRules that Python
  can read are attributes, 2 in all: 'horizontal', 'vertical'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQC2::QTileRules::~QTileRules()': the destructor: Python removes
    its C++ QQC2::QTileRules by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QTileRules is created at the first use, not by
    'QQC2::QTileRules(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QTileRules back gives a copy the ritual made
    for Python, in a new cute QQC2::QTileRules.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QTileRules'

  #  What C++ makes a QQC2::QTileRules of, unasked, where a QQC2::QTileRules
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQC2::QTileRules is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt.TileRule',)

  #  Qt's '~QQC2::QTileRules()'. Naming it makes this a value class: Python
  #  owns every C++ QQC2::QTileRules behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC210QTileRulesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QTileRules, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  horizontal = Field()
  vertical = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @horizontal.GET
  def _getHorizontal(self) -> Qt.TileRule:
    """
    Reads Qt's data member 'Qt::TileRule QQC2::QTileRules::horizontal'.
    """
    #  reads the data member Qt::TileRule QQC2::QTileRules::horizontal
    return Qt.TileRule(self.uglySide.call(
        'ritual_get_4QQC210QTileRules10horizontal',
    ))

  @vertical.GET
  def _getVertical(self) -> Qt.TileRule:
    """
    Reads Qt's data member 'Qt::TileRule QQC2::QTileRules::vertical'.
    """
    #  reads the data member Qt::TileRule QQC2::QTileRules::vertical
    return Qt.TileRule(self.uglySide.call(
        'ritual_get_4QQC210QTileRules8vertical',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @horizontal.SET
  def _setHorizontal(self, value: Qt.TileRule) -> None:
    """
    Writes Qt's data member 'Qt::TileRule QQC2::QTileRules::horizontal'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TileRule):
      raise TypeException('horizontal', value, Qt.TileRule)
    #  writes the data member Qt::TileRule QQC2::QTileRules::horizontal
    self.uglySide.call(
        'ritual_set_4QQC210QTileRules10horizontal', value.value,
    )

  @vertical.SET
  def _setVertical(self, value: Qt.TileRule) -> None:
    """
    Writes Qt's data member 'Qt::TileRule QQC2::QTileRules::vertical'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TileRule):
      raise TypeException('vertical', value, Qt.TileRule)
    #  writes the data member Qt::TileRule QQC2::QTileRules::vertical
    self.uglySide.call('ritual_set_4QQC210QTileRules8vertical', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTileRules:
    """
    Gives a new QQC2::QTileRules made by Qt's copy constructor: a C++
    QQC2::QTileRules of its own, which Python owns, holding what this one
    holds.
    """
    return QTileRules(self)

  def __deepcopy__(self, memo: dict) -> QTileRules:
    """As '__copy__': C++ copies a QQC2::QTileRules whole."""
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
    Notes what was given, for Qt's 'QQC2::QTileRules::QTileRules(Qt::TileRule
    horizontalRule, Qt::TileRule verticalRule)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qtilerules.html#QTileRules

    Parameters
    ----------

    horizontalRule : Qt.TileRule
      Passed on as its number.

    verticalRule : Qt.TileRule
      Passed on as its number.
    """
    #  QQC2::QTileRules::QTileRules(Qt::TileRule horizontalRule, Qt::TileRule
    #      verticalRule)
    self._noteCreation(QTileRules, lambda: Rituals.callFrom(
        'QtQuickNativeStyle',
        'ritual_ZN4QQC210QTileRulesC1EN2Qt8TileRuleES2_',
        horizontalRule.value, verticalRule.value,
    ))

  @overload()
  @overload(Qt.TileRule)
  def __init__(self, rule: Qt.TileRule = Qt.TileRule.StretchTile) -> None:
    """
    Notes what was given, for Qt's 'QQC2::QTileRules::QTileRules(Qt::TileRule
    rule)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qtilerules.html#QTileRules

    Parameters
    ----------

    rule : Qt.TileRule
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TileRule.StretchTile.
    """
    #  QQC2::QTileRules::QTileRules(Qt::TileRule rule)
    self._noteCreation(QTileRules, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC210QTileRulesC1EN2Qt8TileRuleE',
        rule.value,
    ))

  @overload(THIS)
  def __init__(self, other: QTileRules) -> None:
    """
    Notes what was given, for Qt's 'QQC2::QTileRules::QTileRules(const
    QQC2::QTileRules &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqc2-qtilerules.html#QTileRules

    Parameters
    ----------

    other : QTileRules
      Passed on as a value: Qt reads the C++ QQC2::QTileRules, which stays
      Python's own.
    """
    #  QQC2::QTileRules::QTileRules(const QQC2::QTileRules &other)
    self._noteCreation(QTileRules, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC210QTileRulesC1ERKS0_',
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
