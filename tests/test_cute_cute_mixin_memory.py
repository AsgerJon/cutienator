"""
TestCuteCuteMixinMemory tests 'CuteMixin._memoryOf', what a ritual is
handed in the place of memory Qt reads or writes, as 'const void *data'
or 'GLint *params'.

What to know before adding a test
---------------------------------

- '_memoryOf' gives where the memory begins and what it made for the
  call; the test reads the memory back at that address with 'ctypes',
  while it keeps what was made.
- Nothing of Qt is needed: no ritual runs.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes

from worktoy.work_test import BaseTest

from cutienator.cute import CuteMixin


class TestCuteCuteMixinMemory(BaseTest):
  """Tests 'CuteMixin._memoryOf'."""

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
