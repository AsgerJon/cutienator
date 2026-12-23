"""
TestLedgerByHandMatrix3x3 tests the items of the ledger written by hand
on 2026-12-07 (group matrix3x3): the cute class QMatrix3x3, Qt's name for
QGenericMatrix<3, 3, float>, written by hand, and the functions of
QMatrix4x4, QQuaternion, QOpenGLTextureBlitter, Qt3DExtras'
QTextureMaterial and QAbstractSpriteSheet that take or give one. They run
against the real target files. Where a check stands on a ritual the
target files here do not have yet (one written by hand on 2026-12-07),
it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  The 9 numbers 1 to 9, row by row, and the same matrix column by column,
#  as Qt keeps it.
ROWS = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0]
COLUMNS = [1.0, 4.0, 7.0, 2.0, 5.0, 8.0, 3.0, 6.0, 9.0]
IDENTITY = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]


def _app() -> Any:
  """Gives the application of the tests, made once: a QObject of Qt3D
  wants one, of any kind."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandMatrix3x3(BaseTest):
  """The items of group matrix3x3, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _assertNumbers(self, given: List[float], wanted: List[float]) -> None:
    """The numbers are the ones wanted, to the precision of a float."""
    self.assertEqual(len(given), len(wanted))
    for one, other in zip(given, wanted):
      self.assertAlmostEqual(one, other, places=5)

  #  QMatrix3x3 itself

  def test_matrix_made(self) -> None:
    """The four ways to make one: identity, numbers row by row, a copy,
    and Qt::Uninitialized."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QMatrix3x3
    plain = QMatrix3x3()
    self.assertTrue(self._orSkip(plain.isIdentity))
    self.assertEqual(plain.data(), IDENTITY)
    numbers = QMatrix3x3(ROWS)
    self.assertEqual(numbers.copyDataTo(), ROWS)
    self.assertEqual(numbers.data(), COLUMNS)
    self.assertEqual(numbers.constData(), COLUMNS)
    self.assertEqual(QMatrix3x3((*ROWS,)).copyDataTo(), ROWS)
    twin = QMatrix3x3(numbers)
    self.assertTrue(twin == numbers)
    twin[0, 0] = 10.0
    self.assertEqual(numbers(0, 0), 1.0)
    self.assertEqual(copy.copy(numbers).copyDataTo(), ROWS)
    self.assertEqual(copy.deepcopy(numbers).copyDataTo(), ROWS)
    loose = QMatrix3x3(Qt.Initialization.Uninitialized)
    loose.fill(2.5)
    self.assertEqual(loose.data(), [2.5] * 9)

  def test_matrix_numbers_refused(self) -> None:
    """Other than 9 numbers, or something not a number, is refused
    before C++."""
    from cutienator.QtGui import QMatrix3x3
    with self.assertRaises(ValueError):
      QMatrix3x3(ROWS[:8])
    with self.assertRaises(ValueError):
      QMatrix3x3(ROWS + [10.0])
    with self.assertRaises(TypeException):
      QMatrix3x3(ROWS[:8] + ['9'])
    with self.assertRaises(TypeException):
      QMatrix3x3(ROWS[:8] + [True])
    with self.assertRaises(TypeError):
      QMatrix3x3('123456789')

  def test_matrix_elements(self) -> None:
    """An element is read by row and column, and written by
    'matrix[row, column] = value'; Qt's order is column by column."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3(ROWS)
    self.assertEqual(self._orSkip(lambda: matrix(0, 1)), 2.0)
    self.assertEqual(matrix(2, 0), 7.0)
    self.assertEqual(matrix[1, 2], 6.0)
    matrix[1, 2] = -0.5
    matrix[2, 2] = 4
    self.assertEqual(matrix(1, 2), -0.5)
    self.assertEqual(matrix[2, 2], 4.0)
    self.assertEqual(
        matrix.copyDataTo(), [1.0, 2.0, 3.0, 4.0, 5.0, -0.5, 7.0, 8.0, 4.0])
    self.assertEqual(matrix.data()[7], -0.5)

  def test_matrix_elements_refused(self) -> None:
    """A row or a column outside 0, 1, 2 is refused with IndexError, a
    key not a pair or a value not a number with TypeException, all before
    C++."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3()
    with self.assertRaises(IndexError):
      matrix(3, 0)
    with self.assertRaises(IndexError):
      matrix(0, -1)
    with self.assertRaises(IndexError):
      matrix[2, 3]
    with self.assertRaises(IndexError):
      matrix[-1, 0] = 1.0
    with self.assertRaises(TypeException):
      matrix[0]
    with self.assertRaises(TypeException):
      matrix[0, 1, 2]
    with self.assertRaises(TypeException):
      matrix[0, 1.0]
    with self.assertRaises(TypeException):
      matrix[0, 0] = '1'
    with self.assertRaises(TypeException):
      matrix[True, 0]

  def test_matrix_identity_fill_transposed(self) -> None:
    """isIdentity, setToIdentity, fill and transposed."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3(ROWS)
    self.assertFalse(self._orSkip(matrix.isIdentity))
    self.assertEqual(matrix.transposed().copyDataTo(), COLUMNS)
    matrix.fill(-1.0)
    self.assertEqual(matrix.copyDataTo(), [-1.0] * 9)
    matrix.setToIdentity()
    self.assertTrue(matrix.isIdentity())
    self.assertEqual(matrix.copyDataTo(), IDENTITY)

  def test_matrix_arithmetic(self) -> None:
    """The operators Qt declares for QGenericMatrix, for QMatrix3x3."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3(ROWS)
    identity = QMatrix3x3()
    added = self._orSkip(lambda: matrix + matrix)
    self.assertEqual(added.copyDataTo(), [2 * x for x in ROWS])
    self.assertEqual(
        (matrix - identity).copyDataTo(),
        [0.0, 2.0, 3.0, 4.0, 4.0, 6.0, 7.0, 8.0, 8.0])
    self.assertEqual(
        (matrix * matrix).copyDataTo(),
        [30.0, 36.0, 42.0, 66.0, 81.0, 96.0, 102.0, 126.0, 150.0])
    self.assertEqual((matrix * identity).copyDataTo(), ROWS)
    self.assertEqual((matrix * 2).copyDataTo(), [2 * x for x in ROWS])
    self.assertEqual((0.5 * matrix).copyDataTo(), [x / 2 for x in ROWS])
    self.assertEqual((matrix / 4).copyDataTo(), [x / 4 for x in ROWS])
    self.assertEqual((-matrix).copyDataTo(), [-x for x in ROWS])
    self.assertEqual(matrix.copyDataTo(), ROWS)

  def test_matrix_in_place(self) -> None:
    """+=, -=, *= and /= change the matrix itself."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3(ROWS)
    same = matrix
    self._orSkip(lambda: matrix.__iadd__(QMatrix3x3(ROWS)))
    matrix -= QMatrix3x3()
    matrix *= 3
    matrix /= 2
    self.assertIs(matrix, same)
    wanted = [(2 * x - (1.0 if i in (0, 4, 8) else 0.0)) * 1.5
              for i, x in enumerate(ROWS)]
    self._assertNumbers(matrix.copyDataTo(), wanted)

  def test_matrix_compare(self) -> None:
    """== and != as Qt compares; anything not a QMatrix3x3 is not
    equal."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3(ROWS)
    self.assertTrue(self._orSkip(lambda: matrix == QMatrix3x3(ROWS)))
    self.assertFalse(matrix != QMatrix3x3(ROWS))
    self.assertTrue(matrix != QMatrix3x3())
    self.assertFalse(matrix == ROWS)
    self.assertFalse(matrix == 1.0)

  def test_matrix_arithmetic_refused(self) -> None:
    """An operand Qt declares no operator for is refused by Python."""
    from cutienator.QtGui import QMatrix3x3
    matrix = QMatrix3x3(ROWS)
    with self.assertRaises(TypeError):
      matrix + 1.0
    with self.assertRaises(TypeError):
      matrix / matrix
    with self.assertRaises(TypeError):
      matrix * 'x'

  def test_matrix_in_package(self) -> None:
    """QtGui names the class."""
    import cutienator.QtGui as QtGui
    from cutienator.QtGui._q_matrix3x3 import QMatrix3x3
    self.assertIs(QtGui.QMatrix3x3, QMatrix3x3)
    self.assertIn('QMatrix3x3', dir(QtGui))
    self.assertEqual(QMatrix3x3.__qt_class__, 'QMatrix3x3')

  #  QMatrix4x4

  def test_matrix4x4_normal_matrix(self) -> None:
    """The normal matrix of a scale is its inverse, at the top left."""
    from cutienator.QtGui import QMatrix3x3, QMatrix4x4
    matrix = QMatrix4x4()
    matrix.scale(2.0, 4.0, 8.0)
    normal = matrix.normalMatrix()
    self.assertIsInstance(normal, QMatrix3x3)
    self.assertEqual(
        self._orSkip(normal.copyDataTo),
        [0.5, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 0.125])
    self.assertTrue(QMatrix4x4().normalMatrix().isIdentity())

  def test_matrix4x4_to_generic_matrix(self) -> None:
    """toGenericMatrix(3, 3) gives the 3 by 3 matrix at the top left."""
    from cutienator.QtGui import QMatrix3x3, QMatrix4x4
    matrix = QMatrix4x4(*(float(x) for x in range(1, 17)))
    small = matrix.toGenericMatrix(3, 3)
    self.assertIsInstance(small, QMatrix3x3)
    self.assertEqual(
        self._orSkip(small.copyDataTo),
        [1.0, 2.0, 3.0, 5.0, 6.0, 7.0, 9.0, 10.0, 11.0])

  def test_matrix4x4_to_generic_matrix_refused(self) -> None:
    """A size Qt has no name for names the class missing (the seven others
    Qt names have a cute class since 2026-12-22); a size below 1 or a bool
    is refused before C++."""
    from cutienator.QtGui import QMatrix4x4
    matrix = QMatrix4x4()
    with self.assertRaises(NotImplementedError) as caught:
      matrix.toGenericMatrix(2, 5)
    self.assertIn('QGenericMatrix<2, 5, float>', str(caught.exception))
    with self.assertRaises(NotImplementedError) as caught:
      matrix.toGenericMatrix(4, 4)
    self.assertIn('QGenericMatrix<4, 4, float>', str(caught.exception))
    with self.assertRaises(NotImplementedError) as caught:
      matrix.toGenericMatrix(1, 5)
    self.assertIn('QGenericMatrix<1, 5, float>', str(caught.exception))
    with self.assertRaises(TypeError):
      matrix.toGenericMatrix(0, 3)
    with self.assertRaises(TypeError):
      matrix.toGenericMatrix(3, -1)
    with self.assertRaises(TypeException):
      matrix.toGenericMatrix(True, 3)
    with self.assertRaises(TypeError):
      matrix.toGenericMatrix('3', 3)

  #  QQuaternion

  def test_quaternion_to_rotation_matrix(self) -> None:
    """A quarter turn about z, as a rotation matrix."""
    from cutienator.QtGui import QMatrix3x3, QQuaternion
    turn = QQuaternion.fromAxisAndAngle(0.0, 0.0, 1.0, 90.0)
    rotation = turn.toRotationMatrix()
    self.assertIsInstance(rotation, QMatrix3x3)
    self._assertNumbers(
        self._orSkip(rotation.copyDataTo),
        [0.0, -1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0])

  def test_quaternion_from_rotation_matrix(self) -> None:
    """A quarter turn about z, from its rotation matrix; anything but a
    QMatrix3x3 refused."""
    from cutienator.QtGui import QMatrix3x3, QQuaternion
    rotation = QMatrix3x3([0.0, -1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0])
    turn = self._orSkip(lambda: QQuaternion.fromRotationMatrix(rotation))
    self.assertIsInstance(turn, QQuaternion)
    half = 0.5 ** 0.5
    self.assertAlmostEqual(turn.scalar(), half, places=5)
    self.assertAlmostEqual(turn.z(), half, places=5)
    self.assertAlmostEqual(turn.x(), 0.0, places=5)
    self.assertAlmostEqual(turn.y(), 0.0, places=5)
    with self.assertRaises(TypeError):
      QQuaternion.fromRotationMatrix([0.0] * 9)

  #  QOpenGLTextureBlitter

  def test_blitter_source_transform(self) -> None:
    """The source transform of a part of a texture, for both origins."""
    from cutienator.QtCore import QRectF, QSize
    from cutienator.QtGui import QMatrix3x3
    from cutienator.QtOpenGL import QOpenGLTextureBlitter
    Origin = QOpenGLTextureBlitter.Origin
    part, size = QRectF(16.0, 32.0, 32.0, 16.0), QSize(64, 64)
    bottom = QOpenGLTextureBlitter.sourceTransform(
        part, size, Origin.OriginBottomLeft)
    self.assertIsInstance(bottom, QMatrix3x3)
    self.assertEqual(
        self._orSkip(bottom.copyDataTo),
        [0.5, 0.0, 0.25, 0.0, 0.25, 0.5, 0.0, 0.0, 1.0])
    top = QOpenGLTextureBlitter.sourceTransform(
        part, size, Origin.OriginTopLeft)
    self.assertEqual(
        top.copyDataTo(), [0.5, 0.0, 0.25, 0.0, -0.25, 0.5, 0.0, 0.0, 1.0])
    with self.assertRaises(TypeError):
      QOpenGLTextureBlitter.sourceTransform(part, part, Origin.OriginTopLeft)

  def test_blitter_blit_takes_matrix3x3(self) -> None:
    """The form of blit taking a QMatrix3x3 is there, and refuses
    anything else before C++ (no OpenGL context is asked for): a texture
    a GLuint cannot hold too."""
    from cutienator.QtGui import QMatrix3x3, QMatrix4x4
    from cutienator.QtOpenGL import QOpenGLTextureBlitter
    blitter = QOpenGLTextureBlitter()
    with self.assertRaises(TypeError):
      blitter.blit(1, QMatrix4x4(), [0.0] * 9)
    with self.assertRaises(OverflowError):
      blitter.blit(-1, QMatrix4x4(), QMatrix3x3())
    with self.assertRaises(OverflowError):
      blitter.blit(2 ** 32, QMatrix4x4(), QMatrix3x3())

  #  Qt3DExtras

  def test_material_texture_transform(self) -> None:
    """A new QTextureMaterial has the identity as its texture
    transform."""
    from cutienator.QtGui import QMatrix3x3
    from cutienator import Qt3DExtras
    material = self._orSkip(Qt3DExtras.QTextureMaterial)
    transform = material.textureTransform()
    self.assertIsInstance(transform, QMatrix3x3)
    self.assertTrue(self._orSkip(transform.isIdentity))

  def test_material_set_texture_transform(self) -> None:
    """The texture transform set is the one read back; anything but a
    QMatrix3x3 refused."""
    from cutienator.QtGui import QMatrix3x3
    from cutienator import Qt3DExtras
    material = self._orSkip(Qt3DExtras.QTextureMaterial)
    wanted = self._orSkip(lambda: QMatrix3x3(ROWS).transposed())
    material.setTextureTransform(wanted)
    self.assertTrue(material.textureTransform() == wanted)
    self.assertEqual(material.textureTransform().copyDataTo(), COLUMNS)
    with self.assertRaises(TypeError):
      material.setTextureTransform(ROWS)

  def test_material_texture_transform_changed(self) -> None:
    """The signal hands a function connected to it a QMatrix3x3 of its
    own, when the transform is set and when it is emitted."""
    from cutienator.QtGui import QMatrix3x3
    from cutienator import Qt3DExtras
    material = self._orSkip(Qt3DExtras.QTextureMaterial)
    seen = []
    material.textureTransformChanged.connect(
        lambda given: seen.append(given))
    wanted = self._orSkip(lambda: QMatrix3x3(ROWS).transposed())
    material.setTextureTransform(wanted)
    self.assertEqual(len(seen), 1)
    self.assertIsInstance(seen[0], QMatrix3x3)
    self.assertEqual(seen[0].copyDataTo(), COLUMNS)
    material.textureTransformChanged.emit(QMatrix3x3())
    self.assertEqual(len(seen), 2)
    self.assertTrue(seen[1].isIdentity())

  def test_sprite_sheet_texture_transform(self) -> None:
    """A sprite grid with no texture has the identity as its texture
    transform."""
    from cutienator.QtGui import QMatrix3x3
    from cutienator import Qt3DExtras
    grid = self._orSkip(Qt3DExtras.QSpriteGrid)
    transform = grid.textureTransform()
    self.assertIsInstance(transform, QMatrix3x3)
    self.assertEqual(self._orSkip(transform.copyDataTo), IDENTITY)

  def test_sprite_sheet_texture_transform_changed(self) -> None:
    """The signal of QAbstractSpriteSheet hands a QMatrix3x3, when
    emitted from Python too; anything else is refused."""
    from cutienator.QtGui import QMatrix3x3
    from cutienator import Qt3DExtras
    grid = self._orSkip(Qt3DExtras.QSpriteGrid)
    seen = []
    grid.textureTransformChanged.connect(lambda given: seen.append(given))
    sent = QMatrix3x3(ROWS)
    self._orSkip(lambda: grid.textureTransformChanged.emit(sent))
    self.assertEqual(len(seen), 1)
    self.assertIsInstance(seen[0], QMatrix3x3)
    self.assertEqual(seen[0].copyDataTo(), ROWS)
    with self.assertRaises(TypeError):
      grid.textureTransformChanged.emit(ROWS)
