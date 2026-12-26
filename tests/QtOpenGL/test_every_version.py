"""
TestEveryVersion calls the functions of OpenGL by each class Qt has for a
version of it, as QOpenGLFunctions_3_3_Core: what one function sets another
one is asked for. By hand, as the answers are those of OpenGL and not of Qt.

It needs a screen with OpenGL, and tries the versions that has; of a function
a version lacks nothing is said.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
from typing import Any, Tuple

from tests.open_gl import KINDS, OpenGLTest, Version

VERTEX = """#version 110
uniform float f1; uniform vec2 f2; uniform vec3 f3; uniform vec4 f4;
uniform int i1; uniform ivec2 i2;
uniform ivec3 i3; uniform ivec4 i4;
uniform mat2 m2; uniform mat3 m3; uniform mat4 m4;
attribute vec4 place;
void main() {
  gl_Position = m4 * (place * f1 + vec4(f2, f3.x, f4.y)
      + vec4(m3[0], m2[1].y)
      + vec4(float(i1 + i2.x + i3.y + i4.z)) + vec4(f3, m2[0].x));
}
"""
FRAGMENT = """#version 110
void main() { gl_FragColor = vec4(1.0, 0.5, 0.25, 1.0); }
"""


class TestEveryVersion(OpenGLTest):
  """The classes for the versions of OpenGL."""

  def forms(self, one: Version, name: str,
            before: Tuple = ()) -> Any:
    """Calls every form there is of a function for numbers, as glColor3f and
    glColor4usv of 'glColor', with 1, 2, 3, 4, or as many as it takes. Gives
    its name, how many it takes, and these."""
    for count in (1, 2, 3, 4):
      for ending, (kind, _) in KINDS.items():
        values = [at + 1 for at in range(count)]
        for form in ('', 'v'):
          full = '%s%d%s%s' % (name, count, ending, form)
          if not one.has(full):
            continue
          if form:
            handed = array.array(kind, values)
            getattr(one, full)(*before, handed)
          else:
            getattr(one, full)(*before, *values)
          yield full, count, values

  def test_numbers_that_stay(self) -> None:
    """The colour, the place in a texture and their like, by every form."""
    for one in self.each('glBegin'):
      for name, pname, isPart, rest in (
          ('glColor', 0x0B00, True, (0, 0, 0, 1)),
          ('glSecondaryColor', 0x8459, True, (0, 0, 0, 1)),
          ('glNormal', 0x0B02, True, (0, 0, 0)),
          ('glTexCoord', 0x0B03, False, (0, 0, 0, 1)),
          ('glRasterPos', 0x0B07, False, None),
          ('glWindowPos', 0x0B07, False, None)):
        for full, count, values in self.forms(one, name):
          given = one.floats(pname, 4 if rest is None else len(rest))
          if rest is None:
            #  Where that is in the window: across and up, by the matrices.
            if name == 'glWindowPos':
              self.assertNear(given[:2], values[:2], full)
            continue
          compare = self.assertPart if isPart else self.assertNear
          compare(given[:count], values, full)
          self.assertNear(given[count:], rest[count:], full)

  def test_several_textures(self) -> None:
    """A place in the texture of each unit."""
    for one in self.each('glMultiTexCoord2f', 'glClientActiveTexture'):
      for full, count, values in self.forms(
          one, 'glMultiTexCoord', (0x84C1,)):
        one.glActiveTexture(0x84C1)
        self.assertNear(one.floats(0x0B03, 4), [
            *values, *(0, 0, 0, 1)[count:]], full)
        one.glActiveTexture(0x84C0)

  def test_attributes(self) -> None:
    """The numbers of a vertex, by every form of glVertexAttrib."""
    for one in self.each('glVertexAttrib4f', 'glGetVertexAttribfv'):
      for full, count, values in self.forms(
          one, 'glVertexAttrib', (2,)):
        self.assertNear(
            one.ask('f', 4, 'glGetVertexAttribfv', 2, 0x8626),
            [*values, *(0, 0, 0, 1)[count:]], full)
        self.assertNear(
            one.ask('d', 4, 'glGetVertexAttribdv', 2, 0x8626),
            [*values, *(0, 0, 0, 1)[count:]], full)
      for ending, (kind, whole) in KINDS.items():
        full = 'glVertexAttrib4N%sv' % ending
        if one.has(full):
          values = [whole, 0, whole, 0]
          getattr(one, full)(2, array.array(kind, values))
          self.assertNear(one.ask(
              'f', 4, 'glGetVertexAttribfv', 2, 0x8626)[::2], [1, 1], full)
          self.assertPart(one.ask(
              'f', 4, 'glGetVertexAttribfv', 2, 0x8626)[1::2], [0, 0], full)
      one.glVertexAttrib4Nub(2, 255, 0, 255, 0)
      self.assertNear(one.ask(
          'f', 4, 'glGetVertexAttribfv', 2, 0x8626), [1, 0, 1, 0], 'Nub')

  def test_whole_attributes(self) -> None:
    """Whole numbers that stay whole, and those of twice the length."""
    for one in self.each('glVertexAttribI4i'):
      for full, count, values in self.forms(
          one, 'glVertexAttribI', (2,)):
        isSigned = full.rstrip('v')[-2] not in 'u'
        name = 'glGetVertexAttribI%s' % ('iv' if isSigned else 'uiv')
        self.assertEqual(one.ask(
            'i' if isSigned else 'I', 4, name, 2, 0x8626), [
                *values, *(0, 0, 0, 1)[count:]], full)
    for one in self.each('glVertexAttribL4d'):
      for full, count, values in self.forms(
          one, 'glVertexAttribL', (2,)):
        self.assertEqual(one.ask(
            'd', 4, 'glGetVertexAttribLdv', 2, 0x8626)[:count], values, full)

  def test_other_numbers(self) -> None:
    """The place in a map of colours, the fog, and whether an edge shows."""
    for one in self.each('glIndexf'):
      for ending, (kind, _) in KINDS.items():
        if one.has('glIndex' + ending):
          getattr(one, 'glIndex' + ending)(5)
          self.assertEqual(one.floats(0x0B01), [5.0], ending)
          getattr(one, 'glIndex%sv' % ending)(array.array(kind, [7]))
          self.assertEqual(one.floats(0x0B01), [7.0], ending)
      one.glEdgeFlag(0)
      self.assertEqual(one.wholes(0x0B43), [0])
      one.glEdgeFlagv(array.array('B', [1]))
      self.assertEqual(one.wholes(0x0B43), [1])
    for one in self.each('glFogCoordf'):
      for ending in 'fd':
        getattr(one, 'glFogCoord' + ending)(.5)
        self.assertEqual(one.floats(0x8453), [.5])
        getattr(one, 'glFogCoord%sv' % ending)(array.array(ending, [.25]))
        self.assertEqual(one.floats(0x8453), [.25])

  def test_matrices(self) -> None:
    """Loaded, moved, turned, pushed and popped."""
    for one in self.each('glMatrixMode'):
      one.glMatrixMode(0x1700)
      whole = [float(at) for at in range(16)]
      turned = [whole[4 * (at % 4) + at // 4] for at in range(16)]
      for ending in 'fd':
        one.glLoadIdentity()
        getattr(one, 'glLoadMatrix' + ending)(array.array(ending, whole))
        self.assertEqual(one.floats(0x0BA6, 16), whole)
        self.assertEqual(one.ask('d', 16, 'glGetDoublev', 0x0BA6), whole)
        one.glLoadIdentity()
        getattr(one, 'glMultMatrix' + ending)(array.array(ending, whole))
        self.assertEqual(one.floats(0x0BA6, 16), whole)
        for name in ('glLoadTransposeMatrix', 'glMultTransposeMatrix'):
          if one.has(name + ending):
            one.glLoadIdentity()
            getattr(one, name + ending)(array.array(ending, whole))
            self.assertEqual(one.floats(0x0BA6, 16), turned, name)
        one.glLoadIdentity()
        getattr(one, 'glTranslate' + ending)(2.0, 3.0, 4.0)
        self.assertEqual(one.floats(0x0BA6, 16)[12:], [2.0, 3.0, 4.0, 1.0])
        one.glPushMatrix()
        self.assertEqual(one.wholes(0x0BA3), [2])
        one.glLoadIdentity()
        getattr(one, 'glScale' + ending)(2.0, 3.0, 4.0)
        self.assertEqual(one.floats(0x0BA6, 16)[::5], [2.0, 3.0, 4.0, 1.0])
        one.glPopMatrix()
        self.assertEqual(one.floats(0x0BA6, 16)[12:], [2.0, 3.0, 4.0, 1.0])
        one.glLoadIdentity()
        getattr(one, 'glRotate' + ending)(90.0, 0.0, 0.0, 1.0)
        self.assertNear(one.floats(0x0BA6, 16)[:5], [0, 1, 0, 0, -1], ending)
      one.glLoadIdentity()
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glOrtho(0.0, 4.0, 0.0, 2.0, -1.0, 1.0)
      self.assertNear(one.floats(0x0BA7, 16)[::5], [.5, 1, -1, 1], 'ortho')
      one.glLoadIdentity()
      one.glFrustum(-1.0, 1.0, -1.0, 1.0, 1.0, 3.0)
      self.assertNear(one.floats(0x0BA7, 16)[10:12], [-2, -1], 'frustum')
      one.glLoadIdentity()

  def test_settings(self) -> None:
    """One function sets, and what is asked by a number gives it back."""
    rows = (
        ('glClearColor', (.25, .5, .75, 1.0), 0x0C22, 'f'),
        ('glClearDepth', (.5,), 0x0B73, 'f'),
        ('glClearDepthf', (.25,), 0x0B73, 'f'),
        ('glClearStencil', (3,), 0x0B91, 'i'),
        ('glClearIndex', (3.0,), 0x0C20, 'f'),
        ('glClearAccum', (.25, .5, .75, 1.0), 0x0B80, 'f'),
        ('glDepthRange', (.25, .75), 0x0B70, 'f'),
        ('glDepthRangef', (.125, .5), 0x0B70, 'f'),
        ('glViewport', (1, 2, 30, 40), 0x0BA2, 'i'),
        ('glScissor', (3, 4, 50, 60), 0x0C10, 'i'),
        ('glLineWidth', (1.0,), 0x0B21, 'f'),
        ('glPointSize', (2.0,), 0x0B11, 'f'),
        ('glCullFace', (0x0404,), 0x0B45, 'i'),
        ('glFrontFace', (0x0900,), 0x0B46, 'i'),
        ('glDepthFunc', (0x0203,), 0x0B74, 'i'),
        ('glDepthMask', (0,), 0x0B72, 'i'),
        ('glColorMask', (1, 0, 1, 0), 0x0C23, 'i'),
        ('glLogicOp', (0x1506,), 0x0BF0, 'i'),
        ('glShadeModel', (0x1D00,), 0x0B54, 'i'),
        ('glStencilMask', (5,), 0x0B98, 'i'),
        ('glIndexMask', (5,), 0x0C21, 'i'),
        ('glListBase', (7,), 0x0B32, 'i'),
        ('glMatrixMode', (0x1701,), 0x0BA0, 'i'),
        ('glActiveTexture', (0x84C2,), 0x84E0, 'i'),
        ('glClientActiveTexture', (0x84C2,), 0x84E1, 'i'),
        ('glBlendColor', (.25, .5, .75, 1.0), 0x8005, 'f'),
        ('glBlendEquation', (0x8007,), 0x8009, 'i'),
        ('glSampleCoverage', (.5, 1), 0x80AA, 'f'),
        ('glPixelZoom', (2.0, 2.0), 0x0D16, 'f'),
        ('glProvokingVertex', (0x8E4D,), 0x8E4F, 'i'),
        ('glPrimitiveRestartIndex', (9,), 0x8F9E, 'i'),
        ('glMinSampleShading', (.5,), 0x8C37, 'f'),
        ('glPixelStorei', (0x0CF5, 2), 0x0CF5, 'i'),
        ('glPixelStoref', (0x0D05, 2.0), 0x0D05, 'i'),
        ('glPixelTransferi', (0x0D18, 1), 0x0D18, 'i'),
        ('glPixelTransferf', (0x0D18, 2.0), 0x0D18, 'f'),
        ('glHint', (0x0C52, 0x1102), 0x0C52, 'i'),
        ('glPointParameterf', (0x8128, 3.0), 0x8128, 'f'),
        ('glPointParameteri', (0x8128, 4), 0x8128, 'f'),
        ('glPatchParameteri', (0x8E72, 4), 0x8E72, 'i'),
        ('glFogf', (0x0B62, .5), 0x0B62, 'f'),
        ('glFogi', (0x0B65, 0x2601), 0x0B65, 'i'),
        ('glLightModelf', (0x0B52, 1.0), 0x0B52, 'f'),
        ('glLightModeli', (0x0B52, 0), 0x0B52, 'i'),
        ('glRenderMode', (0x1C00,), 0x0C40, 'i'),
        ('glLineStipple', (3, 0x5555), 0x0B26, 'i'))
    for name, args, pname, kind in rows:
      for one in self.each(name):
        values = args
        if len(args) == 2 and args[0] == pname:
          values = args[1:]
        elif name in ('glSampleCoverage', 'glLineStipple', 'glPixelZoom'):
          values = args[:1]
        before = one.floats(pname, 4)
        getattr(one, name)(*args)
        given = (one.floats if kind == 'f' else one.wholes)(
            pname, len(values))
        self.assertNear(given, values, name)
        if name in ('glDepthMask', 'glColorMask'):
          given = one.ask('B', len(values), 'glGetBooleanv', pname)
          self.assertEqual(given, [*values], name)
        #  Put back, as the next test has the same context.
        if len(args) == 2 and args[0] == pname:
          getattr(one, name)(pname, type(args[1])(before[0]))
        elif name in ('glMatrixMode', 'glActiveTexture', 'glListBase',
                      'glClientActiveTexture'):
          getattr(one, name)(int(before[0]))
        elif name in ('glPixelZoom', 'glDepthRange', 'glDepthRangef'):
          getattr(one, name)(*(1.0, 1.0) if name[2] == 'P' else (0.0, 1.0))
        elif name in ('glDepthMask', 'glColorMask', 'glStencilMask'):
          getattr(one, name)(*(1 for _ in args) if name[2] in 'DC' else (
              0xFFFFFFFF,))

  def test_settings_of_two(self) -> None:
    """What has a place for each, or a side for each."""
    for one in self.each('glStencilFunc'):
      one.glStencilFunc(0x0203, 2, 3)
      self.assertEqual([one.wholes(pname)[0] for pname in (
          0x0B92, 0x0B97, 0x0B93)], [0x0203, 2, 3])
      one.glStencilOp(0x1E01, 0x1E02, 0x1E03)
      self.assertEqual([one.wholes(pname)[0] for pname in (
          0x0B94, 0x0B95, 0x0B96)], [0x1E01, 0x1E02, 0x1E03])
      one.glBlendFunc(0x0302, 0x0303)
      self.assertEqual([one.wholes(pname)[0] for pname in (
          0x0BE1, 0x0BE0)], [0x0302, 0x0303])
      one.glPolygonMode(0x0408, 0x1B01)
      self.assertEqual(one.wholes(0x0B40), [0x1B01])
      one.glPolygonMode(0x0408, 0x1B02)
      if one.has('glPolygonOffset'):
        one.glPolygonOffset(1.5, 2.5)
        self.assertEqual(one.floats(0x8038) + one.floats(0x2A00), [1.5, 2.5])
      for name in (0x0BE2, 0x0B71, 0x0C11):
        one.glEnable(name)
        self.assertEqual(one.glIsEnabled(name), 1)
        one.glDisable(name)
        self.assertEqual(one.glIsEnabled(name), 0)
    for one in self.each('glBlendFuncSeparate'):
      one.glBlendFuncSeparate(0x0302, 0x0303, 1, 0)
      self.assertEqual([one.wholes(pname)[0] for pname in (
          0x80C9, 0x80C8, 0x80CB, 0x80CA)], [0x0302, 0x0303, 1, 0])
    for one in self.each('glStencilFuncSeparate'):
      one.glStencilFuncSeparate(0x0405, 0x0204, 5, 6)
      one.glStencilOpSeparate(0x0405, 0x1E01, 0x1E02, 0x1E03)
      one.glStencilMaskSeparate(0x0405, 7)
      self.assertEqual([one.wholes(pname)[0] for pname in (
          0x8800, 0x8CA3, 0x8CA4, 0x8801, 0x8802, 0x8803, 0x8CA5)], [
              0x0204, 5, 6, 0x1E01, 0x1E02, 0x1E03, 7])
      one.glBlendEquationSeparate(0x8007, 0x8008)
      self.assertEqual([one.wholes(pname)[0] for pname in (
          0x8009, 0x883D)], [0x8007, 0x8008])

  def test_lights_and_matter(self) -> None:
    """By every form, and asked for in both kinds of numbers."""
    for one in self.each('glLightfv'):
      for name, first, pname in (('glLight', 0x4001, 0x1200),
                                 ('glMaterial', 0x0404, 0x1201)):
        ask = 'glGetLight%s' if name == 'glLight' else 'glGetMaterial%s'
        getattr(one, name + 'fv')(
            first, pname, array.array('f', [.25, .5, .75, 1.0]))
        self.assertNear(one.ask('f', 4, ask % 'fv', first, pname),
                        [.25, .5, .75, 1.0], name)
        getattr(one, name + 'iv')(
            first, pname, array.array('i', [2**31 - 1, 0, 0, 2**31 - 1]))
        self.assertNear(one.ask('f', 4, ask % 'fv', first, pname),
                        [1, 0, 0, 1], name)
        self.assertEqual(one.ask('i', 4, ask % 'iv', first, pname)[1:3],
                         [0, 0])
      one.glLightf(0x4001, 0x1207, .5)
      self.assertEqual(one.ask('f', 1, 'glGetLightfv', 0x4001, 0x1207), [.5])
      one.glLighti(0x4001, 0x1207, 2)
      self.assertEqual(one.ask('f', 1, 'glGetLightfv', 0x4001, 0x1207), [2])
      one.glMaterialf(0x0404, 0x1601, 5.0)
      self.assertEqual(
          one.ask('f', 1, 'glGetMaterialfv', 0x0404, 0x1601), [5.0])
      one.glMateriali(0x0404, 0x1601, 7)
      self.assertEqual(
          one.ask('f', 1, 'glGetMaterialfv', 0x0404, 0x1601), [7.0])
      one.glFogfv(0x0B66, array.array('f', [.25, .5, .75, 1.0]))
      self.assertNear(one.floats(0x0B66, 4), [.25, .5, .75, 1.0], 'fog')
      one.glFogiv(0x0B66, array.array('i', [2**31 - 1, 0, 0, 0]))
      self.assertNear(one.floats(0x0B66, 4), [1, 0, 0, 0], 'fog')
      one.glLightModelfv(0x0B53, array.array('f', [.25, .5, .75, 1.0]))
      self.assertNear(one.floats(0x0B53, 4), [.25, .5, .75, 1.0], 'model')
      one.glLightModeliv(0x0B53, array.array('i', [2**31 - 1, 0, 0, 0]))
      self.assertNear(one.floats(0x0B53, 4), [1, 0, 0, 0], 'model')
      one.glClipPlane(0x3000, array.array('d', [1.0, 2.0, 3.0, 4.0]))
      self.assertEqual(one.ask('d', 4, 'glGetClipPlane', 0x3000),
                       [1.0, 2.0, 3.0, 4.0])
      one.glColorMaterial(0x0404, 0x1602)
      self.assertEqual(one.wholes(0x0B55) + one.wholes(0x0B56),
                       [0x0404, 0x1602])
      one.glAlphaFunc(0x0204, .5)
      self.assertEqual(one.wholes(0x0BC1), [0x0204])
      self.assertNear(one.floats(0x0BC2), [.5], 'alpha')

  def test_vertices_come_back(self) -> None:
    """Every form of glVertex and glRect, by the memory OpenGL writes what it
    would draw into."""
    for one in self.each('glFeedbackBuffer'):
      one.glMatrixMode(0x1701)
      one.glLoadIdentity()
      one.glOrtho(0.0, 100.0, 0.0, 100.0, -10.0, 10.0)
      one.glMatrixMode(0x1700)
      one.glLoadIdentity()
      one.glViewport(0, 0, 100, 100)
      room = array.array('f', [0.0] * 64)
      one.glFeedbackBuffer(64, 0x0600, room)
      for count in (2, 3, 4):
        for ending, (kind, _) in KINDS.items():
          values = [20, 30, 5, 2][:count]
          for form in ('', 'v'):
            full = 'glVertex%d%s%s' % (count, ending, form)
            if not one.has(full):
              continue
            one.glRenderMode(0x1C01)
            one.glBegin(0)
            getattr(one, full)(*([array.array(kind, values)] if form
                                 else values))
            one.glEnd()
            self.assertEqual(one.glRenderMode(0x1C00), 3, full)
            divided = values[3] if count == 4 else 1
            self.assertNear(room[:3], [
                0x0701, 20 / divided, 30 / divided], full)
      for ending in 'dfis':
        for form in ('', 'v'):
          one.glRenderMode(0x1C01)
          kind = KINDS[ending][0]
          full = 'glRect%s%s' % (ending, form)
          getattr(one, full)(*([array.array(kind, [10, 20]), array.array(
              kind, [30, 40])] if form else [10, 20, 30, 40]))
          self.assertGreater(one.glRenderMode(0x1C00), 0, full)
          self.assertEqual(room[0], 0x0703, full)
          #  A rectangle, or the two triangles of it.
          count = int(room[1])
          self.assertEqual({round(each) for each in room[2:2 + 2 * count]},
                           {10, 20, 30, 40}, full)
      one.glRenderMode(0x1C01)
      one.glPassThrough(7.0)
      self.assertEqual(one.glRenderMode(0x1C00), 2)
      self.assertEqual([*room[:2]], [0x0700, 7.0])

  def test_names_and_lists(self) -> None:
    """The stack of names, and calls that are kept and made again."""
    for one in self.each('glNewList'):
      room = array.array('I', [0] * 64)
      one.glSelectBuffer(64, room)
      one.glRenderMode(0x1C02)
      one.glInitNames()
      one.glPushName(5)
      one.glLoadName(6)
      one.glPushName(7)
      self.assertEqual(one.wholes(0x0D70), [2])
      one.glPopName()
      self.assertEqual(one.wholes(0x0D70), [1])
      one.glRenderMode(0x1C00)
      first = one.glGenLists(2)
      for at in (0, 1):
        one.glNewList(first + at, 0x1300)
        one.glColor3f(.25 * (at + 1), 0.0, 0.0)
        one.glEndList()
      self.assertEqual(one.glIsList(first), 1)
      one.glCallList(first)
      self.assertNear(one.floats(0x0B00, 1), [.25], 'list')
      one.glListBase(first)
      one.glCallLists(1, 0x1405, array.array('I', [1]))
      self.assertNear(one.floats(0x0B00, 1), [.5], 'lists')
      one.glListBase(0)
      one.glDeleteLists(first, 2)
      self.assertEqual(one.glIsList(first), 0)
      one.glPushAttrib(0x0001)
      one.glColor3f(0.0, 1.0, 0.0)
      self.assertEqual(one.wholes(0x0BB0), [1])
      one.glPopAttrib()
      self.assertNear(one.floats(0x0B00, 1), [.5], 'pushed')
      if one.has('glPushClientAttrib'):
        one.glPixelStorei(0x0CF5, 4)
        one.glPushClientAttrib(1)
        one.glPixelStorei(0x0CF5, 1)
        one.glPopClientAttrib()
        self.assertEqual(one.wholes(0x0CF5), [4])

  def test_buffers(self) -> None:
    """Filled, changed, read, copied, mapped and let go."""
    for one in self.each('glGenBuffers', 'glBufferData'):
      names = one.ask('I', 2, 'glGenBuffers', 2)
      self.assertEqual(len({*names} - {0}), 2)
      one.glBindBuffer(0x8892, names[0])
      self.assertEqual(one.glIsBuffer(names[0]), 1)
      self.assertEqual(one.wholes(0x8894), [names[0]])
      one.glBufferData(0x8892, 8, b'abcdefgh', 0x88E4)
      one.glBufferSubData(0x8892, 2, 3, bytearray(b'XYZ'))
      room = bytearray(8)
      one.glGetBufferSubData(0x8892, 0, 8, room)
      self.assertEqual(bytes(room), b'abXYZfgh')
      self.assertEqual(one.ask(
          'i', 1, 'glGetBufferParameteriv', 0x8892, 0x8764), [8])
      with self.assertRaises(ValueError):
        one.glBufferData(0x8892, 90, b'too short', 0x88E4)
      place = one.glMapBuffer(0x8892, 0x88B8)
      self.assertGreater(place, 0)
      self.assertEqual(one.glUnmapBuffer(0x8892), 1)
      if one.has('glCopyBufferSubData'):
        one.glBindBuffer(0x8F36, names[0])
        one.glBindBuffer(0x8F37, names[1])
        one.glBufferData(0x8F37, 4, None, 0x88E4)
        one.glBufferData(0x8F36, 4, array.array('B', [9, 8, 7, 6]), 0x88E4)
        one.glCopyBufferSubData(0x8F36, 0x8F37, 1, 0, 3)
        room = bytearray(3)
        one.glGetBufferSubData(0x8F37, 0, 3, room)
        self.assertEqual(bytes(room), bytes((8, 7, 6)))
      one.glBindBuffer(0x8892, 0)
      one.glDeleteBuffers(2, array.array('I', names))
      self.assertEqual(one.glIsBuffer(names[0]), 0)

  def test_textures(self) -> None:
    """Dots go in, and the same come out."""
    dots = bytes(range(16))
    for one in self.each('glGenTextures', 'glGetTexImage'):
      names = one.ask('I', 1, 'glGenTextures', 1)
      one.glPixelStorei(0x0CF5, 1)
      one.glPixelStorei(0x0D05, 1)
      one.glBindTexture(0x0DE1, names[0])
      self.assertEqual(one.glIsTexture(names[0]), 1)
      one.glTexImage2D(0x0DE1, 0, 0x8058, 2, 2, 0, 0x1908, 0x1401, dots)
      self.assertEqual([one.ask(
          'i', 1, 'glGetTexLevelParameteriv', 0x0DE1, 0, pname)[0]
                        for pname in (0x1000, 0x1001)], [2, 2])
      self.assertEqual(one.ask(
          'f', 1, 'glGetTexLevelParameterfv', 0x0DE1, 0, 0x1000), [2.0])
      room = bytearray(16)
      one.glGetTexImage(0x0DE1, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), dots)
      one.glTexSubImage2D(
          0x0DE1, 0, 1, 1, 1, 1, 0x1908, 0x1401, array.array('B', [9] * 4))
      one.glGetTexImage(0x0DE1, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), dots[:12] + b'\t' * 4)
      one.glTexParameteri(0x0DE1, 0x2801, 0x2600)
      self.assertEqual(one.ask(
          'i', 1, 'glGetTexParameteriv', 0x0DE1, 0x2801), [0x2600])
      one.glTexParameterf(0x0DE1, 0x2801, 9729.0)
      self.assertEqual(one.ask(
          'f', 1, 'glGetTexParameterfv', 0x0DE1, 0x2801), [9729.0])
      one.glTexParameteriv(0x0DE1, 0x2801, array.array('i', [0x2600]))
      self.assertEqual(one.ask(
          'i', 1, 'glGetTexParameteriv', 0x0DE1, 0x2801), [0x2600])
      one.glTexParameterfv(
          0x0DE1, 0x1004, array.array('f', [.25, .5, .75, 1.0]))
      self.assertNear(one.ask('f', 4, 'glGetTexParameterfv', 0x0DE1, 0x1004),
                      [.25, .5, .75, 1.0], 'border')
      one.glDeleteTextures(1, array.array('I', names))
      self.assertEqual(one.glIsTexture(names[0]), 0)
      one.glTexImage1D(0x0DE0, 0, 0x8058, 4, 0, 0x1908, 0x1401, dots)
      one.glTexSubImage1D(0x0DE0, 0, 3, 1, 0x1908, 0x1401, b'ABCD')
      one.glGetTexImage(0x0DE0, 0, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room), dots[:12] + b'ABCD')
      if one.has('glTexImage3D'):
        one.glTexImage3D(
            0x806F, 0, 0x8058, 1, 2, 2, 0, 0x1908, 0x1401, dots)
        one.glTexSubImage3D(
            0x806F, 0, 0, 1, 1, 1, 1, 1, 0x1908, 0x1401, b'EFGH')
        one.glGetTexImage(0x806F, 0, 0x1908, 0x1401, room)
        self.assertEqual(bytes(room), dots[:12] + b'EFGH')

  def createProgram(self, one: Version) -> int:
    """Gives a program with a number of every kind in it."""
    program = one.glCreateProgram()
    self.assertEqual(one.glIsProgram(program), 1)
    for kind, text in ((0x8B31, VERTEX), (0x8B30, FRAGMENT)):
      shader = one.glCreateShader(kind)
      self.assertEqual(one.glIsShader(shader), 1)
      one.glShaderSource(shader, 1, [text], None)
      one.glCompileShader(shader)
      self.assertEqual(one.ask(
          'i', 1, 'glGetShaderiv', shader, 0x8B81), [1], shader)
      room = bytearray(len(text) + 1)
      self.assertEqual(
          one.glGetShaderSource(shader, len(room), room), len(text))
      self.assertEqual(bytes(room[:-1]).decode(), text)
      one.glAttachShader(program, shader)
      one.glDeleteShader(shader)
    one.glBindAttribLocation(program, 3, 'place')
    one.glLinkProgram(program)
    self.assertEqual(one.ask('i', 1, 'glGetProgramiv', program, 0x8B82), [1])
    self.assertEqual(one.glGetAttribLocation(program, 'place'), 3)
    return program

  def test_uniforms(self) -> None:
    """The numbers of a program, by every form of glUniform."""
    for one in self.each('glCreateProgram', 'glBegin'):
      program = self.createProgram(one)
      one.glUseProgram(program)
      self.assertEqual(one.wholes(0x8B8D), [program])
      for name in ('glUniform', 'glProgramUniform'):
        first = (program,) if name == 'glProgramUniform' else ()
        for count in (1, 2, 3, 4):
          for ending, kind, ask in (('f', 'f', 'glGetUniformfv'),
                                    ('i', 'i', 'glGetUniformiv')):
            place = one.glGetUniformLocation(
                program, '%s%d' % (ending, count))
            self.assertGreaterEqual(place, 0)
            full = '%s%d%s' % (name, count, ending)
            if not one.has(full):
              continue
            values = [at + 1 for at in range(count)]
            getattr(one, full)(*first, place, *values)
            self.assertEqual(
                one.ask(kind, count, ask, program, place), values, full)
            values.reverse()
            getattr(one, full + 'v')(
                *first, place, 1, array.array(kind, values))
            self.assertEqual(
                one.ask(kind, count, ask, program, place), values, full)
          if count == 1:
            continue
          full = '%sMatrix%dfv' % (name, count)
          if not one.has(full):
            continue
          place = one.glGetUniformLocation(program, 'm%d' % count)
          values = [at + 1 for at in range(count * count)]
          getattr(one, full)(*first, place, 1, 0, array.array('f', values))
          self.assertEqual(one.ask(
              'f', count * count, 'glGetUniformfv', program, place), values)
          getattr(one, full)(*first, place, 1, 1, array.array('f', values))
          self.assertEqual(one.ask(
              'f', count * count, 'glGetUniformfv', program, place)[:2],
                           [1, count + 1], full)
      one.glValidateProgram(program)
      one.glUseProgram(0)
      one.glDeleteProgram(program)
      self.assertEqual(one.glIsProgram(program), 0)

  def test_objects(self) -> None:
    """Of each kind one is made, taken, and let go."""
    for made, bind, ask, gone, target in (
        ('glGenQueries', None, 'glIsQuery', 'glDeleteQueries', None),
        ('glGenVertexArrays', 'glBindVertexArray', 'glIsVertexArray',
         'glDeleteVertexArrays', None),
        ('glGenFramebuffers', 'glBindFramebuffer', 'glIsFramebuffer',
         'glDeleteFramebuffers', 0x8D40),
        ('glGenRenderbuffers', 'glBindRenderbuffer', 'glIsRenderbuffer',
         'glDeleteRenderbuffers', 0x8D41),
        ('glGenSamplers', 'glBindSampler', 'glIsSampler',
         'glDeleteSamplers', 0),
        ('glGenTransformFeedbacks', 'glBindTransformFeedback',
         'glIsTransformFeedback', 'glDeleteTransformFeedbacks', 0x8E22),
        ('glGenProgramPipelines', 'glBindProgramPipeline',
         'glIsProgramPipeline', 'glDeleteProgramPipelines', None)):
      for one in self.each(made, ask, gone):
        names = one.ask('I', 3, made, 3)
        self.assertEqual(len({*names} - {0}), 3, made)
        first = () if target is None else (target,)
        if bind is None:
          one.glBeginQuery(0x8914, names[1])
          one.glEndQuery(0x8914)
          self.assertIn(one.ask(
              'I', 1, 'glGetQueryObjectuiv', names[1], 0x8867)[0], (0, 1))
        else:
          getattr(one, bind)(*first, names[1])
        self.assertEqual(getattr(one, ask)(names[1]), 1, ask)
        if bind is not None:
          getattr(one, bind)(*first, 0)
        getattr(one, gone)(3, array.array('I', names))
        self.assertEqual(getattr(one, ask)(names[1]), 0, gone)

  def test_drawn(self) -> None:
    """A colour goes over a buffer of its own, and is read back."""
    for one in self.each('glGenFramebuffers', 'glRenderbufferStorage'):
      frame = one.ask('I', 1, 'glGenFramebuffers', 1)
      store = one.ask('I', 1, 'glGenRenderbuffers', 1)
      one.glBindFramebuffer(0x8D40, frame[0])
      one.glBindRenderbuffer(0x8D41, store[0])
      one.glRenderbufferStorage(0x8D41, 0x8058, 4, 4)
      self.assertEqual([one.ask(
          'i', 1, 'glGetRenderbufferParameteriv', 0x8D41, pname)[0]
                        for pname in (0x8D42, 0x8D43)], [4, 4])
      one.glFramebufferRenderbuffer(0x8D40, 0x8CE0, 0x8D41, store[0])
      self.assertEqual(one.glCheckFramebufferStatus(0x8D40), 0x8CD5)
      one.glViewport(0, 0, 4, 4)
      one.glDisable(0x0C11)
      one.glClearColor(1.0, .2, .4, 1.0)
      one.glClear(0x4000)
      one.glEnable(0x0C11)
      one.glScissor(0, 0, 2, 4)
      one.glClearBufferfv(0x1800, 0, array.array('f', [0.0, 1.0, 0.0, 1.0]))
      one.glDisable(0x0C11)
      one.glFlush()
      one.glFinish()
      one.glPixelStorei(0x0D05, 1)
      room = bytearray(4 * 4 * 4)
      one.glReadPixels(0, 0, 4, 4, 0x1908, 0x1401, room)
      self.assertEqual(bytes(room[:16]), bytes(
          (0, 255, 0, 255) * 2 + (255, 51, 102, 255) * 2))
      with self.assertRaises(ValueError):
        one.glReadPixels(0, 0, 4, 4, 0x1908, 0x1401, bytearray(63))
      one.glBindFramebuffer(0x8D40, 0)
      one.glDeleteFramebuffers(1, array.array('I', frame))
      one.glDeleteRenderbuffers(1, array.array('I', store))

  def test_words(self) -> None:
    """What OpenGL says of itself."""
    for one in self.each('glGetString'):
      version = one.glGetString(0x1F02)
      wanted = one.name.split('_')[1:3]
      found = version.split()[0].split('.')
      self.assertGreaterEqual([*map(int, found[:2])], [*map(int, wanted)])
      self.assertNotEqual(one.glGetString(0x1F00), '')
      self.assertNotEqual(one.glGetString(0x1F01), '')
      if one.has('glGetStringi'):
        count = one.wholes(0x821D)[0]
        self.assertGreater(count, 0)
        self.assertTrue(one.glGetStringi(0x1F03, 0).startswith('GL_'))
      one.glEnable(0xFFFF)
      self.assertEqual(one.glGetError(), 0x0500)

  def test_waiting(self) -> None:
    """A mark in the row of work, and what is waited for."""
    for one in self.each('glFenceSync'):
      mark = one.glFenceSync(0x9117, 0)
      self.assertEqual(one.glIsSync(mark), 1)
      one.glWaitSync(mark, 0, 2**64 - 1)
      self.assertIn(
          one.glClientWaitSync(mark, 1, 10**9), (0x911A, 0x911C))
      one.glDeleteSync(mark)
