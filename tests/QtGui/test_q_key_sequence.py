"""
TestQKeySequence asks each function of QKeySequence what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QKeyCombination, QList, Qt
from cutienator.QtGui import QGuiApplication, QKeySequence

from tests.charon_test import CharonTest


class TestQKeySequence(CharonTest):
  """The functions of QKeySequence."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeySequence('Ctrl+A')
    self.other = QKeySequence('Alt+F4')
    self.empty = QKeySequence()

  def test_list_to_string(self) -> None:
    """What 'listToString' answers."""
    #  QString QKeySequence::listToString(const QList<QKeySequence> &list,
    #      SequenceFormat format)
    self.assertAnswer(
        QKeySequence.listToString(
            QList[QKeySequence](
                [
                    QKeySequence('Ctrl+A'),
                    QKeySequence('Alt+F4'),
                    QKeySequence('Ctrl+A')]),
            QKeySequence.SequenceFormat.PortableText),
        'Ctrl+A; Alt+F4; Ctrl+A')
    self.assertAnswer(
        QKeySequence.listToString(
            QList[QKeySequence](
                [
                    QKeySequence('Alt+F4'),
                    QKeySequence('Ctrl+A'),
                    QKeySequence('Alt+F4')]),
            QKeySequence.SequenceFormat.PortableText),
        'Alt+F4; Ctrl+A; Alt+F4')
    self.assertAnswer(
        QKeySequence.listToString(
            QList[QKeySequence](
                [
                    QKeySequence('Ctrl+A'),
                    QKeySequence('Alt+F4'),
                    QKeySequence('Ctrl+A')])),
        'Ctrl+A; Alt+F4; Ctrl+A')

  def test_mnemonic(self) -> None:
    """What 'mnemonic' answers."""
    #  QKeySequence QKeySequence::mnemonic(const QString &text)
    self.assertAnswer(QKeySequence.mnemonic('Hello World'), QKeySequence())
    self.assertAnswer(QKeySequence.mnemonic('abcdefgh'), QKeySequence())

  def test_key_bindings(self) -> None:
    """What 'keyBindings' answers."""
    #  QList<QKeySequence> QKeySequence::keyBindings(StandardKey key)
    self.assertAnswer(
        QKeySequence.keyBindings(QKeySequence.StandardKey.HelpContents),
        QList[QKeySequence]([QKeySequence('F1'), QKeySequence('Help')]))
    self.assertAnswer(
        QKeySequence.keyBindings(QKeySequence.StandardKey.Cancel),
        QList[QKeySequence]([QKeySequence('Esc'), QKeySequence('Cancel')]))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QKeySequence::count() const
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(empty.count(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QKeySequence::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QKeySequence::toString(SequenceFormat format) const
    self.assertAnswer(
        one.toString(QKeySequence.SequenceFormat.PortableText), 'Ctrl+A')
    self.assertAnswer(
        other.toString(QKeySequence.SequenceFormat.PortableText), 'Alt+F4')
    self.assertAnswer(one.toString(), 'Ctrl+A')

  def test_matches(self) -> None:
    """What 'matches' answers."""
    one, other = self.one, self.other
    #  SequenceMatch QKeySequence::matches(const QKeySequence &seq) const
    self.assertAnswer(one.matches(other), QKeySequence.SequenceMatch.NoMatch)
    self.assertAnswer(other.matches(one), QKeySequence.SequenceMatch.NoMatch)

  def test_is_detached(self) -> None:
    """What 'isDetached' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QKeySequence::isDetached() const
    self.assertAnswer(one.isDetached(), True)
    self.assertAnswer(other.isDetached(), True)
    self.assertAnswer(empty.isDetached(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QKeySequence::operator==(const QKeySequence &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QKeySequence('Ctrl+A'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QKeySequence::operator!=(const QKeySequence &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QKeySequence('Ctrl+A'), True)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool QKeySequence::operator<(const QKeySequence &ks) const
    self.assertAnswer(one < other, True)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QKeySequence('Ctrl+A'), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool QKeySequence::operator>(const QKeySequence &other) const
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, True)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QKeySequence('Ctrl+A'), True)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool QKeySequence::operator<=(const QKeySequence &other) const
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QKeySequence('Ctrl+A'), False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool QKeySequence::operator>=(const QKeySequence &other) const
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QKeySequence('Ctrl+A'), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &in, const QKeySequence &ks)
    self.assertAnswer(
        self.written(one), QByteArray(b'\x00\x00\x00\x01\x04\x00\x00A'))
    self.assertAnswer(
        self.written(other), QByteArray(b'\x00\x00\x00\x01\t\x00\x003'))

  def test_made(self) -> None:
    """What a new QKeySequence answers."""
    #  QKeySequence::QKeySequence()
    self.assertAnswer(QKeySequence(), QKeySequence())
    #  QKeySequence::QKeySequence(int k1, int k2, int k3, int k4)
    self.assertAnswer(
        QKeySequence(2, 3, 5, 7), QKeySequence('\x02, \x03, \x05, \x07'))
    self.assertAnswer(
        QKeySequence(3, 5, 7, 2), QKeySequence('\x03, \x05, \x07, \x02'))
    self.assertAnswer(QKeySequence(2), QKeySequence('\x02'))
    self.assertAnswer(QKeySequence(2, 3), QKeySequence('\x02, \x03'))
    self.assertAnswer(
        QKeySequence(2, 3, 5), QKeySequence('\x02, \x03, \x05'))
    #  QKeySequence::QKeySequence(QKeyCombination k1, QKeyCombination k2,
    #      QKeyCombination k3, QKeyCombination k4)
    self.assertAnswer(
        QKeySequence(
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5),
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5)),
        QKeySequence('Ctrl+A, Shift+F5, Ctrl+A, Shift+F5'))
    self.assertAnswer(
        QKeySequence(
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5),
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5),
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)),
        QKeySequence('Shift+F5, Ctrl+A, Shift+F5, Ctrl+A'))
    self.assertAnswer(
        QKeySequence(
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)),
        QKeySequence('Ctrl+A'))
    self.assertAnswer(
        QKeySequence(
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5)),
        QKeySequence('Ctrl+A, Shift+F5'))
    self.assertAnswer(
        QKeySequence(
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A),
            QKeyCombination(
                Qt.KeyboardModifier.ShiftModifier, Qt.Key.Key_F5),
            QKeyCombination(
                Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)),
        QKeySequence('Ctrl+A, Shift+F5, Ctrl+A'))
    #  QKeySequence::QKeySequence(const QKeySequence &ks)
    self.assertAnswer(
        QKeySequence(QKeySequence('Alt+F4')), QKeySequence('Alt+F4'))
    self.assertAnswer(
        QKeySequence(QKeySequence('Ctrl+A')), QKeySequence('Ctrl+A'))
    #  QKeySequence::QKeySequence(StandardKey key)
    self.assertAnswer(
        QKeySequence(QKeySequence.StandardKey.HelpContents),
        QKeySequence('F1'))
    self.assertAnswer(
        QKeySequence(QKeySequence.StandardKey.Cancel), QKeySequence('Esc'))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QKeySequence::swap(QKeySequence &other)
    given = QKeySequence('Ctrl+A')
    one.swap(given)
    self.assertAnswer(one, QKeySequence('Ctrl+A'))
    self.assertAnswer(given, QKeySequence('Ctrl+A'))
    given = QKeySequence('Alt+F4')
    other.swap(given)
    self.assertAnswer(other, QKeySequence('Alt+F4'))
    self.assertAnswer(given, QKeySequence('Alt+F4'))
