"""
TestQCommandLineParser asks each function of QCommandLineParser what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCommandLineOption, QCommandLineParser, QList
from cutienator.QtCore import QStringList

from tests.charon_test import CharonTest


class TestQCommandLineParser(CharonTest):
  """The functions of QCommandLineParser."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCommandLineParser()
    self.other = QCommandLineParser()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCommandLineParser::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    self.assertAnswer(
        QCommandLineParser.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCommandLineParser.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCommandLineParser.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCommandLineParser.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_application_description(self) -> None:
    """What 'applicationDescription' answers."""
    one, other = self.one, self.other
    #  QString QCommandLineParser::applicationDescription() const
    self.assertAnswer(one.applicationDescription(), '')
    self.assertAnswer(other.applicationDescription(), '')

  def test_error_text(self) -> None:
    """What 'errorText' answers."""
    one, other = self.one, self.other
    #  QString QCommandLineParser::errorText() const
    self.assertAnswer(one.errorText(), '')
    self.assertAnswer(other.errorText(), '')

  def test_is_set(self) -> None:
    """What 'isSet' answers."""
    one, other = self.one, self.other
    #  bool QCommandLineParser::isSet(const QString &name) const
    self.assertAnswer(one.isSet('Hello World'), False)
    self.assertAnswer(other.isSet('abcdefgh'), False)
    self.assertAnswer(one.isSet('x=1; y=2'), False)
    self.assertAnswer(other.isSet('Hello World'), False)
    #  bool QCommandLineParser::isSet(const QCommandLineOption &option) const
    self.assertAnswer(
        one.isSet(QCommandLineOption('a', 'one of them')), False)
    self.assertAnswer(other.isSet(QCommandLineOption('b')), False)
    self.assertAnswer(
        one.isSet(QCommandLineOption('a', 'one of them')), False)
    self.assertAnswer(other.isSet(QCommandLineOption('b')), False)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QCommandLineParser::value(const QString &name) const
    self.assertAnswer(one.value('Hello World'), '')
    self.assertAnswer(other.value('abcdefgh'), '')
    #  QString QCommandLineParser::value(const QCommandLineOption &option)
    #      const
    self.assertAnswer(one.value(QCommandLineOption('a', 'one of them')), '')
    self.assertAnswer(other.value(QCommandLineOption('b')), '')

  def test_values(self) -> None:
    """What 'values' answers."""
    one, other = self.one, self.other
    #  QStringList QCommandLineParser::values(const QString &name) const
    self.assertAnswer(one.values('Hello World'), QStringList([]))
    self.assertAnswer(other.values('abcdefgh'), QStringList([]))
    #  QStringList QCommandLineParser::values(const QCommandLineOption
    #      &option) const
    self.assertAnswer(
        one.values(QCommandLineOption('a', 'one of them')), QStringList([]))
    self.assertAnswer(other.values(QCommandLineOption('b')), QStringList([]))

  def test_positional_arguments(self) -> None:
    """What 'positionalArguments' answers."""
    one, other = self.one, self.other
    #  QStringList QCommandLineParser::positionalArguments() const
    self.assertAnswer(one.positionalArguments(), QStringList([]))
    self.assertAnswer(other.positionalArguments(), QStringList([]))

  def test_option_names(self) -> None:
    """What 'optionNames' answers."""
    one, other = self.one, self.other
    #  QStringList QCommandLineParser::optionNames() const
    self.assertAnswer(one.optionNames(), QStringList([]))
    self.assertAnswer(other.optionNames(), QStringList([]))

  def test_unknown_option_names(self) -> None:
    """What 'unknownOptionNames' answers."""
    one, other = self.one, self.other
    #  QStringList QCommandLineParser::unknownOptionNames() const
    self.assertAnswer(one.unknownOptionNames(), QStringList([]))
    self.assertAnswer(other.unknownOptionNames(), QStringList([]))

  def test_help_text(self) -> None:
    """What 'helpText' answers."""
    one, other = self.one, self.other
    #  QString QCommandLineParser::helpText() const
    self.assertAnswer(one.helpText(), 'Usage: <executable_name>\n\n')
    self.assertAnswer(other.helpText(), 'Usage: <executable_name>\n\n')

  def test_set_single_dash_word_option_mode(self) -> None:
    """What 'setSingleDashWordOptionMode' answers."""
    one, other = self.one, self.other
    #  void QCommandLineParser::setSingleDashWordOptionMode(
    #      SingleDashWordOptionMode parsingMode)
    one.setSingleDashWordOptionMode(
        QCommandLineParser.SingleDashWordOptionMode.ParseAsLongOptions)
    other.setSingleDashWordOptionMode(
        QCommandLineParser.SingleDashWordOptionMode.ParseAsLongOptions)

  def test_set_options_after_positional_arguments_mode(self) -> None:
    """What 'setOptionsAfterPositionalArgumentsMode' answers."""
    one, other = self.one, self.other
    #  void QCommandLineParser::setOptionsAfterPositionalArgumentsMode(
    #      OptionsAfterPositionalArgumentsMode mode)
    one.setOptionsAfterPositionalArgumentsMode(
        QCommandLineParser.OptionsAfterPositionalArgumentsMode
        .ParseAsPositionalArguments)
    other.setOptionsAfterPositionalArgumentsMode(
        QCommandLineParser.OptionsAfterPositionalArgumentsMode
        .ParseAsPositionalArguments)

  def test_set_application_description(self) -> None:
    """What 'setApplicationDescription' answers."""
    one, other = self.one, self.other
    #  void QCommandLineParser::setApplicationDescription(const QString
    #      &description)
    one.setApplicationDescription('Hello World')
    self.assertAnswer(one.applicationDescription(), 'Hello World')
    self.assertAnswer(
        one.helpText(), 'Usage: <executable_name>\nHello World\n\n')
    other.setApplicationDescription('abcdefgh')
    self.assertAnswer(other.applicationDescription(), 'abcdefgh')
    self.assertAnswer(
        other.helpText(), 'Usage: <executable_name>\nabcdefgh\n\n')

  def test_made(self) -> None:
    """What a new QCommandLineParser answers."""
    #  QCommandLineParser::QCommandLineParser()
    made = QCommandLineParser()

  def test_add_option(self) -> None:
    """What 'addOption' answers."""
    one, other = self.one, self.other
    #  bool QCommandLineParser::addOption(const QCommandLineOption
    #      &commandLineOption)
    self.assertAnswer(
        one.addOption(QCommandLineOption('a', 'one of them')), True)
    self.assertAnswer(
        one.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -a  one of them'
        '\n')
    self.assertAnswer(other.addOption(QCommandLineOption('b')), True)
    self.assertAnswer(
        other.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -b\n')
    self.assertAnswer(
        one.addOption(QCommandLineOption('a', 'one of them')), False)
    self.assertAnswer(other.addOption(QCommandLineOption('b')), False)

  def test_add_options(self) -> None:
    """What 'addOptions' answers."""
    one, other = self.one, self.other
    #  bool QCommandLineParser::addOptions(const QList<QCommandLineOption>
    #      &options)
    self.assertAnswer(
        one.addOptions(
            QList[QCommandLineOption](
                [
                    QCommandLineOption('a', 'one of them'),
                    QCommandLineOption('b'),
                    QCommandLineOption('a', 'one of them')])),
        False)
    self.assertAnswer(
        one.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -a  one of them'
        '\n  -b\n')
    self.assertAnswer(
        other.addOptions(
            QList[QCommandLineOption](
                [
                    QCommandLineOption('b'),
                    QCommandLineOption('a', 'one of them'),
                    QCommandLineOption('b')])),
        False)
    self.assertAnswer(
        other.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -b\n  -a  one of'
        ' them\n')
    self.assertAnswer(
        one.addOptions(
            QList[QCommandLineOption](
                [
                    QCommandLineOption('a', 'one of them'),
                    QCommandLineOption('b'),
                    QCommandLineOption('a', 'one of them')])),
        False)
    self.assertAnswer(
        other.addOptions(
            QList[QCommandLineOption](
                [
                    QCommandLineOption('b'),
                    QCommandLineOption('a', 'one of them'),
                    QCommandLineOption('b')])),
        False)

  def test_add_version_option(self) -> None:
    """What 'addVersionOption' answers."""
    one, other = self.one, self.other
    #  QCommandLineOption QCommandLineParser::addVersionOption()
    given = one.addVersionOption()
    self.assertIs(type(given), QCommandLineOption)
    self.assertAnswer(given.names(), QStringList(['v', 'version']))
    self.assertAnswer(given.valueName(), '')
    self.assertAnswer(given.description(), 'Displays version information.')
    self.assertAnswer(given.defaultValues(), QStringList([]))
    self.assertAnswer(given.flags(), QCommandLineOption.Flags(0))
    self.assertAnswer(
        one.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -v, --version  D'
        'isplays version information.\n')
    given = other.addVersionOption()
    self.assertIs(type(given), QCommandLineOption)
    self.assertAnswer(given.names(), QStringList(['v', 'version']))
    self.assertAnswer(given.valueName(), '')
    self.assertAnswer(given.description(), 'Displays version information.')
    self.assertAnswer(given.defaultValues(), QStringList([]))
    self.assertAnswer(given.flags(), QCommandLineOption.Flags(0))
    self.assertAnswer(
        other.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -v, --version  D'
        'isplays version information.\n')

  def test_add_help_option(self) -> None:
    """What 'addHelpOption' answers."""
    one, other = self.one, self.other
    #  QCommandLineOption QCommandLineParser::addHelpOption()
    given = one.addHelpOption()
    self.assertIs(type(given), QCommandLineOption)
    self.assertAnswer(given.names(), QStringList(['h', 'help']))
    self.assertAnswer(given.valueName(), '')
    self.assertAnswer(
        given.description(), 'Displays help on commandline options.')
    self.assertAnswer(given.defaultValues(), QStringList([]))
    self.assertAnswer(given.flags(), QCommandLineOption.Flags(0))
    self.assertAnswer(
        one.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -h, --help  Disp'
        'lays help on commandline options.\n  --help-all  Displays help, in'
        'cluding generic Qt options.\n')
    given = other.addHelpOption()
    self.assertIs(type(given), QCommandLineOption)
    self.assertAnswer(given.names(), QStringList(['h', 'help']))
    self.assertAnswer(given.valueName(), '')
    self.assertAnswer(
        given.description(), 'Displays help on commandline options.')
    self.assertAnswer(given.defaultValues(), QStringList([]))
    self.assertAnswer(given.flags(), QCommandLineOption.Flags(0))
    self.assertAnswer(
        other.helpText(),
        'Usage: <executable_name> [options]\n\nOptions:\n  -h, --help  Disp'
        'lays help on commandline options.\n  --help-all  Displays help, in'
        'cluding generic Qt options.\n')

  def test_add_positional_argument(self) -> None:
    """What 'addPositionalArgument' answers."""
    one, other = self.one, self.other
    #  void QCommandLineParser::addPositionalArgument(const QString &name,
    #      const QString &description, const QString &syntax)
    one.addPositionalArgument('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(
        one.helpText(),
        'Usage: <executable_name> x=1; y=2\n\nArguments:\n  Hello World  ab'
        'cdefgh\n')
    other.addPositionalArgument('abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(
        other.helpText(),
        'Usage: <executable_name> Hello World\n\nArguments:\n  abcdefgh  x='
        '1; y=2\n')
    one.addPositionalArgument('Hello World', 'abcdefgh')
    self.assertAnswer(
        one.helpText(),
        'Usage: <executable_name> x=1; y=2 Hello World\n\nArguments:\n  Hel'
        'lo World  abcdefgh\n  Hello World  abcdefgh\n')

  def test_clear_positional_arguments(self) -> None:
    """What 'clearPositionalArguments' answers."""
    one, other = self.one, self.other
    #  void QCommandLineParser::clearPositionalArguments()
    one.clearPositionalArguments()
    other.clearPositionalArguments()

  def test_process(self) -> None:
    """What 'process' answers."""
    one, other = self.one, self.other
    #  void QCommandLineParser::process(const QStringList &arguments)
    one.process(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.positionalArguments(),
        QStringList(['bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.process(QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.positionalArguments(),
        QStringList(['gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_parse(self) -> None:
    """What 'parse' answers."""
    one, other = self.one, self.other
    #  bool QCommandLineParser::parse(const QStringList &arguments)
    self.assertAnswer(
        one.parse(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        True)
    self.assertAnswer(
        one.positionalArguments(),
        QStringList(['bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        other.parse(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        True)
    self.assertAnswer(
        other.positionalArguments(),
        QStringList(['gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        one.parse(QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w'])),
        True)
    self.assertAnswer(
        one.positionalArguments(),
        QStringList(['q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(
        other.parse(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        True)
    self.assertAnswer(
        other.positionalArguments(),
        QStringList(['bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
