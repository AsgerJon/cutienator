"""
TestLedgerP180GlMemory tests the functions of OpenGL taking memory of
Python, which GL reads or writes as far as a count, a pname or a picture
says, without a look: memory shorter than that, and None where GL reads or
writes, are refused with ValueError, and memory as large works as before.
Cured by hand on 2026-12-18 (the ledger's P180). OpenGL needs a display, so
stand-ins answer for it here: a side noting the calls, and the state GL is
asked for ('GlMemory._glInts') as each test gives it.
What each test expects was first seen with Qt 6.12.0 and Mesa's OpenGL 4.6.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ast
import inspect
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator import QtGui, QtOpenGL
from cutienator.cute import GlMemory

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

#  Far more than the memory the tests hand over.
FAR = 1 << 28

#  The names of the looks, one of which each function taking memory calls.
LOOKS = ('_memoryHolds', '_glPixelsFit', '_glTexelFits', '_glTextFits',
         '_glTextsFit', '_glTexImageFits', '_glCompressedImageFits',
         '_glFilterFits', '_cuteDataFits')

#  The functions whose memory GL keeps and reads as it draws, and those
#  whose memory GL never reads: none of them looks at the call.
UNLOOKED = ('glColorPointer', 'glEdgeFlagPointer', 'glFogCoordPointer',
            'glIndexPointer', 'glInterleavedArrays', 'glNormalPointer',
            'glSecondaryColorPointer', 'glTexCoordPointer',
            'glVertexAttribIPointer', 'glVertexAttribLPointer',
            'glVertexAttribPointer', 'glVertexPointer',
            'glDebugMessageCallback', 'setAttributeArray')


class _Side:
  """Stands in for the Ugly of an object of OpenGL, which needs a display:
  it notes what is called."""

  def __init__(self) -> None:
    """Nothing called yet."""
    self.asked = []

  def getAddress(self) -> int:
    """Where the C++ object is."""
    return 0

  def isGone(self) -> bool:
    """Whether Qt has removed the C++ object."""
    return False

  def call(self, name: str, *args: Any) -> Any:
    """Notes the call."""
    self.asked.append((name, args))
    return 0


class _Context:
  """Stands in for the QOpenGLContext that is current."""

  def __init__(self, extensions: tuple = (), functions: Any = None) -> None:
    """A context with these extensions and these functions."""
    self.extensions, self.made = extensions, functions

  def hasExtension(self, extension: bytes) -> bool:
    """Whether it has an extension."""
    return extension in self.extensions

  def functions(self) -> Any:
    """Its functions."""
    return self.made


def floats(count: int) -> array.array:
  """Memory of 'count' floats."""
  return array.array('f', [0.5]) * count


def ints(count: int) -> array.array:
  """Memory of 'count' ints."""
  return array.array('i', [0]) * count


class TestLedgerP180GlMemory(BaseTest):
  """Tests of memory shorter than what OpenGL reads or writes there."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _made(self, name: str) -> Tuple[Any, _Side, Any]:
    """An object of a class of OpenGL's functions on a stand-in, the side,
    and the patch that sends QtGui's calls there too."""
    part = QtGui if name in ('QOpenGLFunctions',
                             'QOpenGLExtraFunctions') else QtOpenGL
    cls = getattr(part, name)
    functions, side = cls.__new__(cls), _Side()
    functions.__ugly_side__ = side
    patch = mock.patch.object(
        cls, '_callAs', lambda _, base, *given: side.call(*given),
        create=True)
    return functions, side, patch

  @staticmethod
  def _state(values: Dict[int, int], asked: List[int] = None) -> Any:
    """GL's answers for '_glInts': each pname its value, alignment 4 where
    not given, 0 else; each pname asked is noted in 'asked'."""
    known = {0x0CF5: 4, 0x0D05: 4}
    known.update(values)

    def answers(*pnames: int) -> list:
      """The answers."""
      if asked is not None:
        asked.extend(pnames)
      return [known.get(pname, 0) for pname in pnames]
    return mock.patch.object(GlMemory, '_glInts', staticmethod(answers))

  def _refused(self, side: _Side, call: Any, *args: Any) -> None:
    """The call raises ValueError and reaches nothing."""
    before = len(side.asked)
    with self.assertRaises(ValueError):
      call(*args)
    self.assertEqual(len(side.asked), before)

  def _taken(self, side: _Side, call: Any, *args: Any) -> None:
    """The call reaches the stand-in."""
    before = len(side.asked)
    call(*args)
    self.assertGreater(len(side.asked), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  COUNTS BY NAME AND HANDED OVER # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_counts_by_name(self) -> None:
    """A count the name says: 'glVertex3fv' reads three floats, in the
    oldest class of functions and the newest."""
    for name in ('QOpenGLFunctions_1_0',
                 'QOpenGLFunctions_4_5_Compatibility'):
      gl, side, patch = self._made(name)
      with self.subTest(name=name), patch:
        self._refused(side, gl.glVertex3fv, floats(2))
        self._refused(side, gl.glVertex3fv, [1.0, 2.0])
        self._taken(side, gl.glVertex3fv, [1.0, 2.0, 3.0])
        self._refused(side, gl.glColor4ubv, b'abc')
        self._taken(side, gl.glColor4ubv, b'abcd')
        self._refused(side, gl.glLoadMatrixf, floats(15))
        self._taken(side, gl.glLoadMatrixf, floats(16))
        self._refused(side, gl.glRectfv, floats(2), floats(1))
        self._taken(side, gl.glRectfv, floats(2), floats(2))

  def test_counts_handed_over(self) -> None:
    """A count handed over: 'glUniform4fv' reads four floats for each, in
    QtGui's two classes and in QtOpenGL's."""
    for name in ('QOpenGLFunctions', 'QOpenGLExtraFunctions',
                 'QOpenGLFunctions_4_5_Core'):
      gl, side, patch = self._made(name)
      with self.subTest(name=name), patch:
        self._refused(side, gl.glUniform4fv, 0, 2, floats(7))
        self._taken(side, gl.glUniform4fv, 0, 2, floats(8))
        self._refused(side, gl.glUniformMatrix3fv, 0, 2, False, floats(17))
        self._taken(side, gl.glUniformMatrix3fv, 0, 2, False, floats(18))
        self._taken(side, gl.glUniform4fv, 0, 0, None)

  def test_names_made_and_removed(self) -> None:
    """'glGenTextures' writes as many names as asked, 'glDeleteBuffers'
    reads as many."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    with patch:
      self._refused(side, gl.glGenTextures, FAR, ints(1))
      self._taken(side, gl.glGenTextures, 3, ints(3))
      self._refused(side, gl.glDeleteBuffers, 2, ints(1))
      self._taken(side, gl.glCreateQueries, 0x8914, 2, ints(2))

  def test_bytes_handed_over(self) -> None:
    """A size in bytes: 'glBufferData' takes None (GL makes room alone),
    'glBufferSubData' refuses it."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    with patch:
      self._refused(side, gl.glBufferData, 0x8892, FAR, b'abc', 0x88E4)
      self._taken(side, gl.glBufferData, 0x8892, FAR, None, 0x88E4)
      self._refused(side, gl.glBufferSubData, 0x8892, 0, 8, None)
      self._refused(side, gl.glGetBufferSubData, 0x8892, 0, 4,
                    bytearray(3))
      self._taken(side, gl.glGetBufferSubData, 0x8892, 0, 4, bytearray(4))

  def test_an_address_is_the_program_s_own(self) -> None:
    """None where GL reads is refused; an int is passed on as it is."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Compatibility')
    with patch:
      self._refused(side, gl.glVertex3fv, None)
      self._taken(side, gl.glVertex3fv, 4096)
      self.assertEqual(side.asked[-1][1][-1], 4096)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  BY A PNAME # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_pname_counts(self) -> None:
    """'glGetIntegerv' and its like write as many values as measured for
    the pname, and the most of the table (16) for one GL's headers do not
    name."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Compatibility')
    with patch:
      self._refused(side, gl.glGetIntegerv, 0x0BA2, ints(1))
      self._taken(side, gl.glGetIntegerv, 0x0BA2, ints(4))
      self._taken(side, gl.glGetIntegerv, 0x0D33, ints(1))
      self._refused(side, gl.glGetFloatv, 0x0BA6, floats(15))
      self._taken(side, gl.glGetFloatv, 0x0BA6, floats(16))
      self._refused(side, gl.glGetIntegerv, 0x7777, ints(15))
      self._taken(side, gl.glGetIntegerv, 0x7777, ints(16))
      self._refused(side, gl.glGetBooleanv, 0x0C23, bytearray(3))
      self._taken(side, gl.glGetBooleanv, 0x0C23, bytearray(4))
      self._refused(side, gl.glGetIntegeri_v, 0x0C10, 0, ints(3))

  def test_pname_asked_of_gl(self) -> None:
    """'GL_COMPRESSED_TEXTURE_FORMATS' is as many values as GL says
    'GL_NUM_COMPRESSED_TEXTURE_FORMATS' is."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    asked = []
    with patch, self._state({0x86A2: 12}, asked):
      self._refused(side, gl.glGetIntegerv, 0x86A3, ints(11))
      self._taken(side, gl.glGetIntegerv, 0x86A3, ints(12))
    self.assertIn(0x86A2, asked)

  def test_pname_families(self) -> None:
    """Lights, materials, textures, clearing and programs by their own
    tables."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Compatibility')
    with patch:
      self._refused(side, gl.glLightfv, 0x4000, 0x1203, floats(3))
      self._taken(side, gl.glLightfv, 0x4000, 0x1203, floats(4))
      self._taken(side, gl.glLightfv, 0x4000, 0x1204, floats(3))
      self._refused(side, gl.glMaterialfv, 0x0404, 0x1602, floats(3))
      self._refused(side, gl.glTexParameterfv, 0x0DE1, 0x1004, floats(3))
      self._taken(side, gl.glTexParameteriv, 0x0DE1, 0x2801, ints(1))
      self._refused(side, gl.glClearBufferfv, 0x1800, 0, floats(3))
      self._taken(side, gl.glClearBufferfv, 0x1801, 0, floats(1))
      self._refused(side, gl.glGetProgramiv, 1, 0x8267, ints(2))
      self._taken(side, gl.glGetProgramiv, 1, 0x8B82, ints(1))
      self._refused(side, gl.glPatchParameterfv, 0x8E74, floats(3))

  def test_a_value_of_windows_alone(self) -> None:
    """'GL_DEVICE_NODE_MASK_EXT', on which Mesa's OpenGL ends the program,
    is refused where the current context has not its extension."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    current = QtGui.QOpenGLContext
    with patch:
      with mock.patch.object(current, 'currentContext', lambda: _Context()):
        self._refused(side, gl.glGetIntegerv, 0x959A, ints(16))
      extension = (b'GL_EXT_external_objects_win32',)
      with mock.patch.object(current, 'currentContext',
                             lambda: _Context(extension)):
        self._taken(side, gl.glGetIntegerv, 0x959A, ints(16))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PICTURES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_rows_as_laid_out(self) -> None:
    """A picture of 3 by 2 RGB bytes is 21 bytes with rows of 4 bytes, 18
    with rows of 1, and 24 with rows of 5 pixels."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    picture = (0x0DE1, 0, 0x8051, 3, 2, 0, 0x1907, 0x1401)
    with patch:
      with self._state({}):
        self._refused(side, gl.glTexImage2D, *picture, bytes(20))
        self._taken(side, gl.glTexImage2D, *picture, bytes(21))
      with self._state({0x0CF5: 1}):
        self._refused(side, gl.glTexImage2D, *picture, bytes(17))
        self._taken(side, gl.glTexImage2D, *picture, bytes(18))
      with self._state({0x0CF5: 1, 0x0CF2: 5}):
        self._refused(side, gl.glTexImage2D, *picture, bytes(23))
        self._taken(side, gl.glTexImage2D, *picture, bytes(24))

  def test_skips_and_images(self) -> None:
    """Rows and pixels skipped, and for three dimensions the height of each
    image and the images skipped."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    flat = (0x0DE1, 0, 0x8051, 3, 2, 0, 0x1907, 0x1401)
    with patch, self._state({0x0CF5: 1, 0x0CF3: 1, 0x0CF4: 2}):
      self._refused(side, gl.glTexImage2D, *flat, bytes(32))
      self._taken(side, gl.glTexImage2D, *flat, bytes(33))
    deep = (0x806F, 0, 0x8058, 2, 2, 2, 0, 0x1908, 0x1401)
    with patch, self._state({0x806E: 3, 0x806D: 1}):
      self._refused(side, gl.glTexImage3D, *deep, bytes(63))
      self._taken(side, gl.glTexImage3D, *deep, bytes(64))

  def test_bits_of_a_bitmap(self) -> None:
    """'glBitmap' reads bits, rows as the unpack state lays them out; with
    no width and height it only moves, and None is taken."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Compatibility')
    with patch, self._state({}):
      self._refused(side, gl.glBitmap, 9, 2, 0.0, 0.0, 0.0, 0.0, bytes(5))
      self._taken(side, gl.glBitmap, 9, 2, 0.0, 0.0, 0.0, 0.0, bytes(6))
      self._taken(side, gl.glBitmap, 0, 0, 0.0, 0.0, 2.0, 0.0, None)

  def test_none_and_bound_buffers(self) -> None:
    """None makes room in 'glTexImage2D' and is refused by
    'glTexSubImage2D'; where a buffer is bound for it, GL takes an offset:
    an int or None, and memory is refused."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    whole = (0x0DE1, 0, 0x8058, 64, 64, 0, 0x1908, 0x1401)
    part = (0x0DE1, 0, 0, 0, 64, 64, 0x1908, 0x1401)
    read = (0, 0, 4, 4, 0x1908, 0x1401)
    with patch:
      with self._state({}):
        self._taken(side, gl.glTexImage2D, *whole, None)
        self._refused(side, gl.glTexSubImage2D, *part, None)
      with self._state({0x88EF: 7}):
        self._taken(side, gl.glTexSubImage2D, *part, None)
        self._taken(side, gl.glTexSubImage2D, *part, 16)
        self._refused(side, gl.glTexSubImage2D, *part, bytes(1 << 15))
      with self._state({0x88ED: 7}):
        self._refused(side, gl.glReadPixels, *read, bytearray(64))
        self._taken(side, gl.glReadPixels, *read, 0)

  def test_pack_state_asked(self) -> None:
    """'glReadPixels' writes by the pack state, which GL is asked for."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    asked = []
    read = (0, 0, 4, 4, 0x1908, 0x1401)
    with patch, self._state({}, asked):
      self._refused(side, gl.glReadPixels, *read, bytearray(63))
      self._taken(side, gl.glReadPixels, *read, bytearray(64))
    for pname in (0x88ED, 0x0D02, 0x0D03, 0x0D04, 0x0D05):
      self.assertIn(pname, asked)
    self.assertNotIn(0x0CF5, asked)

  def test_one_element(self) -> None:
    """'glClearTexImage' reads one element of its format and type, and
    None fills with zeros."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    with patch:
      self._refused(side, gl.glClearTexImage, 1, 0, 0x1908, 0x1406,
                    bytes(15))
      self._taken(side, gl.glClearTexImage, 1, 0, 0x1908, 0x1406, bytes(16))
      self._refused(side, gl.glClearTexImage, 1, 0, 0x1908, 0x8035,
                    bytes(3))
      self._taken(side, gl.glClearTexImage, 1, 0, 0x1908, 0x8035, bytes(4))
      self._taken(side, gl.glClearTexImage, 1, 0, 0x1908, 0x1406, None)

  def test_level_asked_of_gl(self) -> None:
    """'glGetTexImage' writes the level of the texture, as large as GL
    says it is."""
    cls = QtOpenGL.QOpenGLFunctions_4_5_Compatibility
    gl, side, patch = self._made(cls.__name__)
    sizes = {0x1000: 4, 0x1001: 4, 0x8071: 1}

    def level(_: Any, target: int, level_: int, pname: int,
              box: Any) -> None:
      """GL's answer for a level of 4 by 4."""
      box[0] = sizes[pname]
    with patch, self._state({}), mock.patch.object(
        cls, 'glGetTexLevelParameteriv', level):
      self._refused(side, gl.glGetTexImage, 0x0DE1, 0, 0x1908, 0x1401,
                    bytearray(63))
      self._taken(side, gl.glGetTexImage, 0x0DE1, 0, 0x1908, 0x1401,
                  bytearray(64))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  INDICES, TEXTS AND MAPS  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_indices_or_an_offset(self) -> None:
    """'glDrawElements' reads 'count' indices from memory, or takes an
    offset into the element buffer bound."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    with patch:
      with self._state({}):
        self._refused(side, gl.glDrawElements, 4, 6, 0x1403, bytes(11))
        self._taken(side, gl.glDrawElements, 4, 6, 0x1403, bytes(12))
      with self._state({0x8895: 1}):
        self._refused(side, gl.glDrawElements, 4, 6, 0x1403, bytes(12))
        self._taken(side, gl.glDrawElements, 4, 6, 0x1403, 0)
        self._taken(side, gl.glDrawElements, 4, 6, 0x1403, None)

  def test_texts_of_a_shader(self) -> None:
    """'glShaderSource' reads 'count' texts, none shorter than its length
    where one is given."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    with patch:
      self._refused(side, gl.glShaderSource, 1, 2, ['void main() {}'], None)
      self._taken(side, gl.glShaderSource, 1, 1, ['void main() {}'], None)
      self._refused(side, gl.glShaderSource, 1, 1, ['ab'],
                    array.array('i', [3]))
      self._taken(side, gl.glShaderSource, 1, 1, ['ab'],
                  array.array('i', [2]))
      self._taken(side, gl.glShaderSource, 1, 1, ['ab'],
                  array.array('i', [-1]))
      self._refused(side, gl.glShaderSource, 1, 1, [None], None)
      self._refused(side, gl.glTransformFeedbackVaryings, 1, 2, ['a'],
                    0x8C8C)

  def test_a_text_ends_in_a_zero(self) -> None:
    """A name GL reads up to its zero byte; a label as long as said, or up
    to its zero for a length below 0."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Core')
    with patch:
      self._refused(side, gl.glGetUniformLocation, 1, bytearray(b'abc'))
      self._taken(side, gl.glGetUniformLocation, 1, 'abc')
      self._taken(side, gl.glGetUniformLocation, 1, b'abc')
      self._refused(side, gl.glGetUniformLocation, 1, None)
      self._refused(side, gl.glObjectLabel, 0x82E1, 1, 5, b'ab')
      self._taken(side, gl.glObjectLabel, 0x82E1, 1, -1, b'ab')
      self._taken(side, gl.glObjectLabel, 0x82E1, 1, 0, None)

  def test_points_of_maps(self) -> None:
    """'glMap1f' and 'glMap2f' read the points the orders and strides
    reach; a stride below a point GL refuses itself."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Compatibility')
    with patch:
      self._refused(side, gl.glMap1f, 0x0D97, 0.0, 1.0, 3, 8, floats(23))
      self._taken(side, gl.glMap1f, 0x0D97, 0.0, 1.0, 3, 8, floats(24))
      self._taken(side, gl.glMap1f, 0x0D97, 0.0, 1.0, 2, 8, floats(3))
      self._refused(side, gl.glMap2f, 0x0DB7, 0.0, 1.0, 3, 2, 0.0, 1.0, 6,
                    2, floats(11))
      self._taken(side, gl.glMap2f, 0x0DB7, 0.0, 1.0, 3, 2, 0.0, 1.0, 6, 2,
                  floats(12))

  def test_sizes_asked_of_gl(self) -> None:
    """A map of pixels as large as GL says, and the points of a map of the
    order GL says."""
    cls = QtOpenGL.QOpenGLFunctions_4_5_Compatibility
    gl, side, patch = self._made(cls.__name__)

    def order(_: Any, target: int, query: int, box: Any) -> None:
      """GL's answer for a map of order 8."""
      box[0] = 8
    with patch, self._state({0x0CB2: 256}), mock.patch.object(
        cls, 'glGetMapiv', order):
      self._refused(side, gl.glGetPixelMapfv, 0x0C72, floats(255))
      self._taken(side, gl.glGetPixelMapfv, 0x0C72, floats(256))
      self._refused(side, gl.glGetMapfv, 0x0D97, 0x0A00, floats(23))
      self._taken(side, gl.glGetMapfv, 0x0D97, 0x0A00, floats(24))
      self._taken(side, gl.glGetMapfv, 0x0D97, 0x0A01, floats(1))

  def test_uniform_asked_of_gl(self) -> None:
    """'glGetUniformfv' writes as many floats as the uniform at the
    location has: 16 for a matrix of 4 by 4, none where none is."""
    cls = QtOpenGL.QOpenGLFunctions_4_5_Core
    gl, side, patch = self._made(cls.__name__)

    def program(_: Any, id_: int, pname: int, box: Any) -> None:
      """One uniform, of a name of one letter."""
      box[0] = 1 if pname == 0x8B86 else 2

    def active(_: Any, id_: int, index: int, room: int, name: Any) -> tuple:
      """The uniform 'm', a matrix of 4 by 4."""
      name[:1] = b'm'
      return 1, 1, 0x8B5C
    with patch, mock.patch.object(cls, 'glGetProgramiv', program), \
        mock.patch.object(cls, 'glGetActiveUniform', active), \
        mock.patch.object(cls, 'glGetUniformLocation',
                          lambda _, id_, name: 5 if name == b'm' else -1):
      self._refused(side, gl.glGetUniformfv, 1, 5, floats(15))
      self._taken(side, gl.glGetUniformfv, 1, 5, floats(16))
      self._taken(side, gl.glGetUniformfv, 1, 9, floats(1))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  KEPT BY GL # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_feedback_is_kept(self) -> None:
    """'glFeedbackBuffer' and 'glSelectBuffer' are as large as said, and
    kept for GL, which writes there later."""
    gl, side, patch = self._made('QOpenGLFunctions_4_5_Compatibility')
    kept = []
    with patch, mock.patch.object(
        QtGui.QOpenGLContext, '_keepArray',
        lambda *given: kept.append(given)):
      self._refused(side, gl.glFeedbackBuffer, 100, 0x0600, floats(99))
      self._taken(side, gl.glFeedbackBuffer, 100, 0x0600, floats(100))
      self._taken(side, gl.glSelectBuffer, 10, ints(10))
    self.assertEqual([one[0] for one in kept],
                     ['glFeedbackBuffer', 'glSelectBuffer'])
    self.assertIsNotNone(kept[0][1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE CLASSES OF QtOpenGL  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_buffer(self) -> None:
    """QOpenGLBuffer reads and writes 'count' bytes."""
    buffer = QtOpenGL.QOpenGLBuffer.__new__(QtOpenGL.QOpenGLBuffer)
    side = buffer.__ugly_side__ = _Side()
    self._refused(side, buffer.read, 0, bytearray(3), 8)
    self._taken(side, buffer.read, 0, bytearray(8), 8)
    self._refused(side, buffer.write, 0, b'abc', 8)
    self._refused(side, buffer.allocate, b'abc', 8)
    self._taken(side, buffer.allocate, None, 8)

  def test_shader_program_values(self) -> None:
    """QOpenGLShaderProgram reads 'count' times the size of a tuple, and
    'columns' times 'rows'; nothing for sizes Qt does not take."""
    cls = QtOpenGL.QOpenGLShaderProgram
    program = cls.__new__(cls)
    side = program.__ugly_side__ = _Side()
    self._refused(side, program.setUniformValueArray, 1, floats(7), 2, 4)
    self._taken(side, program.setUniformValueArray, 1, floats(8), 2, 4)
    self._taken(side, program.setUniformValueArray, 1, floats(1), 2, 5)
    self._refused(side, program.setUniformValueArray, 1, ints(1), 2)
    self._refused(side, program.setAttributeValue, 1, floats(15), 4, 4)
    self._taken(side, program.setAttributeValue, 1, floats(16), 4, 4)

  def test_texture_data(self) -> None:
    """QOpenGLTexture reads the picture of a level, or of a part, by its
    options or GL's unpack state."""
    cls = QtOpenGL.QOpenGLTexture
    texture = cls.__new__(cls)
    side = texture.__ugly_side__ = _Side()
    gl, _, __ = self._made('QOpenGLFunctions')
    rgba = cls.PixelFormat.RGBA, cls.PixelType.UInt8
    rgb = cls.PixelFormat.RGB, cls.PixelType.UInt8
    options = QtOpenGL.QOpenGLPixelTransferOptions()
    options.setAlignment(1)
    with self._state({}), mock.patch.object(
        QtGui.QOpenGLContext, 'currentContext',
        lambda: _Context(functions=gl)), mock.patch.object(
            cls, 'target', lambda _: cls.Target.Target2D), \
        mock.patch.object(cls, 'width', lambda _: 8), \
        mock.patch.object(cls, 'height', lambda _: 8), \
        mock.patch.object(cls, 'depth', lambda _: 1):
      self._refused(side, texture.setData, *rgba, bytes(255))
      self._taken(side, texture.setData, *rgba, bytes(256))
      self._refused(side, texture.setData, 1, *rgba, bytes(63))
      self._taken(side, texture.setData, 1, *rgba, bytes(64))
      self._refused(side, texture.setData, 0, 0, 0, 2, 2, 1, *rgba,
                    bytes(15))
      self._taken(side, texture.setData, 0, 0, 0, 2, 2, 1, *rgba, bytes(16))
      self._refused(side, texture.setData, 1, *rgb, bytes(47), options)
      self._taken(side, texture.setData, 1, *rgb, bytes(48), options)
      self._refused(side, texture.setCompressedData, 8, b'abc')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EVERY FUNCTION LOOKS # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_every_function_looks(self) -> None:
    """Every function of OpenGL's classes taking memory looks at it before
    Qt is called, but for those whose memory GL keeps or never reads."""
    classes = [QtGui.QOpenGLFunctions, QtGui.QOpenGLExtraFunctions,
               QtOpenGL.QOpenGLBuffer, QtOpenGL.QOpenGLShaderProgram,
               QtOpenGL.QOpenGLTexture]
    classes += [getattr(QtOpenGL, name) for name in dir(QtOpenGL)
                if name.startswith('QOpenGLFunctions_')
                and not name.endswith('Backend')]
    looked, unlooked = 0, []
    for cls in classes:
      tree = ast.parse(open(inspect.getsourcefile(cls)).read())
      for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == cls.__name__:
          for func in node.body:
            if not isinstance(func, ast.FunctionDef):
              continue
            text = ast.unparse(func)
            if '_memoryOf(' not in text:
              continue
            if any('%s(' % look in text for look in LOOKS):
              looked += 1
            elif func.name not in UNLOOKED:
              unlooked.append('%s.%s' % (cls.__name__, func.name))
    self.assertEqual(unlooked, [])
    self.assertGreater(looked, 7000)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE RITUAL # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_asking_without_a_context(self) -> None:
    """GL is asked in one call to C++, which answers 0 where no context is
    current, as in this test."""
    self.assertEqual(GlMemory._glInts(0x0CF5, 0x88EF, 0x0D33), [0, 0, 0])
