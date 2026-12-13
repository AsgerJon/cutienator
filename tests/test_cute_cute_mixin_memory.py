"""
TestCuteCuteMixinMemory tests 'CuteMixin._memoryOf', what a ritual is
handed in the place of memory Qt reads or writes, as 'const void *data'
or 'GLint *params'; that bytes Qt keeps the address of, as those of
'QByteArray.setRawData', live as long as the cute object reading them;
and that the QObjects whose removal is posted as Python ends are all
removed while Python is there, by 'CuteMixin._finishDeletes'.

What to know before adding a test
---------------------------------

- '_memoryOf' gives where the memory begins and what it made for the
  call; the test reads the memory back at that address with 'ctypes',
  while it keeps what was made.
- Nothing of Qt is needed for '_memoryOf': no ritual runs. The tests of
  the bytes Qt keeps run the rituals of QByteArray on the target file
  of QtCore, and take and free other memory in between, which would
  overwrite bytes freed too early.
- How a program ends is seen only in a process of its own: the test of
  the removals as Python ends runs '_ENDING' so, on the target files of
  QtCore and QtGui, and reads how that process ended.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import os
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


#  The text handed to Qt as raw data: long enough that its bytes are
#  memory of their own.
_RAW = 'hello world, raw data ' * 50

#  A program whose QObjects, let go of as it ends, hold one another only
#  through the functions their connections hold: Qt's removal of the
#  first lets go of the next, whose removal is posted then, and so on.
#  Each of those connected to a function of Python as well. A removal
#  left posted after Python ends lets go of that function through a
#  Python that is gone, which ended such a process in a crash.
_ENDING = '''
import functools
import sys

from cutienator.cute import Signal
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

application = QGuiApplication(sys.argv[:1])


class Pair(QObject):
  other = Signal(int)
  two = Signal()


def connected(through):
  first, seen = Pair(), []
  last = first
  for count in range(4):
    following = Pair()
    following.other.connect(seen.append)
    last.two.connect(through(following, count))
    last = following
  first.two.emit()
  return seen


print(connected(lambda one, count: functools.partial(
    one.other.emit, count)), flush=True)
print(connected(lambda one, count: lambda: one.other.emit(count + 10)),
      flush=True)
'''


def _churn() -> None:
  """Takes and frees memory of the size of the bytes of '_RAW', filled
  with other bytes, so that bytes freed too early read otherwise."""
  size = len(_RAW.encode())
  junk = []  # type: List[Any]
  for count in range(3000):
    junk.append(b'~' * size)
    junk.append('~' * (size - 10) + str(count))
  del junk


class TestCuteCuteMixinMemory(BaseTest):
  """Tests 'CuteMixin._memoryOf', and the bytes Qt keeps."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ADDRESSES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_none_and_an_address(self) -> None:
    """None is no address; an int is passed on as it is; a bool is no
    address."""
    self.assertEqual(CuteMixin._memoryOf(None), (None, None))
    self.assertEqual(CuteMixin._memoryOf(4096, None, True), (4096, None))
    with self.assertRaises(TypeError):
      CuteMixin._memoryOf(True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MEMORY QT READS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_bytes_are_not_copied(self) -> None:
    """The address of bytes is where Python keeps them."""
    data = b'abc'
    address, kept = CuteMixin._memoryOf(data)
    self.assertIs(kept, data)
    self.assertEqual(ctypes.string_at(address, 3), b'abc')

  def test_other_memory_read_only_is_copied(self) -> None:
    """A memoryview that cannot be written is copied for the call."""
    address, kept = CuteMixin._memoryOf(memoryview(b'wxyz')[1:])
    self.assertEqual(ctypes.string_at(address, 3), b'xyz')
    self.assertEqual(ctypes.addressof(kept), address)

  def test_text_where_the_numbers_are_letters(self) -> None:
    """A str is its bytes in UTF-8 with a zero byte after them."""
    address, kept = CuteMixin._memoryOf('blå', ctypes.c_char)
    self.assertEqual(ctypes.string_at(address), 'blå'.encode())
    self.assertEqual(ctypes.addressof(kept), address)

  def test_a_list_of_numbers(self) -> None:
    """A list or tuple is made into numbers as C has them."""
    address, kept = CuteMixin._memoryOf([1.5, 2.5], ctypes.c_float)
    numbers = ctypes.cast(address, ctypes.POINTER(ctypes.c_float))
    self.assertEqual((numbers[0], numbers[1]), (1.5, 2.5))
    address, kept = CuteMixin._memoryOf((7, 8), ctypes.c_int)
    numbers = ctypes.cast(address, ctypes.POINTER(ctypes.c_int))
    self.assertEqual((numbers[0], numbers[1]), (7, 8))

  def test_a_list_of_texts(self) -> None:
    """Each text, str or bytes, ends in a zero byte."""
    address, kept = CuteMixin._memoryOf(['ab', b'cd'], ctypes.c_char_p)
    texts = ctypes.cast(address, ctypes.POINTER(ctypes.c_char_p))
    self.assertEqual((texts[0], texts[1]), (b'ab', b'cd'))

  def test_what_is_refused_for_reading(self) -> None:
    """A list where no list is taken, a str where the numbers are no
    letters, an object without memory, memory not in one piece."""
    for refused in (([1],), ('text', ctypes.c_float), (object(),)):
      with self.assertRaises(TypeError):
        CuteMixin._memoryOf(*refused)
    with self.assertRaises(ValueError):
      CuteMixin._memoryOf(memoryview(b'abcd')[::2])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MEMORY QT WRITES  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_written_memory_is_the_object_itself(self) -> None:
    """What is written at the address is seen in the object."""
    data = bytearray(4)
    address, kept = CuteMixin._memoryOf(data, None, True)
    ctypes.memmove(address, b'wxyz', 4)
    self.assertEqual(data, bytearray(b'wxyz'))
    numbers = array.array('i', [0, 0])
    address, kept = CuteMixin._memoryOf(numbers, ctypes.c_int, True)
    ctypes.cast(address, ctypes.POINTER(ctypes.c_int))[1] = 9
    self.assertEqual(numbers[1], 9)

  def test_what_is_refused_for_writing(self) -> None:
    """Memory that cannot be written, and what would be made for the
    call, where what Qt wrote would be lost."""
    for refused in (b'abcd', 'text', [1, 2], (1, 2)):
      with self.assertRaises(TypeError):
        CuteMixin._memoryOf(refused, ctypes.c_char, True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MEMORY QT KEEPS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_raw_data_set_is_kept(self) -> None:
    """The bytes of the text 'setRawData' hands Qt, which reads them
    where they are, live as long as the QByteArray: each call's, also
    when the call is the first use of the object."""
    from cutienator.QtCore import QByteArray
    for made in (True, False):
      with self.subTest(made=made):
        raw = QByteArray()
        if made:
          _ = raw.uglySide
        raw.setRawData(_RAW, len(_RAW))
        _churn()
        self.assertEqual(bytes(raw), _RAW.encode())
        raw.setRawData('vwxyz', 5)
        _churn()
        self.assertEqual(bytes(raw), b'vwxyz')
        self.assertEqual(raw.__kept_raw_data__, (_RAW.encode(), b'vwxyz'))

  def test_raw_data_made_is_kept(self) -> None:
    """The QByteArray 'fromRawData' gives keeps the bytes it reads where
    they are, after the caller let go of them."""
    from cutienator.QtCore import QByteArray

    def made() -> Any:
      return QByteArray.fromRawData(_RAW.encode())

    raw = made()
    _churn()
    self.assertEqual(bytes(raw), _RAW.encode())
    self.assertEqual(raw.__kept_bytes__, (_RAW.encode(),))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REMOVALS AS PYTHON ENDS  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_removals_posted_as_python_ends(self) -> None:
    """A program whose QObjects, let go of as it ends, are let go of one
    by the removal of another, ends without a crash: each removal
    posted, also while '_finishDeletes' runs the removals, is run while
    Python is there."""
    import cutienator
    #  The folder cutienator is found in, as this process found it, first
    #  on the path of the process of its own.
    found = os.path.dirname(os.path.dirname(os.path.abspath(
        cutienator.__file__)))
    paths = [found] + [
        os.path.abspath(each)
        for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
        if each]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    done = subprocess.run(
        [sys.executable, '-B', '-c', _ENDING], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        universal_newlines=True, timeout=600)
    said = done.stdout + done.stderr
    self.assertEqual(done.returncode, 0, said[-4000:])
    self.assertEqual(done.stdout.split(), ['[0]', '[10]'], said[-4000:])
