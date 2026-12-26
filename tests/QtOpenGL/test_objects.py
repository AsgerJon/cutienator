"""
TestObjects works on what OpenGL keeps, by each class Qt has for a version:
textures, the frames that are drawn on, and buffers; those of version 4.5 by
their names alone. By hand, as the answers are those of OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
from typing import List

from tests.open_gl import OpenGLTest, Version

DOTS = bytes(range(16))
RED = bytes((255, 0, 0, 255))
FLAT, LINE, DEEP, ROWS = 0x0DE1, 0x0DE0, 0x806F, 0x8C1A
RGBA8, RGBA, BYTES = 0x8058, 0x1908, 0x1401


class TestObjects(OpenGLTest):
  """The functions for objects, of every version."""

  def names(self, one: Version, kind: str, count: int = 1) -> List[int]:
    """Gives new names, as 'Textures', and lets them go after the test."""
    names = one.ask('I', count, 'glGen' + kind, count)

    def leave() -> None:
      """Lets them go, with the context they are of."""
      one.context.makeCurrent(one.surface)
      getattr(one, 'glDelete' + kind)(count, array.array('I', names))

    self.addCleanup(leave)
    return names

  def made(self, one: Version, kind: str, *before: int) -> List[int]:
    """Gives one of version 4.5, made by 'glCreate...', which there is
    without being bound."""
    names = one.ask('I', 1, 'glCreate' + kind, *before, 1)
    ask = 'glIs%s' % (kind[:-3] + 'y' if kind.endswith('ies') else kind[:-1])
    self.assertEqual(getattr(one, ask)(names[0]), 1, kind)

    def leave() -> None:
      """Lets it go."""
      one.context.makeCurrent(one.surface)
      getattr(one, 'glDelete' + kind)(1, array.array('I', names))

    self.addCleanup(leave)
    return names

  def dotsOf(self, one: Version, target: int, size: int = 16,
             level: int = 0) -> bytes:
    """Gives the dots of the texture that is bound."""
    room = bytearray(size)
    one.glPixelStorei(0x0D05, 1)
    one.glGetTexImage(target, level, RGBA, BYTES, room)
    return bytes(room)

  def level(self, one: Version, target: int, pname: int,
            level: int = 0) -> int:
    """Gives a number of a level of the texture that is bound."""
    return one.ask(
        'i', 1, 'glGetTexLevelParameteriv', target, level, pname)[0]

  def test_first_textures(self) -> None:
    """With no names: version 1.0 had but the one of each kind."""
    for one in self.each('glTexImage2D', 'glTexImage1D', 'glGetTexImage'):
      one.glPixelStorei(0x0CF5, 1)
      one.glTexImage2D(FLAT, 0, RGBA8, 2, 2, 0, RGBA, BYTES, DOTS)
      self.assertEqual(self.dotsOf(one, FLAT), DOTS)
      self.assertEqual(self.level(one, FLAT, 0x1000), 2)
      self.assertEqual(one.ask(
          'f', 1, 'glGetTexLevelParameterfv', FLAT, 0, 0x1001), [2.0])
      one.glTexImage1D(LINE, 0, RGBA8, 4, 0, RGBA, BYTES, DOTS)
      self.assertEqual(self.dotsOf(one, LINE), DOTS)
    for one in self.each('glTexParameteriv', 'glGetTexParameterfv'):
      name = self.names(one, 'Textures')
      one.glBindTexture(FLAT, name[0])
      one.glTexParameteri(FLAT, 0x2801, 0x2600)
      self.assertEqual(one.ask(
          'i', 1, 'glGetTexParameteriv', FLAT, 0x2801), [0x2600])
      one.glTexParameterf(FLAT, 0x2801, 9729.0)
      self.assertEqual(one.ask(
          'f', 1, 'glGetTexParameterfv', FLAT, 0x2801), [9729.0])
      one.glTexParameteriv(FLAT, 0x2801, array.array('i', [0x2600]))
      self.assertEqual(one.ask(
          'i', 1, 'glGetTexParameteriv', FLAT, 0x2801), [0x2600])
      one.glTexParameterfv(FLAT, 0x2801, array.array('f', [9729.0]))
      self.assertEqual(one.ask(
          'f', 1, 'glGetTexParameterfv', FLAT, 0x2801), [9729.0])
      one.glBindTexture(FLAT, 0)
    for one in self.each('glTexSubImage2D', 'glIsTexture'):
      name = self.names(one, 'Textures')
      self.assertEqual(one.glIsTexture(name[0]), 0)
      one.glBindTexture(FLAT, name[0])
      self.assertEqual(one.glIsTexture(name[0]), 1)
      one.glPixelStorei(0x0CF5, 1)
      one.glTexImage2D(FLAT, 0, RGBA8, 2, 2, 0, RGBA, BYTES, DOTS)
      one.glTexSubImage2D(FLAT, 0, 1, 1, 1, 1, RGBA, BYTES, b'ABCD')
      self.assertEqual(self.dotsOf(one, FLAT), DOTS[:12] + b'ABCD')
      one.glBindTexture(FLAT, 0)
    for one in self.each('glTexSubImage3D', 'glTexImage3D'):
      name = self.names(one, 'Textures')
      one.glBindTexture(DEEP, name[0])
      one.glPixelStorei(0x0CF5, 1)
      one.glTexImage3D(DEEP, 0, RGBA8, 1, 2, 2, 0, RGBA, BYTES, DOTS)
      one.glTexSubImage3D(DEEP, 0, 0, 1, 1, 1, 1, 1, RGBA, BYTES, b'EFGH')
      self.assertEqual(self.dotsOf(one, DEEP), DOTS[:12] + b'EFGH')
      one.glBindTexture(DEEP, 0)

  def test_first_drawings(self) -> None:
    """Dots drawn, copied, and read, in the versions that can and in those
    that need another one for the frame."""
    for one in self.each('glReadPixels', 'glDrawBuffer', 'glReadBuffer'):
      if one.helper is None:
        continue
      self.frame(one)
      one.glDrawBuffer(0x8CE0)
      self.assertEqual(one.wholes(0x0C01), [0x8CE0])
      one.glReadBuffer(0x8CE0)
      self.assertEqual(one.wholes(0x0C02), [0x8CE0])
      one.glClearColor(1.0, 0.0, 0.0, 1.0)
      one.glClear(0x4000)
      one.glFlush()
      one.glFinish()
      self.assertEqual(self.dots(one), [RED] * 16)
      self.assertEqual(
          one.ask('d', 4, 'glGetDoublev', 0x0C22), [1.0, 0.0, 0.0, 1.0])
    for one in self.each('glDrawPixels', 'glCopyPixels', 'glBitmap'):
      if one.helper is None:
        continue
      self.frame(one)
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glMatrixMode(0x1700)
      one.glLoadIdentity()
      one.glPixelStorei(0x0CF5, 1)
      one.glPixelZoom(1.0, 1.0)
      one.glRasterPos2f(-1.0, -1.0)
      one.glDrawPixels(1, 1, RGBA, BYTES, RED)
      black = bytes((0, 0, 0, 255))
      self.assertEqual(self.dots(one), [RED] + [black] * 15)
      one.glRasterPos2f(0.0, 0.0)
      one.glCopyPixels(0, 0, 1, 1, 0x1800)
      self.assertEqual(self.dots(one)[10], RED)
      self.black(one)
      one.glColor3f(1.0, 0.0, 0.0)
      one.glRasterPos2f(-1.0, -1.0)
      #  Two of every four, in one row.
      one.glBitmap(4, 1, 0.0, 0.0, 0.0, 0.0, bytes((0b10100000,)))
      self.assertEqual(self.dots(one)[:5], [RED, black, RED, black, black])

  def test_copied_into_textures(self) -> None:
    """Out of what is drawn, into the whole of one or a part."""
    for one in self.each('glCopyTexImage2D', 'glCopyTexSubImage1D'):
      if one.helper is None:
        continue
      self.frame(one)
      one.glClearColor(1.0, 0.0, 0.0, 1.0)
      one.glClear(0x4000)
      names = self.names(one, 'Textures', 3)
      one.glBindTexture(FLAT, names[0])
      one.glCopyTexImage2D(FLAT, 0, RGBA8, 0, 0, 2, 2, 0)
      self.assertEqual(self.dotsOf(one, FLAT), RED * 4)
      one.glTexImage2D(FLAT, 0, RGBA8, 2, 2, 0, RGBA, BYTES, bytes(16))
      one.glCopyTexSubImage2D(FLAT, 0, 1, 1, 0, 0, 1, 1)
      self.assertEqual(self.dotsOf(one, FLAT), bytes(12) + RED)
      one.glBindTexture(LINE, names[1])
      one.glCopyTexImage1D(LINE, 0, RGBA8, 0, 0, 4, 0)
      self.assertEqual(self.dotsOf(one, LINE), RED * 4)
      one.glTexImage1D(LINE, 0, RGBA8, 4, 0, RGBA, BYTES, bytes(16))
      one.glCopyTexSubImage1D(LINE, 0, 3, 0, 0, 1)
      self.assertEqual(self.dotsOf(one, LINE), bytes(12) + RED)
      if one.has('glCopyTexSubImage3D'):
        one.glBindTexture(DEEP, names[2])
        one.glTexImage3D(
            DEEP, 0, RGBA8, 1, 2, 2, 0, RGBA, BYTES, bytes(16))
        one.glCopyTexSubImage3D(DEEP, 0, 0, 1, 1, 0, 0, 1, 1)
        self.assertEqual(self.dotsOf(one, DEEP), bytes(12) + RED)

  def test_pressed_together(self) -> None:
    """Dots that are kept in less memory; no way is known for a line of
    them, and OpenGL says so."""
    block, other = bytes(range(8)), bytes(range(8, 16))
    for one in self.each(
        'glCompressedTexImage2D', 'glGetCompressedTexImage'):
      names = self.names(one, 'Textures', 3)
      one.glPixelStorei(0x0CF5, 1)
      one.glBindTexture(FLAT, names[0])
      one.glCompressedTexImage2D(FLAT, 0, 0x8DBB, 4, 4, 0, 8, block)
      room = bytearray(8)
      one.glGetCompressedTexImage(FLAT, 0, room)
      self.assertEqual(bytes(room), block)
      one.glCompressedTexSubImage2D(FLAT, 0, 0, 0, 4, 4, 0x8DBB, 8, other)
      one.glGetCompressedTexImage(FLAT, 0, room)
      self.assertEqual(bytes(room), other)
      one.glBindTexture(ROWS, names[1])
      one.glCompressedTexImage3D(
          ROWS, 0, 0x8DBB, 4, 4, 2, 0, 16, block + other)
      one.glCompressedTexSubImage3D(
          ROWS, 0, 0, 0, 1, 4, 4, 1, 0x8DBB, 8, block)
      room = bytearray(16)
      one.glGetCompressedTexImage(ROWS, 0, room)
      self.assertEqual(bytes(room), block * 2)
      one.glBindTexture(LINE, names[2])
      one.glCompressedTexImage1D(LINE, 0, 0x8DBB, 4, 0, 8, block)
      self.assertIn(one.glGetError(), (0x0500, 0x0502))
      one.glCompressedTexSubImage1D(LINE, 0, 0, 4, 0x8DBB, 8, block)
      self.assertIn(one.glGetError(), (0x0500, 0x0501, 0x0502))

  def test_first_choices(self) -> None:
    """Which textures are to stay near, how points shrink, and a store of
    colours a window may have."""
    for one in self.each('glPrioritizeTextures'):
      names = self.names(one, 'Textures', 2)
      for name in names:
        one.glBindTexture(FLAT, name)
        one.glTexImage2D(FLAT, 0, RGBA8, 1, 1, 0, RGBA, BYTES, bytes(4))
      one.glPrioritizeTextures(
          2, array.array('I', names), array.array('f', [.25, .75]))
      self.assertEqual(one.ask(
          'f', 1, 'glGetTexParameterfv', FLAT, 0x8066), [.75])
      room = array.array('B', [7, 7])
      if one.glAreTexturesResident(2, array.array('I', names), room):
        #  Where all are it writes nothing.
        self.assertEqual([*room], [7, 7])
      else:
        self.assertIn(0, room)
    for one in self.each('glPointParameterfv', 'glPointParameteriv'):
      one.glPointParameterfv(0x8128, array.array('f', [2.5]))
      self.assertEqual(one.floats(0x8128), [2.5])
      one.glPointParameteriv(0x8128, array.array('i', [3]))
      self.assertEqual(one.floats(0x8128), [3.0])
      one.glPointParameterfv(0x8128, array.array('f', [1.0]))
    for one in self.each('glAccum'):
      one.glAccum(0x0100, 1.0)
      #  The windows of today have no such store.
      self.assertIn(one.glGetError(), (0, 0x0502))
      one.glAccum(0x0B00, 1.0)
      self.assertEqual(one.glGetError(), 0x0500)

  def test_packed_places(self) -> None:
    """The place of a corner in one number, ten bits for each part."""
    for one in self.each('glVertexP2ui', 'glFeedbackBuffer'):
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glOrtho(0.0, 100.0, 0.0, 100.0, -10.0, 10.0)
      one.glMatrixMode(0x1700)
      one.glLoadIdentity()
      one.glViewport(0, 0, 100, 100)
      room = array.array('f', [0.0] * 16)
      one.glFeedbackBuffer(16, 0x0600, room)
      whole = 20 | 30 << 10 | 5 << 20 | 1 << 30
      for count in (2, 3, 4):
        for form in ('', 'v'):
          full = 'glVertexP%dui%s' % (count, form)
          one.glRenderMode(0x1C01)
          one.glBegin(0)
          getattr(one, full)(
              0x8368, array.array('I', [whole]) if form else whole)
          one.glEnd()
          self.assertEqual(one.glRenderMode(0x1C00), 3, full)
          self.assertNear(room[:3], [0x0701, 20, 30], full)

  def test_first_programs(self) -> None:
    """Numbers of a corner that lie in memory, in the versions that knew no
    other way."""
    for one in self.each('glVertexAttribPointer', 'glDrawBuffers'):
      if one.has('glGenVertexArrays') or one.helper is None:
        continue
      program = self.link(
          one, '#version 110\nattribute vec4 place;\n'
          'void main() { gl_Position = place; }\n')
      room = bytearray(20)
      self.assertEqual(
          one.glGetActiveAttrib(program, 0, 20, room), (5, 1, 0x8B52))
      names = self.names(one, 'Buffers')
      one.glBindBuffer(0x8892, names[0])
      one.glBufferData(0x8892, 48, bytes(48), 0x88E4)
      one.glVertexAttribPointer(1, 3, 0x1406, 0, 16, 4)
      self.assertEqual([one.ask(
          'i', 1, 'glGetVertexAttribiv', 1, pname)[0]
                        for pname in (0x8622, 0x8623, 0x8624)], [0, 3, 16])
      self.assertEqual(one.ask(
          'Q', 1, 'glGetVertexAttribPointerv', 1, 0x8645), [4])
      one.glEnableVertexAttribArray(1)
      self.assertEqual(one.ask(
          'i', 1, 'glGetVertexAttribiv', 1, 0x8622), [1])
      one.glDisableVertexAttribArray(1)
      self.assertEqual(one.ask(
          'i', 1, 'glGetVertexAttribiv', 1, 0x8622), [0])
      one.glBindBuffer(0x8892, 0)
      self.frame(one)
      one.glDrawBuffers(1, array.array('I', [0x8CE0]))
      self.assertEqual(one.wholes(0x8825), [0x8CE0])
      one.glDeleteProgram(program)

  def test_first_buffers(self) -> None:
    """Counted, lent, and a part of one at a place with a number."""
    for one in self.each('glGetQueryObjectiv', 'glGetBufferPointerv'):
      counts = self.names(one, 'Queries')
      one.glBeginQuery(0x8914, counts[0])
      self.assertEqual(one.ask(
          'i', 1, 'glGetQueryiv', 0x8914, 0x8865), counts)
      one.glEndQuery(0x8914)
      self.assertEqual(one.ask(
          'i', 1, 'glGetQueryObjectiv', counts[0], 0x8866), [0])
      names = self.names(one, 'Buffers')
      one.glBindBuffer(0x8892, names[0])
      one.glBufferData(0x8892, 8, b'abcdefgh', 0x88E8)
      self.assertEqual(one.ask(
          'Q', 1, 'glGetBufferPointerv', 0x8892, 0x88BD), [0])
      where = one.glMapBuffer(0x8892, 0x88B8)
      self.assertEqual(one.ask(
          'Q', 1, 'glGetBufferPointerv', 0x8892, 0x88BD), [where])
      self.assertEqual(ctypes.string_at(where, 8), b'abcdefgh')
      one.glUnmapBuffer(0x8892)
      if one.has('glMapBufferRange', 'glBindBufferRange'):
        where = one.glMapBufferRange(0x8892, 2, 4, 0x0002 | 0x0010)
        ctypes.memmove(where, b'WXYZ', 4)
        one.glFlushMappedBufferRange(0x8892, 0, 4)
        one.glUnmapBuffer(0x8892)
        room = bytearray(8)
        one.glGetBufferSubData(0x8892, 0, 8, room)
        self.assertEqual(bytes(room), b'abWXYZgh')
        one.glBindBufferRange(0x8C8E, 1, names[0], 0, 8)
        self.assertEqual(one.ask(
            'i', 1, 'glGetIntegeri_v', 0x8C8F, 1), names)
        one.glBindBufferBase(0x8C8E, 1, 0)
      one.glBindBuffer(0x8892, 0)

  def test_several_samples(self) -> None:
    """More than one for each dot, in a texture and in a store that is only
    drawn on."""
    for one in self.each('glTexImage2DMultisample', 'glGetMultisamplefv'):
      names = self.names(one, 'Textures', 2)
      one.glBindTexture(0x9100, names[0])
      one.glTexImage2DMultisample(0x9100, 4, RGBA8, 8, 6, 1)
      self.assertEqual([self.level(one, 0x9100, pname) for pname in (
          0x9106, 0x1000, 0x1001, 0x9107)], [4, 8, 6, 1])
      one.glBindTexture(0x9102, names[1])
      one.glTexImage3DMultisample(0x9102, 4, RGBA8, 8, 6, 2, 1)
      self.assertEqual([self.level(one, 0x9102, pname) for pname in (
          0x9106, 0x8071)], [4, 2])
      frame = self.names(one, 'Framebuffers')
      one.glBindFramebuffer(0x8D40, frame[0])
      one.glFramebufferTexture(0x8D40, 0x8CE0, names[0], 0)
      self.assertEqual(one.glCheckFramebufferStatus(0x8D40), 0x8CD5)
      self.assertEqual(one.wholes(0x80A9), [4])
      places = {(*one.ask('f', 2, 'glGetMultisamplefv', 0x8E50, at),)
                for at in range(4)}
      self.assertEqual(len(places), 4)
      self.assertTrue(all(0 <= each <= 1 for pair in places
                          for each in pair))
      one.glBindFramebuffer(0x8D40, 0)
    for one in self.each('glFramebufferTexture', 'glSampleMaski'):
      one.glSampleMaski(0, 5)
      self.assertEqual(one.ask('i', 1, 'glGetIntegeri_v', 0x8E52, 0), [5])
      one.glSampleMaski(0, 0xFFFFFFFF)
      if not one.has('glTexStorage2DMultisample'):
        continue
      names = self.names(one, 'Textures', 2)
      one.glBindTexture(0x9100, names[0])
      one.glTexStorage2DMultisample(0x9100, 4, RGBA8, 8, 6, 1)
      self.assertEqual([self.level(one, 0x9100, pname) for pname in (
          0x9106, 0x1000, 0x1001)], [4, 8, 6])
      one.glBindTexture(0x9102, names[1])
      one.glTexStorage3DMultisample(0x9102, 4, RGBA8, 8, 6, 2, 1)
      self.assertEqual([self.level(one, 0x9102, pname) for pname in (
          0x9106, 0x8071)], [4, 2])
    for one in self.each('glRenderbufferStorageMultisample'):
      name = self.names(one, 'Renderbuffers')
      one.glBindRenderbuffer(0x8D41, name[0])
      one.glRenderbufferStorageMultisample(0x8D41, 4, RGBA8, 8, 6)
      self.assertEqual([one.ask(
          'i', 1, 'glGetRenderbufferParameteriv', 0x8D41, pname)[0]
                        for pname in (0x8CAB, 0x8D42, 0x8D43)], [4, 8, 6])
      one.glBindRenderbuffer(0x8D41, 0)

  def test_room_that_stays(self) -> None:
    """Textures whose size is said once, with all their levels."""
    for one in self.each('glTexStorage2D', 'glTexStorage3D'):
      names = self.names(one, 'Textures', 5)
      for target, name, size in ((FLAT, names[0], (4, 2)),
                                 (DEEP, names[1], (4, 2, 2)),
                                 (LINE, names[2], (4,))):
        full = 'glTexStorage%dD' % len(size)
        if not one.has(full):
          continue
        one.glBindTexture(target, name)
        getattr(one, full)(target, 2, RGBA8, *size)
        self.assertEqual([self.level(one, target, 0x1000, at)
                          for at in (0, 1)], [4, 2], full)
        self.assertEqual(one.ask(
            'i', 1, 'glGetTexParameteriv', target, 0x912F), [1])
      one.glPixelStorei(0x0CF5, 1)
      if one.has('glCopyImageSubData'):
        one.glBindTexture(FLAT, names[0])
        one.glTexSubImage2D(FLAT, 0, 0, 0, 2, 2, RGBA, BYTES, DOTS)
        one.glCopyImageSubData(
            names[0], FLAT, 0, 0, 0, 0, names[1], DEEP, 0, 0, 0, 1, 2, 1, 1)
        one.glBindTexture(DEEP, names[1])
        self.assertEqual(self.dotsOf(one, DEEP, 64)[32:40], DOTS[:8])
      if one.has('glTextureView'):
        one.glTextureView(names[3], FLAT, names[0], RGBA8, 0, 1, 0, 1)
        one.glBindTexture(FLAT, names[3])
        self.assertEqual(self.dotsOf(one, FLAT, 32)[:8], DOTS[:8])
        self.assertEqual(one.ask(
            'i', 1, 'glGetTexParameteriv', FLAT, 0x82DC), [1])
      if one.has('glClearTexImage', 'glClearTexSubImage'):
        one.glBindTexture(FLAT, names[0])
        one.glClearTexImage(names[0], 0, RGBA, BYTES, b'abcd')
        self.assertEqual(self.dotsOf(one, FLAT, 32), b'abcd' * 8)
        one.glClearTexSubImage(
            names[0], 0, 1, 0, 0, 1, 1, 1, RGBA, BYTES, b'WXYZ')
        self.assertEqual(
            self.dotsOf(one, FLAT, 32)[:12], b'abcdWXYZabcd')
      if one.has('glInvalidateTexImage'):
        #  What it held is no longer needed; it is there all the same.
        one.glInvalidateTexSubImage(names[0], 0, 0, 0, 0, 1, 1, 1)
        one.glInvalidateTexImage(names[0], 0)
        self.assertEqual(one.glIsTexture(names[0]), 1)
      if one.has('glTexBufferRange'):
        buffer = self.names(one, 'Buffers')
        one.glBindBuffer(0x8C2A, buffer[0])
        one.glBufferData(0x8C2A, 1024, bytes(1024), 0x88E4)
        one.glBindTexture(0x8C2A, names[4])
        step = one.wholes(0x919F)[0]
        one.glTexBufferRange(0x8C2A, RGBA8, buffer[0], step, 64)
        self.assertEqual([self.level(one, 0x8C2A, pname) for pname in (
            0x1000, 0x919D, 0x919E)], [16, step, 64])
        one.glBindTexture(0x8C2A, 0)

  def test_what_can_be(self) -> None:
    """What the driver says of a kind of dots."""
    for one in self.each('glGetInternalformativ'):
      count = one.ask(
          'i', 1, 'glGetInternalformativ', 0x8D41, RGBA8, 0x9380, 1)[0]
      self.assertGreater(count, 0)
      samples = one.ask(
          'i', count, 'glGetInternalformativ', 0x8D41, RGBA8, 0x80A9, count)
      self.assertEqual(samples, sorted(samples, reverse=True))
      if one.has('glGetInternalformati64v'):
        self.assertEqual(one.ask(
            'q', count, 'glGetInternalformati64v', 0x8D41, RGBA8, 0x80A9,
            count), samples)

  def test_frames(self) -> None:
    """One with nothing on it but a size, and one that is no longer
    needed."""
    for one in self.each(
        'glFramebufferParameteri', 'glInvalidateFramebuffer'):
      name = self.names(one, 'Framebuffers')
      one.glBindFramebuffer(0x8D40, name[0])
      one.glFramebufferParameteri(0x8D40, 0x9310, 32)
      self.assertEqual(one.ask(
          'i', 1, 'glGetFramebufferParameteriv', 0x8D40, 0x9310), [32])
      one.glBindFramebuffer(0x8D40, 0)
      self.frame(one)
      parts = array.array('I', [0x8CE0])
      one.glInvalidateSubFramebuffer(0x8D40, 1, parts, 0, 0, 1, 1)
      one.glInvalidateFramebuffer(0x8D40, 1, parts)
      self.black(one)
      self.assertEqual(self.dots(one), [bytes((0, 0, 0, 255))] * 16)

  def test_buffers_filled(self) -> None:
    """With the same thing all over, once for good, and several at their
    places by one call."""
    for one in self.each('glClearBufferData', 'glClearBufferSubData'):
      names = self.names(one, 'Buffers')
      one.glBindBuffer(0x8892, names[0])
      one.glBufferData(0x8892, 16, None, 0x88E4)
      one.glClearBufferData(0x8892, RGBA8, RGBA, BYTES, b'abcd')
      one.glClearBufferSubData(0x8892, RGBA8, 4, 8, RGBA, BYTES, b'WXYZ')
      room = bytearray(16)
      one.glGetBufferSubData(0x8892, 0, 16, room)
      self.assertEqual(bytes(room), b'abcdWXYZWXYZabcd')
      one.glInvalidateBufferSubData(names[0], 0, 4)
      one.glInvalidateBufferData(names[0])
      self.assertEqual(one.ask(
          'i', 1, 'glGetBufferParameteriv', 0x8892, 0x8764), [16])
      one.glBindBuffer(0x8892, 0)
    for one in self.each('glBufferStorage', 'glBindBuffersBase'):
      names = self.names(one, 'Buffers', 2)
      for name in names:
        one.glBindBuffer(0x8892, name)
        one.glBufferStorage(0x8892, 16, DOTS, 0x0001)
        self.assertEqual([one.ask(
            'i', 1, 'glGetBufferParameteriv', 0x8892, pname)[0]
                          for pname in (0x821F, 0x8220)], [1, 1])
      one.glBindBuffer(0x8892, 0)
      row = array.array('I', names)
      one.glBindBuffersBase(0x8A11, 1, 2, row)
      self.assertEqual([one.ask(
          'i', 1, 'glGetIntegeri_v', 0x8A28, at)[0] for at in (1, 2)], names)
      one.glBindBuffersRange(
          0x8A11, 1, 2, row, array.array('q', [0, 0]),
          array.array('q', [16, 8]))
      self.assertEqual([one.ask(
          'q', 1, 'glGetInteger64i_v', 0x8A2A, at)[0] for at in (1, 2)],
                       [16, 8])
      one.glBindBuffersBase(0x8A11, 1, 2, None)
      self.assertEqual(
          one.ask('i', 1, 'glGetIntegeri_v', 0x8A28, 1), [0])
      textures = self.names(one, 'Textures', 2)
      for name in textures:
        one.glBindTexture(FLAT, name)
        one.glTexStorage2D(FLAT, 1, RGBA8, 2, 2)
      one.glBindTextures(1, 2, array.array('I', textures))
      samplers = self.names(one, 'Samplers', 2)
      for at, name in enumerate(samplers):
        one.glBindSampler(at, name)
      one.glBindSamplers(1, 2, array.array('I', samplers))
      for at in (1, 2):
        one.glActiveTexture(0x84C0 + at)
        self.assertEqual(one.wholes(0x8069), [textures[at - 1]])
        self.assertEqual(one.wholes(0x8919), [samplers[at - 1]])
      one.glActiveTexture(0x84C0)
      one.glBindTextures(0, 3, None)
      one.glBindSamplers(0, 3, None)
      one.glBindImageTextures(0, 2, array.array('I', textures))
      self.assertEqual([one.ask(
          'i', 1, 'glGetIntegeri_v', 0x8F3A, at)[0]
                        for at in (0, 1)], textures)
      one.glBindImageTextures(0, 2, None)

  def test_clip_and_barrier(self) -> None:
    """Which corner is the first, and a wait for what was drawn."""
    for one in self.each('glClipControl', 'glTextureBarrier'):
      one.glClipControl(0x8CA2, 0x935F)
      self.assertEqual(
          one.wholes(0x935C) + one.wholes(0x935D), [0x8CA2, 0x935F])
      one.glClipControl(0x8CA1, 0x935E)
      one.glTextureBarrier()

  def test_textures_by_name(self) -> None:
    """Of version 4.5: made, filled and read, bound or not."""
    for one in self.each('glCreateTextures', 'glTextureSubImage3D'):
      one.glPixelStorei(0x0CF5, 1)
      one.glPixelStorei(0x0D05, 1)

      def dots(name: int, size: int = 16) -> bytes:
        """Gives the dots of one."""
        room = bytearray(size)
        one.glGetTextureImage(name, 0, RGBA, BYTES, size, room)
        return bytes(room)

      line, flat, deep = (self.made(one, 'Textures', target)[0]
                          for target in (LINE, FLAT, DEEP))
      one.glTextureStorage1D(line, 1, RGBA8, 4)
      one.glTextureSubImage1D(line, 0, 0, 4, RGBA, BYTES, DOTS)
      self.assertEqual(dots(line), DOTS)
      one.glTextureStorage3D(deep, 1, RGBA8, 1, 2, 2)
      one.glTextureSubImage3D(
          deep, 0, 0, 0, 0, 1, 2, 2, RGBA, BYTES, DOTS)
      self.assertEqual(dots(deep), DOTS)
      room = bytearray(4)
      one.glGetTextureSubImage(
          deep, 0, 0, 1, 1, 1, 1, 1, RGBA, BYTES, 4, room)
      self.assertEqual(bytes(room), DOTS[12:])
      one.glTextureStorage2D(flat, 2, RGBA8, 2, 2)
      one.glTextureSubImage2D(flat, 0, 0, 0, 2, 2, RGBA, BYTES, RED * 4)
      one.glGenerateTextureMipmap(flat)
      one.glGetTextureImage(flat, 1, RGBA, BYTES, 4, room)
      self.assertEqual(bytes(room), RED)
      self.assertEqual(one.ask(
          'f', 1, 'glGetTextureLevelParameterfv', flat, 1, 0x1000), [1.0])
      one.glTextureParameterfv(
          flat, 0x1004, array.array('f', [.25, .5, .75, 1.0]))
      self.assertNear(one.ask(
          'f', 4, 'glGetTextureParameterfv', flat, 0x1004),
                      [.25, .5, .75, 1.0], 'border')
      one.glTextureParameteriv(flat, 0x2801, array.array('i', [0x2600]))
      self.assertEqual(one.ask(
          'i', 1, 'glGetTextureParameteriv', flat, 0x2801), [0x2600])
      for ending, kind in (('iv', 'i'), ('uiv', 'I')):
        getattr(one, 'glTextureParameterI' + ending)(
            flat, 0x1004, array.array(kind, [1, 2, 3, 4]))
        self.assertEqual(one.ask(
            kind, 4, 'glGetTextureParameterI' + ending, flat, 0x1004),
                         [1, 2, 3, 4])
      self.frame(one)
      one.glClearColor(1.0, 0.0, 0.0, 1.0)
      one.glClear(0x4000)
      one.glCopyTextureSubImage1D(line, 0, 3, 0, 0, 1)
      self.assertEqual(dots(line), DOTS[:12] + RED)
      one.glCopyTextureSubImage3D(deep, 0, 0, 1, 1, 0, 0, 1, 1)
      self.assertEqual(dots(deep), DOTS[:12] + RED)
      one.glTextureSubImage2D(flat, 0, 0, 0, 2, 2, RGBA, BYTES, DOTS)
      one.glCopyTextureSubImage2D(flat, 0, 1, 1, 0, 0, 1, 1)
      self.assertEqual(dots(flat), DOTS[:12] + RED)
      several, rows = (self.made(one, 'Textures', target)[0]
                       for target in (0x9100, 0x9102))
      one.glTextureStorage2DMultisample(several, 4, RGBA8, 8, 6, 1)
      one.glTextureStorage3DMultisample(rows, 4, RGBA8, 8, 6, 2, 1)
      self.assertEqual([one.ask(
          'i', 1, 'glGetTextureLevelParameteriv', name, 0, pname)[0]
                        for name, pname in (
                            (several, 0x9106), (rows, 0x8071))], [4, 2])
      buffer = self.made(one, 'Buffers')
      one.glNamedBufferData(buffer[0], 1024, None, 0x88E4)
      view = self.made(one, 'Textures', 0x8C2A)[0]
      one.glTextureBuffer(view, RGBA8, buffer[0])
      self.assertEqual(one.ask(
          'i', 1, 'glGetTextureLevelParameteriv', view, 0, 0x1000), [256])
      one.glTextureBufferRange(view, RGBA8, buffer[0], 0, 64)
      self.assertEqual(one.ask(
          'i', 1, 'glGetTextureLevelParameteriv', view, 0, 0x1000), [16])

  def test_pressed_together_by_name(self) -> None:
    """In less memory, and read with a word of how much room there is."""
    block, other = bytes(range(8)), bytes(range(8, 16))
    for one in self.each('glCompressedTextureSubImage2D'):
      one.glPixelStorei(0x0CF5, 1)
      flat, rows, line = (self.made(one, 'Textures', target)[0]
                          for target in (FLAT, ROWS, LINE))
      one.glTextureStorage2D(flat, 1, 0x8DBB, 4, 4)
      one.glCompressedTextureSubImage2D(
          flat, 0, 0, 0, 4, 4, 0x8DBB, 8, block)
      room = bytearray(8)
      one.glGetCompressedTextureImage(flat, 0, 8, room)
      self.assertEqual(bytes(room), block)
      room = bytearray(8)
      one.glBindTexture(FLAT, flat)
      one.glGetnCompressedTexImage(FLAT, 0, 8, room)
      self.assertEqual(bytes(room), block)
      one.glTextureStorage3D(rows, 1, 0x8DBB, 4, 4, 2)
      one.glCompressedTextureSubImage3D(
          rows, 0, 0, 0, 0, 4, 4, 2, 0x8DBB, 16, block + other)
      one.glGetCompressedTextureSubImage(
          rows, 0, 0, 0, 1, 4, 4, 1, 8, room)
      self.assertEqual(bytes(room), other)
      one.glTextureStorage1D(line, 1, RGBA8, 4)
      one.glCompressedTextureSubImage1D(line, 0, 0, 4, 0x8DBB, 8, block)
      self.assertIn(one.glGetError(), (0x0500, 0x0501, 0x0502))
      dots = self.made(one, 'Textures', FLAT)[0]
      one.glTextureStorage2D(dots, 1, RGBA8, 2, 2)
      one.glTextureSubImage2D(dots, 0, 0, 0, 2, 2, RGBA, BYTES, DOTS)
      one.glBindTexture(FLAT, dots)
      room = bytearray(16)
      one.glGetnTexImage(FLAT, 0, RGBA, BYTES, 16, room)
      self.assertEqual(bytes(room), DOTS)
      one.glBindTexture(FLAT, 0)

  def test_frames_by_name(self) -> None:
    """Drawn on, copied and asked, with none of them bound."""
    for one in self.each('glCreateFramebuffers', 'glBlitNamedFramebuffer'):
      one.glPixelStorei(0x0D05, 1)
      first, second = (self.made(one, 'Framebuffers')[0] for _ in 'ab')
      store = self.made(one, 'Renderbuffers')[0]
      one.glNamedRenderbufferStorage(store, RGBA8, 4, 4)
      self.assertEqual([one.ask(
          'i', 1, 'glGetNamedRenderbufferParameteriv', store, pname)[0]
                        for pname in (0x8D42, 0x8D44)], [4, RGBA8])
      more = self.made(one, 'Renderbuffers')[0]
      one.glNamedRenderbufferStorageMultisample(more, 4, RGBA8, 4, 4)
      self.assertEqual(one.ask(
          'i', 1, 'glGetNamedRenderbufferParameteriv', more, 0x8CAB), [4])
      one.glNamedFramebufferRenderbuffer(first, 0x8CE0, 0x8D41, store)
      self.assertEqual(one.ask(
          'i', 1, 'glGetNamedFramebufferAttachmentParameteriv', first,
          0x8CE0, 0x8CD1), [store])
      one.glClearNamedFramebufferfv(
          first, 0x1800, 0, array.array('f', [1.0, 0.0, 0.0, 1.0]))
      rows = self.made(one, 'Textures', ROWS)[0]
      one.glTextureStorage3D(rows, 1, RGBA8, 4, 4, 2)
      one.glNamedFramebufferTextureLayer(second, 0x8CE0, rows, 0, 1)
      self.assertEqual(one.ask(
          'i', 1, 'glGetNamedFramebufferAttachmentParameteriv', second,
          0x8CE0, 0x8CD4), [1])
      one.glNamedFramebufferReadBuffer(first, 0x8CE0)
      one.glNamedFramebufferDrawBuffer(second, 0x8CE0)
      one.glBindFramebuffer(0x8CA8, first)
      one.glBindFramebuffer(0x8CA9, second)
      self.assertEqual(
          one.wholes(0x0C02) + one.wholes(0x0C01), [0x8CE0, 0x8CE0])
      one.glBlitNamedFramebuffer(
          first, second, 0, 0, 4, 4, 0, 0, 4, 4, 0x4000, 0x2600)
      room = bytearray(64)
      one.glGetTextureSubImage(
          rows, 0, 0, 0, 1, 4, 4, 1, RGBA, BYTES, 64, room)
      self.assertEqual(bytes(room), RED * 16)
      one.glNamedFramebufferDrawBuffers(
          second, 2, array.array('I', [0, 0x8CE0]))
      self.assertEqual(one.wholes(0x8825) + one.wholes(0x8826), [0, 0x8CE0])
      one.glBindFramebuffer(0x8D40, 0)
      one.glNamedFramebufferParameteri(second, 0x9310, 32)
      self.assertEqual(one.ask(
          'i', 1, 'glGetNamedFramebufferParameteriv', second, 0x9310), [32])
      parts = array.array('I', [0x8CE0])
      one.glInvalidateNamedFramebufferSubData(first, 1, parts, 0, 0, 1, 1)
      one.glInvalidateNamedFramebufferData(first, 1, parts)
      for ending, kind, shape in (('iv', 'i', 0x8D82), ('uiv', 'I', 0x8D70)):
        whole = self.made(one, 'Textures', FLAT)[0]
        one.glTextureStorage2D(whole, 1, shape, 1, 1)
        frame = self.made(one, 'Framebuffers')[0]
        one.glNamedFramebufferTexture(frame, 0x8CE0, whole, 0)
        getattr(one, 'glClearNamedFramebuffer' + ending)(
            frame, 0x1800, 0, array.array(kind, [1, 2, 3, 4]))
        given = array.array(kind, [0] * 4)
        one.glGetTextureImage(
            whole, 0, 0x8D99, 0x1404 if kind == 'i' else 0x1405, 16, given)
        self.assertEqual([*given], [1, 2, 3, 4])
      deep = self.made(one, 'Textures', FLAT)[0]
      one.glTextureStorage2D(deep, 1, 0x88F0, 1, 1)
      frame = self.made(one, 'Framebuffers')[0]
      one.glNamedFramebufferTexture(frame, 0x821A, deep, 0)
      #  Qt declares it without the number of the buffer OpenGL 4.5 has
      #  before the depth: that one gets the stencil, in C++ too.
      one.glClearNamedFramebufferfi(frame, 0x84F9, 1.0, 0)
      packed = array.array('I', [0])
      one.glGetTextureImage(deep, 0, 0x84F9, 0x84FA, 4, packed)
      self.assertEqual(packed[0] >> 8, 0xFFFFFF)

  def test_buffers_by_name(self) -> None:
    """Filled, lent, and at the places of an array of corners and of what is
    caught."""
    for one in self.each('glCreateBuffers', 'glClearNamedBufferData'):
      name, other = (self.made(one, 'Buffers')[0] for _ in 'ab')
      one.glNamedBufferData(name, 16, None, 0x88E8)
      one.glNamedBufferData(other, 64, None, 0x88E8)
      one.glClearNamedBufferData(name, RGBA8, RGBA, BYTES, b'abcd')
      one.glClearNamedBufferSubData(
          name, RGBA8, 4, 8, RGBA, BYTES, b'WXYZ')
      room = bytearray(16)
      one.glGetNamedBufferSubData(name, 0, 16, room)
      self.assertEqual(bytes(room), b'abcdWXYZWXYZabcd')
      where = one.glMapNamedBufferRange(name, 0, 4, 0x0002 | 0x0010)
      self.assertEqual(one.ask(
          'Q', 1, 'glGetNamedBufferPointerv', name, 0x88BD), [where])
      ctypes.memmove(where, b'1234', 4)
      one.glFlushMappedNamedBufferRange(name, 0, 4)
      one.glUnmapNamedBuffer(name)
      one.glGetNamedBufferSubData(name, 0, 16, room)
      self.assertEqual(bytes(room[:8]), b'1234WXYZ')
      state = self.made(one, 'VertexArrays')[0]
      one.glVertexArrayElementBuffer(state, name)
      self.assertEqual(one.ask(
          'i', 1, 'glGetVertexArrayiv', state, 0x8895), [name])
      one.glVertexArrayVertexBuffer(state, 1, name, 8, 16)
      one.glVertexArrayVertexBuffers(
          state, 2, 2, array.array('I', [name, other]),
          array.array('q', [4, 12]), array.array('i', [8, 20]))
      self.assertEqual([one.ask(
          'q', 1, 'glGetVertexArrayIndexed64iv', state, at, 0x82D7)[0]
                        for at in (1, 2, 3)], [8, 4, 12])

      def asked(*pnames: int) -> List[int]:
        """What the number at 1 says."""
        return [one.ask('i', 1, 'glGetVertexArrayIndexediv', state, 1,
                        pname)[0] for pname in pnames]

      one.glVertexArrayAttribIFormat(state, 1, 2, 0x1404, 8)
      self.assertEqual(asked(0x8623, 0x88FD, 0x82D5), [2, 1, 8])
      one.glVertexArrayAttribLFormat(state, 1, 1, 0x140A, 4)
      self.assertEqual(asked(0x8623, 0x874E, 0x82D5), [1, 1, 4])
      one.glEnableVertexArrayAttrib(state, 1)
      self.assertEqual(asked(0x8622), [1])
      one.glDisableVertexArrayAttrib(state, 1)
      self.assertEqual(asked(0x8622), [0])
      caught = self.made(one, 'TransformFeedbacks')[0]
      one.glTransformFeedbackBufferBase(caught, 0, name)
      one.glTransformFeedbackBufferRange(caught, 1, other, 16, 32)
      self.assertEqual([one.ask(
          'i', 1, 'glGetTransformFeedbacki_v', caught, 0x8C8F, at)[0]
                        for at in (0, 1)], [name, other])
      self.assertEqual([one.ask(
          'q', 1, 'glGetTransformFeedbacki64_v', caught, pname, 1)[0]
                        for pname in (0x8C84, 0x8C85)], [16, 32])
      self.assertEqual(one.ask(
          'i', 1, 'glGetTransformFeedbackiv', caught, 0x8E24), [0])
      self.made(one, 'Samplers')
      self.made(one, 'ProgramPipelines')
      self.made(one, 'Queries', 0x8914)
