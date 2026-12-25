"""
TestProcesses starts programs by QProcess, each of them Python itself. By
hand: Charon leaves what starts programs to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

from cutienator.QtCore import QCoreApplication, QIODevice, QProcess
from cutienator.QtCore import QProcessEnvironment, QStringList

from tests.in_folder import InFolder

FLAG = QIODevice.OpenModeFlag
CHANNEL = QProcess.ProcessChannel
#  Long enough for the slowest machine; none waits that long.
WAIT = 60000


class TestProcesses(InFolder):
  """The functions of QProcess."""

  @classmethod
  def setUpClass(cls) -> None:
    """What waits needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def words(code: str, *more: str) -> QStringList:
    """Gives what Python is handed to run some code."""
    return QStringList(['-I', '-c', code, *more])

  def run_code(self, code: str, *more: str, **setters: Any) -> QProcess:
    """Runs some code to its end: 'setters' are called before."""
    one = QProcess()
    for name, value in setters.items():
      getattr(one, name)(value)
    one.start(sys.executable, self.words(code, *more))
    self.assertTrue(one.waitForStarted(WAIT))
    one.closeWriteChannel()
    self.assertTrue(one.waitForFinished(WAIT))
    return one

  def test_ended(self) -> None:
    """What it wrote, and the number it ended with."""
    one = QProcess()
    self.assertEqual(one.state(), QProcess.ProcessState.NotRunning)
    self.assertEqual(one.processId(), 0)
    states, ends = [], []
    one.stateChanged.connect(states.append)
    one.finished.connect(lambda *args: ends.append(args))
    one.start(sys.executable, self.words(
        "import sys; print('out'); print('bad', file=sys.stderr); "
        "sys.exit(3)"))
    self.assertTrue(one.waitForStarted(WAIT))
    self.assertGreater(one.processId(), 0)
    self.assertEqual(one.program(), sys.executable)
    self.assertEqual([*one.arguments()][:2], ['-I', '-c'])
    self.assertTrue(one.isSequential())
    self.assertTrue(one.waitForFinished(WAIT))
    self.assertEqual(bytes(one.readAllStandardOutput()).split(), [b'out'])
    self.assertEqual(bytes(one.readAllStandardError()).split(), [b'bad'])
    self.assertEqual(one.exitCode(), 3)
    self.assertEqual(one.exitStatus(), QProcess.ExitStatus.NormalExit)
    self.assertEqual(ends, [(3, QProcess.ExitStatus.NormalExit)])
    kind = QProcess.ProcessState
    self.assertEqual(states, [kind.Starting, kind.Running, kind.NotRunning])

  def test_written_to(self) -> None:
    """Lines go there and come back."""
    one = QProcess()
    one.setProgram(sys.executable)
    one.setArguments(self.words(
        "import sys\n"
        "for line in sys.stdin: print(line.upper().strip(), flush=True)"))
    self.assertTrue(one.open(FLAG.ReadWrite))
    self.assertTrue(one.waitForStarted(WAIT))
    self.assertEqual(one.write(b'abc\n'), 4)
    self.assertTrue(one.waitForBytesWritten(WAIT))
    self.assertEqual(one.bytesToWrite(), 0)
    self.assertTrue(one.waitForReadyRead(WAIT))
    self.assertEqual(bytes(one.readLine()).strip(), b'ABC')
    one.closeWriteChannel()
    self.assertTrue(one.waitForFinished(WAIT))

  def test_stopped(self) -> None:
    """One that waits is ended from here."""
    one = QProcess()
    one.start(sys.executable, self.words('import time; time.sleep(300)'))
    self.assertTrue(one.waitForStarted(WAIT))
    self.assertFalse(one.waitForFinished(1))
    self.assertEqual(one.error(), QProcess.ProcessError.Timedout)
    one.kill()
    self.assertTrue(one.waitForFinished(WAIT))
    self.assertEqual(one.exitStatus(), QProcess.ExitStatus.CrashExit)
    self.assertEqual(one.error(), QProcess.ProcessError.Crashed)

  def test_not_there(self) -> None:
    """A program nobody has."""
    one, told = QProcess(), []
    one.errorOccurred.connect(told.append)
    one.start('%s/none' % self.folder, QStringList())
    self.assertFalse(one.waitForStarted(WAIT))
    self.assertEqual(one.error(), QProcess.ProcessError.FailedToStart)
    self.assertEqual(told, [QProcess.ProcessError.FailedToStart])
    self.assertEqual(
        QProcess.execute('%s/none' % self.folder, QStringList()), -2)

  def test_folder_and_environment(self) -> None:
    """Where it runs, and what words it finds."""
    os.mkdir('sub')
    code = "import os; print(os.path.basename(os.getcwd())); " \
           "print(os.environ.get('CUTE_WORD'))"
    held = QProcessEnvironment.systemEnvironment()
    held.insert('CUTE_WORD', 'hay')
    one = self.run_code(
        code, setWorkingDirectory='sub', setProcessEnvironment=held)
    self.assertEqual(one.workingDirectory(), 'sub')
    self.assertEqual(
        one.processEnvironment().value('CUTE_WORD'), 'hay')
    self.assertEqual(
        bytes(one.readAllStandardOutput()).split(), [b'sub', b'hay'])
    words = QStringList([
        *QProcess.systemEnvironment(), 'CUTE_WORD=straw'])
    one = self.run_code(code, setEnvironment=words)
    self.assertIn('CUTE_WORD=straw', [*one.environment()])
    self.assertEqual(
        bytes(one.readAllStandardOutput()).split()[1], b'straw')

  def test_channels(self) -> None:
    """Both in one, one of them, into files, and into another program."""
    code = "import sys; print('out', flush=True); " \
           "print('bad', file=sys.stderr)"
    kind = QProcess.ProcessChannelMode
    one = self.run_code(code, setProcessChannelMode=kind.MergedChannels)
    self.assertEqual(one.processChannelMode(), kind.MergedChannels)
    self.assertEqual(bytes(one.readAll()).split(), [b'out', b'bad'])
    one = self.run_code(code, setReadChannel=CHANNEL.StandardError)
    self.assertEqual(one.readChannel(), CHANNEL.StandardError)
    self.assertEqual(bytes(one.readAll()).split(), [b'bad'])
    one = self.run_code(code, setStandardOutputFile='out.txt',
                        setStandardErrorFile='bad.txt')
    self.assertEqual(bytes(one.readAll()), b'')
    self.assertEqual(self.read('out.txt').split(), [b'out'])
    self.assertEqual(self.read('bad.txt').split(), [b'bad'])
    one = self.run_code('print(input())', setStandardInputFile='out.txt')
    self.assertEqual(bytes(one.readAll()).split(), [b'out'])
    first, second = QProcess(), QProcess()
    first.setStandardOutputProcess(second)
    first.start(sys.executable, self.words("print('abc')"))
    second.start(sys.executable, self.words('print(input()[::-1])'))
    self.assertTrue(first.waitForFinished(WAIT))
    self.assertTrue(second.waitForFinished(WAIT))
    self.assertEqual(bytes(second.readAll()).split(), [b'cba'])

  def test_of_the_class(self) -> None:
    """Functions that need no object."""
    self.assertEqual(
        [*QProcess.splitCommand('a "b c" d')], ['a', 'b c', 'd'])
    self.assertEqual(QProcess.nullDevice().lower(), os.devnull.lower())
    self.assertEqual(QProcess.execute(
        sys.executable, self.words('import sys; sys.exit(4)')), 4)
    told = {each.partition('=')[0] for each in QProcess.systemEnvironment()}
    self.assertLessEqual({'PATH'}, {each.upper() for each in told})
    started, process = QProcess.startDetached(
        sys.executable, self.words("open('told', 'w').write('x')"),
        self.folder)
    self.assertTrue(started)
    self.assertGreater(process, 0)
    self.assertEqual(QProcess.execute(sys.executable, self.words(
        "import os, time\n"
        "for _ in range(600):\n"
        "  if os.path.exists('told'): break\n"
        "  time.sleep(.1)\n"
        "else: raise SystemExit(1)")), 0)

  @unittest.skipUnless(os.name == 'posix', 'a function run before the start')
  def test_before_it_starts(self) -> None:
    """A function of Python in the new program, before it becomes one."""
    one = QProcess()
    self.assertIsNone(one.childProcessModifier())

    def change() -> None:
      """Runs in the new program."""
      os.environ['CUTE'] = '1'
      os.chdir('sub')

    os.mkdir('sub')
    one.setChildProcessModifier(change)
    self.assertIs(one.childProcessModifier(), change)
    one.start(sys.executable, self.words('import os; print(os.getcwd())'))
    self.assertTrue(one.waitForFinished(WAIT))
    self.assertEqual(
        bytes(one.readAll()).strip(), ('%s/sub' % self.folder).encode())
