"""
The ledger's P211: the seven matrices of Qt other than 3 by 3, with what
takes and gives them, and the functions of QtCanvasPainter that take or give
a QRhi, what it draws into, or a QShader.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import copy
import gc
import os
import unittest
import weakref
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator import QtGui  # NOQA
from cutienator.QtCore import QByteArray, QCoreApplication, QEvent  # NOQA
from cutienator.QtCore import QList, QSize, QVariant, Qt  # NOQA
from cutienator.QtGui import QColor, QGuiApplication, QImage  # NOQA
from cutienator.QtGui import QMatrix4x4, QRhi, QRhiColorAttachment  # NOQA
from cutienator.QtGui import QRhiDepthStencilClearValue  # NOQA
from cutienator.QtGui import QRhiRenderBuffer, QRhiResource  # NOQA
from cutienator.QtGui import QRhiTexture  # NOQA
from cutienator.QtGui import QRhiTextureRenderTargetDescription  # NOQA
from cutienator.QtGui import QShader  # NOQA
from cutienator.occult import Rituals  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  The columns and the rows of the matrices Qt names, QMatrix3x3 among them.
SIZES = tuple((n, m) for n in (2, 3, 4) for m in (2, 3, 4) if n * m < 16)

#  A vertex shader as Qt's tool 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) in vec2 position;
#    layout(std140, binding = 0) uniform buf { mat4 mvp; };
#    void main() { gl_Position = mvp * vec4(position, 0.0, 1.0); }
VERTEX = """
AAAEUHicpZNLTxRBFIW/6a7uBkdgxgEGfAwgSxICCRIIwccKFiw0/gCjISaz4JGA
rv0L/ls3BnLunBo7GFfeTdU999Y951R1A7NMogP0uOaKG8bcMuaKS6BQ8c7BP0KH
a77wja+x+8Quh8Dbv3ou+M410DXa7ujxnyEKRXqQn/9pKU/LYrNRqcsMm0b7FNHc
pY715Ozj2fbN7fn23qsd1ecppwMXaKYkF5/HuiPmgFWdowxnurRTqqnLvGZswjVZ
M6YzWkvP6U/npNgrKvfnvPGttbHs6YTEANh4kL9s5dI8cj6gCL4NytCg/TIlNbAO
DEnBV9v7EokZ1xRbzmft6zmJR+4XNrLPPEO1dRKP7Vm1I+dzxsQxb46OOZQvmHOF
FP4baxr53nqe/cQ++p6tfGBM9UXve/Y3tLZcXzHv0OeVr7a0qPdZy38dvhU/3ui8
7l4+pG+fKubmj1P4L4p403dUoWXJ+uTv2N6WjSuXjqfW8IEq+F4YU2RMbypMOt/T
BP+ae1WTZun8SRU13a941CMt0q3vRO8gLa8pI1ffbzocTH6tlL//HPfFsSvd
"""

#  A fragment shader as 'qsb' baked it, of this source:
#    #version 440
#    layout(location = 0) out vec4 fragColor;
#    void main() { fragColor = vec4(1.0, 0.5, 0.0, 1.0); }
FRAGMENT = """
AAAB83ictZHPSoJBFMV/zozfp35qlqA7MVoa0iJDEExw0cadTyCIIlSC9QA9dptI
zv1mpBfowDD3nnvuufMHqAOBEhXghh0nNuxZcuSVI6ek+I3gH6DRwvYPtfDuLlep
oEY7stc4Exdktr+s1qvxx+d2/Dh5UL2NvxhekdnJtd42h3fxum8Hb1yufoJxg+jf
xeGAW7w5Ke7hyYAh0CdYn3J5DAnUwLTiZzGXp7gRwbQNc/96TnlRjrvkzTj/ntx8
WrFHOtUUP1G186T/kv83jiowx9tM9f1QYVo+aUj3TjgDR/salg==
"""


def matrixClass(columns: int, rows: int) -> Any:
  """Gives the class of a size, as Qt names it: the columns first."""
  return getattr(QtGui, 'QMatrix%dx%d' % (columns, rows))


def numbersOf(columns: int, rows: int, first: float = 1.0) -> List[float]:
  """Gives as many numbers as a matrix of the size has, no two alike."""
  return [first + place for place in range(columns * rows)]


def multiplied(left: Any, right: Any) -> Tuple[int, int, List[float]]:
  """Gives the product of two matrices as it is defined, worked out here:
  its columns, its rows and its numbers, row by row."""
  (n, m), (n2, m2) = left.__matrix_size__, right.__matrix_size__
  assert n == m2
  a, b = left.copyDataTo(), right.copyDataTo()
  return n2, m, [
      sum(a[row * n + k] * b[k * n2 + column] for k in range(n))
      for row in range(m) for column in range(n2)]


class TestMatrices(unittest.TestCase):
  """
  QMatrix2x2 to QMatrix4x3: rows and columns are where Qt has them.
  """

  def test_the_ways_to_make_one(self) -> None:
    """The identity, the numbers row by row, a copy, and one Qt leaves as the
    memory is."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        cls, numbers = matrixClass(n, m), numbersOf(n, m)
        self.assertEqual(cls.__qt_class__, 'QMatrix%dx%d' % (n, m))
        self.assertEqual(cls.__matrix_size__, (n, m))
        self.assertTrue(cls().isIdentity())
        self.assertEqual(cls().copyDataTo(), [
            float(row == column) for row in range(m) for column in range(n)])
        made = cls(numbers)
        self.assertEqual(made.copyDataTo(), numbers)
        self.assertEqual(cls((*numbers,)).copyDataTo(), numbers)
        self.assertEqual(made.data(), [
            numbers[row * n + column]
            for column in range(n) for row in range(m)])
        self.assertEqual(made.constData(), made.data())
        for twin in (cls(made), copy.copy(made), copy.deepcopy(made)):
          self.assertEqual(twin, made)
          twin[0, 0] = -1.0
          self.assertNotEqual(twin, made)
        for take in (cls, copy.copy):
          other = cls(numbers)
          twin = take(other)
          other[0, 0] = -1.0
          self.assertEqual(twin, made, 'a copy is made at once')
        loose = cls(Qt.Initialization.Uninitialized)
        loose.fill(2.5)
        self.assertEqual(loose.data(), [2.5] * (n * m))
        loose.setToIdentity()
        self.assertTrue(loose.isIdentity())

  def test_the_elements(self) -> None:
    """The row comes first, then the column, and each has its own end."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        cls, numbers = matrixClass(n, m), numbersOf(n, m)
        made = cls(numbers)
        for row in range(m):
          for column in range(n):
            wanted = numbers[row * n + column]
            self.assertEqual(made(row, column), wanted)
            self.assertEqual(made[row, column], wanted)
        made[m - 1, 0] = 100
        made[0, n - 1] = 200
        numbers[(m - 1) * n], numbers[n - 1] = 100.0, 200.0
        self.assertEqual(made.copyDataTo(), numbers)
        for spot in ((m, 0), (0, n), (m, n), (-1, 0), (0, -1)):
          with self.assertRaises(IndexError):
            made(*spot)
          with self.assertRaises(IndexError):
            made[spot]
          with self.assertRaises(IndexError):
            made[spot] = 1.0
        for wrong in (0, (0, 1.0), (True, 0), (0, 0, 0)):
          with self.assertRaises(TypeError):
            made[wrong]
        with self.assertRaises(TypeError):
          made[0, 0] = '1'
        self.assertEqual(made.copyDataTo(), numbers)

  def test_another_count_of_numbers_is_refused(self) -> None:
    """Qt reads as many numbers as the matrix has, without a look."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        cls, numbers = matrixClass(n, m), numbersOf(n, m)
        for wrong in ([], numbers[1:], numbers + [1.0]):
          with self.assertRaises(ValueError):
            cls(wrong)
        for wrong in (
            numbers[1:] + ['1'], numbers[1:] + [True], 'x' * n * m):
          with self.assertRaises(TypeError):
            cls(wrong)

  def test_transposed_has_the_sizes_the_other_way(self) -> None:
    """A QMatrix2x3 transposed is a QMatrix3x2."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        made = matrixClass(n, m)(numbersOf(n, m))
        turned = made.transposed()
        self.assertIs(type(turned), matrixClass(m, n))
        self.assertEqual(turned.copyDataTo(), made.data())
        self.assertEqual(turned.transposed(), made)

  def test_sums_and_factors(self) -> None:
    """Every operator Qt has for two matrices of a size or for a number."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        cls = matrixClass(n, m)
        a, b = numbersOf(n, m), numbersOf(n, m, 20.0)
        first, second = cls(a), cls(b)
        for given, wanted in (
            (first + second, [x + y for x, y in zip(a, b)]),
            (first - second, [x - y for x, y in zip(a, b)]),
            (first * 2, [2 * x for x in a]),
            (0.5 * first, [x / 2 for x in a]),
            (first / 4.0, [x / 4 for x in a]),
            (-first, [-x for x in a])):
          self.assertIs(type(given), cls)
          self.assertEqual(given.copyDataTo(), wanted)
        same = first
        first += second
        first -= cls(a)
        first *= 3
        first /= 2
        self.assertIs(first, same)
        self.assertEqual(first.copyDataTo(), [1.5 * x for x in b])

  def test_products(self) -> None:
    """Two matrices are multiplied where the columns of the left one are the
    rows of the right one, and the product has the size C++ gives it."""
    count = 0
    for n, m in SIZES:
      left = matrixClass(n, m)(numbersOf(n, m))
      for n2, m2 in SIZES:
        right = matrixClass(n2, m2)(numbersOf(n2, m2, 5.0))
        with self.subTest(left=(n, m), right=(n2, m2)):
          if n != m2 or (n2, m) == (4, 4):
            #  Qt has no product, or one of 4 by 4 and with no name.
            with self.assertRaises(TypeError):
              left * right
            continue
          product = left * right
          columns, rows, wanted = multiplied(left, right)
          self.assertIs(type(product), matrixClass(columns, rows))
          self.assertEqual(product.copyDataTo(), wanted)
          count += 1
    self.assertEqual(count, 20)

  def test_another_size_is_no_equal_and_no_summand(self) -> None:
    """Two sizes are two classes of C++."""
    for n, m in SIZES:
      other = matrixClass(*SIZES[SIZES.index((n, m)) - 1])()
      made = matrixClass(n, m)()
      with self.subTest(columns=n, rows=m):
        self.assertFalse(made == other)
        self.assertTrue(made != other)
        for call in (lambda: made + other, lambda: made - other,
                     lambda: made / made, lambda: made * 'x'):
          with self.assertRaises(TypeError):
            call()

  def test_lists(self) -> None:
    """'QList[QMatrix2x3]', which a shader program takes."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        cls = matrixClass(n, m)
        first, second = cls(numbersOf(n, m)), cls()
        held = QList[cls]([first, second])
        self.assertEqual([*held], [first, second])
        held.append(first)
        held[1] = first
        del held[0]
        self.assertEqual([*held], [first, first])
        with self.assertRaises(TypeError):
          QList[cls]([QMatrix4x4()])


class TestMatrix4x4(unittest.TestCase):
  """
  QMatrix4x4 gives every size from its top left, and is made of each.
  """

  def test_to_generic_matrix(self) -> None:
    """'toGenericMatrix(N, M)': N columns and M rows, as in C++."""
    whole = QMatrix4x4([float(x) for x in range(1, 17)])
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        corner = whole.toGenericMatrix(n, m)
        self.assertIs(type(corner), matrixClass(n, m))
        self.assertEqual(corner.copyDataTo(), [
            whole(row, column) for row in range(m) for column in range(n)])

  def test_sizes_with_no_name(self) -> None:
    """Qt names no QGenericMatrix of another size, and cutienator has no
    class for one."""
    for n, m in ((4, 4), (1, 3), (5, 2)):
      with self.subTest(columns=n, rows=m):
        with self.assertRaises(NotImplementedError) as caught:
          QMatrix4x4().toGenericMatrix(n, m)
        self.assertIn('QGenericMatrix<%d, %d, float>' % (n, m),
                      str(caught.exception))
    with self.assertRaises(TypeError):
      QMatrix4x4().toGenericMatrix(0, 2)

  def test_made_of_a_smaller_one(self) -> None:
    """The rest of the QMatrix4x4 is the identity."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        small = matrixClass(n, m)(numbersOf(n, m))
        whole = QMatrix4x4(small)
        for row in range(4):
          for column in range(4):
            wanted = float(row == column)
            if row < m and column < n:
              wanted = small(row, column)
            self.assertEqual(whole(row, column), wanted)
        self.assertEqual(whole.toGenericMatrix(n, m), small)

  def test_a_number_is_no_matrix(self) -> None:
    """Qt reads 16 numbers from the address an int stands for, and ended the
    program at one that no memory has."""
    made = QMatrix4x4(numbersOf(4, 4))
    #  Qt keeps the numbers column by column, and reads them row by row.
    self.assertEqual(QMatrix4x4(made.constData()), made.transposed())
    for wrong in (5, 0, -1, 4095, None):
      with self.subTest(given=wrong):
        with self.assertRaises(ValueError):
          QMatrix4x4(wrong)
        with self.assertRaises(ValueError):
          QMatrix4x4(wrong, 2, 2)
    with self.assertRaises(TypeError):
      QMatrix4x4(5.0)

  def test_not_made_unasked(self) -> None:
    """Qt declares the constructor 'explicit': where a QMatrix4x4 is taken a
    smaller one is not."""
    small = matrixClass(2, 2)()
    with self.assertRaises(TypeError):
      QMatrix4x4() + small
    with self.assertRaises(TypeError):
      QMatrix4x4().__iadd__(small) + 1


