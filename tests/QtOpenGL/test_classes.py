"""
TestClasses draws with the classes Qt has around OpenGL: shader programs,
buffers, frames, textures and clocks. By hand, on a screen that has OpenGL;
the class for version 4.5 is asked what they have set.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
import unittest
from typing import Any, List, Tuple

from cutienator.QtCore import QByteArray, QPoint, QPointF, QRect, QRectF
from cutienator.QtCore import QSize, QSizeF
from cutienator.QtGui import QColor, QImage, QMatrix3x3, QMatrix4x4, QPainter
from cutienator.QtGui import QTransform, QVector2D, QVector3D, QVector4D
from cutienator.QtOpenGL import QOpenGLBuffer, QOpenGLDebugLogger
from cutienator.QtOpenGL import QOpenGLDebugMessage
from cutienator.QtOpenGL import QOpenGLFramebufferObject
from cutienator.QtOpenGL import QOpenGLFramebufferObjectFormat
from cutienator.QtOpenGL import QOpenGLPaintDevice
from cutienator.QtOpenGL import QOpenGLPixelTransferOptions, QOpenGLShader
from cutienator.QtOpenGL import QOpenGLShaderProgram, QOpenGLTexture
from cutienator.QtOpenGL import QOpenGLTextureBlitter, QOpenGLTimeMonitor
from cutienator.QtOpenGL import QOpenGLTimerQuery, QOpenGLVertexArrayObject

from tests.in_folder import InFolder
from tests.open_gl import OpenGLTest, Version

VERTEX = """#version 120
uniform int i1; uniform float f1; uniform vec2 f2; uniform vec3 f3;
uniform vec4 f4; uniform mat3 m3; uniform mat4 m4; uniform vec2 row[3];
attribute vec4 place;
void main() {
  gl_Position = place + 0.001 * (vec4(float(i1) + f1, f2, f3.x) + f4
      + m4 * vec4(m3 * f3, 1.0) + vec4(row[0] * row[1], row[2]));
}
"""
FRAGMENT = """#version 120
uniform vec4 colour;
void main() { gl_FragColor = colour; }
"""
GREEN = QColor(0, 255, 0)


class TestClasses(OpenGLTest, InFolder):
  """Each with a context, and what it set asked back."""

  def setUp(self) -> None:
    """A context with all functions OpenGL ever had."""
    super().setUp()
    names = {each.name: each for each in self.versions}
    one = names.get('QOpenGLFunctions_4_5_Compatibility', None)
    if one is None:
      raise unittest.SkipTest('there is no OpenGL 4.5 here')
    self.assertTrue(one.context.makeCurrent(one.surface))
    while one.glGetError():
      pass
    self.one = one  # type: Version

  def program(self) -> QOpenGLShaderProgram:
    """Gives a program that is taken."""
    program = QOpenGLShaderProgram()
    kind = QOpenGLShader.ShaderTypeBit
    self.assertTrue(program.addShaderFromSourceCode(kind.Vertex, VERTEX),
                    program.log())
    self.assertTrue(program.addShaderFromSourceCode(
        kind.Fragment, QByteArray(FRAGMENT.encode())), program.log())
    program.bindAttributeLocation('place', 2)
    self.assertFalse(program.isLinked())
    self.assertTrue(program.link(), program.log())
    self.assertTrue(program.isLinked())
    self.assertTrue(program.bind())
    self.assertEqual(self.one.wholes(0x8B8D), [program.programId()])
    return program

  def test_shaders(self) -> None:
    """Of a text and of a file, and one that is wrong."""
    kind = QOpenGLShader.ShaderTypeBit
    self.assertTrue(QOpenGLShader.hasOpenGLShaders(kind.Vertex))
    one = QOpenGLShader(kind.Fragment)
    self.assertEqual(one.shaderType(), kind.Fragment)
    self.assertTrue(one.compileSourceCode(FRAGMENT), one.log())
    self.assertTrue(one.isCompiled())
    self.assertIn(b'gl_FragColor', bytes(one.sourceCode()))
    self.assertEqual(self.one.glIsShader(one.shaderId()), 1)
    self.write('a.vert', VERTEX.encode())
    other = QOpenGLShader(kind.Vertex)
    self.assertTrue(other.compileSourceFile('a.vert'), other.log())
    wrong = QOpenGLShader(kind.Vertex)
    self.assertFalse(wrong.compileSourceCode('this is no shader'))
    self.assertNotEqual(wrong.log(), '')
    program = QOpenGLShaderProgram()
    self.assertTrue(QOpenGLShaderProgram.hasOpenGLShaderPrograms())
    self.assertTrue(program.create())
    for each in (one, other):
      self.assertTrue(program.addShader(each))
    self.assertEqual(len(program.shaders()), 2)
    self.assertIs(program.shaders()[0], one)
    self.assertTrue(program.link(), program.log())
    program.removeShader(one)
    self.assertEqual(len(program.shaders()), 1)
    program.removeAllShaders()
    self.assertEqual(len(program.shaders()), 0)
    self.assertTrue(QOpenGLShaderProgram().addShaderFromSourceFile(
        kind.Vertex, 'a.vert'))

  def test_uniforms(self) -> None:
    """One of each kind, by its name and by its place."""
    program = self.program()

    def held(name: str, count: int, kind: str = 'f') -> List[float]:
      """Asks OpenGL for what a uniform holds."""
      return self.one.ask(
          kind, count, 'glGetUniform%sv' % kind, program.programId(),
          program.uniformLocation(name))

    whole = QMatrix4x4(*(float(at) for at in range(16)))
    small = QMatrix3x3(array.array('f', range(9)))
    rows: List[Tuple[str, Tuple, List[float]]] = [
        ('f1', (1.5,), [1.5]), ('f2', (1.5, 2.5), [1.5, 2.5]),
        ('f3', (1.0, 2.0, 3.0), [1, 2, 3]),
        ('f4', (1.0, 2.0, 3.0, 4.0), [1, 2, 3, 4]),
        ('f2', (QVector2D(5.0, 6.0),), [5, 6]),
        ('f3', (QVector3D(5.0, 6.0, 7.0),), [5, 6, 7]),
        ('f4', (QVector4D(5.0, 6.0, 7.0, 8.0),), [5, 6, 7, 8]),
        ('f4', (QColor(255, 0, 51, 255),), [1, 0, .2, 1]),
        ('f2', (QPoint(3, 4),), [3, 4]),
        ('f2', (QPointF(.5, 1.5),), [.5, 1.5]),
        ('f2', (QSize(7, 8),), [7, 8]),
        ('f2', (QSizeF(.25, .5),), [.25, .5]),
        ('m4', (whole,), [each for at in range(4)
                          for each in range(at, 16, 4)]),
        ('m3', (small,), [each for at in range(3)
                          for each in range(at, 9, 3)]),
        ('m3', (QTransform(1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0),),
         [1, 2, 3, 4, 5, 6, 7, 8, 9])]
    for name, values, wanted in rows:
      with self.subTest(name=name, values=values):
        program.setUniformValue(name, *values)
        self.assertNear(held(name, len(wanted)), wanted, name)
        zeros = [0.0] * len(wanted)
        getattr(self.one, {1: 'glUniform1fv', 2: 'glUniform2fv',
                           3: 'glUniform3fv', 4: 'glUniform4fv'}.get(
                               len(wanted), 'glUniformMatrix3fv' if len(
                                   wanted) == 9 else 'glUniformMatrix4fv'))(
            program.uniformLocation(name), 1, *((0,) if len(
                wanted) > 4 else ()), array.array('f', zeros))
        program.setUniformValue(program.uniformLocation(name), *values)
        self.assertNear(held(name, len(wanted)), wanted, name)
    program.setUniformValue('i1', 7)
    self.assertEqual(held('i1', 1, 'i'), [7])
    self.assertEqual(program.uniformLocation(QByteArray(b'none')), -1)
    first = self.one.glGetUniformLocation(program.programId(), 'row[1]')
    program.setUniformValueArray(
        'row', [QVector2D(1.0, 2.0), QVector2D(3.0, 4.0), QVector2D()])
    self.assertEqual(self.one.ask(
        'f', 2, 'glGetUniformfv', program.programId(), first), [3.0, 4.0])
    program.setUniformValueArray(
        'row', array.array('f', [9.0, 8.0, 7.0, 6.0, 5.0, 4.0]), 3, 2)
    self.assertEqual(self.one.ask(
        'f', 2, 'glGetUniformfv', program.programId(), first), [7.0, 6.0])
    program.release()
    self.assertEqual(self.one.wholes(0x8B8D), [0])

  def test_attributes(self) -> None:
    """The numbers of a vertex, one for all and one for each."""
    program = self.program()
    self.assertEqual(program.attributeLocation('place'), 2)
    self.assertEqual(program.attributeLocation(QByteArray(b'none')), -1)

    def held() -> List[float]:
      """Asks OpenGL for what the attribute holds."""
      return self.one.ask('f', 4, 'glGetVertexAttribfv', 2, 0x8626)

    for values, wanted in (
        ((1.5,), [1.5, 0, 0, 1]), ((1.0, 2.0), [1, 2, 0, 1]),
        ((1.0, 2.0, 3.0), [1, 2, 3, 1]),
        ((1.0, 2.0, 3.0, 4.0), [1, 2, 3, 4]),
        ((QVector2D(5.0, 6.0),), [5, 6, 0, 1]),
        ((QVector3D(5.0, 6.0, 7.0),), [5, 6, 7, 1]),
        ((QVector4D(5.0, 6.0, 7.0, 8.0),), [5, 6, 7, 8]),
        ((QColor(255, 0, 51, 255),), [1, 0, .2, 1])):
      for place in ('place', 2):
        with self.subTest(values=values, place=place):
          self.one.glVertexAttrib4f(2, 0.0, 0.0, 0.0, 0.0)
          program.setAttributeValue(place, *values)
          #  A driver may keep the last ones as they were, for a while.
          count = 1 if values == (1.5,) else len(
              wanted) - wanted[2:].count(0) - wanted[2:].count(1)
          self.assertNear(held()[:count], wanted[:count], str(values))
    places = array.array('f', [0.0] * 12)
    for place in ('place', 2):
      program.enableAttributeArray(place)
      self.assertEqual(self.one.ask(
          'i', 1, 'glGetVertexAttribiv', 2, 0x8622), [1])
      program.setAttributeArray(place, places, 3, 12)
      self.assertEqual([self.one.ask(
          'i', 1, 'glGetVertexAttribiv', 2, pname)[0] for pname in (
              0x8623, 0x8624, 0x8625)], [3, 12, 0x1406])
      program.setAttributeBuffer(place, 0x1406, 0, 2, 8)
      self.assertEqual([self.one.ask(
          'i', 1, 'glGetVertexAttribiv', 2, pname)[0] for pname in (
              0x8623, 0x8624)], [2, 8])
      program.disableAttributeArray(place)
      self.assertEqual(self.one.ask(
          'i', 1, 'glGetVertexAttribiv', 2, 0x8622), [0])
    program.setPatchVertexCount(4)
    self.assertEqual(program.patchVertexCount(), 4)
    program.setDefaultOuterTessellationLevels([1.0, 2.0, 3.0, 4.0])
    self.assertEqual([*program.defaultOuterTessellationLevels()],
                     [1.0, 2.0, 3.0, 4.0])
    program.setDefaultInnerTessellationLevels([5.0, 6.0])
    self.assertEqual([*program.defaultInnerTessellationLevels()], [5.0, 6.0])
    program.release()

  def test_buffer(self) -> None:
    """Filled, written into, read, lent and let go."""
    one = QOpenGLBuffer(QOpenGLBuffer.Type.VertexBuffer)
    self.assertEqual(one.type(), QOpenGLBuffer.Type.VertexBuffer)
    usage = QOpenGLBuffer.UsagePattern.DynamicDraw
    one.setUsagePattern(usage)
    self.assertEqual(one.usagePattern(), usage)
    self.assertFalse(one.isCreated())
    self.assertTrue(one.create())
    self.assertTrue(one.isCreated())
    self.assertTrue(one.bind())
    self.assertEqual(self.one.wholes(0x8894), [one.bufferId()])
    one.allocate(b'abcdefgh', 8)
    self.assertEqual(one.size(), 8)
    one.write(2, b'XY', 2)
    room = bytearray(8)
    self.assertTrue(one.read(0, room, 8))
    self.assertEqual(bytes(room), b'abXYefgh')
    with self.assertRaises(ValueError):
      one.allocate(b'short', 80)
    where = one.map(QOpenGLBuffer.Access.ReadWrite)
    self.assertEqual(ctypes.string_at(where, 4), b'abXY')
    ctypes.memmove(where, b'1234', 4)
    self.assertTrue(one.unmap())
    where = one.mapRange(4, 2, QOpenGLBuffer.RangeAccessFlag.RangeRead)
    self.assertEqual(ctypes.string_at(where, 2), b'ef')
    self.assertTrue(one.unmap())
    self.assertTrue(one.read(0, room, 8))
    self.assertEqual(bytes(room), b'1234efgh')
    other = QOpenGLBuffer(one)
    self.assertEqual(other.bufferId(), one.bufferId())
    one.release()
    self.assertEqual(self.one.wholes(0x8894), [0])
    number = one.bufferId()
    one.destroy()
    self.assertEqual(self.one.glIsBuffer(number), 0)

  def test_frame(self) -> None:
    """What is drawn on it comes back as an image, and goes to another."""
    shape = QOpenGLFramebufferObjectFormat()
    depth = QOpenGLFramebufferObject.Attachment.CombinedDepthStencil
    shape.setAttachment(depth)
    shape.setInternalTextureFormat(0x8058)
    self.assertEqual(shape.attachment(), depth)
    self.assertEqual(shape.internalTextureFormat(), 0x8058)
    self.assertTrue(QOpenGLFramebufferObject.hasOpenGLFramebufferObjects())
    self.assertTrue(QOpenGLFramebufferObject.hasOpenGLFramebufferBlit())
    one = QOpenGLFramebufferObject(QSize(8, 6), shape)
    self.assertTrue(one.isValid())
    self.assertEqual((one.width(), one.height()), (8, 6))
    self.assertEqual(one.size(), QSize(8, 6))
    self.assertEqual(one.attachment(), depth)
    self.assertEqual(one.format(), shape)
    self.assertTrue(one.bind())
    self.assertTrue(one.isBound())
    self.assertEqual(self.one.wholes(0x8CA6), [one.handle()])
    self.one.glClearColor(0.0, 1.0, 0.0, 1.0)
    self.one.glClear(0x4000)
    self.one.glEnable(0x0C11)
    self.one.glScissor(0, 0, 8, 1)
    self.one.glClearColor(1.0, 0.0, 0.0, 1.0)
    self.one.glClear(0x4000)
    self.one.glDisable(0x0C11)
    image = one.toImage()
    self.assertEqual(image.size(), QSize(8, 6))
    self.assertEqual(image.pixelColor(3, 0), GREEN)
    self.assertEqual(image.pixelColor(3, 5), QColor(255, 0, 0))
    self.assertEqual(one.toImage(False).pixelColor(3, 0), QColor(255, 0, 0))
    one.addColorAttachment(4, 4)
    self.assertEqual(len(one.textures()), 2)
    self.assertEqual([*one.sizes()], [QSize(8, 6), QSize(4, 4)])
    self.assertTrue(one.release())
    other = QOpenGLFramebufferObject(4, 3)
    QOpenGLFramebufferObject.blitFramebuffer(
        other, QRect(0, 0, 4, 3), one, QRect(0, 2, 4, 3))
    self.assertEqual(other.toImage().pixelColor(1, 1), GREEN)
    number = other.takeTexture()
    self.assertEqual(self.one.glIsTexture(number), 1)
    self.one.glDeleteTextures(1, array.array('I', [number]))
    self.assertTrue(QOpenGLFramebufferObject.bindDefault())

  def dots(self, one: QOpenGLTexture, count: int, level: int = 0) -> bytes:
    """Gives the dots of a texture."""
    room = bytearray(count * 4)
    self.one.glPixelStorei(0x0D05, 1)
    self.one.glGetTextureImage(
        one.textureId(), level, 0x1908, 0x1401, len(room), room)
    return bytes(room)

  def test_texture(self) -> None:
    """Made step by step, and of an image."""
    kind = QOpenGLTexture
    one = kind(kind.Target.Target2D)
    self.assertEqual(one.target(), kind.Target.Target2D)
    self.assertTrue(one.create())
    one.setFormat(kind.TextureFormat.RGBA8_UNorm)
    one.setSize(2, 2)
    one.setMipLevels(2)
    self.assertEqual((one.width(), one.height(), one.mipLevels()), (2, 2, 2))
    self.assertEqual(one.maximumMipLevels(), 2)
    self.assertFalse(one.isStorageAllocated())
    one.allocateStorage(kind.PixelFormat.RGBA, kind.PixelType.UInt8)
    self.assertTrue(one.isStorageAllocated())
    data = bytes(range(16))
    one.setData(0, kind.PixelFormat.RGBA, kind.PixelType.UInt8, data)
    self.assertEqual(self.dots(one, 4), data)
    one.setData(1, kind.PixelFormat.RGBA, kind.PixelType.UInt8, b'ABCD')
    self.assertEqual(self.dots(one, 1, 1), b'ABCD')
    with self.assertRaises(ValueError):
      one.setData(0, kind.PixelFormat.RGBA, kind.PixelType.UInt8, b'short')
    options = QOpenGLPixelTransferOptions()
    options.setAlignment(1)
    options.setSkipPixels(1)
    options.setRowLength(3)
    self.assertEqual((options.alignment(), options.skipPixels(),
                      options.rowLength()), (1, 1, 3))
    one.setData(0, kind.PixelFormat.RGBA, kind.PixelType.UInt8,
                bytes(range(24)), options)
    self.assertEqual(
        self.dots(one, 4), bytes((*range(4, 12), *range(16, 24))))
    one.bind(1)
    self.assertTrue(one.isBound(1))
    self.assertEqual(
        kind.boundTextureId(1, kind.BindingTarget.BindingTarget2D),
        one.textureId())
    one.release(1)
    self.assertFalse(one.isBound(1))
    #  Qt adds GL_TEXTURE0 twice as it goes back to the unit it was at.
    self.assertIn(self.one.glGetError(), (0, 0x0500))
    self.one.glActiveTexture(0x84C0)
    one.generateMipMaps()
    number = one.textureId()
    one.destroy()
    self.assertEqual(self.one.glIsTexture(number), 0)

  def test_settings_of_a_texture(self) -> None:
    """Each is read back, and OpenGL has it."""
    kind = QOpenGLTexture
    image = QImage(4, 4, QImage.Format.Format_RGBA8888)
    image.fill(GREEN)
    one = kind(image)
    self.assertTrue(one.isCreated())
    self.assertEqual((one.width(), one.height()), (4, 4))
    self.assertEqual(self.dots(one, 16), bytes((0, 255, 0, 255)) * 16)
    self.assertEqual(self.dots(one, 1, 2), bytes((0, 255, 0, 255)))

    def held(pname: int, letter: str = 'i') -> Any:
      """Asks OpenGL for a setting."""
      return self.one.ask(letter, 1, 'glGetTextureParameter%sv' % letter,
                          one.textureId(), pname)[0]

    rows: List[Tuple[str, Any, int]] = [
        ('MinificationFilter', kind.Filter.Nearest, 0x2801),
        ('MagnificationFilter', kind.Filter.Linear, 0x2800),
        ('ComparisonFunction', kind.ComparisonFunction.CompareLess, 0x884D),
        ('ComparisonMode', kind.ComparisonMode.CompareRefToTexture, 0x884C),
        ('MipBaseLevel', 1, 0x813C), ('MipMaxLevel', 2, 0x813D)]
    for name, value, pname in rows:
      getattr(one, 'set' + name)(value)
      self.assertEqual(getattr(one, name[0].lower() + name[1:])(), value)
      self.assertEqual(held(pname), getattr(value, 'value', value), name)
    for name, value, pname in (('MinimumLevelOfDetail', 1.0, 0x813A),
                               ('MaximumLevelOfDetail', 2.0, 0x813B)):
      getattr(one, 'set' + name)(value)
      self.assertEqual(getattr(one, name[0].lower() + name[1:])(), value)
      self.assertEqual(held(pname, 'f'), value, name)
    one.setLevelofDetailBias(.5)
    self.assertEqual(one.levelofDetailBias(), .5)
    way = kind.CoordinateDirection.DirectionT
    one.setWrapMode(kind.WrapMode.Repeat)
    one.setWrapMode(way, kind.WrapMode.ClampToEdge)
    self.assertEqual(one.wrapMode(way), kind.WrapMode.ClampToEdge)
    self.assertEqual((held(0x2802), held(0x2803)), (0x2901, 0x812F))
    one.setBorderColor(.25, .5, .75, 1.0)
    self.assertNear(self.one.ask(
        'f', 4, 'glGetTextureParameterfv', one.textureId(), 0x1004),
        [.25, .5, .75, 1.0], 'border')
    one.setSwizzleMask(
        kind.SwizzleComponent.SwizzleRed, kind.SwizzleValue.GreenValue)
    self.assertEqual(one.swizzleMask(kind.SwizzleComponent.SwizzleRed),
                     kind.SwizzleValue.GreenValue)
    self.assertEqual(held(0x8E42), 0x1904)
    view = one.createTextureView(
        kind.Target.Target2D, kind.TextureFormat.RGBA8_UNorm, 0, 0, 0, 0)
    if view is not None:
      self.assertTrue(view.isTextureView())
      self.assertEqual(self.dots(view, 16), self.dots(one, 16))
    self.assertTrue(kind.hasFeature(kind.Feature.NPOTTextures))

  def test_state_of_arrays(self) -> None:
    """What the arrays of a drawing are is kept, and taken again."""
    one = QOpenGLVertexArrayObject()
    self.assertTrue(one.create())
    self.assertTrue(one.isCreated())
    one.bind()
    self.assertEqual(self.one.wholes(0x85B5), [one.objectId()])
    one.release()
    self.assertEqual(self.one.wholes(0x85B5), [0])
    binder = QOpenGLVertexArrayObject.Binder(one)
    self.assertEqual(self.one.wholes(0x85B5), [one.objectId()])
    binder.release()
    self.assertEqual(self.one.wholes(0x85B5), [0])
    one.destroy()
    self.assertFalse(one.isCreated())

  def test_painted(self) -> None:
    """A QPainter draws on a frame, and a texture is set down on it."""
    frame = QOpenGLFramebufferObject(
        16, 12, QOpenGLFramebufferObject.Attachment.CombinedDepthStencil)
    self.assertTrue(frame.bind())
    one = QOpenGLPaintDevice(QSize(16, 12))
    self.assertEqual(one.size(), QSize(16, 12))
    self.assertIsNotNone(one.context())
    one.setDotsPerMeterX(1000.0)
    self.assertEqual(one.dotsPerMeterX(), 1000.0)
    self.assertFalse(one.paintFlipped())
    painter = QPainter(one)
    painter.fillRect(0, 0, 16, 12, QColor(255, 255, 255))
    painter.fillRect(2, 2, 4, 4, GREEN)
    painter.end()
    image = frame.toImage()
    self.assertEqual(image.pixelColor(3, 3), GREEN)
    self.assertEqual(image.pixelColor(10, 10), QColor(255, 255, 255))
    small = QImage(2, 2, QImage.Format.Format_RGBA8888)
    small.fill(QColor(255, 0, 0))
    texture, setter = QOpenGLTexture(small), QOpenGLTextureBlitter()
    self.assertTrue(setter.create())
    self.assertTrue(setter.isCreated())
    self.assertTrue(frame.bind())
    self.one.glViewport(0, 0, 16, 12)
    self.one.glDisable(0x0BE2)
    setter.bind()
    setter.blit(
        texture.textureId(), QOpenGLTextureBlitter.targetTransform(
            QRectF(8.0, 6.0, 4.0, 4.0), QRect(0, 0, 16, 12)),
        QOpenGLTextureBlitter.Origin.OriginTopLeft)
    setter.release()
    image = frame.toImage()
    self.assertEqual(image.pixelColor(9, 7), QColor(255, 0, 0))
    self.assertEqual(image.pixelColor(13, 7), QColor(255, 255, 255))
    setter.destroy()
    self.assertTrue(frame.release())

  def test_clocks(self) -> None:
    """How long OpenGL works."""
    one = QOpenGLTimerQuery()
    self.assertTrue(one.create())
    one.begin()
    self.one.glClear(0x4000)
    one.end()
    self.assertGreaterEqual(one.waitForResult(), 0)
    self.assertTrue(one.isResultAvailable())
    self.assertGreater(one.waitForTimestamp(), 0)
    one.destroy()
    mark = QOpenGLTimerQuery()
    self.assertTrue(mark.create())
    mark.recordTimestamp()
    self.assertGreater(mark.waitForResult(), 0)
    mark.destroy()
    other = QOpenGLTimeMonitor()
    other.setSampleCount(3)
    self.assertEqual(other.sampleCount(), 3)
    self.assertTrue(other.create())
    self.assertEqual(len(other.objectIds()), 3)
    self.assertEqual([other.recordSample() for _ in range(3)], [0, 1, 2])
    samples = [*other.waitForSamples()]
    self.assertEqual(sorted(samples), samples)
    self.assertEqual([*other.waitForIntervals()], [
        two - one for one, two in zip(samples, samples[1:])])
    other.reset()
    other.destroy()

  def test_book(self) -> None:
    """What happened is written down, where the context keeps a book."""
    one, told = QOpenGLDebugLogger(), []
    if not one.initialize():
      self.skipTest('this context keeps no book')
    one.messageLogged.connect(lambda each: told.append(each.message()))
    mode = QOpenGLDebugLogger.LoggingMode.SynchronousLogging
    one.startLogging(mode)
    self.assertTrue(one.isLogging())
    self.assertEqual(one.loggingMode(), mode)
    self.assertGreater(one.maximumMessageLength(), 10)
    one.enableMessages()
    one.logMessage(QOpenGLDebugMessage.createApplicationMessage('hay'))
    one.pushGroup('group')
    one.popGroup()
    one.stopLogging()
    self.assertFalse(one.isLogging())
    self.assertIn('hay', told)

  def tearDown(self) -> None:
    """No call has left an error behind."""
    self.one.context.makeCurrent(self.one.surface)
    gc.collect()
    self.assertEqual(self.one.glGetError(), 0)
    super().tearDown()
