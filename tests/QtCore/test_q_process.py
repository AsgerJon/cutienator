"""
TestQProcess asks each function of QProcess what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QProcess, QProcessEnvironment
from cutienator.QtCore import QStringList

from tests.charon_test import CharonTest


class TestQProcess(CharonTest):
  """The functions of QProcess."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QProcess()
    self.other = QProcess()

  def test_program(self) -> None:
    """What 'program' answers."""
    one, other = self.one, self.other
    #  QString QProcess::program() const
    self.assertAnswer(one.program(), '')
    self.assertAnswer(other.program(), '')

  def test_arguments(self) -> None:
    """What 'arguments' answers."""
    one, other = self.one, self.other
    #  QStringList QProcess::arguments() const
    self.assertAnswer(one.arguments(), QStringList([]))
    self.assertAnswer(other.arguments(), QStringList([]))

  def test_process_channel_mode(self) -> None:
    """What 'processChannelMode' answers."""
    one, other = self.one, self.other
    #  ProcessChannelMode QProcess::processChannelMode() const
    self.assertAnswer(
        one.processChannelMode(),
        QProcess.ProcessChannelMode.SeparateChannels)
    self.assertAnswer(
        other.processChannelMode(),
        QProcess.ProcessChannelMode.SeparateChannels)

  def test_input_channel_mode(self) -> None:
    """What 'inputChannelMode' answers."""
    one, other = self.one, self.other
    #  InputChannelMode QProcess::inputChannelMode() const
    self.assertAnswer(
        one.inputChannelMode(),
        QProcess.InputChannelMode.ManagedInputChannel)
    self.assertAnswer(
        other.inputChannelMode(),
        QProcess.InputChannelMode.ManagedInputChannel)

  def test_read_channel(self) -> None:
    """What 'readChannel' answers."""
    one, other = self.one, self.other
    #  ProcessChannel QProcess::readChannel() const
    self.assertAnswer(
        one.readChannel(), QProcess.ProcessChannel.StandardOutput)
    self.assertAnswer(
        other.readChannel(), QProcess.ProcessChannel.StandardOutput)

  def test_working_directory(self) -> None:
    """What 'workingDirectory' answers."""
    one, other = self.one, self.other
    #  QString QProcess::workingDirectory() const
    self.assertAnswer(one.workingDirectory(), '')
    self.assertAnswer(other.workingDirectory(), '')

  def test_environment(self) -> None:
    """What 'environment' answers."""
    one, other = self.one, self.other
    #  QStringList QProcess::environment() const
    self.assertAnswer(one.environment(), QStringList([]))
    self.assertAnswer(other.environment(), QStringList([]))

  def test_process_environment(self) -> None:
    """What 'processEnvironment' answers."""
    one, other = self.one, self.other
    #  QProcessEnvironment QProcess::processEnvironment() const
    given = one.processEnvironment()
    self.assertIs(type(given), QProcessEnvironment)
    self.assertAnswer(given.inheritsFromParent(), True)
    given = other.processEnvironment()
    self.assertIs(type(given), QProcessEnvironment)
    self.assertAnswer(given.inheritsFromParent(), True)

  def test_set_program(self) -> None:
    """What 'setProgram' answers."""
    one, other = self.one, self.other
    #  void QProcess::setProgram(const QString &program)
    one.setProgram('Hello World')
    self.assertAnswer(one.program(), 'Hello World')
    other.setProgram('abcdefgh')
    self.assertAnswer(other.program(), 'abcdefgh')

  def test_set_arguments(self) -> None:
    """What 'setArguments' answers."""
    one, other = self.one, self.other
    #  void QProcess::setArguments(const QStringList &arguments)
    one.setArguments(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.arguments(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setArguments(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.arguments(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_process_channel_mode(self) -> None:
    """What 'setProcessChannelMode' answers."""
    one, other = self.one, self.other
    #  void QProcess::setProcessChannelMode(ProcessChannelMode mode)
    one.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
    self.assertAnswer(
        one.processChannelMode(), QProcess.ProcessChannelMode.MergedChannels)
    other.setProcessChannelMode(
        QProcess.ProcessChannelMode.ForwardedErrorChannel)
    self.assertAnswer(
        other.processChannelMode(),
        QProcess.ProcessChannelMode.ForwardedErrorChannel)

  def test_set_input_channel_mode(self) -> None:
    """What 'setInputChannelMode' answers."""
    one, other = self.one, self.other
    #  void QProcess::setInputChannelMode(InputChannelMode mode)
    one.setInputChannelMode(QProcess.InputChannelMode.ForwardedInputChannel)
    self.assertAnswer(
        one.inputChannelMode(),
        QProcess.InputChannelMode.ForwardedInputChannel)
    other.setInputChannelMode(
        QProcess.InputChannelMode.ForwardedInputChannel)
    self.assertAnswer(
        other.inputChannelMode(),
        QProcess.InputChannelMode.ForwardedInputChannel)

  def test_set_read_channel(self) -> None:
    """What 'setReadChannel' answers."""
    one, other = self.one, self.other
    #  void QProcess::setReadChannel(ProcessChannel channel)
    one.setReadChannel(QProcess.ProcessChannel.StandardError)
    self.assertAnswer(
        one.readChannel(), QProcess.ProcessChannel.StandardError)
    other.setReadChannel(QProcess.ProcessChannel.StandardError)
    self.assertAnswer(
        other.readChannel(), QProcess.ProcessChannel.StandardError)

  def test_set_unix_process_parameters(self) -> None:
    """What 'setUnixProcessParameters' answers."""
    one, other = self.one, self.other
    #  void QProcess::setUnixProcessParameters(UnixProcessFlags flagsOnly)
    one.setUnixProcessParameters(
        QProcess.UnixProcessFlags.ResetSignalHandlers)
    other.setUnixProcessParameters(
        QProcess.UnixProcessFlags.DisableCoreDumps)

  def test_set_working_directory(self) -> None:
    """What 'setWorkingDirectory' answers."""
    one, other = self.one, self.other
    #  void QProcess::setWorkingDirectory(const QString &dir)
    one.setWorkingDirectory('Hello World')
    self.assertAnswer(one.workingDirectory(), 'Hello World')
    other.setWorkingDirectory('abcdefgh')
    self.assertAnswer(other.workingDirectory(), 'abcdefgh')

  def test_set_environment(self) -> None:
    """What 'setEnvironment' answers."""
    one, other = self.one, self.other
    #  void QProcess::setEnvironment(const QStringList &environment)
    one.setEnvironment(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setEnvironment(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_process_environment(self) -> None:
    """What 'setProcessEnvironment' answers."""
    one, other = self.one, self.other
    #  void QProcess::setProcessEnvironment(const QProcessEnvironment
    #      &environment)
    one.setProcessEnvironment(
        QProcessEnvironment(QProcessEnvironment.Initialization(3)))
    other.setProcessEnvironment(QProcessEnvironment())

  def test_made(self) -> None:
    """What a new QProcess answers."""
    #  QProcess::QProcess(QObject *parent)
    parent = QObject()
    made = QProcess(parent)
    parent2 = QObject()
    made = QProcess(parent2)
    made = QProcess()

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QProcess::finished(int exitCode, QProcess::ExitStatus exitStatus)
    self.assertEmits(
        one.finished,
        (2, QProcess.ExitStatus.CrashExit),
        (2, QProcess.ExitStatus.CrashExit))
    self.assertEmits(
        other.finished,
        (3, QProcess.ExitStatus.CrashExit),
        (3, QProcess.ExitStatus.CrashExit))
    self.assertEmits(one.finished, (2,), (2, QProcess.ExitStatus.NormalExit))

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QProcess::errorOccurred(QProcess::ProcessError error)
    self.assertEmits(
        one.errorOccurred,
        (QProcess.ProcessError.Crashed,),
        (QProcess.ProcessError.Crashed,))
    self.assertEmits(
        other.errorOccurred,
        (QProcess.ProcessError.UnknownError,),
        (QProcess.ProcessError.UnknownError,))

class TestQProcessOfQt(TestQProcess):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