class _Noting:
  """Stands in the place of the C++ side of a shader program: gcheap has no
  OpenGL, so what would reach C++ is looked at."""

  def __init__(self) -> None:
    """Nothing asked yet."""
    self.asked = []

  def call(self, *args: Any) -> None:
    """Notes what is asked."""
    self.asked.append(args)


class TestShaderProgram(unittest.TestCase):
  """
  The forms of QOpenGLShaderProgram taking a matrix.
  """

  def setUp(self) -> None:
    """A shader program whose C++ side notes what it is asked."""
    if 'QtOpenGL' not in Rituals.getInstalledParts():
      self.skipTest('QtOpenGL is not installed here')
    from cutienator.QtOpenGL import QOpenGLShaderProgram
    self.side = _Noting()
    self.program = QOpenGLShaderProgram.__new__(QOpenGLShaderProgram)
    object.__setattr__(self.program, '__ugly_side__', self.side)

  def _checkRitual(self, function: str, n: int, m: int, count: int) -> None:
    """The last ritual asked for is Qt's function of that size, it is there,
    and it takes what it was handed."""
    ritual, *given = self.side.asked[-1]
    self.assertIn(function, ritual)
    self.assertIn('QGenericMatrixILi%dELi%dEfE' % (n, m), ritual)
    self.assertEqual(len(given), count)
    sigil = Rituals.getSigils('QtOpenGL')[ritual]
    self.assertEqual(len(sigil) - 2, count)

  def test_one_matrix(self) -> None:
    """By the place of the uniform and by its name."""
    for n, m in SIZES:
      with self.subTest(columns=n, rows=m):
        matrix = matrixClass(n, m)()
        for where, wanted in ((3, 3), ('m', b'm'), (b'm', b'm')):
          self.program.setUniformValue(where, matrix)
          self._checkRitual('15setUniformValueE', n, m, 2)
          self.assertEqual(self.side.asked[-1][1:], (
              wanted, matrix.uglySide.getAddress()))

  def test_a_list_of_matrices(self) -> None:
    """A list or a tuple of one size, by the place and by the name."""
    for n, m in SIZES:
      cls = matrixClass(n, m)
      for given in ([cls(), cls()], (cls(),), QList[cls]([cls()])):
        with self.subTest(columns=n, rows=m, given=type(given).__name__):
          for where, wanted in ((3, 3), ('m', b'm')):
            self.program.setUniformValueArray(where, given)
            self._checkRitual('20setUniformValueArrayE', n, m, 2)
            self.assertEqual(self.side.asked[-1][1], wanted)

  def test_two_sizes_in_one_list_are_refused(self) -> None:
    """C++ takes the address of the first of many alike."""
    for wrong in ([matrixClass(2, 2)(), matrixClass(2, 3)()],
                  [matrixClass(2, 2)(), 1.0]):
      with self.assertRaises(TypeError):
        self.program.setUniformValueArray(3, wrong)
    self.assertEqual(self.side.asked, [])


