"""
TestDevicesTakenForQts reads, writes and closes files, buffers and a
program that runs, by the functions of the classes below them, the way it
goes for a device Qt made: Python asks C++, and C++ asks the object. By
hand: Charon leaves files and programs to it, and has no memory to read
into.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import sys
import unittest
from typing import Any

from cutienator.QtCore import QBuffer, QByteArray, QCoreApplication, QFile
from cutienator.QtCore import QFileDevice, QIODevice, QProcess, QSaveFile
from cutienator.QtCore import QStringList

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts, written
from tests.in_folder import InFolder

FLAG, ACCESS = QIODevice.OpenModeFlag, QFileDevice.Permission
#  Long enough for the slowest machine; none waits that long.
WAIT = 60000


class TestDevicesTakenForQts(AskedThroughCpp, InFolder):
  """QIODevice, QBuffer, QFileDevice, QFile, QSaveFile and QProcess."""

  @classmethod
  def setUpClass(cls) -> None:
    """What waits needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def taken(self, one: Any) -> Any:
    """Has an object taken for Qt's own until the test ends."""
    ugly = one.uglySide
    ugly.getAddress()
    self.addCleanup(setattr, ugly, '__is_ours__', ugly.isOurs())
    ugly.__is_ours__ = False
    return one

  def file(self, how: Any, data: bytes = b'one\ntwo\n') -> QFile:
    """Gives an open file that holds something."""
    self.write('hay.txt', data)
    one = QFile('hay.txt')
    self.assertTrue(one.open(how))
    self.addCleanup(one.close)
    return one

  def test_device(self) -> None:
    """QIODevice asks the buffer that it is."""
    base, one = QIODevice, QBuffer()
    one.setData(b'one\ntwo\nthree')
    self.assertTrue(one.open(FLAG.ReadWrite))
    self.taken(one)
    self.assertEqual((base.size(one), base.pos(one)), (13, 0))
    self.assertIs(base.seek(one, 4), True)
    self.assertEqual((base.pos(one), base.atEnd(one)), (4, False))
    room = bytearray(b'.' * 9)
    #  A line, with a nought behind it where there is room for one.
    self.assertEqual(base.readLineData(one, room, 9), 4)
    self.assertEqual(bytes(room[:4]), b'two\n')
    self.assertEqual(bytes(room[5:]), b'....')
    self.assertIs(base.seek(one, 0), True)
    self.assertEqual(base.skipData(one, 5), 5)
    self.assertEqual(base.writeData(one, b'WO'), 2)
    self.assertEqual(bytes(one.data()), b'one\ntWO\nthree')
    #  A buffer grows as one goes to a place behind its end.
    self.assertIs(base.seek(one, 13), True)
    self.assertIs(base.atEnd(one), True)
    base.close(one)
    self.assertFalse(one.isOpen())
    self.assertIs(base.seek(one, 1), False)

  def test_device_of_a_program(self) -> None:
    """The same functions, as a program wrote them."""
    base = QIODevice
    self.asked(base, 'pos', answer=2 ** 40)
    self.asked(base, 'size', answer=2 ** 41)
    self.asked(base, 'seek', 2 ** 33, answer=True)
    self.asked(base, 'atEnd', answer=True)
    self.asked(base, 'close')
    self.asked(base, 'writeData', b'a\0b', answer=3)
    kind = written(base, skipData=6)
    one = kind()
    self.assertTrue(one.open(FLAG.ReadOnly))
    with asQts(one):
      self.assertEqual(base.skipData(one, 77), 6)
    self.assertIn(('skipData', (77,)), kind.heard)

  def test_buffer(self) -> None:
    """QBuffer reads and writes at the place where it is."""
    for isQts in (False, True):
      with self.subTest(isQts=isQts):
        one, room = QBuffer(), bytearray(b'....')
        one.setData(b'needle')
        self.assertTrue(one.open(FLAG.ReadWrite))
        if isQts:
          self.taken(one)
        self.assertTrue(one.seek(3))
        self.assertEqual(QBuffer.readData(one, room, 2), 2)
        self.assertEqual(bytes(room), b'dl..')
        self.assertEqual(QBuffer.readData(one, room, 4), 3)
        self.assertEqual(bytes(room), b'dle.')
        self.assertEqual(QBuffer.writeData(one, b'HAY\0'), 4)
        self.assertEqual(bytes(one.data()), b'neeHAY\0')

  def test_file_asked_as_a_device(self) -> None:
    """QFileDevice has answers of its own, and QFile has better ones."""
    base, one = QFileDevice, self.file(FLAG.ReadWrite)
    #  The class alone knows no name: Qt's own gives an empty one.
    self.assertEqual(base.fileName(one), '')
    self.assertEqual(base.size(one), 8)
    rights = ACCESS.ReadOwner | ACCESS.WriteOwner
    self.assertIs(base.setPermissions(one, rights), True)
    self.assertTrue(base.permissions(one) & ACCESS.WriteOwner)
    self.assertIs(base.resize(one, 5), True)
    self.assertEqual(os.path.getsize('hay.txt'), 5)
    with asQts(one):
      self.assertEqual(base.fileName(one), 'hay.txt')
      self.assertEqual(base.size(one), 5)
      self.assertIs(base.resize(one, 3), True)
      self.assertEqual(os.path.getsize('hay.txt'), 3)
      self.assertIs(base.setPermissions(one, ACCESS.ReadOwner), True)
      self.assertFalse(base.permissions(one) & ACCESS.WriteOwner)
      self.assertTrue(base.permissions(one) & ACCESS.ReadOwner)
      self.assertIs(base.setPermissions(one, rights), True)
      self.assertTrue(base.permissions(one) & ACCESS.WriteOwner)

  def test_file_read_and_written(self) -> None:
    """The bytes of a file, by the functions Qt calls for them."""
    base = QFileDevice
    one = self.taken(self.file(FLAG.ReadWrite | FLAG.Unbuffered))
    room = bytearray(b'.' * 9)
    self.assertEqual(base.readData(one, room, 2), 2)
    self.assertEqual(bytes(room), b'on.......')
    self.assertEqual(base.readLineData(one, room, 9), 2)
    self.assertEqual(bytes(room[:2]), b'e\n')
    self.assertEqual(base.writeData(one, b'TW\0'), 3)
    self.assertTrue(one.flush())
    self.assertEqual(self.read('hay.txt'), b'one\nTW\0\n')

  def test_file_opened(self) -> None:
    """QFile as Qt opens it."""
    self.write('hay.txt', b'needle')
    one = self.taken(QFile('hay.txt'))
    self.assertIs(one.open(FLAG.ReadOnly), True)
    self.assertEqual(bytes(one.readAll()), b'needle')
    one.close()
    missing = self.taken(QFile('none.txt'))
    self.assertIs(missing.open(FLAG.ReadOnly), False)
    self.assertEqual(missing.error(), QFileDevice.FileError.OpenError)

  @unittest.skipIf(sys.platform == 'win32',
                   'the C of Python and that of Qt are two there')
  def test_file_opened_by_c(self) -> None:
    """QFile takes what 'fopen' gave: an address, as one or as a
    number."""
    c = ctypes.CDLL(None)
    c.fopen.restype = ctypes.c_void_p
    for isNumber in (False, True):
      with self.subTest(isNumber=isNumber):
        self.write('hay.txt', b'needle')
        stream, one = c.fopen(b'hay.txt', b'r+'), QFile()
        self.assertTrue(stream)
        #  An address is larger than any number of a file (P385), save in
        #  a Python that lies at the bottom of the memory.
        given = stream if isNumber and stream > 0x7fffffff else (
            ctypes.c_void_p(stream))
        self.assertIs(one.open(
            given, FLAG.ReadWrite,
            QFileDevice.FileHandleFlag.AutoCloseHandle), True)
        self.assertEqual(bytes(one.read(4)), b'need')
        self.assertTrue(one.seek(0))
        self.assertEqual(one.write(b'N'), 1)
        self.assertGreaterEqual(one.handle(), 0)
        #  Qt closes it, as it was told to, and so it is written.
        one.close()
        self.assertEqual(self.read('hay.txt'), b'Needle')

  def test_file_saved(self) -> None:
    """QSaveFile writes beside the file until it is told that it is done."""
    self.write('hay.txt', b'old')
    one = self.taken(QSaveFile('hay.txt'))
    self.assertIs(one.open(FLAG.ReadOnly), False)
    self.assertIs(one.open(FLAG.WriteOnly), True)
    self.assertEqual(one.writeData(b'new\0'), 4)
    self.assertTrue(one.flush())
    self.assertEqual(self.read('hay.txt'), b'old')
    self.assertTrue(one.commit())
    self.assertEqual(self.read('hay.txt'), b'new\0')

  def process(self) -> QProcess:
    """Gives Python as it says each line in large letters."""
    one = QProcess()
    one.setProgram(sys.executable)
    one.setArguments(QStringList(['-I', '-c', (
        'import sys\n'
        'for line in sys.stdin: print(line.upper().strip(), flush=True)')]))
    return one

  def test_program(self) -> None:
    """QProcess is opened, written to, read from and closed."""
    one, room = self.taken(self.process()), bytearray(b'....')
    self.assertIs(one.isSequential(), True)
    self.assertIs(one.waitForReadyRead(1), False)
    self.assertIs(one.waitForBytesWritten(1), False)
    self.assertIs(one.open(FLAG.ReadWrite), True)
    self.assertTrue(one.waitForStarted(WAIT))
    self.assertEqual(one.writeData(b'abc\n'), 4)
    self.assertEqual(one.bytesToWrite(), 4)
    self.assertIs(one.waitForBytesWritten(WAIT), True)
    self.assertEqual(one.bytesToWrite(), 0)
    self.assertIs(one.waitForReadyRead(WAIT), True)
    #  What Qt has is in its own memory already: this gives nothing more.
    self.assertEqual(one.readData(room, 4), 0)
    self.assertEqual(bytes(one.readLine()).strip(), b'ABC')
    one.close()
    self.assertEqual(one.state(), QProcess.ProcessState.NotRunning)
    self.assertFalse(one.isOpen())

  def test_program_of_a_program(self) -> None:
    """What a program hands on with 'super()'."""

    class Own(QProcess):
      """Notes what it is asked."""

      asked = []  # type: Any

      def readData(self, room: Any, length: int) -> int:
        """Hands it on."""
        said = super().readData(room, length)
        self.asked.append(('read', length, said))
        return said

      def writeData(self, data: Any) -> int:
        """Hands it on."""
        said = super().writeData(data)
        self.asked.append(('written', bytes(data), said))
        return said

    one, plain = Own(), self.process()
    one.setProgram(plain.program())
    one.setArguments(plain.arguments())
    self.assertTrue(one.open(FLAG.ReadWrite))
    self.assertTrue(one.waitForStarted(WAIT))
    self.assertEqual(one.write(b'abc\n'), 4)
    self.assertEqual(one.asked, [('written', b'abc\n', 4)])
    self.assertTrue(one.waitForReadyRead(WAIT))
    self.assertEqual(bytes(one.readAll()).strip(), b'ABC')
    self.assertIn('read', [each[0] for each in one.asked])
    one.closeWriteChannel()
    self.assertTrue(one.waitForFinished(WAIT))
    #  An end is -1 for Qt, and so is all that comes after it.
    self.assertEqual(one.readData(bytearray(4), 4), -1)

  @unittest.skipIf(sys.platform == 'win32', 'it is a function of Unix')
  def test_program_that_gives_up(self) -> None:
    """What runs before the program may say that it cannot."""
    one = self.process()
    one.setChildProcessModifier(
        lambda: one.failChildProcessModifier('no hay', 9))
    one.start()
    self.assertFalse(one.waitForStarted(WAIT))
    self.assertEqual(one.error(), QProcess.ProcessError.FailedToStart)
    self.assertIn('no hay', one.errorString())
    self.assertIn(os.strerror(9), one.errorString())
    self.assertEqual(QByteArray(b'').size(), one.readAll().size())
