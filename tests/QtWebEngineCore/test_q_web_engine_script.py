"""
TestQWebEngineScript asks each function of QWebEngineScript what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineScript

from tests.charon_test import CharonTest


class TestQWebEngineScript(CharonTest):
  """The functions of QWebEngineScript."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineScript()
    self.other = QWebEngineScript()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineScript::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_source_url(self) -> None:
    """What 'sourceUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineScript::sourceUrl() const
    self.assertAnswer(one.sourceUrl(), QUrl())
    self.assertAnswer(other.sourceUrl(), QUrl())

  def test_source_code(self) -> None:
    """What 'sourceCode' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineScript::sourceCode() const
    self.assertAnswer(one.sourceCode(), '')
    self.assertAnswer(other.sourceCode(), '')

  def test_injection_point(self) -> None:
    """What 'injectionPoint' answers."""
    one, other = self.one, self.other
    #  InjectionPoint QWebEngineScript::injectionPoint() const
    self.assertAnswer(
        one.injectionPoint(), QWebEngineScript.InjectionPoint.Deferred)
    self.assertAnswer(
        other.injectionPoint(), QWebEngineScript.InjectionPoint.Deferred)

  def test_world_id(self) -> None:
    """What 'worldId' answers."""
    one, other = self.one, self.other
    #  quint32 QWebEngineScript::worldId() const
    self.assertAnswer(one.worldId(), 1)
    self.assertAnswer(other.worldId(), 1)

  def test_runs_on_sub_frames(self) -> None:
    """What 'runsOnSubFrames' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineScript::runsOnSubFrames() const
    self.assertAnswer(one.runsOnSubFrames(), False)
    self.assertAnswer(other.runsOnSubFrames(), False)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::setName(const QString &a0)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_source_url(self) -> None:
    """What 'setSourceUrl' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::setSourceUrl(const QUrl &url)
    one.setSourceUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.sourceUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSourceUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.sourceUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_source_code(self) -> None:
    """What 'setSourceCode' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::setSourceCode(const QString &a0)
    one.setSourceCode('Hello World')
    self.assertAnswer(one.sourceCode(), 'Hello World')
    other.setSourceCode('abcdefgh')
    self.assertAnswer(other.sourceCode(), 'abcdefgh')

  def test_set_injection_point(self) -> None:
    """What 'setInjectionPoint' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::setInjectionPoint(InjectionPoint a0)
    one.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentReady)
    self.assertAnswer(
        one.injectionPoint(), QWebEngineScript.InjectionPoint.DocumentReady)
    other.setInjectionPoint(QWebEngineScript.InjectionPoint.DocumentCreation)
    self.assertAnswer(
        other.injectionPoint(),
        QWebEngineScript.InjectionPoint.DocumentCreation)

  def test_set_world_id(self) -> None:
    """What 'setWorldId' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::setWorldId(quint32 a0)
    one.setWorldId(2)
    self.assertAnswer(one.worldId(), 2)
    other.setWorldId(3)
    self.assertAnswer(other.worldId(), 3)

  def test_set_runs_on_sub_frames(self) -> None:
    """What 'setRunsOnSubFrames' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::setRunsOnSubFrames(bool on)
    one.setRunsOnSubFrames(True)
    self.assertAnswer(one.runsOnSubFrames(), True)
    other.setRunsOnSubFrames(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineScript::operator==(const QWebEngineScript &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWebEngineScript(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineScript::operator!=(const QWebEngineScript &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWebEngineScript(), False)

  def test_made(self) -> None:
    """What a new QWebEngineScript answers."""
    one, other = self.one, self.other
    #  QWebEngineScript::QWebEngineScript()
    made = QWebEngineScript()
    #  QWebEngineScript::QWebEngineScript(const QWebEngineScript &other)
    made = QWebEngineScript(other)
    made = QWebEngineScript(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEngineScript::swap(QWebEngineScript &other)
    one.swap(other)
    other.swap(one)
