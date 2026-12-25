"""
TestGlMemory tests how much OpenGL is said to read and write where that
depends on what it answers: uniforms, filters, maps, tables and lists. A
stand-in answers in its place, since most of these are of an OpenGL no
machine here has. The functions themselves are in
'test_ledger_p180_gl_memory'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import inspect
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.cute import GlMemory
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

#  What is handed over in the place of memory: None, an offset, and an
#  address far from every offset.
NOTHING, OFFSET, FAR = (None, None), (16, None), (1 << 20, None)


class _Gl:
  """Stands for the functions of OpenGL: it answers what it is told to, and
  has the looks of 'GlMemory' for its own."""

  def __init__(self, ints: Dict[int, int] = None, **answers: Any) -> None:
    """Takes the ints GL has by name, and what its functions answer."""
    self.ints, self.answers = {0x0D05: 1, 0x0CF5: 1}, answers
    self.ints.update(ints or {})
    self.asked = []  # type: List[Tuple]

  def __getattr__(self, name: str) -> Any:
    """A look of 'GlMemory', or a function of GL writing its answer."""
    if name.startswith('gl'):
      return lambda *args: self._write(name, *args)
    held = inspect.getattr_static(GlMemory, name)
    return held.__get__(self, type(self))

  def _write(self, name: str, *args: Any) -> None:
    """Writes what a function answers for its last name into the box."""
    self.asked.append((name, *args[:-1]))
    given = self.answers[name]
    if isinstance(given, dict):
      given = given[args[-2]]
    if not isinstance(given, (list, tuple)):
      given = [given]
    args[-1][:len(given)] = array.array('i', given)

  def _glInts(self, *pnames: int) -> list:
    """The ints it was told of."""
    return [self.ints.get(pname, 0) for pname in pnames]

  def _glLevelInts(self, target: int, level: int, *pnames: int) -> list:
    """The same of a level of a texture."""
    return self._glInts(*pnames)


def _bytes(count: int) -> Any:
  """Memory of that many bytes, as '_memoryOf' gives it."""
  made = (ctypes.c_char * count)()
  return ctypes.addressof(made), made


class _Program(_Gl):
  """Stands for a program with uniforms, each its name, count, type and
  place."""

  def __init__(self, *uniforms: Any) -> None:
    """Takes them."""
    self.uniforms = uniforms
    longest = max((len(one[0]) for one in uniforms), default=0)
    _Gl.__init__(self, glGetProgramiv={
        0x8B86: len(uniforms), 0x8B87: longest + 1})

  def glGetActiveUniform(self, program: int, index: int, room: int,
                         name: bytearray) -> tuple:
    """Gives one by its number."""
    text, count, type_, _ = self.uniforms[index]
    name[:len(text)] = text
    return len(text), count, type_

  def glGetUniformLocation(self, program: int, text: bytes) -> int:
    """Gives the place of one by its name, or of an element of it."""
    base, _, rest = text.partition(b'[')
    for name, count, _, place in self.uniforms:
      if name.partition(b'[')[0] == base and place >= 0:
        return place + (int(rest[:-1]) if rest else 0)
    return -1


class TestGlMemory(BaseTest):
  """Tests of 'GlMemory'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The class is of QtGui."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')

  def _holds(self, look: Any, need: int, *args: Any) -> None:
    """A look takes memory of as many bytes, and refuses one less."""
    look(_bytes(need), 'f', *args)
    if need:
      with self.assertRaises(ValueError):
        look(_bytes(need - 1), 'f', *args)

  #@ OFFSETS

  def test_offset_or_address(self) -> None:
    """A small number is an offset where a buffer is bound, and refused where
    none is; a large one is an address of the program's own, whose word it
    is; memory is refused where a buffer is bound."""
    bound, free = _Gl({0x88EF: 3}), _Gl()
    self.assertIs(bound._glUnbound(OFFSET, 'f', 0x88EF), False)
    with self.assertRaises(ValueError) as caught:
      free._glUnbound(OFFSET, 'f', 0x88EF)
    self.assertIn('an offset into a buffer', str(caught.exception))
    for gl in (bound, free):
      self.assertIs(gl._glUnbound(FAR, 'f', 0x88EF), False)
    self.assertIs(free._glUnbound(_bytes(4), 'f', 0x88EF), True)
    with self.assertRaises(ValueError):
      bound._glUnbound(_bytes(4), 'f', 0x88EF)

  def test_texts(self) -> None:
    """A list of texts is looked at where there are any, and where it is
    one: memory of addresses is the program's word."""
    gl, room = _Gl(), (ctypes.c_void_p * 2)(1, 2)
    where = ctypes.addressof(room)
    self.assertIsNone(gl._glTextsFit((where, room), 0, None, 'f'))
    self.assertIsNone(gl._glTextsFit((where, room), 2, None, 'f'))
    texts = (ctypes.c_char_p * 2)(b'a', None)
    with self.assertRaises(ValueError):
      gl._glTextsFit((ctypes.addressof(texts), texts), 2, None, 'f')

  #@ UNIFORMS

  def test_uniforms(self) -> None:
    """How many values the uniform at a place has: by its type, each element
    of an array at a place of its own, and one of no place passed by."""
    program = _Program(
        (b'gone', 1, 0x1406, -1), (b'matrix', 1, 0x8B5C, 0),
        (b'points[0]', 3, 0x8B51, 5), (b'odd', 1, 0xFFFF, 20))
    count = program._glUniformCount
    self.assertEqual(count(1, -1), 0)
    self.assertEqual(count(1, 0), 16)
    self.assertEqual([count(1, at) for at in (5, 6, 7)], [3, 3, 3])
    self.assertEqual(count(1, 8), 0)
    self.assertEqual(count(1, 20), 16)
    self.assertEqual(_Program()._glUniformCount(1, 0), 0)

  def test_lists_of_what_is_active(self) -> None:
    """One int for each name, but for the list of indices as many as GL says
    there are."""
    for kind, name, asked, counted in (
        ('uniformblock', 'glGetActiveUniformBlockiv', 0x8A43, 0x8A42),
        ('atomicbuffer', 'glGetActiveAtomicCounterBufferiv', 0x92C6,
         0x92C5),
        ('subroutineuniform', 'glGetActiveSubroutineUniformiv', 0x8E4B,
         0x8E4A)):
      with self.subTest(kind=kind):
        gl = _Gl(**{name: {counted: 7}})
        self.assertEqual(gl._glActiveCount(kind, (1, 2), 0x8A3F), 1)
        self.assertEqual(gl.asked, [])
        self.assertEqual(gl._glActiveCount(kind, (1, 2), asked), 7)
        self.assertEqual(gl.asked, [(name, 1, 2, counted)])
        gl = _Gl(**{name: {counted: -3}})
        self.assertEqual(gl._glActiveCount(kind, (1, 2), asked), 0)

  #@ PICTURES GL WRITES

  def test_picture_of_a_texture(self) -> None:
    """'glGetTexImage' writes the level of the texture bound; an offset into
    a bound buffer is GL's to look at."""
    gl = _Gl({0x1000: 4, 0x1001: 3, 0x8071: 1})
    #  Red alone, a byte each.
    self._holds(gl._glTexImageFits, 12, 0x0DE1, 0, 0x1903, 0x1401)
    self.assertIsNone(
        gl._glTexImageFits(OFFSET, 'f', 0x0DE1, 0, 0x1903, 0x1401))

  def test_compressed_picture(self) -> None:
    """'glGetCompressedTexImage' writes as many bytes as the level has."""
    gl = _Gl({0x86A0: 10})
    self._holds(gl._glCompressedImageFits, 10, 0x0DE1, 0)
    bound = _Gl({0x86A0: 10, 0x88ED: 4})
    self.assertIsNone(
        bound._glCompressedImageFits(OFFSET, 'f', 0x0DE1, 0))

  def test_filters(self) -> None:
    """The tables and filters of the imaging part of GL, each as large as GL
    says."""
    for kind, answers, need in (
        ('colortable', {'glGetColorTableParameteriv': {0x80D9: 6}}, 6),
        ('convolution', {'glGetConvolutionParameteriv': {
            0x8018: 5, 0x8019: 3}}, 15),
        ('row', {'glGetConvolutionParameteriv': {0x8018: 5, 0x8019: 3}}, 5),
        ('column', {'glGetConvolutionParameteriv': {
            0x8018: 5, 0x8019: 3}}, 3),
        ('histogram', {'glGetHistogramParameteriv': {0x8026: 9}}, 9),
        ('minmax', {}, 2)):
      with self.subTest(kind=kind):
        gl = _Gl(**answers)
        self._holds(gl._glFilterFits, need, kind, 0x80D0, 0x1903, 0x1401)
        self.assertIsNone(gl._glFilterFits(
            OFFSET, 'f', kind, 0x80D0, 0x1903, 0x1401))

  #@ MAPS AND LISTS

  def test_maps(self) -> None:
    """What 'glGetMapdv' writes: the orders, the ends of the range, or the
    points, 4 for what GL has not."""
    gl = _Gl(glGetMapiv={0x0A01: [3, 5]})
    one, two = 0x0D97, 0x0DB7
    count = gl._glMapCount
    self.assertEqual([count(one, 0x0A01), count(two, 0x0A01)], [1, 2])
    self.assertEqual([count(one, 0x0A02), count(two, 0x0A02)], [2, 4])
    self.assertEqual([count(one, 0x0A00), count(two, 0x0A00)], [9, 45])
    self.assertEqual([count(0x1234, 0x0A00), count(one, 0x1234)], [4, 4])

  def test_points_of_a_map(self) -> None:
    """What 'glMap2f' reads: the last point of both sides; none where GL
    refuses the strides."""
    points = GlMemory._glMapPoints
    self.assertEqual(points(0x0D97, 3, 4), 12)
    self.assertEqual(points(0x0DB7, 3, 4, 12, 2), 24)
    self.assertEqual(points(0x0DB7, 3, 4, 2, 2), 0)
    self.assertEqual(points(0x0D97, 2, 4), 0)
    self.assertEqual(points(0x0D97, 3, 0), 0)
    self.assertEqual(points(0x1234, 3, 4), 0)

  def test_pixel_maps(self) -> None:
    """What 'glGetPixelMapfv' writes: the size of the map, or the most a map
    has for one GL has not."""
    gl = _Gl({0x0CB0: 8, 0x0D34: 256})
    self.assertEqual(gl._glPixelMapCount(0x0C70), 8)
    self.assertEqual(gl._glPixelMapCount(0x0C71), 0)
    self.assertEqual(gl._glPixelMapCount(0x1234), 256)

  def test_names_of_lists(self) -> None:
    """The bytes of a name 'glCallLists' reads: by its type, and 4 for one
    GL has not."""
    self.assertEqual(
        [GlMemory._glListBytes(type_) for type_ in (
            0x1400, 0x1403, 0x1406, 0x1407, 0x1408, 0x1409, 0x1234)],
        [1, 2, 4, 2, 3, 4, 4])

  def test_commands(self) -> None:
    """The bytes of the commands of 'glMultiDrawArraysIndirect': one behind
    the other, or a stride apart."""
    count = GlMemory._glIndirectBytes
    self.assertEqual(
        [count(0, 0, 16), count(-1, 0, 16), count(1, 0, 16),
         count(3, 0, 16), count(3, 20, 16)], [0, 0, 16, 48, 56])
