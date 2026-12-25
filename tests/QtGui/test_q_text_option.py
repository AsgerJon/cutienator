"""
TestQTextOption asks each function of QTextOption what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, Qt
from cutienator.QtGui import QGuiApplication, QTextOption

from tests.charon_test import CharonTest


class TestQTextOption(CharonTest):
  """The functions of QTextOption."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextOption(Qt.AlignmentFlag.AlignRight)
    self.other = QTextOption(Qt.AlignmentFlag.AlignHCenter)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QTextOption::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignRight)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignHCenter)

  def test_text_direction(self) -> None:
    """What 'textDirection' answers."""
    one, other = self.one, self.other
    #  Qt::LayoutDirection QTextOption::textDirection() const
    self.assertAnswer(one.textDirection(), Qt.LayoutDirection.LeftToRight)
    self.assertAnswer(other.textDirection(), Qt.LayoutDirection.LeftToRight)

  def test_wrap_mode(self) -> None:
    """What 'wrapMode' answers."""
    one, other = self.one, self.other
    #  WrapMode QTextOption::wrapMode() const
    self.assertAnswer(one.wrapMode(), QTextOption.WrapMode.WordWrap)
    self.assertAnswer(other.wrapMode(), QTextOption.WrapMode.WordWrap)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QTextOption::flags() const
    self.assertAnswer(one.flags(), QTextOption.Flags(0))
    self.assertAnswer(other.flags(), QTextOption.Flags(0))

  def test_tab_stop_distance(self) -> None:
    """What 'tabStopDistance' answers."""
    one, other = self.one, self.other
    #  qreal QTextOption::tabStopDistance() const
    self.assertAnswer(one.tabStopDistance(), -1.0)
    self.assertAnswer(other.tabStopDistance(), -1.0)

  def test_tab_array(self) -> None:
    """What 'tabArray' answers."""
    one, other = self.one, self.other
    #  QList<qreal> QTextOption::tabArray() const
    self.assertAnswer(one.tabArray(), QList[float]([]))
    self.assertAnswer(other.tabArray(), QList[float]([]))

  def test_tabs(self) -> None:
    """What 'tabs' answers."""
    one, other = self.one, self.other
    #  QList<Tab> QTextOption::tabs() const
    self.assertEqual(len(one.tabs()), 0)
    self.assertEqual(len(other.tabs()), 0)

  def test_use_design_metrics(self) -> None:
    """What 'useDesignMetrics' answers."""
    one, other = self.one, self.other
    #  bool QTextOption::useDesignMetrics() const
    self.assertAnswer(one.useDesignMetrics(), False)
    self.assertAnswer(other.useDesignMetrics(), False)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_set_text_direction(self) -> None:
    """What 'setTextDirection' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setTextDirection(Qt::LayoutDirection aDirection)
    one.setTextDirection(Qt.LayoutDirection.RightToLeft)
    self.assertAnswer(one.textDirection(), Qt.LayoutDirection.RightToLeft)
    other.setTextDirection(Qt.LayoutDirection.LayoutDirectionAuto)
    self.assertAnswer(
        other.textDirection(), Qt.LayoutDirection.LayoutDirectionAuto)

  def test_set_wrap_mode(self) -> None:
    """What 'setWrapMode' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setWrapMode(WrapMode wrap)
    one.setWrapMode(QTextOption.WrapMode.WordWrap)
    other.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
    self.assertAnswer(
        other.wrapMode(), QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setFlags(Flags flags)
    one.setFlags(QTextOption.Flags.ShowTabsAndSpaces)
    self.assertAnswer(one.flags(), QTextOption.Flags.ShowTabsAndSpaces)
    other.setFlags(QTextOption.Flags.IncludeTrailingSpaces)
    self.assertAnswer(other.flags(), QTextOption.Flags.IncludeTrailingSpaces)

  def test_set_tab_stop_distance(self) -> None:
    """What 'setTabStopDistance' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setTabStopDistance(qreal tabStopDistance)
    one.setTabStopDistance(1.5)
    self.assertAnswer(one.tabStopDistance(), 1.5)
    other.setTabStopDistance(0.25)
    self.assertAnswer(other.tabStopDistance(), 0.25)

  def test_set_tab_array(self) -> None:
    """What 'setTabArray' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setTabArray(const QList<qreal> &tabStops)
    one.setTabArray(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.tabArray(),
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertEqual(len(one.tabs()), 8)
    other.setTabArray(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.tabArray(),
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertEqual(len(other.tabs()), 8)

  def test_set_use_design_metrics(self) -> None:
    """What 'setUseDesignMetrics' answers."""
    one, other = self.one, self.other
    #  void QTextOption::setUseDesignMetrics(bool b)
    one.setUseDesignMetrics(True)
    self.assertAnswer(one.useDesignMetrics(), True)
    other.setUseDesignMetrics(False)

  def test_made(self) -> None:
    """What a new QTextOption answers."""
    one, other = self.one, self.other
    #  QTextOption::QTextOption()
    made = QTextOption()
    self.assertAnswer(made.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(
        made.textDirection(), Qt.LayoutDirection.LayoutDirectionAuto)
    #  QTextOption::QTextOption(Qt::Alignment alignment)
    made = QTextOption(Qt.Alignment.AlignLeft)
    self.assertAnswer(made.alignment(), Qt.Alignment.AlignLeft)
    made = QTextOption(Qt.Alignment.AlignCenter)
    self.assertAnswer(made.alignment(), Qt.Alignment.AlignCenter)
    #  QTextOption::QTextOption(const QTextOption &o)
    made = QTextOption(other)
    self.assertAnswer(made.alignment(), Qt.Alignment.AlignHCenter)
    made = QTextOption(one)
