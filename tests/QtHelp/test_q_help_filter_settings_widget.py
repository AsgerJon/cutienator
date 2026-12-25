"""
TestQHelpFilterSettingsWidget asks each function of QHelpFilterSettingsWidget
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QRect, QStringList, QVersionNumber, Qt
from cutienator.QtHelp import QHelpFilterSettingsWidget
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQHelpFilterSettingsWidget(CharonTest):
  """The functions of QHelpFilterSettingsWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpFilterSettingsWidget()
    self.other = QHelpFilterSettingsWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpFilterSettingsWidget::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QHelpFilterSettingsWidget.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QHelpFilterSettingsWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QHelpFilterSettingsWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpFilterSettingsWidget.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpFilterSettingsWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_set_available_components(self) -> None:
    """What 'setAvailableComponents' answers."""
    one, other = self.one, self.other
    #  void QHelpFilterSettingsWidget::setAvailableComponents(const
    #      QStringList &components)
    one.setAvailableComponents(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setAvailableComponents(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_available_versions(self) -> None:
    """What 'setAvailableVersions' answers."""
    one, other = self.one, self.other
    #  void QHelpFilterSettingsWidget::setAvailableVersions(const
    #      QList<QVersionNumber> &versions)
    one.setAvailableVersions(
        QList[QVersionNumber](
            [
                QVersionNumber(6, 12, 1),
                QVersionNumber(6, 2),
                QVersionNumber(7, 0, 3)]))
    other.setAvailableVersions(
        QList[QVersionNumber](
            [
                QVersionNumber(6, 2),
                QVersionNumber(7, 0, 3),
                QVersionNumber(6, 12, 1)]))

  def test_made(self) -> None:
    """What a new QHelpFilterSettingsWidget answers."""
    #  QHelpFilterSettingsWidget::QHelpFilterSettingsWidget(QWidget *parent)
    parent = QWidget()
    made = QHelpFilterSettingsWidget(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QHelpFilterSettingsWidget(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QHelpFilterSettingsWidget()
