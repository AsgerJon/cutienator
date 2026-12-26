"""
TestDrawingAndObjects draws with the functions of OpenGL, by each class Qt
has for a version of it, and works on the objects OpenGL keeps. By hand, as
the answers are those of OpenGL and not of Qt; see 'test_every_version'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
from typing import Any, List

from tests.open_gl import OpenGLTest, Version

PASSING = """#version 150
in vec4 place; out vec4 told;
void main() { told = place * 2.0; gl_Position = place; }
"""
COLOURING = """#version 150
out vec4 colour;
void main() { colour = vec4(1.0, 0.0, 1.0, 1.0); }
"""
COUNTED = """#version 400
uniform uint u1; uniform uvec2 u2; uniform uvec3 u3; uniform uvec4 u4;
uniform double d1; uniform dvec2 d2; uniform dvec3 d3; uniform dvec4 d4;
uniform mat2x3 m2x3; uniform mat3x2 m3x2; uniform mat2x4 m2x4;
uniform mat4x2 m4x2; uniform mat3x4 m3x4; uniform mat4x3 m4x3;
uniform dmat2 d2x2; uniform dmat3 d3x3; uniform dmat4 d4x4;
uniform dmat2x3 d2x3; uniform dmat3x2 d3x2; uniform dmat2x4 d2x4;
uniform dmat4x2 d4x2; uniform dmat3x4 d3x4; uniform dmat4x3 d4x3;
layout(std140) uniform Block { vec4 inside; vec4 beside; };
subroutine float way(float x);
subroutine(way) float twice(float x) { return x * 2.0; }
subroutine(way) float half_(float x) { return x * 0.5; }
subroutine uniform way chosen;
void main() {
  double sum = d1 + d2.x + d3.y + d4.z + d2x2[0].x + d3x3[1].y + d4x4[2].z
      + d2x3[0].x + d3x2[0].x + d2x4[0].x + d4x2[0].x + d3x4[0].x
      + d4x3[0].x;
  float more = m2x3[0].x + m3x2[0].x + m2x4[0].x + m4x2[0].x + m3x4[0].x
      + m4x3[0].x + float(u1 + u2.x + u3.y + u4.z) + inside.x + beside.y;
  gl_Position = vec4(chosen(float(sum) + more));
}
"""


class TestDrawingAndObjects(OpenGLTest):
  """Arrays, pictures, programs, and what version 4.5 does directly."""

  def link(self, one: Version, *texts: str,
           before: Any = None) -> int:
    """Gives a program of a shader for the places and, where there are two
    texts, one for the colours."""
    program = one.glCreateProgram()
    for kind, text in zip((0x8B31, 0x8B30), texts):
      shader = one.glCreateShader(kind)
      one.glShaderSource(shader, 1, [text], None)
      one.glCompileShader(shader)
      room = bytearray(2000)
      count = one.glGetShaderInfoLog(shader, 2000, room)
      self.assertEqual(one.ask('i', 1, 'glGetShaderiv', shader, 0x8B81), [1],
                       bytes(room[:count]).decode())
      one.glAttachShader(program, shader)
      self.assertIn(shader, one.ask('I', 4, 'glGetAttachedShaders',
                                    program, 4))
    if before is not None:
      before(program)
    one.glLinkProgram(program)
    room = bytearray(2000)
    count = one.glGetProgramInfoLog(program, 2000, room)
    self.assertEqual(one.ask('i', 1, 'glGetProgramiv', program, 0x8B82), [1],
                     bytes(room[:count]).decode())
    return program

  def frame(self, one: Version, size: int = 4) -> None:
    """Has OpenGL draw on dots of its own, all black."""
    names = one.ask('I', 1, 'glGenFramebuffers', 1)
    texture = one.ask('I', 1, 'glGenTextures', 1)
    one.glBindTexture(0x0DE1, texture[0])
    one.glTexImage2D(
        0x0DE1, 0, 0x8058, size, size, 0, 0x1908, 0x1401, None)
    one.glTexParameteri(0x0DE1, 0x2801, 0x2600)
    one.glBindFramebuffer(0x8D40, names[0])
    one.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, texture[0], 0)
    self.assertEqual(one.glCheckFramebufferStatus(0x8D40), 0x8CD5)
    one.glViewport(0, 0, size, size)
    self.black(one)
    self.addCleanup(self.leave, one, names, texture)

  @staticmethod
  def black(one: Version) -> None:
    """Paints all of it black."""
    one.glClearColor(0.0, 0.0, 0.0, 1.0)
    one.glClear(0x4000)

  @staticmethod
  def leave(one: Version, names: List[int], texture: List[int]) -> None:
    """Lets the dots go."""
    one.context.makeCurrent(one.surface)
    one.glBindFramebuffer(0x8D40, 0)
    one.glDeleteFramebuffers(1, array.array('I', names))
    one.glDeleteTextures(1, array.array('I', texture))

  @staticmethod
  def dots(one: Version, size: int = 4) -> List[bytes]:
    """Gives the dots, from the lower left on."""
    one.glPixelStorei(0x0D05, 1)
    room = bytearray(size * size * 4)
    one.glReadPixels(0, 0, size, size, 0x1908, 0x1401, room)
    return [bytes(room[at:at + 4]) for at in range(0, len(room), 4)]

  def test_arrays_of_the_old_kind(self) -> None:
    """Each array of a vertex is read as it is drawn."""
    for one in self.each('glVertexPointer', 'glFeedbackBuffer'):
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glOrtho(0.0, 100.0, 0.0, 100.0, -10.0, 10.0)
      one.glMatrixMode(0x1700)
      one.glLoadIdentity()
      one.glViewport(0, 0, 100, 100)
      room = array.array('f', [0.0] * 200)
      one.glFeedbackBuffer(200, 0x0604, room)
      places = array.array('f', [20.0, 30.0, 40.0, 50.0, 60.0, 70.0])
      colours = array.array('f', [.25, .5, .75, .5, .25, 0.0, 1.0, 0.0, .5])
      textures = array.array('f', [1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
      one.glEnableClientState(0x8074)
      one.glEnableClientState(0x8076)
      one.glEnableClientState(0x8078)
      self.assertEqual(one.glIsEnabled(0x8074), 1)
      one.glVertexPointer(2, 0x1406, 0, places)
      one.glColorPointer(3, 0x1406, 0, colours)
      one.glTexCoordPointer(2, 0x1406, 0, textures)
      self.assertEqual(one.wholes(0x807A), [2])
      self.assertEqual(
          one.ask('Q', 1, 'glGetPointerv', 0x808E),
          [places.buffer_info()[0]])

      def vertices() -> List[List[float]]:
        """Gives what was drawn: where, which colour, where in a texture."""
        count, out, at = one.glRenderMode(0x1C00), [], 0
        while at < count:
          self.assertEqual(room[at], 0x0701)
          out.append([*room[at + 1:at + 3], *room[at + 5:at + 8],
                      *room[at + 9:at + 11]])
          at += 13
        return out

      wanted = [[*places[2 * at:2 * at + 2], *colours[3 * at:3 * at + 3],
                 *textures[2 * at:2 * at + 2]] for at in range(3)]
      calls = {
          'glDrawArrays': (lambda: one.glDrawArrays(0, 0, 3), [0, 1, 2]),
          'glDrawElements': (lambda: one.glDrawElements(
              0, 2, 0x1405, array.array('I', [2, 0])), [2, 0]),
          'glArrayElement': (lambda: (one.glBegin(0), one.glArrayElement(1),
                                      one.glEnd()), [1])}
      if one.has('glDrawRangeElements'):
        calls['glDrawRangeElements'] = lambda: one.glDrawRangeElements(
            0, 0, 2, 2, 0x1403, array.array('H', [1, 2])), [1, 2]
      if one.has('glMultiDrawArrays'):
        calls['glMultiDrawArrays'] = lambda: one.glMultiDrawArrays(
            0, array.array('i', [2, 0]), array.array('i', [1, 2]), 2), [
                2, 0, 1]
        first, last = array.array('I', [1]), array.array('I', [0, 2])
        calls['glMultiDrawElements'] = lambda: one.glMultiDrawElements(
            0, array.array('i', [1, 2]), 0x1405, array.array('Q', [
                first.buffer_info()[0], last.buffer_info()[0]]), 2), [
                    1, 0, 2]
      for name, (call, order) in calls.items():
        one.glRenderMode(0x1C01)
        call()
        for given, at in zip(vertices(), order):
          self.assertNear(given, wanted[at], name)
      one.glDisableClientState(0x8076)
      one.glDisableClientState(0x8078)
      one.glRenderMode(0x1C01)
      one.glInterleavedArrays(0x2A20, 0, places)
      one.glDrawArrays(0, 1, 2)
      self.assertNear(sum((each[:2] for each in vertices()), []),
                      [40.0, 50.0, 60.0, 70.0], 'interleaved')
      one.glDisableClientState(0x8074)

  def test_other_arrays_of_the_old_kind(self) -> None:
    """Where each lies is asked back."""
    held = array.array('f', [0.0] * 16)
    for one in self.each('glNormalPointer', 'glEdgeFlagPointer'):
      one.glNormalPointer(0x1406, 0, held)
      one.glIndexPointer(0x1406, 0, held)
      one.glEdgeFlagPointer(0, held)
      where = held.buffer_info()[0]
      for pname in (0x808F, 0x8091, 0x8093):
        self.assertEqual(one.ask('Q', 1, 'glGetPointerv', pname), [where])
      if one.has('glFogCoordPointer'):
        one.glFogCoordPointer(0x1406, 0, held)
        one.glSecondaryColorPointer(3, 0x1406, 0, held)
        for pname in (0x8456, 0x845D):
          self.assertEqual(one.ask('Q', 1, 'glGetPointerv', pname), [where])

  def test_curves(self) -> None:
    """Points on a line and on a sheet, worked out by OpenGL."""
    for one in self.each('glMap1f'):
      for ending in 'fd':
        line = array.array(ending, [0.0, 0.0, 0.0, 8.0, 4.0, 2.0])
        getattr(one, 'glMap1' + ending)(0x0D97, 0.0, 1.0, 3, 2, line)
        sheet = array.array(ending, [
            0.0, 0.0, 0.0, 0.0, 4.0, 0.0, 8.0, 0.0, 0.0, 8.0, 4.0, 0.0])
        getattr(one, 'glMap2' + ending)(
            0x0DB7, 0.0, 1.0, 6, 2, 0.0, 1.0, 3, 2, sheet)
        self.assertEqual(one.ask(
            ending, 6, 'glGetMap%sv' % ending, 0x0D97, 0x0A00), [*line])
        self.assertEqual(one.ask(
            'i', 1, 'glGetMapiv', 0x0D97, 0x0A01), [2])
      one.glEnable(0x0D97)
      one.glEnable(0x0DB7)
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glOrtho(0.0, 100.0, 0.0, 100.0, -10.0, 10.0)
      one.glMatrixMode(0x1700)
      one.glLoadIdentity()
      one.glViewport(0, 0, 100, 100)
      room = array.array('f', [0.0] * 64)
      one.glFeedbackBuffer(64, 0x0600, room)

      def drawn(name: str, *args: Any) -> List[float]:
        """Gives where one point is."""
        one.glRenderMode(0x1C01)
        one.glBegin(0)
        getattr(one, name)(*args)
        one.glEnd()
        self.assertEqual(one.glRenderMode(0x1C00), 3, name)
        return [*room[1:3]]

      for ending in 'fd':
        self.assertNear(drawn('glEvalCoord1' + ending, .5), [4, 2], ending)
        self.assertNear(drawn('glEvalCoord1%sv' % ending, array.array(
            ending, [.25])), [2, 1], ending)
        self.assertNear(
            drawn('glEvalCoord2' + ending, .5, .25), [4, 1], ending)
        self.assertNear(drawn('glEvalCoord2%sv' % ending, array.array(
            ending, [.25, .5])), [2, 2], ending)
        getattr(one, 'glMapGrid1' + ending)(4, 0.0, 1.0)
        self.assertEqual(one.wholes(0x0DD1), [4])
        getattr(one, 'glMapGrid2' + ending)(4, 0.0, 1.0, 2, 0.0, 1.0)
        self.assertEqual(one.wholes(0x0DD3, 2), [4, 2])
      self.assertNear(drawn('glEvalPoint1', 1), [2, 1], 'point')
      self.assertNear(drawn('glEvalPoint2', 1, 1), [2, 2], 'point')
      one.glRenderMode(0x1C01)
      one.glEvalMesh1(0x1B00, 0, 4)
      self.assertEqual(one.glRenderMode(0x1C00), 15)
      one.glRenderMode(0x1C01)
      one.glEvalMesh2(0x1B00, 0, 1, 0, 1)
      self.assertEqual(one.glRenderMode(0x1C00), 12)
      one.glDisable(0x0D97)
      one.glDisable(0x0DB7)

  def test_ways_of_a_texture(self) -> None:
    """How places in it are made, and how it joins a colour."""
    for one in self.each('glTexGenfv', 'glTexEnvfv'):
      for ending, kind in (('i', 'i'), ('f', 'f'), ('d', 'd')):
        getattr(one, 'glTexGen' + ending)(0x2000, 0x2500, 0x2401)
        self.assertEqual(one.ask(
            kind, 1, 'glGetTexGen%sv' % ending, 0x2000, 0x2500), [0x2401])
        getattr(one, 'glTexGen%sv' % ending)(
            0x2000, 0x2501, array.array(kind, [1, 2, 3, 4]))
        self.assertEqual(one.ask(
            kind, 4, 'glGetTexGen%sv' % ending, 0x2000, 0x2501),
            [1, 2, 3, 4], ending)
      one.glTexEnvi(0x2300, 0x2200, 0x2101)
      self.assertEqual(
          one.ask('i', 1, 'glGetTexEnviv', 0x2300, 0x2200), [0x2101])
      one.glTexEnvf(0x2300, 0x2200, 8448.0)
      self.assertEqual(
          one.ask('f', 1, 'glGetTexEnvfv', 0x2300, 0x2200), [8448.0])
      one.glTexEnvfv(0x2300, 0x2201, array.array('f', [.25, .5, .75, 1.0]))
      self.assertNear(one.ask('f', 4, 'glGetTexEnvfv', 0x2300, 0x2201),
                      [.25, .5, .75, 1.0], 'colour')
      one.glTexEnviv(0x2300, 0x2200, array.array('i', [0x2101]))
      self.assertEqual(
          one.ask('i', 1, 'glGetTexEnviv', 0x2300, 0x2200), [0x2101])

  def test_maps_of_dots(self) -> None:
    """The stipple of a polygon, and the maps dots go through."""
    pattern = bytes(range(128))
    for one in self.each('glPolygonStipple'):
      one.glPixelStorei(0x0CF5, 1)
      one.glPixelStorei(0x0D05, 1)
      one.glPolygonStipple(pattern)
      room = bytearray(128)
      one.glGetPolygonStipple(room)
      self.assertEqual(bytes(room), pattern)
      for ending, kind, values in (('fv', 'f', [.25, .5]),
                                   ('uiv', 'I', [0, 2**32 - 1]),
                                   ('usv', 'H', [0, 65535])):
        getattr(one, 'glPixelMap' + ending)(
            0x0C76, 2, array.array(kind, values))
        self.assertNear(one.ask(
            kind, 2, 'glGetPixelMap' + ending, 0x0C76), values, ending)

  def test_dots_drawn(self) -> None:
    """A picture and a pattern of bits, set down where the place is."""
    for one in self.each('glDrawPixels', 'glGenFramebuffers'):
      self.frame(one)
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glOrtho(0.0, 4.0, 0.0, 4.0, -1.0, 1.0)
      one.glMatrixMode(0x1700)
      one.glLoadIdentity()
      one.glPixelZoom(1.0, 1.0)
      one.glPixelStorei(0x0CF5, 1)
      one.glDisable(0x0DE1)
      one.glRasterPos2i(1, 1)
      one.glDrawPixels(2, 1, 0x1908, 0x1401, bytes(
          (255, 0, 0, 255, 0, 255, 0, 255)))
      found = self.dots(one)
      self.assertEqual(found[5], bytes((255, 0, 0, 255)))
      self.assertEqual(found[6], bytes((0, 255, 0, 255)))
      self.assertEqual(found[4], bytes((0, 0, 0, 255)))
      one.glRasterPos2i(1, 3)
      one.glCopyPixels(1, 1, 2, 1, 0x1800)
      self.assertEqual(self.dots(one)[13:15], found[5:7])
      one.glColor3f(0.0, 0.0, 1.0)
      one.glRasterPos2i(0, 2)
      one.glBitmap(4, 1, 0.0, 0.0, 1.0, 0.0, bytes((0b10100000,)))
      self.assertEqual([each == bytes((0, 0, 255, 255))
                        for each in self.dots(one)[8:12]], [
                            True, False, True, False])

  def test_arrays_and_programs(self) -> None:
    """Three points go through a program, and what it makes is caught."""
    for one in self.each('glTransformFeedbackVaryings',
                         'glGenVertexArrays', 'glCreateProgram'):
      if one.wholes(0x821B) + one.wholes(0x821C) < [3, 2]:
        continue
      self.frame(one)

      def before(program: int) -> None:
        """Says what is caught, and where things lie."""
        one.glBindAttribLocation(program, 1, 'place')
        one.glBindFragDataLocation(program, 0, 'colour')
        one.glTransformFeedbackVaryings(program, 1, ['told'], 0x8C8C)

      program = self.link(one, PASSING, COLOURING, before=before)
      self.assertEqual(one.glGetFragDataLocation(program, 'colour'), 0)
      room = bytearray(20)
      self.assertEqual(one.glGetTransformFeedbackVarying(
          program, 0, 20, room)[1:], (1, 0x8B52))
      self.assertEqual(bytes(room[:4]), b'told')
      room = bytearray(20)
      self.assertEqual(
          one.glGetActiveAttrib(program, 0, 20, room), (5, 1, 0x8B52))
      self.assertEqual(bytes(room[:5]), b'place')
      state = one.ask('I', 1, 'glGenVertexArrays', 1)
      one.glBindVertexArray(state[0])
      buffers = one.ask('I', 3, 'glGenBuffers', 3)
      places = array.array('f', [
          -1.0, -1.0, 0.0, 1.0, 3.0, -1.0, 0.0, 1.0, -1.0, 3.0, 0.0, 1.0])
      one.glBindBuffer(0x8892, buffers[0])
      one.glBufferData(0x8892, 48, places, 0x88E4)
      one.glVertexAttribPointer(1, 4, 0x1406, 0, 0, None)
      one.glEnableVertexAttribArray(1)
      for pname, wanted in ((0x8622, 1), (0x8623, 4), (0x8625, 0x1406),
                            (0x889F, buffers[0])):
        self.assertEqual(one.ask(
            'i', 1, 'glGetVertexAttribiv', 1, pname), [wanted])
      self.assertEqual(one.ask(
          'Q', 1, 'glGetVertexAttribPointerv', 1, 0x8645), [0])
      one.glBindBuffer(0x8893, buffers[1])
      one.glBufferData(0x8893, 12, array.array('I', [0, 1, 2]), 0x88E4)
      one.glBindBuffer(0x8C8E, buffers[2])
      one.glBufferData(0x8C8E, 48, None, 0x88E8)
      one.glBindBufferBase(0x8C8E, 0, buffers[2])
      one.glUseProgram(program)
      query = one.ask('I', 1, 'glGenQueries', 1)
      one.glBeginQuery(0x8C88, query[0])
      self.assertEqual(
          one.ask('i', 1, 'glGetQueryiv', 0x8C88, 0x8865), query)
      one.glBeginTransformFeedback(4)
      one.glDrawArrays(4, 0, 3)
      one.glEndTransformFeedback()
      one.glEndQuery(0x8C88)
      self.assertEqual(
          one.ask('i', 1, 'glGetQueryObjectiv', query[0], 0x8866), [1])
      given = array.array('f', [0.0] * 12)
      one.glGetBufferSubData(0x8C8E, 0, 48, given)
      self.assertEqual([*given], [2 * each for each in places])
      magenta = bytes((255, 0, 255, 255))
      self.assertEqual({*self.dots(one)}, {magenta})
      calls = {
          'glDrawElements': (4, 3, 0x1405, None),
          'glDrawRangeElements': (4, 0, 2, 3, 0x1405, None),
          'glMultiDrawArrays': (
              4, array.array('i', [0]), array.array('i', [3]), 1),
          'glDrawArraysInstanced': (4, 0, 3, 2),
          'glDrawElementsInstanced': (4, 3, 0x1405, None, 2),
          'glDrawElementsBaseVertex': (4, 3, 0x1405, None, 0),
          'glDrawRangeElementsBaseVertex': (4, 0, 2, 3, 0x1405, None, 0),
          'glDrawElementsInstancedBaseVertex': (4, 3, 0x1405, None, 2, 0),
          'glDrawArraysInstancedBaseInstance': (4, 0, 3, 2, 0),
          'glDrawElementsInstancedBaseInstance': (
              4, 3, 0x1405, None, 2, 0),
          'glDrawElementsInstancedBaseVertexBaseInstance': (
              4, 3, 0x1405, None, 2, 0, 0)}
      for name, args in calls.items():
        if one.has(name):
          self.black(one)
          getattr(one, name)(*args)
          self.assertEqual({*self.dots(one)}, {magenta}, name)
      if one.has('glDrawArraysIndirect'):
        orders = one.ask('I', 1, 'glGenBuffers', 1)
        one.glBindBuffer(0x8F3F, orders[0])
        one.glBufferData(
            0x8F3F, 20, array.array('I', [3, 1, 0, 0, 0]), 0x88E4)
        for name, args in (('glDrawArraysIndirect', (4, None)),
                           ('glDrawElementsIndirect', (4, 0x1405, None))):
          self.black(one)
          getattr(one, name)(*args)
          self.assertEqual({*self.dots(one)}, {magenta}, name)
        one.glBindBuffer(0x8F3F, 0)
        one.glDeleteBuffers(1, array.array('I', orders))
      seen = one.ask('I', 1, 'glGenQueries', 1)
      one.glBeginQuery(0x8914, seen[0])
      one.glDrawArrays(4, 0, 3)
      one.glEndQuery(0x8914)
      self.black(one)
      one.glBeginConditionalRender(seen[0], 0x8E13)
      one.glDrawArrays(4, 0, 3)
      one.glEndConditionalRender()
      self.assertEqual({*self.dots(one)}, {magenta})
      one.glDeleteQueries(1, array.array('I', seen))
      one.glDisableVertexAttribArray(1)
      if one.has('glVertexAttribDivisor'):
        one.glVertexAttribDivisor(1, 2)
        self.assertEqual(one.ask(
            'i', 1, 'glGetVertexAttribiv', 1, 0x88FE), [2])
      one.glVertexAttribIPointer(1, 2, 0x1404, 8, 4)
      self.assertEqual(one.ask(
          'i', 1, 'glGetVertexAttribiv', 1, 0x8624), [8])
      self.assertEqual(one.ask(
          'Q', 1, 'glGetVertexAttribPointerv', 1, 0x8645), [4])
      one.glUseProgram(0)
      one.glBindVertexArray(0)
      one.glBindBufferBase(0x8C8E, 0, 0)
      one.glBindBuffer(0x8892, 0)
      one.glDeleteVertexArrays(1, array.array('I', state))
      one.glDeleteBuffers(3, array.array('I', buffers))
      one.glDeleteProgram(program)

  def test_numbers_of_a_program(self) -> None:
    """Of twice the length, without a sign, in matrices of any shape; and
    what a program says of its blocks and its ways."""
    for one in self.each('glUniform1d', 'glUniformMatrix2x3fv'):
      program = self.link(one, COUNTED)
      one.glUseProgram(program)
      for name in ('glUniform', 'glProgramUniform'):
        if not one.has(name + '1d'):
          continue
        first = (program,) if name == 'glProgramUniform' else ()
        for ending, kind, ask, letter in (
            ('ui', 'I', 'glGetUniformuiv', 'u'),
            ('d', 'd', 'glGetUniformdv', 'd')):
          for count in (1, 2, 3, 4):
            place = one.glGetUniformLocation(
                program, '%s%d' % (letter, count))
            values = [at + 1 for at in range(count)]
            full = '%s%d%s' % (name, count, ending)
            getattr(one, full)(*first, place, *values)
            self.assertEqual(
                one.ask(kind, count, ask, program, place), values, full)
            values.reverse()
            getattr(one, full + 'v')(
                *first, place, 1, array.array(kind, values))
            self.assertEqual(
                one.ask(kind, count, ask, program, place), values, full)
        for across in (2, 3, 4):
          for down in (2, 3, 4):
            values = [at + 1 for at in range(across * down)]
            for kind, letter in (('f', 'm'), ('d', 'd')):
              shape = '%dx%d' % (across, down)
              if across == down and kind == 'f':
                continue
              full = '%sMatrix%s%sv' % (
                  name, across if across == down else shape, kind)
              place = one.glGetUniformLocation(program, letter + shape)
              self.assertGreaterEqual(place, 0, shape)
              getattr(one, full)(
                  *first, place, 1, 0, array.array(kind, values))
              self.assertEqual(one.ask(
                  kind, len(values), 'glGetUniform%sv' % kind, program,
                  place), values, full)
      block = one.glGetUniformBlockIndex(program, 'Block')
      self.assertEqual(block, 0)
      room = bytearray(20)
      self.assertEqual(
          one.glGetActiveUniformBlockName(program, 0, 20, room), 5)
      self.assertEqual(bytes(room[:5]), b'Block')
      one.glUniformBlockBinding(program, 0, 3)
      self.assertEqual(one.ask(
          'i', 1, 'glGetActiveUniformBlockiv', program, 0, 0x8A3F), [3])
      self.assertEqual(one.ask(
          'i', 1, 'glGetActiveUniformBlockiv', program, 0, 0x8A40), [32])
      index = one.ask('I', 1, 'glGetUniformIndices', program, 1, ['beside'])
      self.assertEqual(one.ask(
          'i', 1, 'glGetActiveUniformsiv', program, 1,
          array.array('I', index), 0x8A3B), [16])
      room = bytearray(20)
      self.assertEqual(
          one.glGetActiveUniformName(program, index[0], 20, room), 6)
      self.assertEqual(bytes(room[:6]), b'beside')
      self.assertEqual(one.ask(
          'i', 1, 'glGetProgramStageiv', program, 0x8B31, 0x8DE5), [2])
      way = one.glGetSubroutineIndex(program, 0x8B31, 'half_')
      self.assertEqual(
          one.glGetSubroutineUniformLocation(program, 0x8B31, 'chosen'), 0)
      room = bytearray(20)
      self.assertEqual(one.glGetActiveSubroutineName(
          program, 0x8B31, way, 20, room), 5)
      self.assertEqual(bytes(room[:5]), b'half_')
      room = bytearray(20)
      self.assertEqual(one.glGetActiveSubroutineUniformName(
          program, 0x8B31, 0, 20, room), 6)
      self.assertEqual(one.ask(
          'i', 1, 'glGetActiveSubroutineUniformiv', program, 0x8B31, 0,
          0x8E4A), [2])
      one.glUniformSubroutinesuiv(0x8B31, 1, array.array('I', [way]))
      self.assertEqual(one.ask(
          'I', 1, 'glGetUniformSubroutineuiv', 0x8B31, 0), [way])
      one.glUseProgram(0)
      one.glDeleteProgram(program)

  def test_settings_with_a_place(self) -> None:
    """One for each buffer drawn on, or for each window."""
    for one in self.each('glEnablei', 'glColorMaski'):
      one.glEnablei(0x0BE2, 1)
      self.assertEqual([one.glIsEnabledi(0x0BE2, at) for at in (0, 1)],
                       [0, 1])
      one.glDisablei(0x0BE2, 1)
      self.assertEqual(one.glIsEnabledi(0x0BE2, 1), 0)
      one.glColorMaski(1, 1, 0, 1, 0)
      self.assertEqual(one.ask(
          'B', 4, 'glGetBooleani_v', 0x0C23, 1), [1, 0, 1, 0])
      self.assertEqual(one.ask(
          'i', 4, 'glGetIntegeri_v', 0x0C23, 1), [1, 0, 1, 0])
      one.glColorMaski(1, 1, 1, 1, 1)
      one.glClampColor(0x891C, 0)
      self.assertEqual(one.wholes(0x891C), [0])
    for one in self.each('glBlendFunci', 'glBlendEquationi'):
      one.glBlendFunci(1, 0x0302, 0x0303)
      self.assertEqual([one.ask('i', 1, 'glGetIntegeri_v', pname, 1)[0]
                        for pname in (0x80C9, 0x80C8)], [0x0302, 0x0303])
      one.glBlendFuncSeparatei(1, 1, 0, 0x0302, 0x0303)
      self.assertEqual([one.ask('i', 1, 'glGetIntegeri_v', pname, 1)[0]
                        for pname in (0x80C9, 0x80C8, 0x80CB, 0x80CA)],
                       [1, 0, 0x0302, 0x0303])
      one.glBlendEquationi(1, 0x8007)
      self.assertEqual(
          one.ask('i', 1, 'glGetIntegeri_v', 0x8009, 1), [0x8007])
      one.glBlendEquationSeparatei(1, 0x8007, 0x8008)
      self.assertEqual(
          one.ask('i', 1, 'glGetIntegeri_v', 0x883D, 1), [0x8008])
      one.glPatchParameterfv(0x8E73, array.array('f', [2.0, 3.0]))
      self.assertEqual(one.floats(0x8E73, 2), [2.0, 3.0])
    for one in self.each('glViewportIndexedf', 'glScissorIndexed'):
      one.glViewportIndexedf(1, 1.0, 2.0, 30.0, 40.0)
      self.assertEqual(one.ask(
          'f', 4, 'glGetFloati_v', 0x0BA2, 1), [1.0, 2.0, 30.0, 40.0])
      one.glViewportIndexedfv(1, array.array('f', [5.0, 6.0, 7.0, 8.0]))
      self.assertEqual(one.ask(
          'f', 4, 'glGetFloati_v', 0x0BA2, 1), [5.0, 6.0, 7.0, 8.0])
      one.glViewportArrayv(1, 1, array.array('f', [1.0, 2.0, 3.0, 4.0]))
      self.assertEqual(one.ask(
          'f', 4, 'glGetFloati_v', 0x0BA2, 1), [1.0, 2.0, 3.0, 4.0])
      one.glScissorIndexed(1, 1, 2, 30, 40)
      self.assertEqual(one.ask(
          'i', 4, 'glGetIntegeri_v', 0x0C10, 1), [1, 2, 30, 40])
      one.glScissorIndexedv(1, array.array('i', [5, 6, 7, 8]))
      self.assertEqual(one.ask(
          'i', 4, 'glGetIntegeri_v', 0x0C10, 1), [5, 6, 7, 8])
      one.glScissorArrayv(1, 1, array.array('i', [1, 2, 3, 4]))
      self.assertEqual(one.ask(
          'i', 4, 'glGetIntegeri_v', 0x0C10, 1), [1, 2, 3, 4])
      one.glDepthRangeIndexed(1, .25, .75)
      self.assertEqual(
          one.ask('d', 2, 'glGetDoublei_v', 0x0B70, 1), [.25, .75])
      one.glDepthRangeArrayv(1, 1, array.array('d', [.5, 1.0]))
      self.assertEqual(
          one.ask('d', 2, 'glGetDoublei_v', 0x0B70, 1), [.5, 1.0])

  def test_samplers(self) -> None:
    """How a texture is read, apart from the texture."""
    for one in self.each('glGenSamplers', 'glSamplerParameteri'):
      names = one.ask('I', 1, 'glGenSamplers', 1)
      one.glBindSampler(1, names[0])
      one.glSamplerParameteri(names[0], 0x2801, 0x2600)
      self.assertEqual(one.ask(
          'i', 1, 'glGetSamplerParameteriv', names[0], 0x2801), [0x2600])
      one.glSamplerParameterf(names[0], 0x813A, 2.5)
      self.assertEqual(one.ask(
          'f', 1, 'glGetSamplerParameterfv', names[0], 0x813A), [2.5])
      one.glSamplerParameteriv(names[0], 0x2801, array.array('i', [0x2601]))
      self.assertEqual(one.ask(
          'i', 1, 'glGetSamplerParameteriv', names[0], 0x2801), [0x2601])
      one.glSamplerParameterfv(
          names[0], 0x1004, array.array('f', [.25, .5, .75, 1.0]))
      self.assertNear(one.ask(
          'f', 4, 'glGetSamplerParameterfv', names[0], 0x1004),
          [.25, .5, .75, 1.0], 'border')
      for ending, kind in (('iv', 'i'), ('uiv', 'I')):
        getattr(one, 'glSamplerParameterI' + ending)(
            names[0], 0x1004, array.array(kind, [1, 2, 3, 4]))
        self.assertEqual(one.ask(
            kind, 4, 'glGetSamplerParameterI' + ending, names[0], 0x1004),
            [1, 2, 3, 4])
      one.glBindSampler(1, 0)
      one.glDeleteSamplers(1, array.array('I', names))

  def test_copies(self) -> None:
    """From what is drawn into a texture, and from one frame to another."""
    red = bytes((255, 0, 0, 255))
    for one in self.each('glCopyTexImage2D', 'glBlitFramebuffer'):
      self.frame(one)
      one.glClearColor(1.0, 0.0, 0.0, 1.0)
      one.glClear(0x4000)
      names = one.ask('I', 4, 'glGenTextures', 4)
      one.glPixelStorei(0x0D05, 1)
      one.glBindTexture(0x0DE1, names[0])
      one.glCopyTexImage2D(0x0DE1, 0, 0x8058, 0, 0, 2, 2, 0)
      room = bytearray(16)
      one.glGetTexImage(0x0DE1, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), red * 4)
      one.glTexImage2D(
          0x0DE1, 0, 0x8058, 2, 2, 0, 0x1908, 0x1401, bytes(16))
      one.glCopyTexSubImage2D(0x0DE1, 0, 1, 1, 0, 0, 1, 1)
      one.glGetTexImage(0x0DE1, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), bytes(12) + red)
      one.glGenerateMipmap(0x0DE1)
      self.assertEqual(one.ask(
          'i', 1, 'glGetTexLevelParameteriv', 0x0DE1, 1, 0x1000), [1])
      one.glBindTexture(0x0DE0, names[1])
      one.glCopyTexImage1D(0x0DE0, 0, 0x8058, 0, 0, 4, 0)
      one.glGetTexImage(0x0DE0, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), red * 4)
      one.glTexImage1D(0x0DE0, 0, 0x8058, 4, 0, 0x1908, 0x1401, bytes(16))
      one.glCopyTexSubImage1D(0x0DE0, 0, 3, 0, 0, 1)
      one.glGetTexImage(0x0DE0, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), bytes(12) + red)
      one.glBindTexture(0x806F, names[2])
      one.glTexImage3D(
          0x806F, 0, 0x8058, 1, 2, 2, 0, 0x1908, 0x1401, bytes(16))
      one.glCopyTexSubImage3D(0x806F, 0, 0, 1, 1, 0, 0, 1, 1)
      one.glGetTexImage(0x806F, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), bytes(12) + red)
      for ending, kind in (('iv', 'i'), ('uiv', 'I')):
        getattr(one, 'glTexParameterI' + ending)(
            0x0DE1, 0x1004, array.array(kind, [1, 2, 3, 4]))
        self.assertEqual(one.ask(
            kind, 4, 'glGetTexParameterI' + ending, 0x0DE1, 0x1004),
            [1, 2, 3, 4])
      other = one.ask('I', 1, 'glGenFramebuffers', 1)
      one.glBindTexture(0x0DE1, names[3])
      one.glTexImage2D(
          0x0DE1, 0, 0x8058, 4, 4, 0, 0x1908, 0x1401, bytes(64))
      one.glBindFramebuffer(0x8CA9, other[0])
      one.glFramebufferTexture2D(0x8CA9, 0x8CE0, 0x0DE1, names[3], 0)
      one.glBlitFramebuffer(0, 0, 4, 4, 0, 0, 2, 2, 0x4000, 0x2600)
      one.glBindFramebuffer(0x8CA8, other[0])
      self.assertEqual(sum(each == red for each in self.dots(one)), 4)
      one.glFramebufferTexture1D(0x8CA9, 0x8CE0, 0x0DE0, names[1], 0)
      one.glFramebufferTexture3D(0x8CA9, 0x8CE0, 0x806F, names[2], 0, 1)
      one.glFramebufferTextureLayer(0x8CA9, 0x8CE0, names[2], 0, 1)
      self.assertEqual(one.ask(
          'i', 1, 'glGetFramebufferAttachmentParameteriv', 0x8CA9, 0x8CE0,
          0x8CD1), [names[2]])
      one.glClearBufferiv(0x1800, 1, array.array('i', [1, 2, 3, 4]))
      one.glClearBufferuiv(0x1800, 1, array.array('I', [1, 2, 3, 4]))
      one.glClearBufferfi(0x84F9, 0, .5, 1)
      one.glDrawBuffers(1, array.array('I', [0x8CE0]))
      self.assertEqual(one.wholes(0x8825), [0x8CE0])
      one.glReadBuffer(0x8CE0)
      self.assertEqual(one.wholes(0x0C02), [0x8CE0])
      one.glDrawBuffer(0)
      self.assertEqual(one.wholes(0x0C01), [0])
      one.glBindFramebuffer(0x8D40, 0)
      one.glDeleteFramebuffers(1, array.array('I', other))
      one.glDeleteTextures(4, array.array('I', names))

  def test_textures_pressed_together(self) -> None:
    """Dots that are kept in less memory, 16 of them in 8 bytes."""
    block, other = bytes(range(8)), bytes(range(8, 16))
    for one in self.each('glCompressedTexImage2D', 'glTexParameterIiv'):
      names = one.ask('I', 2, 'glGenTextures', 2)
      one.glPixelStorei(0x0CF5, 1)
      one.glBindTexture(0x0DE1, names[0])
      one.glCompressedTexImage2D(0x0DE1, 0, 0x8DBB, 4, 4, 0, 8, block)
      room = bytearray(8)
      one.glGetCompressedTexImage(0x0DE1, 0, room)
      self.assertEqual(bytes(room), block)
      one.glCompressedTexSubImage2D(
          0x0DE1, 0, 0, 0, 4, 4, 0x8DBB, 8, other)
      one.glGetCompressedTexImage(0x0DE1, 0, room)
      self.assertEqual(bytes(room), other)
      with self.assertRaises(ValueError):
        one.glCompressedTexImage2D(0x0DE1, 0, 0x8DBB, 4, 4, 0, 8, b'short')
      one.glBindTexture(0x8C1A, names[1])
      one.glCompressedTexImage3D(
          0x8C1A, 0, 0x8DBB, 4, 4, 2, 0, 16, block + other)
      one.glCompressedTexSubImage3D(
          0x8C1A, 0, 0, 0, 1, 4, 4, 1, 0x8DBB, 8, block)
      room = bytearray(16)
      one.glGetCompressedTexImage(0x8C1A, 0, room)
      self.assertEqual(bytes(room), block * 2)
      one.glDeleteTextures(2, array.array('I', names))

  def test_memory_lent(self) -> None:
    """A part of a buffer, written in place."""
    for one in self.each('glMapBufferRange', 'glCopyBufferSubData'):
      names = one.ask('I', 1, 'glGenBuffers', 1)
      one.glBindBuffer(0x8892, names[0])
      one.glBufferData(0x8892, 8, b'abcdefgh', 0x88E8)
      where = one.glMapBufferRange(0x8892, 2, 4, 0x0002 | 0x0010)
      self.assertEqual(one.ask(
          'Q', 1, 'glGetBufferPointerv', 0x8892, 0x88BD), [where])
      ctypes.memmove(where, b'WXYZ', 4)
      one.glFlushMappedBufferRange(0x8892, 0, 4)
      self.assertEqual(one.glUnmapBuffer(0x8892), 1)
      room = bytearray(8)
      one.glGetBufferSubData(0x8892, 0, 8, room)
      self.assertEqual(bytes(room), b'abWXYZgh')
      if one.has('glGetBufferParameteri64v'):
        self.assertEqual(one.ask(
            'q', 1, 'glGetBufferParameteri64v', 0x8892, 0x8764), [8])
        self.assertGreater(one.ask('q', 1, 'glGetInteger64v', 0x8A30)[0], 0)
      one.glBindBufferRange(0x8A11, 2, names[0], 0, 8)
      self.assertEqual(one.ask(
          'i', 1, 'glGetIntegeri_v', 0x8A28, 2), names)
      if one.has('glGetInteger64i_v'):
        self.assertEqual(one.ask(
            'q', 1, 'glGetInteger64i_v', 0x8A2A, 2), [8])
      one.glBindBufferBase(0x8A11, 2, 0)
      if one.has('glTexBuffer'):
        texture = one.ask('I', 1, 'glGenTextures', 1)
        one.glBindTexture(0x8C2A, texture[0])
        one.glTexBuffer(0x8C2A, 0x8058, names[0])
        self.assertEqual(one.ask(
            'i', 1, 'glGetTexLevelParameteriv', 0x8C2A, 0, 0x1000), [2])
        one.glDeleteTextures(1, array.array('I', texture))
      one.glDeleteBuffers(1, array.array('I', names))

  def test_packed(self) -> None:
    """Four numbers in one, ten bits for each of three."""
    whole = 1 | 2 << 10 | 3 << 20 | 1 << 30
    for one in self.each('glVertexAttribP4ui', 'glGetVertexAttribfv'):
      for count in (1, 2, 3, 4):
        for form in ('', 'v'):
          full = 'glVertexAttribP%dui%s' % (count, form)
          getattr(one, full)(2, 0x8368, 0, array.array('I', [whole])
                             if form else whole)
          self.assertEqual(one.ask(
              'f', 4, 'glGetVertexAttribfv', 2, 0x8626)[:count],
              [1.0, 2.0, 3.0, 1.0][:count], full)
    for one in self.each('glTexCoordP4ui'):
      for name, pname, counts in (
          ('glTexCoordP', 0x0B03, (1, 2, 3, 4)),
          ('glColorP', 0x0B00, (3, 4)),
          ('glNormalP', 0x0B02, (3,)), ('glSecondaryColorP', 0x8459, (3,)),
          ('glMultiTexCoordP', 0x0B03, (1, 2, 3, 4))):
        first = (0x84C0,) if name == 'glMultiTexCoordP' else ()
        for count in counts:
          for form in ('', 'v'):
            full = '%s%dui%s' % (name, count, form)
            getattr(one, full)(*first, 0x8368, array.array('I', [whole])
                               if form else whole)
            given = one.floats(pname, count)
            if name.endswith('CoordP'):
              self.assertEqual(given, [1.0, 2.0, 3.0, 1.0][:count], full)
            else:
              self.assertNear(given[:3], [
                  1 / 1023, 2 / 1023, 3 / 1023], full)

  def test_times(self) -> None:
    """A clock of the work done, in a number of twice the length."""
    for one in self.each('glQueryCounter', 'glGetQueryObjecti64v'):
      names = one.ask('I', 1, 'glGenQueries', 1)
      one.glQueryCounter(names[0], 0x8E28)
      one.glFinish()
      first = one.ask('q', 1, 'glGetQueryObjecti64v', names[0], 0x8866)
      self.assertGreater(first[0], 0)
      self.assertEqual(one.ask(
          'Q', 1, 'glGetQueryObjectui64v', names[0], 0x8866), first)
      one.glDeleteQueries(1, array.array('I', names))
    for one in self.each('glGetSynciv', 'glFenceSync'):
      mark = one.glFenceSync(0x9117, 0)
      room = array.array('i', [0])
      self.assertEqual(one.glGetSynciv(mark, 0x9112, 1, room), 1)
      self.assertEqual([*room], [0x9116])
      one.glDeleteSync(mark)

  def test_directly(self) -> None:
    """Version 4.5 works on an object by its name, bound or not."""
    for one in self.each('glCreateBuffers', 'glNamedBufferData'):
      names = one.ask('I', 2, 'glCreateBuffers', 2)
      one.glNamedBufferData(names[0], 8, b'abcdefgh', 0x88E4)
      one.glNamedBufferSubData(names[0], 1, 2, b'XY')
      room = bytearray(8)
      one.glGetNamedBufferSubData(names[0], 0, 8, room)
      self.assertEqual(bytes(room), b'aXYdefgh')
      one.glNamedBufferStorage(names[1], 4, b'1234', 0x0100)
      self.assertEqual(one.ask(
          'i', 1, 'glGetNamedBufferParameteriv', names[1], 0x8764), [4])
      self.assertEqual(one.ask(
          'q', 1, 'glGetNamedBufferParameteri64v', names[1], 0x8764), [4])
      one.glCopyNamedBufferSubData(names[1], names[0], 0, 4, 4)
      one.glGetNamedBufferSubData(names[0], 0, 8, room)
      self.assertEqual(bytes(room), b'aXYd1234')
      where = one.glMapNamedBuffer(names[0], 0x88B8)
      self.assertEqual(ctypes.string_at(where, 3), b'aXY')
      self.assertEqual(one.glUnmapNamedBuffer(names[0]), 1)
      one.glDeleteBuffers(2, array.array('I', names))
      texture = one.ask('I', 1, 'glCreateTextures', 0x0DE1, 1)
      one.glPixelStorei(0x0CF5, 1)
      one.glPixelStorei(0x0D05, 1)
      one.glTextureStorage2D(texture[0], 1, 0x8058, 2, 2)
      one.glTextureSubImage2D(
          texture[0], 0, 0, 0, 2, 2, 0x1908, 0x1401, bytes(range(16)))
      room = bytearray(16)
      one.glGetTextureImage(texture[0], 0, 0x1908, 0x1401, 16, room)
      self.assertEqual(bytes(room), bytes(range(16)))
      one.glTextureParameteri(texture[0], 0x2801, 0x2600)
      self.assertEqual(one.ask(
          'i', 1, 'glGetTextureParameteriv', texture[0], 0x2801), [0x2600])
      one.glTextureParameterf(texture[0], 0x813A, 1.5)
      self.assertEqual(one.ask(
          'f', 1, 'glGetTextureParameterfv', texture[0], 0x813A), [1.5])
      self.assertEqual(one.ask(
          'i', 1, 'glGetTextureLevelParameteriv', texture[0], 0, 0x1000),
          [2])
      one.glBindTextureUnit(3, texture[0])
      frame = one.ask('I', 1, 'glCreateFramebuffers', 1)
      one.glNamedFramebufferTexture(frame[0], 0x8CE0, texture[0], 0)
      self.assertEqual(
          one.glCheckNamedFramebufferStatus(frame[0], 0x8D40), 0x8CD5)
      one.glClearNamedFramebufferfv(
          frame[0], 0x1800, 0, array.array('f', [1.0, 0.0, 0.0, 1.0]))
      one.glGetTextureImage(texture[0], 0, 0x1908, 0x1401, 16, room)
      self.assertEqual(bytes(room), bytes((255, 0, 0, 255)) * 4)
      one.glDeleteFramebuffers(1, array.array('I', frame))
      one.glDeleteTextures(1, array.array('I', texture))
      state = one.ask('I', 1, 'glCreateVertexArrays', 1)
      one.glEnableVertexArrayAttrib(state[0], 1)
      one.glVertexArrayAttribFormat(state[0], 1, 3, 0x1406, 0, 8)
      one.glVertexArrayAttribBinding(state[0], 1, 2)
      one.glVertexArrayBindingDivisor(state[0], 2, 5)
      for pname, wanted in ((0x8622, 1), (0x8623, 3), (0x82D5, 8)):
        self.assertEqual(one.ask(
            'i', 1, 'glGetVertexArrayIndexediv', state[0], 1, pname),
            [wanted])
      one.glDeleteVertexArrays(1, array.array('I', state))

  def test_words_for_things(self) -> None:
    """An object is given a word, and says it; a word goes into the book of
    what happened."""
    for one in self.each('glObjectLabel', 'glDebugMessageInsert'):
      names = one.ask('I', 1, 'glGenBuffers', 1)
      one.glBindBuffer(0x8892, names[0])
      one.glObjectLabel(0x82E0, names[0], 3, b'hay')
      room = bytearray(10)
      self.assertEqual(one.glGetObjectLabel(0x82E0, names[0], 10, room), 3)
      self.assertEqual(bytes(room[:3]), b'hay')
      one.glPushDebugGroup(0x824A, 7, 3, b'one')
      one.glPopDebugGroup()
      one.glBindBuffer(0x8892, 0)
      one.glDeleteBuffers(1, array.array('I', names))
