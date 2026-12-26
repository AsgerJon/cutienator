"""
TestQCommandLineOption asks each function of QCommandLineOption what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCommandLineOption, QStringList

from tests.charon_test import CharonTest


class TestQCommandLineOption(CharonTest):
  """The functions of QCommandLineOption."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCommandLineOption('a', 'one of them')
    self.other = QCommandLineOption('b')

  def test_names(self) -> None:
    """What 'names' answers."""
    one, other = self.one, self.other
    #  QStringList QCommandLineOption::names() const
    self.assertAnswer(one.names(), QStringList(['a']))
    self.assertAnswer(other.names(), QStringList(['b']))

  def test_value_name(self) -> None:
    """What 'valueName' answers."""
    one, other = self.one, self.other
    #  QString QCommandLineOption::valueName() const
    self.assertAnswer(one.valueName(), '')
    self.assertAnswer(other.valueName(), '')

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QCommandLineOption::description() const
    self.assertAnswer(one.description(), 'one of them')
    self.assertAnswer(other.description(), '')

  def test_default_values(self) -> None:
    """What 'defaultValues' answers."""
    one, other = self.one, self.other
    #  QStringList QCommandLineOption::defaultValues() const
    self.assertAnswer(one.defaultValues(), QStringList([]))
    self.assertAnswer(other.defaultValues(), QStringList([]))

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QCommandLineOption::flags() const
    self.assertAnswer(one.flags(), QCommandLineOption.Flags(0))
    self.assertAnswer(other.flags(), QCommandLineOption.Flags(0))

  def test_set_value_name(self) -> None:
    """What 'setValueName' answers."""
    one, other = self.one, self.other
    #  void QCommandLineOption::setValueName(const QString &name)
    one.setValueName('Hello World')
    self.assertAnswer(one.valueName(), 'Hello World')
    other.setValueName('abcdefgh')
    self.assertAnswer(other.valueName(), 'abcdefgh')

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QCommandLineOption::setDescription(const QString &description)
    one.setDescription('Hello World')
    self.assertAnswer(one.description(), 'Hello World')
    other.setDescription('abcdefgh')
    self.assertAnswer(other.description(), 'abcdefgh')

  def test_set_default_value(self) -> None:
    """What 'setDefaultValue' answers."""
    one, other = self.one, self.other
    #  void QCommandLineOption::setDefaultValue(const QString &defaultValue)
    one.setDefaultValue('Hello World')
    self.assertAnswer(one.defaultValues(), QStringList(['Hello World']))
    other.setDefaultValue('abcdefgh')
    self.assertAnswer(other.defaultValues(), QStringList(['abcdefgh']))

  def test_set_default_values(self) -> None:
    """What 'setDefaultValues' answers."""
    one, other = self.one, self.other
    #  void QCommandLineOption::setDefaultValues(const QStringList
    #      &defaultValues)
    one.setDefaultValues(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.defaultValues(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setDefaultValues(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.defaultValues(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QCommandLineOption::setFlags(Flags aflags)
    one.setFlags(QCommandLineOption.Flags.HiddenFromHelp)
    self.assertAnswer(one.flags(), QCommandLineOption.Flags.HiddenFromHelp)
    other.setFlags(QCommandLineOption.Flags.IgnoreOptionsAfter)
    self.assertAnswer(
        other.flags(), QCommandLineOption.Flags.IgnoreOptionsAfter)

  def test_made(self) -> None:
    """What a new QCommandLineOption answers."""
    one, other = self.one, self.other
    #  QCommandLineOption::QCommandLineOption(const QString &name)
    made = QCommandLineOption('Hello World')
    self.assertAnswer(made.names(), QStringList(['Hello World']))
    self.assertAnswer(made.description(), '')
    made = QCommandLineOption('abcdefgh')
    self.assertAnswer(made.names(), QStringList(['abcdefgh']))
    self.assertAnswer(made.description(), '')
    #  QCommandLineOption::QCommandLineOption(const QStringList &names)
    made = QCommandLineOption(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.names(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.description(), '')
    made = QCommandLineOption(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        made.names(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.description(), '')
    #  QCommandLineOption::QCommandLineOption(const QString &name, const
    #      QString &description, const QString &valueName, const QString
    #      &defaultValue)
    made = QCommandLineOption(
        'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.names(), QStringList(['Hello World']))
    self.assertAnswer(made.valueName(), 'x=1; y=2')
    self.assertAnswer(made.description(), 'abcdefgh')
    self.assertAnswer(made.defaultValues(), QStringList(['Hello World']))
    made = QCommandLineOption(
        'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertAnswer(made.names(), QStringList(['abcdefgh']))
    self.assertAnswer(made.valueName(), 'Hello World')
    self.assertAnswer(made.description(), 'x=1; y=2')
    self.assertAnswer(made.defaultValues(), QStringList(['abcdefgh']))
    made = QCommandLineOption('Hello World', 'abcdefgh')
    self.assertAnswer(made.names(), QStringList(['Hello World']))
    self.assertAnswer(made.description(), 'abcdefgh')
    made = QCommandLineOption('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.names(), QStringList(['Hello World']))
    self.assertAnswer(made.valueName(), 'x=1; y=2')
    self.assertAnswer(made.description(), 'abcdefgh')
    #  QCommandLineOption::QCommandLineOption(const QStringList &names, const
    #      QString &description, const QString &valueName, const QString
    #      &defaultValue)
    made = QCommandLineOption(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        'Hello World',
        'abcdefgh',
        'x=1; y=2')
    self.assertAnswer(
        made.names(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.valueName(), 'abcdefgh')
    self.assertAnswer(made.description(), 'Hello World')
    self.assertAnswer(made.defaultValues(), QStringList(['x=1; y=2']))
    made = QCommandLineOption(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        'abcdefgh',
        'x=1; y=2',
        'Hello World')
    self.assertAnswer(
        made.names(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.valueName(), 'x=1; y=2')
    self.assertAnswer(made.description(), 'abcdefgh')
    self.assertAnswer(made.defaultValues(), QStringList(['Hello World']))
    made = QCommandLineOption(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        'Hello World')
    self.assertAnswer(
        made.names(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.description(), 'Hello World')
    made = QCommandLineOption(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        'Hello World',
        'abcdefgh')
    self.assertAnswer(
        made.names(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(made.valueName(), 'abcdefgh')
    self.assertAnswer(made.description(), 'Hello World')
    #  QCommandLineOption::QCommandLineOption(const QCommandLineOption
    #      &other)
    made = QCommandLineOption(other)
    self.assertAnswer(made.names(), QStringList(['b']))
    self.assertAnswer(made.description(), '')
    made = QCommandLineOption(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCommandLineOption::swap(QCommandLineOption &other)
    one.swap(other)
    self.assertAnswer(one.names(), QStringList(['b']))
    self.assertAnswer(one.description(), '')
    other.swap(one)