class TestCanvas(unittest.TestCase):
  """
  QtCanvasPainter with a QRhi of the program's own, on the Null backend,
  which needs no graphics card and draws nothing.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw by the Null backend."""
    if 'QtCanvasPainter' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtCanvasPainter is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(['p211'])

  def setUp(self) -> None:
    """A QRhi Python owns, and a factory made ready with it."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    self.rhi = QRhi.create(QRhi.Implementation.Null, None)
    self.factory = QCanvasPainterFactory()
    self.painter = self.factory.create(self.rhi)
    self.driver = self.factory.paintDriver()

  def _texture(self, rhi: Any = None) -> QRhiTexture:
    """A texture that can be drawn into."""
    texture = (rhi or self.rhi).newTexture(
        QRhiTexture.Format.RGBA8, QSize(32, 16), 1,
        QRhiTexture.Flag.RenderTarget)
    self.assertTrue(texture.create())
    return texture

  def _target(self, rhi: Any = None, made: bool = True) -> Any:
    """A render target of 32 by 16 with what Qt wants, or one that is not
    made ready."""
    rhi, texture = rhi or self.rhi, self._texture(rhi)
    depth = rhi.newRenderBuffer(
        QRhiRenderBuffer.Type.DepthStencil, QSize(32, 16))
    self.assertTrue(depth.create())
    described = QRhiTextureRenderTargetDescription(
        QRhiColorAttachment(texture), depth)
    target = rhi.newTextureRenderTarget(described)
    if made:
      target.setRenderPassDescriptor(
          target.newCompatibleRenderPassDescriptor())
      self.assertTrue(target.create())
    return target

  def _begin(self) -> Any:
    """Begins a frame, and gives its command buffer."""
    result, cb = self.rhi.beginOffscreenFrame()
    self.assertEqual(result, QRhi.FrameOpResult.FrameOpSuccess)
    self.driver.resetForNewFrame()
    return cb

  def _draw(self) -> None:
    """Draws a little of everything."""
    self.painter.setFillStyle(QColor(Qt.GlobalColor.red))
    self.painter.beginPath()
    self.painter.circle(8., 8., 5.)
    self.painter.fill()
    self.painter.fillRect(1., 1., 4., 4.)

  def _window(self) -> Tuple[Any, Any]:
    """A render control and its window, which have a QRhi of Qt's own."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      self.skipTest('QtQuick is not installed here')
    from cutienator.QtQuick import QQuickRenderControl, QQuickWindow
    from cutienator.QtQuick import QSGRendererInterface
    QQuickWindow.setSceneGraphBackend('rhi')
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Null)
    control = QQuickRenderControl()
    window = QQuickWindow(control)
    self.assertTrue(control.initialize())
    return control, window

  @staticmethod
  def _remove(*gone: Any) -> None:
    """Has Qt remove objects now."""
    for one in gone:
      one.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  #  The factory

  def test_create(self) -> None:
    """The painter and the driver are there from 'create' on, each one and
    the same."""
    from cutienator.QtCanvasPainter import QCanvasPainter
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    from cutienator.QtCanvasPainter import QCanvasRhiPaintDriver
    factory = QCanvasPainterFactory()
    self.assertFalse(factory.isValid())
    self.assertIsNone(factory.painter())
    self.assertIsNone(factory.paintDriver())
    painter = factory.create(self.rhi)
    self.assertTrue(factory.isValid())
    self.assertIsInstance(painter, QCanvasPainter)
    self.assertIs(factory.painter(), painter)
    self.assertIs(factory.create(self.rhi), painter)
    driver = factory.paintDriver()
    self.assertIsInstance(driver, QCanvasRhiPaintDriver)
    self.assertIs(factory.paintDriver(), driver)
    for wrong in (None, 5, factory):
      with self.assertRaises(TypeError):
        factory.create(wrong)

  def test_another_qrhi_is_refused_until_destroy(self) -> None:
    """Qt goes on with the first one and says nothing."""
    other = QRhi.create(QRhi.Implementation.Null, None)
    with self.assertRaises(ValueError):
      self.factory.create(other)
    self.factory.destroy()
    self.assertIsNotNone(self.factory.create(other))
    self.assertTrue(self.factory.isValid())

  def test_the_factory_lives_as_long_as_what_it_gave(self) -> None:
    """'QCanvasPainterFactory().create(rhi)': nobody else holds the factory,
    and nobody the QRhi."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    painter = QCanvasPainterFactory().create(
        QRhi.create(QRhi.Implementation.Null, None))
    gc.collect()
    painter.fillRect(0., 0., 4., 4.)
    canvas = painter.createCanvas(QSize(8, 8))
    texture = canvas.texture()
    del painter, canvas
    gc.collect()
    self.assertEqual(texture.pixelSize(), QSize(8, 8))

  def test_shared_instance(self) -> None:
    """One factory for a QRhi, ready at once."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    shared = QCanvasPainterFactory.sharedInstance(self.rhi)
    self.assertTrue(shared.isValid())
    self.assertIs(QCanvasPainterFactory.sharedInstance(self.rhi), shared)
    self.assertIsNot(shared.painter(), self.painter)
    other = QRhi.create(QRhi.Implementation.Null, None)
    self.assertIsNot(QCanvasPainterFactory.sharedInstance(other), shared)
    del other
    gc.collect()
    for wrong in (None, 5):
      with self.assertRaises(TypeError):
        QCanvasPainterFactory.sharedInstance(wrong)

  def test_destroy_ends_what_was_given(self) -> None:
    """The painter, the driver, an image and a texture would read what is
    gone; a canvas is a null canvas, a copy of another color too."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    canvas = self.painter.createCanvas(QSize(8, 8))
    copied = QCanvasOffscreenCanvas(canvas)
    copied.setFillColor(QColor(Qt.GlobalColor.red))
    texture, image = canvas.texture(), self.painter.addImage(self._texture())
    self.factory.destroy()
    self.assertFalse(self.factory.isValid())
    self.assertIsNone(self.factory.painter())
    for call in (
        lambda: self.painter.fillRect(0., 0., 4., 4.),
        self.driver.resetForNewFrame, image.width, texture.pixelSize):
      with self.assertRaises(RuntimeError):
        call()
    for one in (canvas, copied):
      self.assertTrue(one.isNull())
      self.assertEqual(one.width(), 0)
      self.assertIsNone(one.texture())
    painter = self.factory.create(self.rhi)
    painter.fillRect(0., 0., 4., 4.)

  def test_a_qrhi_of_qt_s_own_goes(self) -> None:
    """The QRhi Qt Quick makes goes when Qt sees fit: what was made with it
    is let go of in time."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    control, window = self._window()
    own, shared = QCanvasPainterFactory(), (
        QCanvasPainterFactory.sharedInstance(window.rhi()))
    painters = [own.create(window.rhi()), shared.painter()]
    canvases = [one.createCanvas(QSize(8, 8)) for one in painters]
    self._remove(control)
    self.assertFalse(own.isValid())
    with self.assertRaises(RuntimeError):
      shared.isValid()
    for painter in painters:
      with self.assertRaises(RuntimeError):
        painter.fillRect(0., 0., 4., 4.)
    self.assertEqual([one.isNull() for one in canvases], [True, True])
    self.assertIsNotNone(own.create(self.rhi))
    self._remove(window)

  def test_a_shared_factory_stays_with_its_qrhi(self) -> None:
    """Qt removes it with the QRhi it was made for, whatever QRhi it draws
    with by then."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    first = QRhi.create(QRhi.Implementation.Null, None)
    shared = QCanvasPainterFactory.sharedInstance(first)
    shared.destroy()
    with self.assertRaises(ValueError):
      shared.create(self.rhi)
    self.assertFalse(shared.isValid())
    self.assertIsNotNone(shared.create(first))

  def test_asked_for_again_and_again(self) -> None:
    """Qt keeps one function for the shared factory of a window, however
    often a program asks for it and lets go of it."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    control, window = self._window()
    counts = []
    for _ in range(3):
      self.assertTrue(
          QCanvasPainterFactory.sharedInstance(window.rhi()).isValid())
      gc.collect()
      counts.append(len(QRhi._cuteRhiCleanup()[0]))
    self.assertEqual(counts[0], counts[-1])
    self._remove(control, window)

  #  The paint driver

  def test_paint_into_a_render_target(self) -> None:
    """Every way to leave out what Qt leaves out."""
    driver, target = self.driver, self._target()
    red, size = QColor(Qt.GlobalColor.red), QSize(16, 8)
    depth = type(driver).BeginPaintFlag.DepthTest
    cb = self._begin()
    for more in ((), (red,), (Qt.GlobalColor.red,), (red, size),
                 (red, size, 2.0), (red, size, 2, depth), (QMatrix4x4(),),
                 (QMatrix4x4(), depth)):
      with self.subTest(count=len(more)):
        driver.beginPaint(cb, target, *more)
        self._draw()
        driver.endPaint()
    self.assertEqual(
        self.rhi.endOffscreenFrame(), QRhi.FrameOpResult.FrameOpSuccess)

  def test_paint_on_a_canvas(self) -> None:
    """What was painted on a canvas is drawn as an image."""
    driver, target = self.driver, self._target()
    canvas = self.painter.createCanvas(QSize(8, 8))
    depth = type(driver).BeginPaintFlag.DepthTest
    cb = self._begin()
    for more in ((), (depth,)):
      driver.beginPaint(canvas, cb, *more)
      self._draw()
      driver.endPaint()
    driver.beginPaint(cb, target)
    self.painter.drawImage(self.painter.addImage(canvas), 0., 0.)
    driver.endPaint()
    self.rhi.endOffscreenFrame()

  def test_a_pass_of_the_program_s_own(self) -> None:
    """'renderPaint' draws once after each 'endPaint' that recorded no
    pass."""
    driver, target, cb = self.driver, self._target(), self._begin()
    keep = type(driver).EndPaintFlag.DoNotRecordRenderPass
    with self.assertRaises(RuntimeError):
      driver.renderPaint()
    driver.beginPaint(cb, target)
    self._draw()
    driver.endPaint(keep)
    cb.beginPass(target, QColor(Qt.GlobalColor.black),
                 QRhiDepthStencilClearValue(1.0, 0))
    driver.renderPaint()
    with self.assertRaises(RuntimeError):
      driver.renderPaint()
    cb.endPass()
    driver.beginPaint(cb, target)
    driver.endPaint()
    with self.assertRaises(RuntimeError):
      driver.renderPaint()
    self.rhi.endOffscreenFrame()

  def test_a_driver_of_no_factory(self) -> None:
    """Qt reads a renderer such a driver does not have."""
    from cutienator.QtCanvasPainter import QCanvasRhiPaintDriver
    canvas = self.painter.createCanvas(QSize(8, 8))
    target, cb = self._target(), self._begin()
    for call in (
        lambda one: one.resetForNewFrame(), lambda one: one.renderPaint(),
        lambda one: one.beginPaint(cb, target),
        lambda one: one.beginPaint(cb, target, QMatrix4x4()),
        lambda one: one.beginPaint(canvas, cb)):
      with self.assertRaises(RuntimeError):
        call(QCanvasRhiPaintDriver())
    self.rhi.endOffscreenFrame()

  def test_no_paint_without_a_frame(self) -> None:
    """Qt writes into the command buffer without a look."""
    driver, target = self.driver, self._target()
    canvas, cb = self.painter.createCanvas(QSize(8, 8)), self._begin()
    driver.beginPaint(cb, target)
    self.rhi.endOffscreenFrame()
    for call in (driver.endPaint, lambda: driver.beginPaint(cb, target),
                 lambda: driver.beginPaint(cb, target, QMatrix4x4()),
                 lambda: driver.beginPaint(canvas, cb)):
      with self.assertRaises(RuntimeError):
        call()
    #  The next frame of the same QRhi ends what is open.
    self._begin()
    driver.endPaint()
    self.rhi.endOffscreenFrame()

  def test_what_is_painted_on_is_there_until_the_end(self) -> None:
    """The factory, the canvas and the render target stay until
    'endPaint'."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    driver, cb = self.driver, self._begin()
    canvas = self.painter.createCanvas(QSize(8, 8))
    copied = QCanvasOffscreenCanvas(canvas)
    copied.setFillColor(QColor(Qt.GlobalColor.red))
    driver.beginPaint(canvas, cb)
    for call in (self.factory.destroy,
                 lambda: self.factory.create(self.rhi),
                 lambda: self.painter.destroyCanvas(canvas),
                 lambda: self.painter.destroyCanvas(copied)):
      with self.assertRaises(RuntimeError):
        call()
    driver.endPaint()
    self.painter.destroyCanvas(copied)
    self.assertTrue(canvas.isNull())
    target = self._target()
    driver.beginPaint(cb, target)
    target.deleteLater()
    with self.assertRaises(RuntimeError):
      driver.endPaint()
    self.rhi.endOffscreenFrame()

  def test_another_qrhi_s_things_are_refused(self) -> None:
    """Qt mixes the things of two without a look."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    other = QRhi.create(QRhi.Implementation.Null, None)
    _, foreign = other.beginOffscreenFrame()
    painter = QCanvasPainterFactory.sharedInstance(other).painter()
    strange = painter.createCanvas(QSize(8, 8))
    target, cb, driver = self._target(), self._begin(), self.driver
    canvas = self.painter.createCanvas(QSize(8, 8))
    for call in (
        lambda: driver.beginPaint(foreign, target),
        lambda: driver.beginPaint(cb, self._target(other)),
        lambda: driver.beginPaint(cb, self._target(other), QMatrix4x4()),
        lambda: driver.beginPaint(strange, cb),
        lambda: driver.beginPaint(canvas, foreign),
        lambda: self.painter.addImage(self._texture(other)),
        lambda: self.painter.addImage(strange),
        lambda: self.painter.destroyCanvas(strange)):
      with self.assertRaises(ValueError):
        call()
    self.assertFalse(strange.isNull())
    other.endOffscreenFrame()
    self.rhi.endOffscreenFrame()
    with self.assertRaises(ValueError):
      driver.grabCanvas(strange, None, print)

  def test_what_begin_paint_refuses(self) -> None:
    """A target that is not made ready, a 'dpr' that is no scale, and what is
    no such object."""
    driver, target, cb = self.driver, self._target(), self._begin()
    with self.assertRaises(ValueError):
      driver.beginPaint(cb, self._target(made=False))
    red = QColor(Qt.GlobalColor.red)
    for dpr in (0.0, -1.0, float('nan'), float('inf')):
      with self.assertRaises(ValueError):
        driver.beginPaint(cb, target, red, QSize(8, 8), dpr)
    for wrong in ((None, target), (cb, None), (target, cb), (cb, cb),
                  (cb, target, 1.5), (cb,), ()):
      with self.assertRaises(TypeError):
        driver.beginPaint(*wrong)
    driver.beginPaint(cb, target)
    driver.endPaint()
    self.rhi.endOffscreenFrame()

  def test_grab_within_a_frame(self) -> None:
    """Within a frame and outside of a paint Qt writes into a command buffer
    that is not there."""
    canvas, sizes = self.painter.createCanvas(QSize(8, 4)), []

    def note(image: Any) -> None:
      """Notes the size of the picture."""
      sizes.append((image.width(), image.height()))

    self.driver.grabCanvas(canvas, None, note)
    self.assertEqual(sizes, [(8, 4)])
    cb = self._begin()
    with self.assertRaises(RuntimeError):
      self.driver.grabCanvas(canvas, None, note)
    self.driver.beginPaint(canvas, cb)
    self.driver.grabCanvas(canvas, None, note)
    self.driver.endPaint()
    self.rhi.endOffscreenFrame()
    self.assertEqual(sizes, [(8, 4)] * 2)

  def test_a_render_target_that_went(self) -> None:
    """The paint goes with it, and the driver is there for the next one. Qt
    would take no other before the end of the first."""
    driver, target, cb = self.driver, self._target(), self._begin()
    driver.beginPaint(cb, target)
    self._draw()
    target.deleteLater()
    with self.assertRaises(RuntimeError):
      driver.endPaint()
    driver.beginPaint(cb, self._target())
    self._draw()
    driver.endPaint()
    self.rhi.endOffscreenFrame()
    self.factory.destroy()

  def test_what_is_drawn_stays_until_end_paint(self) -> None:
    """'endPaint' reads the texture of every image that was drawn."""
    texture, canvas = self._texture(), self.painter.createCanvas(QSize(8, 8))
    painter, cb = self.painter, self._begin()
    self.driver.beginPaint(cb, self._target())
    images = [painter.addImage(texture), painter.addImage(canvas)]
    for image in images:
      painter.drawImage(image, 0., 0.)
    for _ in range(2):
      for call in (texture.deleteLater, texture.destroy,
                   lambda: painter.destroyCanvas(canvas)):
        with self.assertRaises(RuntimeError):
          call()
    self.assertEqual([one.width() for one in images], [32, 8])
    self.driver.endPaint()
    texture.deleteLater()
    painter.destroyCanvas(canvas)
    for image in images:
      with self.assertRaises(RuntimeError):
        image.width()
    self.rhi.endOffscreenFrame()

  def test_what_render_paint_draws_is_lost(self) -> None:
    """'renderPaint' would draw what has no pipeline, or read a texture or a
    canvas that is gone."""
    driver, painter, target = self.driver, self.painter, self._target()
    keep = type(driver).EndPaintFlag.DoNotRecordRenderPass
    texture, shown, painted = self._texture(), *(
        painter.createCanvas(QSize(8, 8)) for _ in range(2))
    images, cb = [painter.addImage(texture), painter.addImage(shown)], (
        self._begin())
    for loss in (
        lambda: painter.fillRect(0., 0., 4., 4.), texture.deleteLater,
        lambda: painter.destroyCanvas(shown), driver.resetForNewFrame):
      driver.beginPaint(cb, target)
      for image in images[:]:
        painter.drawImage(image, 0., 0.)
      driver.endPaint(keep)
      loss()
      images = [one for one in images if not one.uglySide.isEmptied()]
      with self.assertRaises(RuntimeError) as caught:
        driver.renderPaint()
      self.assertIn('What the last one left is gone', str(caught.exception))
    self.assertEqual(images, [])
    driver.beginPaint(painted, cb)
    driver.endPaint(keep)
    painter.destroyCanvas(painted)
    with self.assertRaises(RuntimeError):
      driver.renderPaint()
    #  What changes nothing of the sort may be done in between.
    driver.beginPaint(cb, target)
    self._draw()
    driver.endPaint(keep)
    painter.addImage(self._texture())
    painter.createCanvas(QSize(8, 8))
    cb.beginPass(target, QColor(Qt.GlobalColor.black),
                 QRhiDepthStencilClearValue(1.0, 0))
    driver.renderPaint()
    cb.endPass()
    self.rhi.endOffscreenFrame()

  def test_grab_by_a_destroyed_factory(self) -> None:
    """A function Qt was never handed is not held."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    canvas, held = QCanvasOffscreenCanvas(), self.driver._getGrabHold()[2]
    self.factory.destroy()
    before = len(held)
    with self.assertRaises(RuntimeError):
      self.driver.grabCanvas(canvas, None, print)
    self.assertEqual(len(held), before)

  #  The canvas and the painter

  def test_the_texture_of_a_canvas_where_another_was(self) -> None:
    """The cute object of a texture the program removed does not stand for
    the one of a canvas made in its place."""
    gone = []
    for _ in range(20):
      gone.append(self._texture())
      gone[-1].deleteLater()
      canvas = self.painter.createCanvas(QSize(32, 16))
      self.assertEqual(canvas.texture().pixelSize(), QSize(32, 16))

  def test_the_texture_holds_the_painter(self) -> None:
    """A canvas may stand for another picture after 'swap', or for none; and
    one out of a QVariant does not say whose it is."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    canvas, seen = self.painter.createCanvas(QSize(8, 4)), (
        weakref.ref(self.factory))
    texture, other = canvas.texture(), QVariant.fromValue(canvas).value()
    self.assertIs(other.texture(), texture)
    canvas.swap(QCanvasOffscreenCanvas())
    self.painter = self.driver = self.factory = None
    gc.collect()
    self.assertIsNotNone(seen())
    self.assertEqual(texture.pixelSize(), QSize(8, 4))
    seen().painter().destroyCanvas(other)
    self.assertTrue(other.isNull())

  def test_a_texture_made_anew_is_drawn(self) -> None:
    """Qt gives its image the number of the one before, and lets go of an
    image by its number as the next paint begins."""
    texture, painter = self._texture(), self.painter
    first = painter.addImage(texture).id()
    texture.destroy()
    self.assertEqual([*painter.__gone_images__], [first])
    self.assertTrue(texture.create())
    image = painter.addImage(texture)
    self.assertEqual(image.id(), first)
    self.assertEqual([*painter.__gone_images__], [])
    texture.deleteLater()
    cb = self._begin()
    #  A paint on a canvas too has Qt let go of it.
    self.driver.beginPaint(painter.createCanvas(QSize(8, 8)), cb)
    self.assertEqual([*painter.__gone_images__], [])
    self.driver.endPaint()
    self.rhi.endOffscreenFrame()

  def test_one_texture_and_two_painters(self) -> None:
    """Each lets go of it, however often it was added, and either refuses
    while it is painting."""
    from cutienator.QtCanvasPainter import QCanvasPainterFactory
    texture, target = self._texture(), self._target()
    other = QCanvasPainterFactory.sharedInstance(self.rhi).painter()
    calls, address = (
        QRhiResource.__removal_calls__, texture.uglySide.getAddress())
    self.painter.addImage(texture)
    call = calls[address]
    for _ in range(3):
      images = [one.addImage(texture) for one in (self.painter, other)]
    self.assertIs(calls[address], call)
    self.driver.beginPaint(self._begin(), target)
    with self.assertRaises(RuntimeError):
      texture.deleteLater()
    self.assertEqual([one.width() for one in images], [32, 32])
    self.driver.endPaint()
    self.rhi.endOffscreenFrame()
    texture.deleteLater()
    for image in images:
      with self.assertRaises(RuntimeError):
        image.width()

  def test_image_by_the_painter_of_an_item(self) -> None:
    """Qt hands out that painter, and no factory: its images end with their
    textures as well, also where the program let go of the painter."""
    control, window = self._window()
    from cutienator.QtCore import QSizeF
    from cutienator.QtQuick import QQuickRenderTarget
    from cutienator.QtCanvasPainter import QCanvasPainterItem
    from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
    made = []

    class Item(QCanvasPainterItem):
      """Notes its renderer."""

      def createItemRenderer(self) -> QCanvasPainterItemRenderer:
        """One that draws nothing."""
        made.append(QCanvasPainterItemRenderer())
        return made[-1]

    item, rhi = Item(window.contentItem()), window.rhi()
    item.setSize(QSizeF(32., 32.))
    target = self._target(rhi)
    window.setRenderTarget(QQuickRenderTarget.fromRhiRenderTarget(target))
    control.polishItems()
    control.beginFrame()
    control.sync()
    control.render()
    control.endFrame()
    texture = self._texture(rhi)
    image = made[0].painter().addImage(texture)
    gc.collect()
    self.assertEqual(image.width(), 32)
    texture.deleteLater()
    with self.assertRaises(RuntimeError):
      made[0].painter().drawImage(image, 0., 0.)
    self._remove(item, control, window)

  def test_the_texture_of_a_canvas(self) -> None:
    """It is the canvas's: the program does not remove it."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    canvas = self.painter.createCanvas(QSize(8, 4))
    texture = canvas.texture()
    self.assertIsInstance(texture, QRhiTexture)
    self.assertEqual(texture.pixelSize(), QSize(8, 4))
    self.assertIs(canvas.texture(), texture)
    for _ in range(2):
      for call in (texture.destroy, texture.deleteLater):
        with self.assertRaises(RuntimeError):
          call()
    self.assertEqual(texture.pixelSize(), QSize(8, 4))
    self.painter.destroyCanvas(canvas)
    self.assertTrue(canvas.isNull())
    with self.assertRaises(RuntimeError):
      texture.pixelSize()
    self.assertIsNone(QCanvasOffscreenCanvas().texture())
    self.painter.destroyCanvas(canvas)

  def test_the_texture_of_a_canvas_that_is_gone(self) -> None:
    """Where it was, other things of the QRhi are made, which the program
    does remove."""
    self.painter.createCanvas(QSize(32, 16)).texture()
    self.painter.addImage(self._texture())
    self.painter = self.driver = self.factory = None
    gc.collect()
    for one in [self._texture() for _ in range(300)]:
      one.deleteLater()

  def test_a_canvas_and_its_copies_go_together(self) -> None:
    """Qt has the copies that share its data follow, and goes on reading by
    the others."""
    from cutienator.QtCanvasPainter import QCanvasOffscreenCanvas
    canvas = self.painter.createCanvas(QSize(8, 4))
    alike, other = QCanvasOffscreenCanvas(canvas), copy.copy(canvas)
    other.setFillColor(QColor(Qt.GlobalColor.red))
    swapped = QCanvasOffscreenCanvas()
    alike.swap(swapped)
    self.assertTrue(alike.isNull())
    self.painter.destroyCanvas(canvas)
    for one in (canvas, other, swapped):
      self.assertTrue(one.isNull())
      self.assertEqual(one.size(), QSize())
    self.painter.createCanvas(QSize(8, 4)).swap(alike)
    self.assertFalse(alike.isNull())
    empty = self.painter.createCanvas(QSize(8, 4))
    empty.swap(QCanvasOffscreenCanvas())
    self.factory.destroy()
    self.assertTrue(alike.isNull())

  def test_image_of_a_texture(self) -> None:
    """The texture of a program is drawn, until the program removes it."""
    texture, target = self._texture(), self._target()
    image = self.painter.addImage(texture)
    self.assertEqual((image.width(), image.height()), (32, 16))
    again = self.painter.addImage(
        texture, type(self.painter).ImageFlag.Nearest)
    self.assertEqual(again, image)
    cb = self._begin()
    self.driver.beginPaint(cb, target)
    self.painter.drawImage(image, 0., 0.)
    self.driver.endPaint()
    self.rhi.endOffscreenFrame()
    texture.deleteLater()
    for one in (image, again):
      with self.assertRaises(RuntimeError):
        self.painter.drawImage(one, 0., 0.)
    #  The same texture made anew is another image.
    texture = self._texture()
    first = self.painter.addImage(texture)
    texture.destroy()
    with self.assertRaises(RuntimeError):
      first.width()
    self.assertTrue(texture.create())
    self.painter.removeImage(self.painter.addImage(texture))
    self.assertEqual(self.painter.addImage(texture).width(), 32)
    for wrong in (None, 5, self.rhi):
      with self.assertRaises(TypeError):
        self.painter.addImage(wrong)

  def test_image_of_a_canvas_that_goes(self) -> None:
    """'destroyCanvas' takes the image back too."""
    canvas = self.painter.createCanvas(QSize(8, 4))
    image = self.painter.addImage(canvas)
    self.assertEqual(image.width(), 8)
    self.painter.destroyCanvas(canvas)
    with self.assertRaises(RuntimeError):
      image.width()

  def test_a_painter_with_nothing_to_draw_with(self) -> None:
    """'QCanvasPainter()' has no renderer, which Qt reads."""
    from cutienator.QtCanvasPainter import QCanvasPainter
    image = QImage(8, 8, QImage.Format.Format_RGBA8888)
    canvas = self.painter.createCanvas(QSize(8, 4))
    for one in (image, self._texture(), canvas):
      with self.assertRaises(RuntimeError):
        QCanvasPainter().addImage(one)

  #  The brush

  def test_shaders_of_a_brush(self) -> None:
    """A QShader is taken as the name of a file is, each of its stage."""
    from cutienator.QtCanvasPainter import QCanvasCustomBrush
    vertex, fragment = (
        QShader.fromSerialized(QByteArray(base64.b64decode(one)))
        for one in (VERTEX, FRAGMENT))
    self.assertTrue(vertex.isValid() and fragment.isValid())
    brush = QCanvasCustomBrush()
    brush.setVertexShader(vertex)
    brush.setFragmentShader(fragment)
    self.assertNotEqual(brush, QCanvasCustomBrush())
    with self.assertRaises(ValueError):
      brush.setVertexShader(fragment)
    with self.assertRaises(ValueError):
      brush.setFragmentShader(vertex)
    twin = QCanvasCustomBrush()
    twin.setVertexShader(vertex)
    self.assertNotEqual(brush, twin)
    twin.setFragmentShader(fragment)
    self.assertEqual(brush, twin)
    target, cb = self._target(), self._begin()
    self.driver.beginPaint(cb, target)
    self.painter.setFillStyle(brush)
    self.painter.fillRect(0., 0., 8., 8.)
    self.driver.endPaint()
    self.rhi.endOffscreenFrame()
    for one in (vertex, fragment):
      twin.setVertexShader(QShader())
      twin.setFragmentShader(QShader())
    self.assertEqual(twin, QCanvasCustomBrush())
    for wrong in (None, 5, brush):
      with self.assertRaises(TypeError):
        brush.setVertexShader(wrong)


if __name__ == '__main__':
  unittest.main()
