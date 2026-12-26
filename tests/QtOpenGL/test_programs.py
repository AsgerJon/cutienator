"""
TestPrograms runs shaders by each class Qt has for a version of OpenGL: their
numbers, pipelines of programs that stand apart, what is caught of a drawing,
and work that draws nothing. By hand, as the answers are those of OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import re
from typing import Any, List, Tuple

from cutienator import QtOpenGL
from cutienator.QtGui import QSurfaceFormat
from cutienator.QtOpenGL import QOpenGLVersionFunctionsFactory
from cutienator.QtOpenGL import QOpenGLVersionProfile

from tests.open_gl import OpenGLTest, Version

SHAPES = ('2x2', '3x3', '4x4', '2x3', '3x2', '2x4', '4x2', '3x4', '4x3')
NUMBERS = """#version 140
uniform float f1; uniform vec2 f2; uniform vec3 f3; uniform vec4 f4;
uniform int i1; uniform ivec2 i2; uniform ivec3 i3; uniform ivec4 i4;
uniform uint ui1; uniform uvec2 ui2; uniform uvec3 ui3; uniform uvec4 ui4;
%s
layout(std140) uniform Block { vec4 inside; vec4 beside; };
in vec4 place;
void main() {
  gl_Position = place + vec4(f1 + f2.x + f3.y + f4.z
      + float(i1 + i2.x + i3.y + i4.z) + float(ui1 + ui2.x + ui3.y + ui4.z)
      + %s) + inside + beside;
}
""" % (' '.join('uniform mat%s m%s;' % (each, each) for each in SHAPES),
       ' + '.join('m%s[0].x' % each for each in SHAPES))
FEEDING = """#version 150
in vec4 place; out vec4 told;
void main() { told = place * 2.0; gl_Position = place; }
"""
MAGENTA = """#version 150
out vec4 colour;
void main() { colour = vec4(1.0, 0.0, 1.0, 1.0); }
"""
TWO_COLOURS = """#version 150
out vec4 colour; out vec4 other;
void main() { colour = vec4(1.0); other = vec4(0.5); }
"""
APART = """#version 410 core
out gl_PerVertex { vec4 gl_Position; };
uniform float f1;
void main() { gl_Position = vec4(f1); }
"""
APART_COLOUR = """#version 410 core
out vec4 colour;
void main() { colour = vec4(1.0); }
"""
WORKING = """#version 430
layout(local_size_x = 1) in;
layout(std430, binding = 0) buffer Store { uint told[4]; };
layout(rgba8, binding = 1) uniform writeonly image2D sheet;
layout(binding = 2, offset = 0) uniform atomic_uint turns;
uniform uint more;
void main() {
  told[gl_WorkGroupID.x] = gl_WorkGroupID.x + more;
  imageStore(sheet, ivec2(0, 0), vec4(1.0, 0.0, 0.0, 1.0));
  atomicCounterIncrement(turns);
}
"""
#  Three corners that hold the whole window between them.
CORNERS = [-1.0, -1.0, 0.0, 1.0, 3.0, -1.0, 0.0, 1.0, -1.0, 3.0, 0.0, 1.0]


class TestPrograms(OpenGLTest):
  """The functions for shaders, of every version."""

  @staticmethod
  def isFrom(one: Version, *wanted: int) -> bool:
    """Says whether the context is of a version, or of a newer one."""
    return one.wholes(0x821B) + one.wholes(0x821C) >= [*wanted]

  def fed(self, one: Version, *texts: str) -> Tuple[int, List[int]]:
    """Gives a program with 'place' at 1 that three corners go into, and the
    names of what is to be let go after it."""

    def before(program: int) -> None:
      """Says what is caught, and where 'place' is."""
      one.glBindAttribLocation(program, 1, 'place')
      if 'told' in texts[0]:
        one.glTransformFeedbackVaryings(program, 1, ['told'], 0x8C8C)

    program = self.link(one, *texts, before=before)
    state = one.ask('I', 1, 'glGenVertexArrays', 1)
    one.glBindVertexArray(state[0])
    buffers = one.ask('I', 2, 'glGenBuffers', 2)
    one.glBindBuffer(0x8892, buffers[0])
    one.glBufferData(0x8892, 48, array.array('f', CORNERS), 0x88E4)
    one.glVertexAttribPointer(1, 4, 0x1406, 0, 0, None)
    one.glEnableVertexAttribArray(1)
    one.glUseProgram(program)
    return program, [state[0], *buffers]

  def end(self, one: Version, program: int, names: List[int]) -> None:
    """Lets all of that go."""
    one.glUseProgram(0)
    one.glBindVertexArray(0)
    one.glBindBuffer(0x8892, 0)
    one.glDeleteVertexArrays(1, array.array('I', names[:1]))
    one.glDeleteBuffers(2, array.array('I', names[1:]))
    one.glDeleteProgram(program)

  def test_every_number(self) -> None:
    """Each kind there is, by itself and in a row, and matrices of every
    shape; for the program that is used, and for one by its name."""
    for one in self.each('glUniform1f', 'glUniform4iv'):
      if not self.isFrom(one, 3, 1):
        continue
      program = self.link(one, NUMBERS)
      one.glUseProgram(program)
      for name in ('glUniform', 'glProgramUniform'):
        first = (program,) if name == 'glProgramUniform' else ()
        for ending, kind, ask in (('f', 'f', 'glGetUniformfv'),
                                  ('i', 'i', 'glGetUniformiv'),
                                  ('ui', 'I', 'glGetUniformuiv')):
          for count in (1, 2, 3, 4):
            full = '%s%d%s' % (name, count, ending)
            if not one.has(full):
              continue
            place = one.glGetUniformLocation(
                program, '%s%d' % (ending, count))
            self.assertGreaterEqual(place, 0, full)
            values = [at + 2 for at in range(count)]
            getattr(one, full)(*first, place, *values)
            self.assertEqual(
                one.ask(kind, count, ask, program, place), values, full)
            values.reverse()
            getattr(one, full + 'v')(
                *first, place, 1, array.array(kind, [
                    each + 5 for each in values]))
            self.assertEqual(one.ask(kind, count, ask, program, place),
                             [each + 5 for each in values], full + 'v')
        for shape in SHAPES:
          full = '%sMatrix%sfv' % (
              name, shape[0] if shape[0] == shape[2] else shape)
          if not one.has(full):
            continue
          across, down = int(shape[0]), int(shape[2])
          values = [at + .5 for at in range(across * down)]
          place = one.glGetUniformLocation(program, 'm' + shape)
          getattr(one, full)(*first, place, 1, 0, array.array('f', values))
          self.assertEqual(one.ask(
              'f', len(values), 'glGetUniformfv', program, place), values,
                           full)
          #  Handed over by its rows.
          getattr(one, full)(*first, place, 1, 1, array.array('f', values))
          self.assertEqual(one.ask(
              'f', len(values), 'glGetUniformfv', program, place), [
                  values[across * row + at] for at in range(across)
                  for row in range(down)], full)
      one.glUseProgram(0)
      one.glDeleteProgram(program)

  def test_a_program_asked(self) -> None:
    """What its shaders were, what it has, and one that is taken away."""
    for one in self.each('glCreateShader', 'glGetShaderSource'):
      if not self.isFrom(one, 3, 1):
        continue
      program = self.link(one, NUMBERS)
      self.assertEqual(one.glIsProgram(program), 1)
      count = one.ask('i', 1, 'glGetProgramiv', program, 0x8B86)[0]
      seen = {}
      for at in range(count):
        room = bytearray(40)
        length, size, kind = one.glGetActiveUniform(program, at, 40, room)
        seen[bytes(room[:length]).decode()] = size, kind
      self.assertEqual(seen['f3'], (1, 0x8B51))
      self.assertEqual(seen['i4'], (1, 0x8B55))
      self.assertEqual(seen['m3x3'], (1, 0x8B5B))
      self.assertEqual(one.glGetAttribLocation(program, 'nothing'), -1)
      self.assertGreaterEqual(one.glGetAttribLocation(program, 'place'), 0)
      self.assertEqual(one.glGetUniformLocation(program, 'nothing'), -1)
      one.glValidateProgram(program)
      self.assertIn(
          one.ask('i', 1, 'glGetProgramiv', program, 0x8B83)[0], (0, 1))
      shader = one.ask('I', 1, 'glGetAttachedShaders', program, 1)[0]
      self.assertEqual(one.glIsShader(shader), 1)
      self.assertEqual(one.glIsShader(program), 0)
      room = bytearray(3000)
      count = one.glGetShaderSource(shader, 3000, room)
      self.assertEqual(bytes(room[:count]).decode(), NUMBERS)
      one.glDeleteShader(shader)
      #  It is there as long as the program has it.
      self.assertEqual(one.ask('i', 1, 'glGetShaderiv', shader, 0x8B80), [1])
      one.glDetachShader(program, shader)
      self.assertEqual(one.glIsShader(shader), 0)
      self.assertEqual(
          one.ask('i', 1, 'glGetProgramiv', program, 0x8B85), [0])
      one.glDeleteProgram(program)
      self.assertEqual(one.glIsProgram(program), 0)

  def test_blocks(self) -> None:
    """Numbers that lie in memory together, asked for by their place."""
    for one in self.each('glGetUniformBlockIndex', 'glGetUniformIndices'):
      program = self.link(one, NUMBERS)
      block = one.glGetUniformBlockIndex(program, 'Block')
      self.assertEqual(block, 0)
      room = bytearray(20)
      self.assertEqual(
          one.glGetActiveUniformBlockName(program, block, 20, room), 5)
      self.assertEqual(bytes(room[:6]), b'Block\0')
      one.glUniformBlockBinding(program, block, 3)
      self.assertEqual([one.ask(
          'i', 1, 'glGetActiveUniformBlockiv', program, block, pname)[0]
                        for pname in (0x8A3F, 0x8A40, 0x8A42)], [3, 32, 2])
      index = one.ask(
          'I', 2, 'glGetUniformIndices', program, 2, ['inside', 'beside'])
      self.assertEqual(one.ask(
          'i', 2, 'glGetActiveUniformsiv', program, 2,
          array.array('I', index), 0x8A3B), [0, 16])
      if one.has('glGetActiveUniformName'):
        room = bytearray(20)
        self.assertEqual(
            one.glGetActiveUniformName(program, index[1], 20, room), 6)
        self.assertEqual(bytes(room[:7]), b'beside\0')
      one.glDeleteProgram(program)

  def test_two_colours(self) -> None:
    """Two that go to the same place, one to be mixed with the other."""
    for one in self.each('glBindFragDataLocationIndexed'):

      def before(program: int) -> None:
        """Says where they go."""
        one.glBindFragDataLocationIndexed(program, 0, 0, 'colour')
        one.glBindFragDataLocationIndexed(program, 0, 1, 'other')

      program = self.link(one, FEEDING, TWO_COLOURS, before=before)
      self.assertEqual([one.glGetFragDataIndex(program, name) for name in (
          'colour', 'other', 'nothing')], [0, 1, -1])
      one.glDeleteProgram(program)

  def test_caught_and_drawn(self) -> None:
    """What a drawing makes is caught, with a rest in between, and drawn
    again without a word of how much it is."""
    for one in self.each('glPauseTransformFeedback'):
      self.frame(one)
      program, names = self.fed(one, FEEDING, MAGENTA)
      caught = one.ask('I', 1, 'glGenTransformFeedbacks', 1)
      one.glBindTransformFeedback(0x8E22, caught[0])
      one.glBindBuffer(0x8C8E, names[2])
      one.glBufferData(0x8C8E, 96, None, 0x88E8)
      one.glBindBufferBase(0x8C8E, 0, names[2])
      counts = one.ask('I', 1, 'glGenQueries', 1)
      if one.has('glBeginQueryIndexed'):
        one.glBeginQueryIndexed(0x8C88, 0, counts[0])
        self.assertEqual(one.ask(
            'i', 1, 'glGetQueryIndexediv', 0x8C88, 0, 0x8865), counts)
      one.glBeginTransformFeedback(4)
      one.glDrawArrays(4, 0, 3)
      one.glPauseTransformFeedback()
      self.assertEqual(one.wholes(0x8E23), [1])
      one.glDrawArrays(4, 0, 3)
      one.glResumeTransformFeedback()
      self.assertEqual(one.wholes(0x8E23), [0])
      one.glEndTransformFeedback()
      if one.has('glEndQueryIndexed'):
        one.glEndQueryIndexed(0x8C88, 0)
        #  Not of the one drawn in the rest.
        self.assertEqual(one.ask(
            'i', 1, 'glGetQueryObjectiv', counts[0], 0x8866), [1])
      given = array.array('f', [0.0] * 12)
      one.glGetBufferSubData(0x8C8E, 0, 48, given)
      self.assertEqual([*given], [2 * each for each in CORNERS])
      for name, args in (
          ('glDrawTransformFeedback', (4, caught[0])),
          ('glDrawTransformFeedbackStream', (4, caught[0], 0)),
          ('glDrawTransformFeedbackInstanced', (4, caught[0], 2)),
          ('glDrawTransformFeedbackStreamInstanced',
           (4, caught[0], 0, 2))):
        if one.has(name):
          self.black(one)
          getattr(one, name)(*args)
          self.assertEqual(
              {*self.dots(one)}, {bytes((255, 0, 255, 255))}, name)
      one.glBindBufferBase(0x8C8E, 0, 0)
      one.glBindTransformFeedback(0x8E22, 0)
      one.glDeleteTransformFeedbacks(1, array.array('I', caught))
      one.glDeleteQueries(1, array.array('I', counts))
      self.end(one, program, names)

  def test_several_at_once(self) -> None:
    """Drawings made by one call, their orders in rows or in memory."""
    for one in self.each('glMultiDrawElements'):
      if not self.isFrom(one, 3, 2) or not one.helper:
        continue
      self.frame(one)
      program, names = self.fed(one, FEEDING, MAGENTA)
      one.glBindBuffer(0x8893, names[2])
      one.glBufferData(0x8893, 24, array.array(
          'I', [0, 1, 2, 0, 1, 2]), 0x88E4)
      counts = array.array('i', [3, 3])
      places = array.array('Q', [0, 12])
      calls = [('glMultiDrawElements', (4, counts, 0x1405, places, 2)),
               ('glMultiDrawElementsBaseVertex', (
                   4, counts, 0x1405, places, 2, array.array('i', [0, 0])))]
      orders = one.ask('I', 1, 'glGenBuffers', 1)
      if one.has('glMultiDrawArraysIndirect'):
        one.glBindBuffer(0x8F3F, orders[0])
        one.glBufferData(0x8F3F, 40, array.array(
            'I', [3, 1, 0, 0, 0, 3, 1, 0, 0, 0]), 0x88E4)
        calls.extend((
            ('glMultiDrawArraysIndirect', (4, None, 2, 20)),
            ('glMultiDrawElementsIndirect', (4, 0x1405, None, 2, 20))))
      for name, args in calls:
        if one.has(name):
          self.black(one)
          getattr(one, name)(*args)
          self.assertEqual(
              {*self.dots(one)}, {bytes((255, 0, 255, 255))}, name)
      if self.isFrom(one, 4, 0):
        one.glBindBuffer(0x8F3F, 0)
      one.glDeleteBuffers(1, array.array('I', orders))
      self.end(one, program, names)

  def test_programs_apart(self) -> None:
    """One for the places and one for the colours, each linked by itself."""
    for one in self.each('glCreateShaderProgramv', 'glUseProgramStages'):
      programs = [
          one.glCreateShaderProgramv(kind, 1, [text])
          for kind, text in ((0x8B31, APART), (0x8B30, APART_COLOUR))]
      for each in programs:
        self.assertEqual(
            one.ask('i', 1, 'glGetProgramiv', each, 0x8B82), [1])
        self.assertEqual(
            one.ask('i', 1, 'glGetProgramiv', each, 0x8258), [1])
      line = one.ask('I', 1, 'glGenProgramPipelines', 1)
      one.glBindProgramPipeline(line[0])
      one.glUseProgramStages(line[0], 1, programs[0])
      one.glUseProgramStages(line[0], 2, programs[1])
      one.glActiveShaderProgram(line[0], programs[0])
      self.assertEqual([one.ask(
          'i', 1, 'glGetProgramPipelineiv', line[0], pname)[0]
                        for pname in (0x8B31, 0x8B30, 0x8259)],
                       [*programs, programs[0]])
      place = one.glGetUniformLocation(programs[0], 'f1')
      one.glUniform1f(place, .5)
      self.assertEqual(one.ask(
          'f', 1, 'glGetUniformfv', programs[0], place), [.5])
      one.glValidateProgramPipeline(line[0])
      count = one.ask('i', 1, 'glGetProgramPipelineiv', line[0], 0x8B84)[0]
      self.assertEqual(one.glGetProgramPipelineInfoLog(
          line[0], 2000, bytearray(2000)), max(count - 1, 0))
      one.glBindProgramPipeline(0)
      one.glDeleteProgramPipelines(1, array.array('I', line))
      for each in programs:
        one.glDeleteProgram(each)

  def test_program_kept(self) -> None:
    """A program that is linked is written into memory, and one is made of
    that again."""
    for one in self.each('glGetProgramBinary', 'glProgramParameteri'):

      def before(each: int) -> None:
        """Asks for one that can be kept, and that stands by itself."""
        one.glProgramParameteri(each, 0x8257, 1)
        one.glProgramParameteri(each, 0x8258, 1)

      program = self.link(one, APART, before=before)
      self.assertEqual([one.ask(
          'i', 1, 'glGetProgramiv', program, pname)[0]
                        for pname in (0x8257, 0x8258)], [1, 1])
      if not one.wholes(0x87FE)[0]:
        #  The driver knows no way to write one.
        one.glDeleteProgram(program)
        continue
      size = one.ask('i', 1, 'glGetProgramiv', program, 0x8741)[0]
      self.assertGreater(size, 0)
      room = bytearray(size)
      length, kind = one.glGetProgramBinary(program, size, room)
      self.assertEqual(length, size)
      other = one.glCreateProgram()
      one.glProgramBinary(other, kind, room, size)
      self.assertEqual(
          one.ask('i', 1, 'glGetProgramiv', other, 0x8B82), [1])
      self.assertGreaterEqual(one.glGetUniformLocation(other, 'f1'), 0)
      one.glDeleteProgram(program)
      one.glDeleteProgram(other)

  def test_compiler(self) -> None:
    """How fine its numbers are, and a shader in no language there is."""
    for one in self.each('glGetShaderPrecisionFormat'):
      ends = array.array('i', [0, 0])
      self.assertGreaterEqual(
          one.glGetShaderPrecisionFormat(0x8B31, 0x8DF2, ends), 23)
      self.assertGreaterEqual(min(ends), 127)
      shader = one.glCreateShader(0x8B31)
      one.glShaderBinary(1, array.array('I', [shader]), 0x1234, b'none', 4)
      self.assertEqual(one.glGetError(), 0x0500)
      one.glDeleteShader(shader)
      one.glReleaseShaderCompiler()

  def test_work(self) -> None:
    """A program that draws nothing: it writes into memory, on a picture,
    and counts."""
    for one in self.each('glDispatchCompute', 'glBindImageTexture'):
      program = self.link(one, WORKING, kinds=(0x91B9,))
      one.glUseProgram(program)
      one.glUniform1ui(one.glGetUniformLocation(program, 'more'), 5)
      names = one.ask('I', 3, 'glGenBuffers', 3)
      for target, at, name, size in (
          (0x90D2, 0, names[0], 16), (0x92C0, 2, names[1], 4)):
        one.glBindBuffer(target, name)
        one.glBufferData(target, size, bytes(size), 0x88E8)
        one.glBindBufferBase(target, at, name)
      sheet = one.ask('I', 1, 'glGenTextures', 1)
      one.glBindTexture(0x0DE1, sheet[0])
      one.glTexStorage2D(0x0DE1, 1, 0x8058, 2, 2)
      one.glBindImageTexture(1, sheet[0], 0, 0, 0, 0x88B9, 0x8058)
      self.assertEqual(
          one.ask('i', 1, 'glGetIntegeri_v', 0x8F3A, 1), sheet)
      one.glDispatchCompute(4, 1, 1)
      one.glMemoryBarrier(0x0200 | 0x0100 | 0x1000)
      told = array.array('I', [0] * 4)
      one.glGetBufferSubData(0x90D2, 0, 16, told)
      self.assertEqual([*told], [5, 6, 7, 8])
      one.glBindBuffer(0x90EE, names[2])
      one.glBufferData(0x90EE, 12, array.array('I', [3, 1, 1]), 0x88E4)
      one.glDispatchComputeIndirect(0)
      one.glMemoryBarrier(0x0200 | 0x0100 | 0x1000)
      if one.has('glMemoryBarrierByRegion'):
        one.glMemoryBarrierByRegion(0x2000)
      count = array.array('I', [0])
      one.glGetBufferSubData(0x92C0, 0, 4, count)
      self.assertEqual([*count], [7])
      room = bytearray(16)
      one.glGetTexImage(0x0DE1, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room[:4]), bytes((255, 0, 0, 255)))
      if one.has('glGetActiveAtomicCounterBufferiv'):
        self.assertEqual([one.ask(
            'i', 1, 'glGetActiveAtomicCounterBufferiv', program, 0, pname)[0]
                          for pname in (0x92C1, 0x92C4, 0x92C5)], [2, 4, 1])
      one.glUseProgram(0)
      one.glBindBuffer(0x90EE, 0)
      for target, at in ((0x90D2, 0), (0x92C0, 2)):
        one.glBindBufferBase(target, at, 0)
      one.glDeleteBuffers(3, array.array('I', names))
      one.glDeleteTextures(1, array.array('I', sheet))
      one.glDeleteProgram(program)

  def test_resources(self) -> None:
    """All a program has is asked for by one row of functions."""
    for one in self.each('glGetProgramResourceIndex'):
      program = self.link(one, WORKING, kinds=(0x91B9,))
      count = one.ask(
          'i', 1, 'glGetProgramInterfaceiv', program, 0x92E1, 0x92F5)[0]
      self.assertEqual(count, 3)
      index = one.glGetProgramResourceIndex(program, 0x92E1, 'more')
      self.assertLess(index, count)
      room = bytearray(20)
      self.assertEqual(one.glGetProgramResourceName(
          program, 0x92E1, index, 20, room), 4)
      self.assertEqual(bytes(room[:5]), b'more\0')
      self.assertEqual(
          one.glGetProgramResourceLocation(program, 0x92E1, 'more'),
          one.glGetUniformLocation(program, 'more'))
      given = array.array('i', [0, 0])
      self.assertEqual(one.glGetProgramResourceiv(
          program, 0x92E1, index, 2, array.array('I', [0x92FA, 0x92FB]), 2,
          given), 2)
      self.assertEqual([*given], [0x1405, 1])
      if one.has('glShaderStorageBlockBinding'):
        store = one.glGetProgramResourceIndex(program, 0x92E6, 'Store')
        one.glShaderStorageBlockBinding(program, store, 3)
        self.assertEqual(one.glGetProgramResourceiv(
            program, 0x92E6, store, 1, array.array('I', [0x9302]), 1,
            given), 1)
        self.assertEqual(given[0], 3)
      one.glDeleteProgram(program)
    for one in self.each('glGetProgramResourceLocationIndex'):
      program = self.link(one, FEEDING, MAGENTA)
      self.assertEqual(one.glGetProgramResourceLocationIndex(
          program, 0x92E4, 'colour'), 0)
      one.glDeleteProgram(program)

  def test_within_bounds(self) -> None:
    """Functions that are told how much room there is, and say when that is
    too little."""
    for one in self.each('glGetnUniformfv'):
      program = self.link(one, NUMBERS)
      one.glUseProgram(program)
      for ending, kind, letter in (('fv', 'f', 'f4'), ('iv', 'i', 'i4'),
                                   ('uiv', 'I', 'ui4')):
        place = one.glGetUniformLocation(program, letter)
        getattr(one, 'glUniform4%s' % ending)(
            place, 1, array.array(kind, [4, 3, 2, 1]))
        room = array.array(kind, [0] * 4)
        getattr(one, 'glGetnUniform' + ending)(program, place, 16, room)
        self.assertEqual([*room], [4, 3, 2, 1])
      self.assertEqual(one.glGetGraphicsResetStatus(), 0)
      one.glUseProgram(0)
      one.glDeleteProgram(program)
      if one.has('glGetnUniformdv'):
        program = self.link(one, (
            '#version 400\nuniform dvec2 d2;\n'
            'void main() { gl_Position = vec4(d2, d2); }\n'))
        one.glUseProgram(program)
        place = one.glGetUniformLocation(program, 'd2')
        one.glUniform2d(place, 1.5, 2.5)
        room = array.array('d', [0.0] * 2)
        one.glGetnUniformdv(program, place, 16, room)
        self.assertEqual([*room], [1.5, 2.5])
        one.glUseProgram(0)
        one.glDeleteProgram(program)
      self.frame(one)
      room = bytearray(64)
      one.glPixelStorei(0x0D05, 1)
      one.glReadnPixels(0, 0, 4, 4, 0x1908, 0x1401, 64, room)
      self.assertEqual(bytes(room), bytes((0, 0, 0, 255)) * 16)
      one.glReadnPixels(0, 0, 4, 4, 0x1908, 0x1401, 60, room)
      self.assertEqual(one.glGetError(), 0x0502)

  def test_vertices_by_their_shape(self) -> None:
    """What a number of a vertex looks like is said apart from where it
    lies."""
    for one in self.each('glVertexAttribFormat', 'glBindVertexBuffer'):
      state = one.ask('I', 1, 'glGenVertexArrays', 1)
      one.glBindVertexArray(state[0])
      names = one.ask('I', 2, 'glGenBuffers', 2)
      for each in names:
        one.glBindBuffer(0x8892, each)
      one.glBindVertexBuffer(2, names[0], 8, 16)
      self.assertEqual([one.ask(
          'i', 1, 'glGetIntegeri_v', pname, 2)[0]
                        for pname in (0x82D7, 0x82D8)], [8, 16])
      one.glVertexAttribFormat(1, 3, 0x1406, 0, 4)

      def asked(*pnames: int) -> List[int]:
        """What the number at 1 says."""
        return [one.ask('i', 1, 'glGetVertexAttribiv', 1, pname)[0]
                for pname in pnames]

      self.assertEqual(asked(0x8623, 0x8625, 0x82D5), [3, 0x1406, 4])
      one.glVertexAttribIFormat(1, 2, 0x1404, 8)
      self.assertEqual(asked(0x8623, 0x88FD, 0x82D5), [2, 1, 8])
      if one.has('glVertexAttribLFormat'):
        one.glVertexAttribLFormat(1, 1, 0x140A, 0)
        self.assertEqual(asked(0x8623, 0x874E, 0x82D5), [1, 1, 0])
      one.glVertexAttribBinding(1, 2)
      self.assertEqual(asked(0x82D4), [2])
      one.glVertexBindingDivisor(2, 5)
      self.assertEqual(
          one.ask('i', 1, 'glGetIntegeri_v', 0x82D6, 2), [5])
      if one.has('glBindVertexBuffers'):
        one.glBindVertexBuffers(
            1, 2, array.array('I', names), array.array('q', [4, 12]),
            array.array('i', [8, 20]))
        self.assertEqual([one.ask(
            'i', 1, 'glGetIntegeri_v', pname, at)[0] for at in (1, 2)
                          for pname in (0x82D7, 0x82D8)], [4, 8, 12, 20])
      one.glBindVertexArray(0)
      one.glDeleteVertexArrays(1, array.array('I', state))
      one.glDeleteBuffers(2, array.array('I', names))
    for one in self.each('glVertexAttribLPointer'):
      program, names = self.fed(one, FEEDING, MAGENTA)
      one.glVertexAttribLPointer(1, 2, 0x140A, 16, 8)
      self.assertEqual([one.ask(
          'i', 1, 'glGetVertexAttribiv', 1, pname)[0]
                        for pname in (0x8623, 0x8624, 0x8625)],
                       [2, 16, 0x140A])
      self.end(one, program, names)
    for one in self.each('glGetVertexAttribdv'):
      if not self.isFrom(one, 3, 1):
        continue
      one.glVertexAttrib4f(3, 1.0, 2.0, 3.0, 4.0)
      for ending, kind in (('dv', 'd'), ('fv', 'f')):
        self.assertEqual(one.ask(
            kind, 4, 'glGetVertexAttrib' + ending, 3, 0x8626),
                         [1.0, 2.0, 3.0, 4.0])
      if one.has('glGetVertexAttribIiv'):
        one.glVertexAttribI4i(3, 1, 2, 3, 4)
        for ending, kind in (('Iiv', 'i'), ('Iuiv', 'I')):
          self.assertEqual(one.ask(
              kind, 4, 'glGetVertexAttrib' + ending, 3, 0x8626),
                           [1, 2, 3, 4])

  def test_words_of_what_happened(self) -> None:
    """A program writes into the book of OpenGL, and reads it."""
    for one in self.each('glDebugMessageControl', 'glGetDebugMessageLog'):
      one.glEnable(0x92E0)
      one.glDebugMessageCallback(None, None)
      if one.has('glGetPointerv'):
        self.assertEqual(one.ask('Q', 1, 'glGetPointerv', 0x8244), [0])
      one.glDebugMessageControl(0x1100, 0x1100, 0x1100, 0, None, 0)
      one.glDebugMessageInsert(0x824A, 0x8251, 6, 0x9146, 3, b'not')
      one.glDebugMessageControl(0x1100, 0x1100, 0x1100, 0, None, 1)
      one.glDebugMessageInsert(0x824A, 0x8251, 7, 0x9146, 3, b'hay')
      rows = [array.array('I', [0] * 8) for _ in range(4)]
      lengths, words = array.array('i', [0] * 8), bytearray(500)
      count = one.glGetDebugMessageLog(
          8, 500, *rows[:4], lengths, words)
      self.assertGreaterEqual(count, 1)
      last = count - 1
      self.assertEqual([row[last] for row in rows],
                       [0x824A, 0x8251, 7, 0x9146])
      said = bytes(words).split(b'\0')[last]
      self.assertEqual(said, b'hay')
      one.glDisable(0x92E0)
      mark = one.glFenceSync(0x9117, 0)
      one.glObjectPtrLabel(mark, 3, b'hay')
      room = bytearray(10)
      self.assertEqual(one.glGetObjectPtrLabel(mark, 10, room), 3)
      self.assertEqual(bytes(room[:4]), b'hay\0')
      one.glDeleteSync(mark)

  def test_handed_out(self) -> None:
    """The functions of a version as Qt itself makes them, for the context
    that is current."""
    for one in self.each():
      if not re.search(r'_\d_\d', one.name):
        continue
      major, minor, *kind = one.name.split('_')[1:]
      profile = QOpenGLVersionProfile()
      profile.setVersion(int(major), int(minor))
      if kind:
        profile.setProfile(getattr(
            QSurfaceFormat.OpenGLContextProfile, kind[0] + 'Profile'))
      given = QOpenGLVersionFunctionsFactory.get(profile, one.context)
      self.assertIs(type(given), getattr(QtOpenGL, one.name))
      self.assertTrue(given.initializeOpenGLFunctions())
      self.assertIs(given.owningContext(), one.context)
      given.glViewport(1, 2, 3, 4)
      self.assertEqual(one.wholes(0x0BA2, 4), [1, 2, 3, 4])
      self.assertIs(
          QOpenGLVersionFunctionsFactory.get(profile, one.context), given)
