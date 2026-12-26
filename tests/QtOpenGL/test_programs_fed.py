"""
TestProgramsFed hands a QOpenGLShaderProgram the numbers of its corners and
its own, from memory and from vectors, keeps programs in a store, and reads
the book OpenGL keeps of what happened. By hand, as OpenGL is asked for each.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import gc
import glob
import os
import sys
import unittest
from typing import Any, List

from cutienator.QtCore import QByteArray, QCoreApplication, Qt
from cutienator.QtGui import QVector2D, QVector3D, QVector4D
from cutienator.QtOpenGL import QOpenGLBuffer, QOpenGLDebugLogger
from cutienator.QtOpenGL import QOpenGLDebugMessage, QOpenGLShader
from cutienator.QtOpenGL import QOpenGLShaderProgram, QOpenGLTimerQuery

from tests.in_folder import InFolder
from tests.open_gl import OpenGLTest, Version

CORNER, COLOUR = (QOpenGLShader.ShaderTypeBit.Vertex,
                  QOpenGLShader.ShaderTypeBit.Fragment)
VERTEX = """#version 120
uniform int one; uniform int many[3]; uniform vec2 pairs[3];
attribute vec4 place; attribute mat2 turned;
void main() {
  gl_Position = place + vec4(turned * pairs[0], pairs[1] + pairs[2])
      + vec4(float(one + many[0] + many[1] * many[2]));
}
"""
FRAGMENT = """#version 120
void main() { gl_FragColor = vec4(1.0, 0.5, 0.25, 1.0); }
"""
Message = QOpenGLDebugMessage
Source, Sort, Weight = Message.Source, Message.Type, Message.Severity


class TestProgramsFed(OpenGLTest, InFolder):
  """Programs, what is handed to them, and the book of OpenGL."""

  def setUp(self) -> None:
    """A context with all functions OpenGL ever had."""
    super().setUp()
    names = {each.name: each for each in self.versions}
    self.one = names.get('QOpenGLFunctions_4_5_Compatibility', None)
    if self.one is None:
      raise unittest.SkipTest('there is no OpenGL 4.5 here')
    self.assertTrue(self.one.context.makeCurrent(self.one.surface))
    while self.one.glGetError():
      pass

  def tearDown(self) -> None:
    """No call has left an error behind."""
    self.one.context.makeCurrent(self.one.surface)
    gc.collect()
    self.assertEqual(self.one.glGetError(), 0)
    super().tearDown()

  def program(self) -> QOpenGLShaderProgram:
    """Gives a program in use, its corners at places of the test."""
    one = QOpenGLShaderProgram()
    self.assertTrue(one.addShaderFromSourceCode(CORNER, VERTEX), one.log())
    self.assertTrue(one.addShaderFromSourceCode(COLOUR, FRAGMENT), one.log())
    one.bindAttributeLocation(QByteArray(b'place'), 5)
    one.bindAttributeLocation(QByteArray(b'turned'), 1)
    self.assertTrue(one.link(), one.log())
    self.assertEqual(
        (one.attributeLocation('place'), one.attributeLocation('turned')),
        (5, 1))
    self.assertTrue(one.bind())
    self.addCleanup(self.one.glUseProgram, 0)
    return one

  def corner(self, place: int, name: int, kind: str = 'i',
             count: int = 1) -> Any:
    """Asks OpenGL for what it knows of a number of the corners."""
    held = self.one.ask(
        kind, count, 'glGetVertexAttrib%sv' % kind, place, name)
    return held if count > 1 else held[0]

  def test_corners_from_memory(self) -> None:
    """Has OpenGL read the corners from memory: from where, how many of what,
    and how far apart."""
    one = self.program()
    small = array.array('B', range(24))
    vectors = (QVector2D(1.5, 2.5), QVector3D(3.5, 4.5, 5.5),
               QVector4D(6.5, 7.5, 8.5, 9.5))
    asked = (0x8623, 0x8624, 0x8625, 0x886A)
    try:
      for place in (5, 'place'):
        for count, vector in enumerate(vectors, 2):
          with self.subTest(place=place, count=count):
            one.setAttributeArray(place, vector)
            self.assertEqual([self.corner(5, name) for name in asked],
                             [count, 0, 0x1406, 0])
            self.assertEqual(
                self.one.ask('Q', 1, 'glGetVertexAttribPointerv', 5, 0x8645),
                [vector.uglySide.getAddress()])
            one.setAttributeArray(place, vector, 32 + count)
            self.assertEqual(self.corner(5, 0x8624), 32 + count)
        #  Whole numbers, that OpenGL takes as parts of one.
        one.setAttributeArray(place, 0x1401, small, 3, 7)
        self.assertEqual([self.corner(5, name) for name in asked],
                         [3, 7, 0x1401, 1])
        self.assertEqual(
            self.one.ask('Q', 1, 'glGetVertexAttribPointerv', 5, 0x8645),
            [small.buffer_info()[0]])
        one.setAttributeArray(place, 0x1403, small, 2)
        self.assertEqual([self.corner(5, name) for name in asked],
                         [2, 0, 0x1403, 1])
    finally:
      one.setAttributeArray(5, 0, 4)
    self.assertEqual(
        self.one.ask('Q', 1, 'glGetVertexAttribPointerv', 5, 0x8645), [0])

  def test_corners_from_a_vector_that_goes(self) -> None:
    """Draws a dot from a vector the program let go of: OpenGL reads there
    each time it draws, so it has to be there as long."""
    one = self.program()
    self.one.glViewport(0, 0, 200, 100)
    one.enableAttributeArray(5)
    try:
      for place in (5, 'place'):
        for kind, count, deep in ((QVector2D, 2, 0.5), (QVector3D, 3, 0.625),
                                  (QVector4D, 4, 0.625)):
          with self.subTest(place=place, kind=kind.__name__):
            given = (0.5, -0.5, 0.25, 1.0)[:count]
            one.setAttributeArray(place, kind(*given))
            gc.collect()
            others = [kind(*given[::-1]) for _ in range(50)]
            room = array.array('f', [0.0] * 8)
            self.one.glFeedbackBuffer(8, 0x0601, room)
            self.one.glRenderMode(0x1C01)
            self.one.glDrawArrays(0, 0, 1)
            self.assertEqual(self.one.glRenderMode(0x1C00), 4)
            self.assertEqual([*room[:4]], [0x0701, 150.0, 25.0, deep])
            self.assertEqual(len(others), 50)
    finally:
      one.disableAttributeArray(5)
      one.setAttributeArray(5, 0, 4)

  def test_corners_all_the_same(self) -> None:
    """Hands over columns of numbers that all corners have."""
    one = self.program()
    for place in (1, 'turned'):
      for rows in (2, 4, 3):
        with self.subTest(place=place, rows=rows):
          for at in (1, 2, 3):
            self.one.glVertexAttrib4f(at, 0.0, 0.0, 0.0, 0.0)
          data = array.array('f', [at + 0.5 for at in range(2 * rows)])
          one.setAttributeValue(place, data, 2, rows)
          held = [self.corner(at, 0x8626, 'f', 4) for at in (1, 2, 3)]
          self.assertEqual(held[0][:rows], [*data[:rows]])
          self.assertEqual(held[1][:rows], [*data[rows:]])
          self.assertEqual(held[2], [0.0] * 4)
          with self.assertRaises(ValueError):
            one.setAttributeValue(place, data[1:], 2, rows)

  def test_its_own_numbers(self) -> None:
    """Hands over whole numbers, one and several, and pairs."""
    one = self.program()

    def held(name: str, kind: str = 'i', count: int = 1) -> List[Any]:
      """Asks OpenGL for what a number holds."""
      place = self.one.glGetUniformLocation(one.programId(), name)
      return self.one.ask(
          kind, count, 'glGetUniform%sv' % kind, one.programId(), place)

    one.setUniformValue(one.uniformLocation('one'), -2147483647)
    self.assertEqual(held('one'), [-2147483647])
    for name in (one.uniformLocation('many'), 'many'):
      data = array.array('i', (7, -8, 9))
      one.setUniformValueArray(name, data, 3)
      self.assertEqual([held('many[%d]' % at)[0] for at in range(3)],
                       [7, -8, 9])
      one.setUniformValueArray(name, array.array('i', (1, 2)), 2)
      self.assertEqual([held('many[%d]' % at)[0] for at in range(3)],
                       [1, 2, 9])
      with self.assertRaises(ValueError):
        one.setUniformValueArray(name, data, 4)
    one.setUniformValueArray(
        one.uniformLocation('pairs'),
        array.array('f', (0.5, 1.5, 2.5, 3.5, 4.5, 5.5)), 3, 2)
    self.assertEqual([held('pairs[%d]' % at, 'f', 2) for at in range(3)],
                     [[0.5, 1.5], [2.5, 3.5], [4.5, 5.5]])
    self.assertEqual(
        one.maxGeometryOutputVertices(), self.one.wholes(0x8DE0)[0])
    self.assertGreaterEqual(one.maxGeometryOutputVertices(), 256)

  def test_kept_in_a_store(self) -> None:
    """Makes programs whose shaders may be kept in a store of files."""
    self.write('a.vert', VERTEX.encode())
    self.write('wrong.frag', b'this is no shader')
    key = Qt.ApplicationAttribute.AA_DisableShaderDiskCache
    had = QCoreApplication.testAttribute(key)
    self.addCleanup(QCoreApplication.setAttribute, key, had)
    before = os.environ.get('XDG_CACHE_HOME')
    os.environ['XDG_CACHE_HOME'] = self.folder
    self.addCleanup(
        lambda: os.environ.pop('XDG_CACHE_HOME') if before is None
        else os.environ.update(XDG_CACHE_HOME=before))
    #  Without a store each shader is made at once. With one Qt keeps the
    #  text until the program is linked; only on Linux the store is told to
    #  be in the folder of this test. Qt looks once for each context.
    for isOff in (True, False) if sys.platform == 'linux' else (True,):
      with self.subTest(isOff=isOff):
        QCoreApplication.setAttribute(key, isOff)
        asker = Version('QOpenGLFunctions_4_5_Compatibility')
        self.assertTrue(asker.open())
        if not isOff and asker.wholes(0x87FE) == [0]:
          self.skipTest('this OpenGL gives no program that can be kept')
        one = QOpenGLShaderProgram()
        self.assertTrue(one.addCacheableShaderFromSourceFile(
            CORNER, 'a.vert'), one.log())
        self.assertEqual(len(one.shaders()), int(isOff))
        self.assertTrue(one.addCacheableShaderFromSourceCode(
            COLOUR, QByteArray(FRAGMENT.encode())), one.log())
        self.assertEqual(len(one.shaders()), 2 * int(isOff))
        self.assertTrue(one.link(), one.log())
        self.assertGreaterEqual(one.attributeLocation('place'), 0)
        self.assertTrue(one.bind())
        one.setUniformValue(one.uniformLocation('one'), 12)
        self.assertEqual(asker.ask(
            'i', 1, 'glGetUniformiv', one.programId(),
            one.uniformLocation('one')), [12])
        one.release()
        #  The store has it now, and has nothing where it is off.
        kept = [name for name in glob.glob(
            self.folder + '/**/qtshadercache-*/*', recursive=True)]
        self.assertEqual(len(kept), int(not isOff))
        self.assertFalse(QOpenGLShaderProgram(
            ).addCacheableShaderFromSourceFile(CORNER, 'none.vert'))
        other = QOpenGLShaderProgram()
        self.assertEqual(other.addCacheableShaderFromSourceFile(
            COLOUR, 'wrong.frag'), not isOff)
        self.assertFalse(other.addCacheableShaderFromSourceCode(
            CORNER, QByteArray(b'neither is this')) and other.link())
        self.assertNotEqual(other.log(), '')
        self.assertEqual(asker.glGetError(), 0)
        del one, other
        gc.collect()
        asker.close()

  def test_a_shader_of_bytes(self) -> None:
    """Makes a shader of the bytes of its text."""
    one = QOpenGLShader(COLOUR)
    self.assertFalse(one.compileSourceCode(QByteArray(b'no shader')))
    self.assertTrue(one.compileSourceCode(QByteArray(FRAGMENT.encode())))
    self.assertTrue(one.isCompiled())
    #  Qt puts lines of its own behind the first one.
    first, second = FRAGMENT.encode().splitlines()
    self.assertTrue(bytes(one.sourceCode()).startswith(first))
    self.assertIn(second, bytes(one.sourceCode()))

  def test_buffers_and_clocks(self) -> None:
    """Gives a buffer room, has two change, and lets go what is bound."""
    kind = QOpenGLBuffer.Type
    one, other = QOpenGLBuffer(kind.VertexBuffer), QOpenGLBuffer(
        kind.IndexBuffer)
    self.assertTrue(one.create() and other.create())
    names = one.bufferId(), other.bufferId()
    self.assertTrue(one.bind() and other.bind())
    one.allocate(1234)
    other.allocate(56)
    self.assertEqual((one.size(), other.size()), (1234, 56))
    one.swap(other)
    self.assertEqual((one.bufferId(), other.bufferId()), names[::-1])
    self.assertEqual((one.type(), other.type()),
                     (kind.IndexBuffer, kind.VertexBuffer))
    self.assertEqual((one.size(), other.size()), (56, 1234))
    self.assertEqual(
        (self.one.wholes(0x8894)[0], self.one.wholes(0x8895)[0]), names)
    QOpenGLBuffer.release(kind.VertexBuffer)
    self.assertEqual(
        (self.one.wholes(0x8894)[0], self.one.wholes(0x8895)[0]),
        (0, names[1]))
    QOpenGLBuffer.release(kind.IndexBuffer)
    self.assertEqual(self.one.wholes(0x8895), [0])
    clock = QOpenGLTimerQuery()
    self.assertEqual(clock.objectId(), 0)
    self.assertTrue(clock.create())
    clock.begin()
    self.assertEqual(self.one.ask(
        'i', 1, 'glGetQueryiv', 0x88BF, 0x8865), [clock.objectId()])
    self.assertGreater(clock.objectId(), 0)
    clock.end()

  def test_a_message(self) -> None:
    """Makes messages for the book, and compares, copies and swaps them."""
    given = ('a word', 17, Weight.HighSeverity, Sort.PortabilityType)

    def held(message: Message) -> Any:
      """Gives all a message says."""
      return (message.message(), message.id(), message.severity(),
              message.type(), message.source())

    one = Message.createThirdPartyMessage(*given)
    self.assertEqual(held(one), (*given, Source.ThirdPartySource))
    plain = Message.createThirdPartyMessage('plain')
    self.assertEqual(held(plain), (
        'plain', 0, Weight.NotificationSeverity, Sort.OtherType,
        Source.ThirdPartySource))
    empty = Message()
    self.assertEqual(held(empty), (
        '', 0, Weight.InvalidSeverity, Sort.InvalidType,
        Source.InvalidSource))
    same = Message.createThirdPartyMessage(*given)
    self.assertTrue(one == same)
    self.assertFalse(one != same)
    others = [Message.createApplicationMessage(*given)]
    for at, value in enumerate((
        'a ward', 18, Weight.LowSeverity, Sort.MarkerType)):
      others.append(Message.createThirdPartyMessage(
          *given[:at], value, *given[at + 1:]))
    for other in others:
      self.assertFalse(one == other)
      self.assertTrue(one != other)
    copied = Message(one)
    self.assertNotEqual(
        copied.uglySide.getAddress(), one.uglySide.getAddress())
    self.assertEqual(held(copied), held(one))
    copied.swap(plain)
    self.assertEqual(held(plain), held(one))
    self.assertEqual((copied.message(), copied.id()), ('plain', 0))

  def test_the_book(self) -> None:
    """Has only some messages written down, by their number, where they come
    from, what they are and how much they weigh."""
    book = QOpenGLDebugLogger()
    if not book.initialize():
      self.skipTest('this context keeps no book')
    #  A context for users keeps its book closed until it is asked.
    self.one.glEnable(0x92E0)
    self.addCleanup(self.one.glDisable, 0x92E0)
    make = Message.createApplicationMessage

    def kept(*messages: Message) -> List[Message]:
      """Logs messages, and gives those the book has."""
      for message in messages:
        book.logMessage(message)
      return [*book.loggedMessages()]

    book.pushGroup('of this test')
    kept()
    low = make('low', 7, Weight.LowSeverity, Sort.OtherType)
    high = make('high', 8, Weight.HighSeverity, Sort.ErrorType)
    third = Message.createThirdPartyMessage(
        'third', 7, Weight.LowSeverity, Sort.OtherType)
    each = low, high, third
    anySource, anyType = Source.AnySource, Sort.AnyType
    book.enableMessages()
    self.assertEqual(kept(*each), [low, high, third])
    self.assertEqual(kept(), [])
    book.disableMessages(anySource, anyType, Weight.LowSeverity)
    self.assertEqual(kept(*each), [high])
    book.enableMessages(
        Source.ThirdPartySource, Sort.OtherType, Weight.LowSeverity)
    self.assertEqual(kept(*each), [high, third])
    book.disableMessages(anySource, Sort.ErrorType)
    self.assertEqual(kept(*each), [third])
    book.enableMessages([7], Source.ApplicationSource, Sort.OtherType)
    self.assertEqual(kept(*each), [low, third])
    book.disableMessages([7, 8], Source.ThirdPartySource, anyType)
    self.assertEqual(kept(*each), [low])
    book.disableMessages()
    self.assertEqual(kept(*each), [])
    book.enableMessages([8])
    self.assertEqual(kept(*each), [high])
    book.popGroup()
    kept()
    heard = []
    book.messageLogged.connect(heard.append)
    book.messageLogged.emit(third)
    self.assertEqual(heard, [third])
    #  And Qt tells it, of each message as it comes.
    book.enableMessages()
    book.startLogging(QOpenGLDebugLogger.LoggingMode.SynchronousLogging)
    try:
      book.logMessage(low)
      book.logMessage(high)
    finally:
      book.stopLogging()
    self.assertEqual(heard, [third, low, high])
    book.messageLogged.disconnect(heard.append)
