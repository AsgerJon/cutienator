"""
The ledger's P207: the classes of OpenGL. A whole number stays one, rows of
numbers are a matrix, a list of texts is the source of a shader, what a
version of OpenGL has is called on what Qt gives for that version, and a call
OpenGL is not ready for raises where it ended the program. OpenGL needs a
display, so where a call reaches OpenGL a stand-in answers for it, as in
'test_ledger_p180_gl_memory'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import ctypes
import gc
import os
import unittest
import weakref
from typing import TYPE_CHECKING
from unittest import mock

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator import QtGui, QtOpenGL  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QSize, Qt  # NOQA
from cutienator.QtGui import QGuiApplication, QMatrix4x4  # NOQA
from cutienator.QtGui import QOpenGLContext  # NOQA
from cutienator.QtOpenGL import QOpenGLShaderProgram  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


class _Side:
  """Stands in for the Ugly of an object of OpenGL, which needs a display:
  it notes the rituals called, and the memory a matrix or a text is in."""

  def __init__(self, floats: int = 0) -> None:
    """Nothing called yet; 'floats' are read where the last argument of a
    ritual says."""
    self.floats, self.asked, self.seen = floats, [], []

  def call(self, name: str, *args: Any) -> Any:
    """Notes the call."""
    self.asked.append(name)
    if self.floats:
      self.seen = (ctypes.c_float * self.floats).from_address(args[-1])[:]
    return 0


class TestOpenGL(unittest.TestCase):
  """Calls C++ takes, and calls that ended the program."""

  @classmethod
  def setUpClass(cls) -> None:
    """Qt's classes of a graphical program need an application."""
    cls.app = QGuiApplication.instance() or QGuiApplication(['p207'])

  @staticmethod
  def _program(floats: int = 0) -> Tuple[QOpenGLShaderProgram, _Side]:
    """A QOpenGLShaderProgram on a stand-in, and the stand-in."""
    program = QOpenGLShaderProgram.__new__(QOpenGLShaderProgram)
    side = program.__ugly_side__ = _Side(floats)
    return program, side

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  UNIFORMS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_whole_number_stays_whole(self) -> None:
    """'program.setUniformValue(b'texture', 0)' reaches the form of a whole
    number, as with a str for the name: OpenGL takes no float for a sampler.
    A float goes to the form of a float."""
    program, side = self._program()
    for name in ('x', b'x'):
      for value, form in ((0, 'i'), (5, 'i'), (True, 'i'),
                          (Qt.GlobalColor.red, 'i'), (1.5, 'f'), (2., 'f')):
        with self.subTest(name=name, value=value):
          program.setUniformValue(name, value)
          self.assertEqual(side.asked[-1], 'ritual_ZN20QOpenGLShaderProgram1'
                                           '5setUniformValueEPKc%s' % form)

  def test_rows_of_numbers_are_a_matrix(self) -> None:
    """2, 3 or 4 rows of as many numbers are 'const GLfloat value[N][N]' of
    C++, handed over in the order they are written in."""
    for size in (2, 3, 4):
      program, side = self._program(size * size)
      rows = [[size * i + j + .5 for j in range(size)] for i in range(size)]
      flat = [each for row in rows for each in row]
      for given in (rows, tuple(map(tuple, rows)), tuple(rows)):
        for name, word in (('m', 'EPKc'), (b'm', 'EPKc'), (4, 'Ei')):
          with self.subTest(size=size, name=name, given=type(given)):
            side.seen = []
            program.setUniformValue(name, given)
            self.assertEqual(
                side.asked[-1], 'ritual_ZN20QOpenGLShaderProgram15setUniform'
                                'Value%sPA%d_Kf' % (word, size))
            self.assertEqual(side.seen, flat)

  def test_rows_that_are_no_matrix(self) -> None:
    """Rows of another count, and what is no number, reach nothing."""
    program, side = self._program()
    for error, given in (
        (ValueError, ()), (ValueError, ((1.,),)),
        (ValueError, ((1., 0.), (0.,))), (ValueError, ((1., 0.),) * 3),
        (ValueError, ((1.,) * 5,) * 5), (TypeError, (1., 0., 0., 1.)),
        (TypeError, ((1., 'x'), (0., 1.))), (TypeError, ('ab', 'cd')),
        (TypeError, ((1., None), (0., 1.)))):
      for name in ('m', 4):
        with self.subTest(given=given, name=name):
          with self.assertRaises(error):
            program.setUniformValue(name, given)
    self.assertEqual(side.asked, [])

  def test_an_address_of_ints_is_one_of_ints(self) -> None:
    """An address handed to 'setUniformValueArray' with a count is that of
    ints, as its text says, not of matrices of four times the size; and None
    is refused where Qt reads."""
    program, side = self._program()
    values = array.array('i', [1, 2])
    for name, word in ((3, 'Ei'), ('x', 'EPKc'), (b'x', 'EPKc')):
      with self.subTest(name=name):
        for given in (values, values.buffer_info()[0]):
          program.setUniformValueArray(name, given, 2)
          self.assertEqual(
              side.asked[-1], 'ritual_ZN20QOpenGLShaderProgram20setUniform'
                              'ValueArray%sPKii' % word)
        before = len(side.asked)
        with self.assertRaises(ValueError):
          program.setUniformValueArray(name, None, 2)
        self.assertEqual(len(side.asked), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXTS OF A SHADER  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _shaderSource(part: Any, name: str) -> Tuple[Any, List[Any]]:
    """'glShaderSource' of a class on a stand-in, and the texts it saw."""
    functions = getattr(part, name).__new__(getattr(part, name))
    texts = []  # type: List[Any]

    def note(*args: Any) -> None:
      """Reads the texts as OpenGL does."""
      count, where = args[-3], args[-2]
      texts.append([each for each in (
          ctypes.c_char_p * count).from_address(where)])

    functions.__ugly_side__ = mock.Mock(call=note)
    return functions, texts

  def test_a_list_of_texts_is_a_source(self) -> None:
    """'glShaderSource' takes a list of texts, each a str or bytes, in every
    class that has it; one text by itself is refused, whose bytes OpenGL
    would take for addresses."""
    for part, name in ((QtGui, 'QOpenGLFunctions'),
                       (QtGui, 'QOpenGLExtraFunctions'),
                       (QtOpenGL, 'QOpenGLFunctions_2_0'),
                       (QtOpenGL, 'QOpenGLFunctions_4_5_Core')):
      functions, texts = self._shaderSource(part, name)
      with self.subTest(name=name), mock.patch.object(
          type(functions), '_callAs', create=True,
          new=lambda own, base, *given: own.__ugly_side__.call(*given)):
        functions.glShaderSource(
            1, 2, ['void main() {', b'}'], None)
        self.assertEqual(texts, [[b'void main() {', b'}']])
        for error, count, given in (
            (ValueError, 2, ['one']), (ValueError, 1, [None]),
            (ValueError, 1, None), (TypeError, 1, [5]),
            (TypeError, 1, 'void main() {}'),
            (TypeError, 1, b'void main() {}'),
            (TypeError, 1, bytearray(b'void main() {}')),
            (TypeError, 1, memoryview(b'void main() {}')),
            (TypeError, 1, ctypes.create_string_buffer(b'void main() {}'))):
          with self.assertRaises(error):
            functions.glShaderSource(1, count, given, None)
        self.assertEqual(len(texts), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FUNCTIONS OF A VERSION # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_of_the_version(self) -> None:
    """'QOpenGLVersionFunctionsFactory.get' gives an object of the class of
    the version Qt answers with, which has the functions of OpenGL. Qt has
    no context to answer for here: a stand-in gives an object C++ made."""
    factory = QtOpenGL.QOpenGLVersionFunctionsFactory
    profile, context = QtOpenGL.QOpenGLVersionProfile(), QOpenGLContext()
    run = Rituals.callFrom
    for name in ('QOpenGLFunctions_2_0', 'QOpenGLFunctions_3_3_Core',
                 'QOpenGLFunctions_4_5_Compatibility'):
      made = run('QtOpenGL', 'ritual_ZN%d%sC1Ev' % (len(name), name))

      def answer(part: str, ritual: str, *args: Any) -> Any:
        """The object for 'get', and C++ for every other ritual."""
        if 'QOpenGLVersionFunctionsFactory3get' in ritual:
          return made
        return run(part, ritual, *args)

      with self.subTest(name=name):
        with mock.patch.object(Rituals, 'callFrom', answer):
          given = factory.get(profile, context)
          self.assertIs(factory.get(profile, context), given)
        self.assertIs(type(given), getattr(QtOpenGL, name))
        with self.assertRaises(RuntimeError):
          given.glGetIntegerv(0x0D33, array.array('i', [0]))
    self.assertIsNone(factory.get())


#  Qt's destructor of a QOpenGLTimerQuery reads what only its 'create' sets,
#  and asks a context without a look, as those of a QOpenGLTimeMonitor and of
#  a QOpenGLTexture whose context is gone do: those made here are held until
#  the program ends, and never removed.
KEPT = []


class TestNotReady(unittest.TestCase):
  """Calls of OpenGL with no current context: each ended the program."""

  @classmethod
  def setUpClass(cls) -> None:
    """Qt's classes of a graphical program need an application."""
    cls.app = QGuiApplication.instance() or QGuiApplication(['p207'])

  def _refused(self, said: str, call: Any, *args: Any) -> None:
    """The call raises RuntimeError, whose words hold 'said'."""
    with self.assertRaises(RuntimeError) as caught:
      call(*args)
    self.assertIn(said, str(caught.exception))

  def test_every_version(self) -> None:
    """The class of each version of OpenGL looks before a function of
    OpenGL, and before 'initializeOpenGLFunctions'."""
    names = [name for name in dir(QtOpenGL)
             if name.startswith('QOpenGLFunctions_')
             and not name.endswith('Backend')]
    self.assertGreater(len(names), 20)
    for name in names:
      with self.subTest(name=name):
        functions = getattr(QtOpenGL, name)()
        self._refused("'%s.initializeOpenGLFunctions'" % name,
                      functions.initializeOpenGLFunctions)
        self.assertFalse(functions.isInitialized())
        self._refused("'%s.glClear'" % name, functions.glClear, 0)
        self._refused("'%s.glGetIntegerv'" % name, functions.glGetIntegerv,
                      0x0D33, array.array('i', [0]))

  def test_a_class_of_a_program(self) -> None:
    """A class of a program built on one of them looks as well, where Qt
    calls what the program wrote anew."""
    asked = []

    class Functions(QtOpenGL.QOpenGLFunctions_3_3_Core):
      """Notes that it was asked."""

      def initializeOpenGLFunctions(self) -> bool:
        """As Qt's own."""
        asked.append(self)
        return super().initializeOpenGLFunctions()

    functions = Functions()
    self._refused('no QOpenGLContext', functions.initializeOpenGLFunctions)
    self.assertEqual(asked, [functions])
    self._refused('no QOpenGLContext', functions.glFlush)

  def test_functions_of_qt_gui(self) -> None:
    """QOpenGLFunctions and QOpenGLExtraFunctions; what Qt looks at itself
    answers as in C++."""
    for name in ('QOpenGLFunctions', 'QOpenGLExtraFunctions'):
      with self.subTest(name=name):
        functions = getattr(QtGui, name)()
        self._refused('no QOpenGLContext',
                      functions.initializeOpenGLFunctions)
        self._refused("'QOpenGLFunctions.glClear'", functions.glClear, 0)
        self.assertFalse(functions.hasOpenGLFeature(
            QtGui.QOpenGLFunctions.OpenGLFeature.Shaders))
    self._refused("'QOpenGLExtraFunctions.glDispatchCompute'",
                  functions.glDispatchCompute, 1, 1, 1)

  def test_functions_of_a_context(self) -> None:
    """What 'functions' of a context gives looks too. It belongs to the
    context, and is refused once that is gone, where its memory was read."""
    context = QtGui.QOpenGLContext()
    functions = context.functions()
    self.assertIs(context.functions(), functions)
    self.assertIsInstance(context.extraFunctions(),
                          QtGui.QOpenGLExtraFunctions)
    self._refused('no QOpenGLContext', functions.glClear, 0)
    self._refused('no QOpenGLContext', context.extraFunctions().glClear, 0)
    context.deleteLater()
    QCoreApplication.sendPostedEvents(
        context, QEvent.Type.DeferredDelete.value)
    for call in (functions.openGLFeatures, functions.glFlush,
                 functions.initializeOpenGLFunctions):
      self._refused('ask the current context for its own', call)

  def test_a_program_of_shaders(self) -> None:
    """The functions of QOpenGLShaderProgram that Qt calls OpenGL in without
    a look; the location -1, of no uniform, is taken but for a matrix, and
    what Qt looks at itself answers as in C++."""
    program = QOpenGLShaderProgram()
    matrix, rows = QMatrix4x4(), ((1., 0.), (0., 1.))
    program.setUniformValue('x', 1.)
    program.setUniformValue('x', rows)
    program.setUniformValue(-1, 1.)
    program.setAttributeValue(-1, 1.)
    self.assertFalse(program.bind())
    self.assertFalse(program.link())
    for call, args in (
        (program.setUniformValue, ('m', matrix)),
        (program.setUniformValue, (b'm', matrix)),
        (program.setUniformValue, ('m', matrix.normalMatrix())),
        (program.setUniformValue, (-1, matrix)),
        (program.setUniformValue, (0, matrix)),
        (program.setUniformValue, (0, 1.)),
        (program.setUniformValue, (0, 1)),
        (program.setUniformValue, (0, rows)),
        (program.setUniformValueArray, (0, [1, 2], 2)),
        (program.setUniformValueArray, (0, [1., 2.], 1, 2)),
        (program.setAttributeValue, (0, 1.)),
        (program.setAttributeArray, (0, array.array('f', [1.]), 1)),
        (program.setAttributeBuffer, (0, 0x1406, 0, 1)),
        (program.enableAttributeArray, (0,)),
        (program.disableAttributeArray, (0,)),
        (program.setPatchVertexCount, (3,)), (program.patchVertexCount, ()),
        (program.maxGeometryOutputVertices, ()), (program.release, ())):
      with self.subTest(call=call.__name__, args=args):
        self._refused("'QOpenGLShaderProgram.%s'" % call.__name__,
                      call, *args)

  def test_what_adds_a_shader(self) -> None:
    """The source of a kind of shader Qt asks the context for, and one kept
    for later: refused, the second call as well, which ended the program.
    One of vertices gives False, as in C++."""
    kinds = QtOpenGL.QOpenGLShader.ShaderTypeBit
    source = 'void main() {}'
    for _ in range(2):
      program = QOpenGLShaderProgram()
      self.assertFalse(program.create())
      self.assertFalse(
          program.addShaderFromSourceCode(kinds.Vertex, source))
      for call, kind in ((program.addShaderFromSourceCode, kinds.Geometry),
                         (program.addShaderFromSourceCode, kinds.Compute),
                         (program.addCacheableShaderFromSourceCode,
                          kinds.Vertex)):
        self._refused('no QOpenGLContext', call, kind, source)
    self.assertEqual(QtOpenGL.QOpenGLShader(kinds.Vertex).shaderId(), 0)
    for kind in (kinds.Geometry, kinds.TessellationControl,
                 kinds.TessellationEvaluation, kinds.Compute):
      self._refused("'QOpenGLShader'", QtOpenGL.QOpenGLShader, kind)

  def test_the_other_classes(self) -> None:
    """What the other classes of QtOpenGL call OpenGL in without a look; and
    what they look at themselves, which answers as in C++."""
    texture = QtOpenGL.QOpenGLTexture(
        QtOpenGL.QOpenGLTexture.Target.Target2D)
    texture.setSize(4, 4)
    self.assertFalse(texture.create())
    texture.allocateStorage()
    self.assertFalse(texture.isStorageAllocated())
    buffer = QtOpenGL.QOpenGLBuffer()
    self.assertFalse(buffer.create())
    self.assertFalse(buffer.bind())
    self.assertEqual(buffer.size(), -1)
    buffer.release()
    array_ = QtOpenGL.QOpenGLVertexArrayObject()
    array_.bind()
    array_.release()
    blitter = QtOpenGL.QOpenGLTextureBlitter()
    blitter.bind()
    timer = QtOpenGL.QOpenGLTimerQuery()
    KEPT.append(timer)
    monitor = QtOpenGL.QOpenGLTimeMonitor()
    KEPT.append(monitor)
    for call, args in (
        (texture.setData, (texture.PixelFormat.RGBA,
                           texture.PixelType.UInt8, bytes(64))),
        (texture.setCompressedData, (4, bytes(4))),
        (texture.bind, ()), (texture.bind, (0,)), (texture.release, ()),
        (texture.isBound, ()), (texture.generateMipMaps, ()),
        (texture.setMinificationFilter, (texture.Filter.Linear,)),
        (texture.setWrapMode, (texture.WrapMode.Repeat,)),
        (texture.setBorderColor, (1., 1., 1., 1.)),
        (texture.setMinimumLevelOfDetail, (1.,)),
        (buffer.read, (0, bytearray(4), 4)),
        (blitter.blit, (1, QMatrix4x4(), blitter.Origin.OriginTopLeft)),
        (timer.begin, ()), (timer.end, ()), (timer.recordTimestamp, ()),
        (timer.waitForTimestamp, ()), (timer.isResultAvailable, ()),
        (timer.waitForResult, ()), (monitor.recordSample, ()),
        (monitor.isResultAvailable, ())):
      name = '%s.%s' % (type(call.__self__).__name__, call.__name__)
      with self.subTest(name=name, args=args):
        self._refused("'%s'" % name, call, *args)

  def test_the_size_of_a_texture(self) -> None:
    """'setSize' sets the wrap mode too where a number is no power of two,
    through nothing here: refused, save for a rectangle, which Qt leaves
    alone. Any other size is noted."""
    cls = QtOpenGL.QOpenGLTexture
    for target, sizes, refused in (
        (cls.Target.Target2D, (5, 3), True),
        (cls.Target.Target2D, (4, 3), True),
        (cls.Target.Target1D, (7,), True),
        (cls.Target.Target2D, (4, 8), False),
        (cls.Target.TargetRectangle, (5, 3), False)):
      with self.subTest(target=target, sizes=sizes):
        texture = cls(target)
        if refused:
          self._refused("'QOpenGLTexture.setSize'", texture.setSize, *sizes)
          continue
        texture.setSize(*sizes)
        self.assertEqual(texture.width(), sizes[0])

  def test_a_framebuffer(self) -> None:
    """A QOpenGLFramebufferObject asks the context as it is made."""
    cls = QtOpenGL.QOpenGLFramebufferObject
    self._refused("'QOpenGLFramebufferObject'", cls, QSize(4, 4))
    self._refused("'QOpenGLFramebufferObject'", cls(4, 4).size)
    self._refused('hasOpenGLFramebufferObjects',
                  cls.hasOpenGLFramebufferObjects)
    self.assertFalse(cls.hasOpenGLFramebufferBlit())
    self.assertFalse(cls.bindDefault())


class TestReady(unittest.TestCase):
  """The same with a current context, where this machine has OpenGL."""

  @classmethod
  def setUpClass(cls) -> None:
    """A context current on a surface that is never shown."""
    cls.app = QGuiApplication.instance() or QGuiApplication(['p207'])
    kind = QtGui.QSurfaceFormat
    wanted = kind()
    wanted.setRenderableType(kind.RenderableType.OpenGL)
    wanted.setVersion(3, 3)
    wanted.setProfile(kind.OpenGLContextProfile.CoreProfile)
    cls.context, cls.surface = cls._context(wanted), None
    if cls.context is None:
      raise unittest.SkipTest('no OpenGL here')
    cls.surface = QtGui.QOffscreenSurface()
    cls.surface.setFormat(cls.context.format())
    cls.surface.create()
    version = (cls.context.format().majorVersion(),
               cls.context.format().minorVersion())
    if version < (3, 3) or cls.context.isOpenGLES():
      raise unittest.SkipTest('an older OpenGL here: %d.%d' % version)

  @staticmethod
  def _context(wanted: QtGui.QSurfaceFormat) -> Any:
    """A context of the format, or None where there is no OpenGL."""
    context = QtGui.QOpenGLContext()
    context.setFormat(wanted)
    return context if context.create() else None

  def _whole(self) -> Any:
    """The functions of the version of the current context; those of 4.5
    where it is a later one, of which Qt has no class and gives none."""
    factory = QtOpenGL.QOpenGLVersionFunctionsFactory
    found = factory.get()
    held = self.context.format()
    if (held.majorVersion(), held.minorVersion()) <= (4, 5):
      return found
    self.assertIsNone(found)
    profile = QtOpenGL.QOpenGLVersionProfile()
    profile.setVersion(4, 5)
    profile.setProfile(
        QtGui.QSurfaceFormat.OpenGLContextProfile.CoreProfile)
    return factory.get(profile)

  def _another(self) -> Any:
    """A further context that shares nothing, current from here on."""
    context = self._context(self.context.format())
    self.assertTrue(context.makeCurrent(self.surface))
    return context

  def _remove(self, context: QOpenGLContext) -> None:
    """Has Qt remove a context, and makes that of the class current."""
    context.doneCurrent()
    context.deleteLater()
    QCoreApplication.sendPostedEvents(
        context, QEvent.Type.DeferredDelete.value)
    self.assertTrue(self.context.makeCurrent(self.surface))

  def _refused(self, said: str, call: Any, *args: Any) -> None:
    """The call raises RuntimeError, whose words hold 'said'."""
    with self.assertRaises(RuntimeError) as caught:
      call(*args)
    self.assertIn(said, str(caught.exception))

  @classmethod
  def tearDownClass(cls) -> None:
    """The context goes with the surface."""
    cls.context.doneCurrent()
    cls.context = cls.surface = None

  def setUp(self) -> None:
    """Every test begins with the context current."""
    self.assertTrue(self.context.makeCurrent(self.surface))

  def test_made_ready(self) -> None:
    """An object is refused until 'initializeOpenGLFunctions' ran, taken
    then, and refused with no current context."""
    for part, name in ((QtGui, 'QOpenGLFunctions'),
                       (QtGui, 'QOpenGLExtraFunctions'),
                       (QtOpenGL, 'QOpenGLFunctions_2_0'),
                       (QtOpenGL, 'QOpenGLFunctions_3_3_Core')):
      with self.subTest(name=name):
        functions = getattr(part, name)()
        if name == 'QOpenGLFunctions_2_0' and not (
            functions.initializeOpenGLFunctions()):
          #  A core profile has it not.
          with self.assertRaises(RuntimeError):
            functions.glFlush()
          continue
        if name != 'QOpenGLFunctions_2_0':
          with self.assertRaises(RuntimeError) as caught:
            functions.glFlush()
          self.assertIn('initializeOpenGLFunctions', str(caught.exception))
          functions.initializeOpenGLFunctions()
        functions.glFlush()
        sizes = array.array('i', [0])
        functions.glGetIntegerv(0x0D33, sizes)
        self.assertGreater(sizes[0], 0)
        self.context.doneCurrent()
        with self.assertRaises(RuntimeError):
          functions.glFlush()
        self.assertTrue(self.context.makeCurrent(self.surface))
        functions.glFlush()

  def test_the_class_of_the_version(self) -> None:
    """'QOpenGLVersionFunctionsFactory.get' gives an object of the class of
    the version, with its functions; the same one each time, and one Qt has
    not made ready until its context is current."""
    factory = QtOpenGL.QOpenGLVersionFunctionsFactory
    profile = QtOpenGL.QOpenGLVersionProfile()
    profile.setVersion(3, 3)
    profile.setProfile(
        QtGui.QSurfaceFormat.OpenGLContextProfile.CoreProfile)
    given = factory.get(profile)
    self.assertIs(type(given), QtOpenGL.QOpenGLFunctions_3_3_Core)
    sizes = array.array('i', [0])
    given.glGetIntegerv(0x0D33, sizes)
    self.assertGreater(sizes[0], 0)
    self.assertIs(factory.get(profile, self.context), given)
    whole = self._whole()
    self.assertIsInstance(whole, QtOpenGL.QAbstractOpenGLFunctions)
    self.assertIsNot(type(whole), QtOpenGL.QAbstractOpenGLFunctions)
    whole.glFlush()
    profile.setVersion(3, 1)
    self.context.doneCurrent()
    legacy = factory.get(profile, self.context)
    self.assertIs(type(legacy), QtOpenGL.QOpenGLFunctions_3_1)
    self.assertFalse(legacy.isInitialized())
    self.context.makeCurrent(self.surface)
    with self.assertRaises(RuntimeError):
      legacy.glFlush()
    self.assertTrue(legacy.initializeOpenGLFunctions())
    legacy.glFlush()

  def test_what_a_context_gave_goes_with_it(self) -> None:
    """The functions of a context that is gone, or was created anew, are
    refused, and so are those made ready in it."""
    context = self._context(self.context.format())
    surface = QtGui.QOffscreenSurface()
    surface.setFormat(context.format())
    surface.create()
    context.makeCurrent(surface)
    own = QtGui.QOpenGLFunctions()
    own.initializeOpenGLFunctions()
    version = QtOpenGL.QOpenGLFunctions_3_3_Core()
    self.assertTrue(version.initializeOpenGLFunctions())
    given = self._whole()
    first, extra = context.functions(), context.extraFunctions()
    for functions in (own, version, given, first, extra):
      functions.glFlush()
    asked = []

    def last() -> None:
      """What the context gave is there until Qt has told of its end."""
      context.makeCurrent(surface)
      first.glFlush()
      asked.append(context.functions())

    context.aboutToBeDestroyed.connect(last)
    self.assertTrue(context.create())
    context.aboutToBeDestroyed.disconnect(last)
    self.assertEqual(len(asked), 1)
    context.makeCurrent(surface)
    with self.assertRaises(RuntimeError):
      version.glFlush()
    for functions in (given, first, extra, *asked):
      self._refused('created anew', functions.glFlush)
    again = context.functions()
    self.assertIsNot(again, first)
    again.glFlush()
    own.initializeOpenGLFunctions()
    own.glFlush()
    context.doneCurrent()
    context.deleteLater()
    QCoreApplication.sendPostedEvents(
        context, QEvent.Type.DeferredDelete.value)
    self.context.makeCurrent(self.surface)
    for functions in (own, again):
      with self.assertRaises(RuntimeError):
        functions.glFlush()
    own.initializeOpenGLFunctions()
    own.glFlush()

  def test_a_context_that_shares(self) -> None:
    """An object made ready in one context is taken in another that shares
    with it, and refused in one that shares nothing."""
    functions = QtGui.QOpenGLFunctions()
    functions.initializeOpenGLFunctions()
    for sharing in (True, False):
      with self.subTest(sharing=sharing):
        other = QtGui.QOpenGLContext()
        other.setFormat(self.context.format())
        if sharing:
          other.setShareContext(self.context)
        self.assertTrue(other.create())
        self.assertTrue(other.makeCurrent(self.surface))
        if sharing:
          functions.glFlush()
        else:
          with self.assertRaises(RuntimeError) as caught:
            functions.glFlush()
          self.assertIn('another', str(caught.exception))
        other.doneCurrent()

  def test_a_program_of_shaders(self) -> None:
    """A program is made at the first call that needs it; one first used
    with no context has none for good, and says so."""
    program = QOpenGLShaderProgram()
    program.release()
    program.setUniformValue('m', QMatrix4x4())
    self.assertNotEqual(program.programId(), 0)
    self.context.doneCurrent()
    late = QOpenGLShaderProgram()
    self.assertFalse(late.create())
    self.context.makeCurrent(self.surface)
    with self.assertRaises(RuntimeError) as caught:
      late.release()
    self.assertIn('Make a new one', str(caught.exception))

  def test_a_program_without_a_shader(self) -> None:
    """'bind' and 'link' of a program that was never made give False, as in
    C++, and make none."""
    program = QOpenGLShaderProgram()
    self.assertFalse(program.bind())
    self.assertFalse(program.link())

  def test_a_program_once_made(self) -> None:
    """What Qt asks for a program itself is refused without a current
    context once there is one: linked or not, with the source of a shader
    kept for later, or none."""
    kinds = QtOpenGL.QOpenGLShader.ShaderTypeBit
    source = '#version 330 core\nvoid main() { gl_Position = vec4(0.); }\n'
    shader = QtOpenGL.QOpenGLShader(kinds.Vertex)
    programs = [QOpenGLShaderProgram() for _ in range(4)]
    self.assertTrue(programs[0].create())
    self.assertTrue(programs[1].addShader(shader))
    self.assertTrue(
        programs[2].addShaderFromSourceCode(kinds.Vertex, source))
    self.assertTrue(
        programs[3].addCacheableShaderFromSourceCode(kinds.Vertex, source))
    self.context.doneCurrent()
    for index, program in enumerate(programs):
      for call, args in (
          (program.bind, ()), (program.link, ()),
          (program.bindAttributeLocation, ('x', 1)),
          (program.addShader, (shader,)), (program.removeShader, (shader,)),
          (program.removeAllShaders, ()),
          (program.defaultOuterTessellationLevels, ()),
          (program.setDefaultInnerTessellationLevels, ([1., 1.],))):
        with self.subTest(index=index, call=call.__name__):
          self._refused("no QOpenGLContext", call, *args)
    self.context.makeCurrent(self.surface)
    self.assertEqual(programs[1].shaders()[0], shader)

  def test_a_shader_not_taken(self) -> None:
    """A shader a refused 'addShader' was handed is kept by nothing."""
    program = QOpenGLShaderProgram()
    self.assertTrue(program.create())
    shader = QtOpenGL.QOpenGLShader(
        QtOpenGL.QOpenGLShader.ShaderTypeBit.Vertex)
    self.context.doneCurrent()
    self._refused('no QOpenGLContext', program.addShader, shader)
    held = weakref.ref(shader)
    del shader
    gc.collect()
    self.assertIsNone(held())

  def test_a_texture_makes_itself(self) -> None:
    """What sets something of a QOpenGLTexture makes it first, as in C++,
    after 'destroy' too; what binds it or hands it pixels does not."""
    cls = QtOpenGL.QOpenGLTexture
    for name, args in (
        ('setMinificationFilter', (cls.Filter.Linear,)),
        ('setMinMagFilters', (cls.Filter.Linear, cls.Filter.Nearest)),
        ('setWrapMode', (cls.WrapMode.Repeat,)),
        ('setBorderColor', (1., 1., 1., 1.)),
        ('setMaximumAnisotropy', (4.,)), ('setMipMaxLevel', (2,)),
        ('setLevelOfDetailRange', (0., 1.)), ('setSize', (5, 3))):
      with self.subTest(name=name):
        texture = cls(cls.Target.Target2D)
        for _ in range(2):
          for call, given in (
              (texture.bind, ()), (texture.generateMipMaps, ()),
              (texture.setData, (cls.PixelFormat.RGBA, cls.PixelType.UInt8,
                                 bytes(64)))):
            self._refused("'create'", call, *given)
          getattr(texture, name)(*args)
          self.assertTrue(texture.isCreated())
          texture.bind()
          texture.destroy()

  def test_a_texture_of_a_context_that_is_gone(self) -> None:
    """A texture calls OpenGL through what its context has: refused once
    that is gone. One destroyed in time is made anew."""
    cls = QtOpenGL.QOpenGLTexture
    context = self._another()
    texture, other = [cls(cls.Target.Target2D) for _ in range(2)]
    KEPT.append(texture)
    texture.setSize(4, 4)
    self.assertTrue(other.create())
    other.destroy()
    self._remove(context)
    for call, args in (
        (texture.bind, ()), (texture.destroy, ()),
        (texture.allocateStorage, ()), (texture.setMipMaxLevel, (1,)),
        (texture.setSize, (4, 4))):
      with self.subTest(call=call.__name__):
        self._refused('is gone', call, *args)
    self.assertTrue(other.create())
    other.bind()
    other.destroy()

  def test_a_vertex_array(self) -> None:
    """'bind' and 'release' of a QOpenGLVertexArrayObject that was made once
    call OpenGL after 'destroy' too, and after its context is gone, and so
    do those of a Binder; it can be made anew in another context."""
    cls = QtOpenGL.QOpenGLVertexArrayObject
    made, bound = cls(), cls()
    self.assertTrue(made.create())
    binder = cls.Binder(bound)
    self.assertTrue(bound.isCreated())
    self.context.doneCurrent()
    for call in (made.bind, made.release, bound.bind, binder.release,
                 binder.rebind, lambda: cls.Binder(made)):
      self._refused('no QOpenGLContext', call)
    self.context.makeCurrent(self.surface)
    binder.rebind()
    binder.release()
    del binder
    for each in (made, bound):
      each.destroy()
      each.release()
    self.context.doneCurrent()
    for each in (made, bound):
      self._refused('no QOpenGLContext', each.release)
    context = self._another()
    self.assertTrue(made.create())
    self.assertTrue(bound.create())
    self._remove(context)
    for each in (made, bound):
      self.assertFalse(each.isCreated())
      self._refused('is gone', each.bind)
    self.assertTrue(made.create())
    made.bind()
    cls.Binder(bound).release()
    bound.bind()
    for each in (made, bound):
      each.destroy()

  def test_a_blitter(self) -> None:
    """A QOpenGLTextureBlitter cannot be made again after 'destroy'. It is
    of use for as long as a context sharing with its own is there."""
    blitter = QtOpenGL.QOpenGLTextureBlitter()
    blitter.destroy()
    self.assertTrue(blitter.create())
    blitter.bind()
    blitter.release()
    self.context.doneCurrent()
    self._refused('no QOpenGLContext', blitter.release)
    self.context.makeCurrent(self.surface)
    blitter.destroy()
    for call in (blitter.create, blitter.bind, blitter.release):
      self._refused("'destroy'", call)
    context = self._another()
    blitter = QtOpenGL.QOpenGLTextureBlitter()
    self.assertTrue(blitter.create())
    sharing = QOpenGLContext()
    sharing.setFormat(context.format())
    sharing.setShareContext(context)
    self.assertTrue(sharing.create())
    self._remove(context)
    sharing.makeCurrent(self.surface)
    blitter.bind()
    blitter.release()
    self._remove(sharing)
    for call in (blitter.bind, blitter.release):
      self._refused('is gone', call)

  def test_a_time_monitor(self) -> None:
    """The results of a QOpenGLTimeMonitor are asked of OpenGL."""
    monitor = QtOpenGL.QOpenGLTimeMonitor()
    KEPT.append(monitor)
    self.assertTrue(monitor.create())
    monitor.recordSample()
    monitor.recordSample()
    self.assertEqual(len(monitor.waitForSamples()), 2)
    self.context.doneCurrent()
    for call in (monitor.waitForSamples, monitor.waitForIntervals):
      self._refused("'QOpenGLTimeMonitor.%s'" % call.__name__, call)

  def test_a_shader(self) -> None:
    """A shader is made and compiled; not without a current context."""
    kinds = QtOpenGL.QOpenGLShader.ShaderTypeBit
    source = '#version 330 core\nvoid main() { gl_Position = vec4(0.); }\n'
    shader = QtOpenGL.QOpenGLShader(kinds.Vertex)
    self.assertNotEqual(shader.shaderId(), 0)
    self.assertTrue(shader.compileSourceCode(source))
    QtOpenGL.QOpenGLShader(kinds.Geometry)
    program = QOpenGLShaderProgram()
    self.assertTrue(program.addShaderFromSourceCode(kinds.Vertex, source))
    self.context.doneCurrent()
    with self.assertRaises(RuntimeError):
      shader.compileSourceCode(source)
    self.assertTrue(shader.isCompiled())

  def test_the_other_classes(self) -> None:
    """The other classes of QtOpenGL: refused before 'create', taken after
    it, and refused with no current context. What sets something of a
    texture makes it; see 'test_a_texture_makes_itself'."""
    texture = QtOpenGL.QOpenGLTexture(
        QtOpenGL.QOpenGLTexture.Target.Target2D)
    buffer = QtOpenGL.QOpenGLBuffer()
    timer = QtOpenGL.QOpenGLTimerQuery()
    KEPT.append(timer)
    for made, call, args in (
        (texture, texture.bind, ()),
        (buffer, buffer.read, (0, bytearray(4), 4)),
        (timer, timer.begin, ()), (timer, timer.end, ())):
      name = '%s.%s' % (type(made).__name__, call.__name__)
      with self.subTest(name=name):
        if not made.isCreated():
          with self.assertRaises(RuntimeError) as caught:
            call(*args)
          self.assertIn("'create'", str(caught.exception))
          self.assertTrue(made.create())
        if made is buffer:
          self.assertTrue(buffer.bind())
          buffer.allocate(b'abcd', 4)
        call(*args)
    self.context.doneCurrent()
    for call, args in ((texture.bind, ()), (texture.allocateStorage, ()),
                       (buffer.allocate, (4,)), (buffer.release, ()),
                       (buffer.unmap, ()), (timer.begin, ()),
                       (timer.destroy, ())):
      with self.subTest(call=call.__name__):
        with self.assertRaises(RuntimeError):
          call(*args)
    self.assertFalse(buffer.bind())
    self.context.makeCurrent(self.surface)
    for made in (texture, buffer, timer):
      made.destroy()
      self.assertFalse(made.isCreated())

  def test_a_framebuffer(self) -> None:
    """A QOpenGLFramebufferObject is made and used with a context."""
    cls = QtOpenGL.QOpenGLFramebufferObject
    self.assertTrue(cls.hasOpenGLFramebufferObjects())
    framebuffer = cls(QSize(4, 4))
    self.assertTrue(framebuffer.isValid())
    self.assertTrue(framebuffer.bind())
    framebuffer.addColorAttachment(4, 4)
    self.assertTrue(framebuffer.release())
    context = self._another()
    gone = cls(4, 4)
    self.assertTrue(gone.isValid())
    self._remove(context)
    self.assertFalse(gone.isValid())
    self._refused("'isValid'", gone.addColorAttachment, 4, 4)
    self.context.doneCurrent()
    self.assertFalse(framebuffer.bind())
    with self.assertRaises(RuntimeError):
      framebuffer.addColorAttachment(4, 4)


if __name__ == '__main__':
  unittest.main()
