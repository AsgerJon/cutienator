"""
TestQShortcut asks each function of QShortcut what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QObject, Qt
from cutienator.QtGui import QGuiApplication, QKeySequence, QShortcut

from tests.charon_test import CharonTest


class TestQShortcut(CharonTest):
  """The functions of QShortcut."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShortcut(QObject())
    self.other = QShortcut(QObject())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QShortcut::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QShortcut.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QShortcut.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QShortcut.tr('Hello World'), 'Hello World')
    self.assertAnswer(QShortcut.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QShortcut::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_key(self) -> None:
    """What 'key' answers."""
    one, other = self.one, self.other
    #  QKeySequence QShortcut::key() const
    self.assertAnswer(one.key(), QKeySequence())
    self.assertAnswer(other.key(), QKeySequence())

  def test_keys(self) -> None:
    """What 'keys' answers."""
    one, other = self.one, self.other
    #  QList<QKeySequence> QShortcut::keys() const
    self.assertAnswer(one.keys(), QList[QKeySequence]([]))
    self.assertAnswer(other.keys(), QList[QKeySequence]([]))

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QShortcut::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_context(self) -> None:
    """What 'context' answers."""
    one, other = self.one, self.other
    #  Qt::ShortcutContext QShortcut::context() const
    self.assertAnswer(one.context(), Qt.ShortcutContext.WindowShortcut)
    self.assertAnswer(other.context(), Qt.ShortcutContext.WindowShortcut)

  def test_auto_repeat(self) -> None:
    """What 'autoRepeat' answers."""
    one, other = self.one, self.other
    #  bool QShortcut::autoRepeat() const
    self.assertAnswer(one.autoRepeat(), True)
    self.assertAnswer(other.autoRepeat(), True)

  def test_whats_this(self) -> None:
    """What 'whatsThis' answers."""
    one, other = self.one, self.other
    #  QString QShortcut::whatsThis() const
    self.assertAnswer(one.whatsThis(), '')
    self.assertAnswer(other.whatsThis(), '')

  def test_set_key(self) -> None:
    """What 'setKey' answers."""
    one, other = self.one, self.other
    #  void QShortcut::setKey(const QKeySequence &key)
    one.setKey(QKeySequence('Ctrl+A'))
    self.assertAnswer(one.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        one.keys(), QList[QKeySequence]([QKeySequence('Ctrl+A')]))
    other.setKey(QKeySequence('Alt+F4'))
    self.assertAnswer(other.key(), QKeySequence('Alt+F4'))
    self.assertAnswer(
        other.keys(), QList[QKeySequence]([QKeySequence('Alt+F4')]))

  def test_set_keys(self) -> None:
    """What 'setKeys' answers."""
    one, other = self.one, self.other
    #  void QShortcut::setKeys(QKeySequence::StandardKey key)
    one.setKeys(QKeySequence.StandardKey.HelpContents)
    self.assertAnswer(one.key(), QKeySequence('F1'))
    self.assertAnswer(
        one.keys(),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))
    other.setKeys(QKeySequence.StandardKey.Cancel)
    self.assertAnswer(other.key(), QKeySequence('Esc'))
    self.assertAnswer(
        other.keys(),
        QList[QKeySequence]([QKeySequence('Esc'), QKeySequence('Cancel')]))
    #  void QShortcut::setKeys(const QList<QKeySequence> &keys)
    one.setKeys(
        QList[QKeySequence](
            [
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A')]))
    self.assertAnswer(one.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        one.keys(),
        QList[QKeySequence](
            [
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A')]))
    other.setKeys(
        QList[QKeySequence](
            [
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4')]))
    self.assertAnswer(other.key(), QKeySequence('Alt+F4'))
    self.assertAnswer(
        other.keys(),
        QList[QKeySequence](
            [
                QKeySequence('Alt+F4'),
                QKeySequence('Ctrl+A'),
                QKeySequence('Alt+F4')]))

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QShortcut::setEnabled(bool enable)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_context(self) -> None:
    """What 'setContext' answers."""
    one, other = self.one, self.other
    #  void QShortcut::setContext(Qt::ShortcutContext context)
    one.setContext(Qt.ShortcutContext.WindowShortcut)
    other.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
    self.assertAnswer(
        other.context(), Qt.ShortcutContext.WidgetWithChildrenShortcut)

  def test_set_auto_repeat(self) -> None:
    """What 'setAutoRepeat' answers."""
    one, other = self.one, self.other
    #  void QShortcut::setAutoRepeat(bool on)
    one.setAutoRepeat(True)
    other.setAutoRepeat(False)
    self.assertAnswer(other.autoRepeat(), False)

  def test_set_whats_this(self) -> None:
    """What 'setWhatsThis' answers."""
    one, other = self.one, self.other
    #  void QShortcut::setWhatsThis(const QString &text)
    one.setWhatsThis('Hello World')
    self.assertAnswer(one.whatsThis(), 'Hello World')
    other.setWhatsThis('abcdefgh')
    self.assertAnswer(other.whatsThis(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QShortcut answers."""
    #  QShortcut::QShortcut(QObject *parent)
    parent7 = QObject()
    made = QShortcut(parent7)
    parent8 = QObject()
    made = QShortcut(parent8)
    #  QShortcut::QShortcut(const QKeySequence &key, QObject *parent, const
    #      char *member, const char *ambiguousMember, Qt::ShortcutContext
    #      context)
    parent9 = QObject()
    made = QShortcut(
        QKeySequence('Ctrl+A'),
        parent9,
        'Hello World',
        'abcdefgh',
        Qt.ShortcutContext.WindowShortcut)
    self.assertAnswer(made.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        made.keys(), QList[QKeySequence]([QKeySequence('Ctrl+A')]))
    parent10 = QObject()
    made = QShortcut(
        QKeySequence('Alt+F4'),
        parent10,
        'abcdefgh',
        'x=1; y=2',
        Qt.ShortcutContext.WidgetWithChildrenShortcut)
    self.assertAnswer(made.key(), QKeySequence('Alt+F4'))
    self.assertAnswer(
        made.keys(), QList[QKeySequence]([QKeySequence('Alt+F4')]))
    self.assertAnswer(
        made.context(), Qt.ShortcutContext.WidgetWithChildrenShortcut)
    parent11 = QObject()
    made = QShortcut(QKeySequence('Ctrl+A'), parent11)
    self.assertAnswer(made.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        made.keys(), QList[QKeySequence]([QKeySequence('Ctrl+A')]))
    parent12 = QObject()
    made = QShortcut(QKeySequence('Ctrl+A'), parent12, 'Hello World')
    self.assertAnswer(made.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        made.keys(), QList[QKeySequence]([QKeySequence('Ctrl+A')]))
    parent13 = QObject()
    made = QShortcut(
        QKeySequence('Ctrl+A'), parent13, 'Hello World', 'abcdefgh')
    self.assertAnswer(made.key(), QKeySequence('Ctrl+A'))
    self.assertAnswer(
        made.keys(), QList[QKeySequence]([QKeySequence('Ctrl+A')]))
    #  QShortcut::QShortcut(QKeySequence::StandardKey key, QObject *parent,
    #      const char *member, const char *ambiguousMember,
    #      Qt::ShortcutContext context)
    parent14 = QObject()
    made = QShortcut(
        QKeySequence.StandardKey.HelpContents,
        parent14,
        'Hello World',
        'abcdefgh',
        Qt.ShortcutContext.WindowShortcut)
    self.assertAnswer(made.key(), QKeySequence('F1'))
    self.assertAnswer(
        made.keys(),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))
    parent15 = QObject()
    made = QShortcut(
        QKeySequence.StandardKey.Cancel,
        parent15,
        'abcdefgh',
        'x=1; y=2',
        Qt.ShortcutContext.WidgetWithChildrenShortcut)
    self.assertAnswer(made.key(), QKeySequence('Esc'))
    self.assertAnswer(
        made.keys(),
        QList[QKeySequence]([QKeySequence('Esc'), QKeySequence('Cancel')]))
    self.assertAnswer(
        made.context(), Qt.ShortcutContext.WidgetWithChildrenShortcut)
    parent16 = QObject()
    made = QShortcut(QKeySequence.StandardKey.HelpContents, parent16)
    self.assertAnswer(made.key(), QKeySequence('F1'))
    self.assertAnswer(
        made.keys(),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))
    parent17 = QObject()
    made = QShortcut(
        QKeySequence.StandardKey.HelpContents, parent17, 'Hello World')
    self.assertAnswer(made.key(), QKeySequence('F1'))
    self.assertAnswer(
        made.keys(),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))
    parent18 = QObject()
    made = QShortcut(
        QKeySequence.StandardKey.HelpContents,
        parent18,
        'Hello World',
        'abcdefgh')
    self.assertAnswer(made.key(), QKeySequence('F1'))
    self.assertAnswer(
        made.keys(),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))

  def test_activated(self) -> None:
    """What 'activated' answers."""
    one, other = self.one, self.other
    #  void QShortcut::activated()
    self.assertEmits(one.activated, (), ())
    self.assertEmits(other.activated, (), ())

  def test_activated_ambiguously(self) -> None:
    """What 'activatedAmbiguously' answers."""
    one, other = self.one, self.other
    #  void QShortcut::activatedAmbiguously()
    self.assertEmits(one.activatedAmbiguously, (), ())
    self.assertEmits(other.activatedAmbiguously, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QShortcut::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), False)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), False)

class TestQShortcutOfQt(TestQShortcut):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
