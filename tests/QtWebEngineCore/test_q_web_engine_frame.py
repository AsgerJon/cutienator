"""
TestQWebEngineFrame asks each function of QWebEngineFrame what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSizeF, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QJSValue
from cutienator.QtWebEngineCore import QWebEngineFrame

from tests.charon_test import CharonTest


class TestQWebEngineFrame(CharonTest):
  """The functions of QWebEngineFrame."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineFrame()
    self.other = QWebEngineFrame()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineFrame::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineFrame::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_html_name(self) -> None:
    """What 'htmlName' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineFrame::htmlName() const
    self.assertAnswer(one.htmlName(), '')
    self.assertAnswer(other.htmlName(), '')

  def test_children(self) -> None:
    """What 'children' answers."""
    one, other = self.one, self.other
    #  QList<QWebEngineFrame> QWebEngineFrame::children() const
    self.assertEqual(len(one.children()), 0)
    self.assertEqual(len(other.children()), 0)

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineFrame::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSizeF QWebEngineFrame::size() const
    self.assertAnswer(one.size(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.size(), QSizeF(-1.0, -1.0))

  def test_is_main_frame(self) -> None:
    """What 'isMainFrame' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineFrame::isMainFrame() const
    self.assertAnswer(one.isMainFrame(), False)
    self.assertAnswer(other.isMainFrame(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QWebEngineFrame &lhs, const QWebEngineFrame
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWebEngineFrame(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QWebEngineFrame &lhs, const QWebEngineFrame
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWebEngineFrame(), False)

  def test_made(self) -> None:
    """What a new QWebEngineFrame answers."""
    one, other = self.one, self.other
    #  QWebEngineFrame::QWebEngineFrame()
    made = QWebEngineFrame()
    #  QWebEngineFrame::QWebEngineFrame(const QWebEngineFrame &other)
    made = QWebEngineFrame(other)
    made = QWebEngineFrame(one)

  def test_run_java_script(self) -> None:
    """What 'runJavaScript' answers."""
    one, other = self.one, self.other
    #  void QWebEngineFrame::runJavaScript(const QString &script, const
    #      QJSValue &callback)
    one.runJavaScript(
        'Hello World', QJSValue(QJSValue.SpecialValue.UndefinedValue))
    other.runJavaScript('abcdefgh', QJSValue())
    #  void QWebEngineFrame::runJavaScript(const QString &script, quint32
    #      worldId, const QJSValue &callback)
    one.runJavaScript(
        'Hello World', 2, QJSValue(QJSValue.SpecialValue.UndefinedValue))
    other.runJavaScript('abcdefgh', 3, QJSValue())
