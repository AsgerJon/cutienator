"""
TestQFormBuilder asks each function of QFormBuilder what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtDesigner import QFormBuilder
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQFormBuilder(CharonTest):
  """The functions of QFormBuilder."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFormBuilder()
    self.other = QFormBuilder()

  def test_widget_by_name(self) -> None:
    """What 'widgetByName' answers."""
    #  QWidget *QFormBuilder::widgetByName(QWidget *topLevel, const QString
    #      &name)
    topLevel = QWidget()
    self.assertIsNone(QFormBuilder.widgetByName(topLevel, 'Hello World'))
    topLevel2 = QWidget()
    self.assertIsNone(QFormBuilder.widgetByName(topLevel2, 'abcdefgh'))

  def test_plugin_paths(self) -> None:
    """What 'pluginPaths' answers."""
    one, other = self.one, self.other
    #  QStringList QFormBuilder::pluginPaths() const
    self.assertAnswer(one.pluginPaths(), QStringList([]))
    self.assertAnswer(other.pluginPaths(), QStringList([]))

  def test_custom_widgets(self) -> None:
    """What 'customWidgets' answers."""
    one, other = self.one, self.other
    #  QList<QDesignerCustomWidgetInterface *> QFormBuilder::customWidgets()
    #      const
    self.assertEqual(len(one.customWidgets()), 0)
    self.assertEqual(len(other.customWidgets()), 0)

  def test_set_plugin_path(self) -> None:
    """What 'setPluginPath' answers."""
    one, other = self.one, self.other
    #  void QFormBuilder::setPluginPath(const QStringList &pluginPaths)
    one.setPluginPath(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.pluginPaths(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setPluginPath(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.pluginPaths(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_made(self) -> None:
    """What a new QFormBuilder answers."""
    #  QFormBuilder::QFormBuilder()
    made = QFormBuilder()

  def test_clear_plugin_paths(self) -> None:
    """What 'clearPluginPaths' answers."""
    one, other = self.one, self.other
    #  void QFormBuilder::clearPluginPaths()
    one.clearPluginPaths()
    other.clearPluginPaths()

  def test_add_plugin_path(self) -> None:
    """What 'addPluginPath' answers."""
    one, other = self.one, self.other
    #  void QFormBuilder::addPluginPath(const QString &pluginPath)
    one.addPluginPath('Hello World')
    self.assertAnswer(one.pluginPaths(), QStringList(['Hello World']))
    other.addPluginPath('abcdefgh')
    self.assertAnswer(other.pluginPaths(), QStringList(['abcdefgh']))

  def test_create_widget(self) -> None:
    """What 'createWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QFormBuilder::createWidget(const QString &widgetName, QWidget
    #      *parentWidget, const QString &name)
    parentWidget = QWidget()
    self.assertIsNone(
        one.createWidget('Hello World', parentWidget, 'abcdefgh'))
    parentWidget2 = QWidget()
    self.assertIsNone(
        other.createWidget('abcdefgh', parentWidget2, 'x=1; y=2'))

  def test_create_layout(self) -> None:
    """What 'createLayout' answers."""
    one, other = self.one, self.other
    #  QLayout *QFormBuilder::createLayout(const QString &layoutName, QObject
    #      *parent, const QString &name)
    parent = QObject()
    self.assertIsNone(one.createLayout('Hello World', parent, 'abcdefgh'))
    parent2 = QObject()
    self.assertIsNone(other.createLayout('abcdefgh', parent2, 'x=1; y=2'))

  def test_update_custom_widgets(self) -> None:
    """What 'updateCustomWidgets' answers."""
    one, other = self.one, self.other
    #  void QFormBuilder::updateCustomWidgets()
    one.updateCustomWidgets()
    other.updateCustomWidgets()

class TestQFormBuilderOfQt(TestQFormBuilder):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
