"""
TestVersionsKept looks at what stands behind the classes for the versions
of OpenGL: the addresses Qt found for each version, copies of them, whose
the functions are, and what says which version there is. By hand, as the
addresses have to be those the driver gives.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import unittest
from typing import Any, List

from cutienator import QtOpenGL
from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtGui import QSurfaceFormat
from cutienator.QtOpenGL import QAbstractOpenGLFunctions
from cutienator.QtOpenGL import QAbstractOpenGLFunctionsPrivate
from cutienator.QtOpenGL import QOpenGLFunctions_1_0
from cutienator.QtOpenGL import QOpenGLFunctions_2_1
from cutienator.QtOpenGL import QOpenGLVersionFunctionsBackend
from cutienator.QtOpenGL import QOpenGLVersionFunctionsFactory
from cutienator.QtOpenGL import QOpenGLVersionProfile
from cutienator.QtOpenGL import QOpenGLVersionStatus

from tests.open_gl import OpenGLTest

Private, Backend = (QAbstractOpenGLFunctionsPrivate,
                    QOpenGLVersionFunctionsBackend)
#  What each version brought, as Qt's 'qopenglversionfunctions.h' has it: how
#  many functions, and the first and the last of them.
BROUGHT = (
    ('1_0_Core', 48, 'Viewport', 'CullFace'),
    ('1_1_Core', 16, 'Indexubv', 'DrawArrays'),
    ('1_2_Core', 6, 'CopyTexSubImage3D', 'BlendColor'),
    ('1_3_Core', 9, 'GetCompressedTexImage', 'ActiveTexture'),
    ('1_4_Core', 7, 'PointParameteriv', 'BlendFuncSeparate'),
    ('1_5_Core', 19, 'GetBufferPointerv', 'GenQueries'),
    ('2_0_Core', 93, 'VertexAttribPointer', 'VertexAttrib1d'),
    ('2_1_Core', 6, 'UniformMatrix4x3fv', 'UniformMatrix2x3fv'),
    ('3_0_Core', 84, 'IsVertexArray', 'VertexAttribI1i'),
    ('3_1_Core', 12, 'CopyBufferSubData', 'DrawArraysInstanced'),
    ('3_2_Core', 19, 'SampleMaski', 'GetInteger64i_v'),
    ('3_3_Core', 58, 'VertexAttribP4uiv', 'VertexAttribDivisor'),
    ('4_0_Core', 46, 'GetQueryIndexediv', 'MinSampleShading'),
    ('4_1_Core', 88, 'GetDoublei_v', 'ReleaseShaderCompiler'),
    ('4_2_Core', 12, 'TexStorage3D', 'DrawArraysInstancedBaseInstance'),
    ('4_3_Core', 43, 'TexStorage3DMultisample', 'DebugMessageControl'),
    ('4_4_Core', 9, 'BindVertexBuffers', 'BufferStorage'),
    ('4_5_Core', 106, 'TextureBarrier', 'ClipControl'),
    ('1_0_Deprecated', 258, 'Translatef', 'NewList'),
    ('1_1_Deprecated', 17, 'PushClientAttrib', 'GetPointerv'),
    ('1_2_Deprecated', 32, 'ColorTableParameterfv', 'ColorTable'),
    ('1_3_Deprecated', 37, 'MultTransposeMatrixd', 'ClientActiveTexture'),
    ('1_4_Deprecated', 38, 'WindowPos3sv', 'FogCoordf'),
    ('2_0_Deprecated', 36, 'VertexAttrib4usv', 'VertexAttrib1d'),
    ('3_0_Deprecated', 20, 'VertexAttribI4usv', 'VertexAttribI1i'),
    ('3_3_Deprecated', 30, 'SecondaryColorP3uiv', 'VertexP2ui'),
    ('4_5_Deprecated', 12, 'GetnMinmax', 'GetnMapdv'),
)
#  How large an address is.
WORD = ctypes.sizeof(ctypes.c_void_p)


def words(one: Any, count: int, first: int = 0) -> List[int]:
  """Gives the addresses that a C++ object holds, from one on."""
  at = one.uglySide.getAddress() + first * WORD
  return [each or 0 for each in (ctypes.c_void_p * count).from_address(at)]


class TestVersionsKept(OpenGLTest):
  """What Qt knows of the versions of OpenGL in a context."""

  def setUp(self) -> None:
    """A context with all functions OpenGL ever had."""
    super().setUp()
    names = {each.name: each for each in self.versions}
    self.one = names.get('QOpenGLFunctions_4_5_Compatibility', None)
    if self.one is None:
      raise unittest.SkipTest('there is no OpenGL 4.5 here')
    self.context = self.one.context
    self.assertTrue(self.context.makeCurrent(self.one.surface))

  def test_what_a_version_brought(self) -> None:
    """Finds the functions of each version, and copies what Qt found."""
    versions = set()
    for name, count, first, last in BROUGHT:
      with self.subTest(name=name):
        kind = getattr(QtOpenGL, 'QOpenGLFunctions_%sBackend' % name)
        version = kind.versionStatus()
        self.assertEqual(version.name.lower(), 'opengl_%s' % name.lower())
        versions.add(version.value)
        one = Private.functionsBackend(self.context, version)
        self.assertIsInstance(one, kind)
        self.assertIsInstance(one, Backend)
        self.assertIs(one.context, self.context)
        #  Behind the context and how many use it come the functions.
        found = words(one, count, 2)
        self.assertEqual(
            (found[0], found[-1]),
            tuple(self.context.getProcAddress('gl' + each) or 0
                  for each in (first, last)))
        copied = kind(one)
        self.assertNotEqual(copied.uglySide.getAddress(),
                            one.uglySide.getAddress())
        self.assertEqual(words(copied, count, 2), found)
        self.assertIs(copied.context, self.context)
        self.assertEqual(copied.refs.loadRelaxed(), one.refs.loadRelaxed())
    self.assertEqual(versions, {*range(len(BROUGHT))})

  def test_functions_of_a_version(self) -> None:
    """Makes the table of a version: with nothing in it, and as a copy, which
    has what the other one has, and stays as it is."""
    for name, count, first, last in BROUGHT:
      with self.subTest(name=name):
        kind = getattr(
            QtOpenGL, 'QOpenGLFunctions_%sBackend' % name).Functions
        one = kind()
        self.assertIsNone(getattr(one, first))
        self.assertIsNone(getattr(one, last))
        self.assertEqual(words(one, count), [0] * count)
        given = [*range(1000, 1000 + count)]
        ctypes.memmove(one.uglySide.getAddress(),
                       (ctypes.c_void_p * count)(*given), count * WORD)
        other = kind(one)
        self.assertNotEqual(
            other.uglySide.getAddress(), one.uglySide.getAddress())
        self.assertEqual(words(other, count), given)
        ctypes.memset(one.uglySide.getAddress(), 0, count * WORD)
        self.assertEqual(words(other, count), given)

  def test_a_backend_of_a_program(self) -> None:
    """Makes what stands behind the functions, for a context or for none."""
    one = Backend(self.context)
    self.assertIs(one.context, self.context)
    self.assertEqual(one.refs.loadRelaxed(), 0)
    self.assertIsNone(Backend(None).context)
    other = Backend(one)
    self.assertNotEqual(
        other.uglySide.getAddress(), one.uglySide.getAddress())
    self.assertIs(other.context, self.context)

  def test_whose_they_are(self) -> None:
    """Sees whose the functions are: of the context they were made ready in,
    and of none once that lets them go."""
    one = QOpenGLFunctions_2_1()
    held = Private.get(one)
    self.assertEqual(held.uglySide.getAddress(),
                     one.d_func().uglySide.getAddress())
    self.assertEqual((held.initialized, held.owningContext), (False, None))
    self.assertTrue(one.initializeOpenGLFunctions())
    self.assertTrue(held.initialized)
    self.assertIs(held.owningContext, self.context)
    self.assertIs(one.owningContext(), self.context)
    #  A copy says the same, and does not hear of what comes after.
    copied = Private(held)
    self.assertNotEqual(
        copied.uglySide.getAddress(), held.uglySide.getAddress())
    empty = Private()
    self.assertEqual((empty.initialized, empty.owningContext), (False, None))
    one.setOwningContext(None)
    self.assertIsNone(one.owningContext())
    self.assertIsNone(held.owningContext)
    self.assertTrue(copied.initialized)
    self.assertIs(copied.owningContext, self.context)
    one.setOwningContext(self.context)
    self.assertIs(held.owningContext, self.context)

  def test_told_that_the_context_goes(self) -> None:
    """Has a context know functions, which it tells as it goes; and has it
    know them no more, so that it does not."""
    for isKnown in (True, False):
      with self.subTest(isKnown=isKnown):
        context = type(self.context)()
        context.setFormat(self.context.format())
        self.assertTrue(context.create())
        self.assertTrue(context.makeCurrent(self.one.surface))
        one = QOpenGLFunctions_1_0()
        self.assertTrue(one.initializeOpenGLFunctions())
        held = one.d_func()
        if isKnown:
          Private.removeExternalFunctions(context, one)
          Private.insertExternalFunctions(context, one)
        else:
          Private.removeExternalFunctions(context, one)
        self.assertTrue(held.initialized)
        context.doneCurrent()
        gone = []
        context.destroyed.connect(lambda: gone.append(True))
        context.deleteLater()
        QCoreApplication.sendPostedEvents(
            context, QEvent.Type.DeferredDelete.value)
        self.assertEqual(gone, [True])
        self.assertEqual(held.initialized, not isKnown)
        #  Else it would go to the context as it is removed itself.
        one.setOwningContext(None)
        self.assertTrue(self.context.makeCurrent(self.one.surface))

  def test_functions_of_a_program(self) -> None:
    """Has a class of a program made ready by Qt's own function."""
    asked = []

    class Own(QAbstractOpenGLFunctions):
      """Functions of a program for no version."""

      def initializeOpenGLFunctions(self) -> bool:
        """Notes that it is asked, and hands it on."""
        asked.append(self)
        return super().initializeOpenGLFunctions()

    one = Own()
    self.assertFalse(one.isInitialized())
    self.assertIsNone(one.owningContext())
    self.assertTrue(one.initializeOpenGLFunctions())
    self.assertEqual(asked, [one])
    self.assertTrue(one.isInitialized())
    self.assertIs(one.owningContext(), self.context)
    #  The context makes the functions of a version, and makes them ready.
    profile = QOpenGLVersionProfile()
    profile.setVersion(2, 1)
    made = QOpenGLVersionFunctionsFactory.get(profile, self.context)
    self.assertIsInstance(made, QOpenGLFunctions_2_1)
    self.assertTrue(QAbstractOpenGLFunctions.initializeOpenGLFunctions(made))
    self.assertTrue(made.isInitialized())
    self.assertIs(made.owningContext(), self.context)
    factory = QOpenGLVersionFunctionsFactory()
    other = QOpenGLVersionFunctionsFactory(factory)
    self.assertNotEqual(other.uglySide.getAddress(),
                        factory.uglySide.getAddress())
    self.assertIs(other.get(profile, self.context), made)

  def test_which_version(self) -> None:
    """Says which version is wanted, and of which kind."""
    kind = QSurfaceFormat.OpenGLContextProfile
    rows = ((1, 5, False, True), (3, 0, False, True), (3, 1, False, False),
            (3, 2, True, False), (4, 0, True, False), (4, 5, True, False))
    self.assertFalse(QOpenGLVersionProfile().isValid())
    for major, minor, hasKinds, isOld in rows:
      with self.subTest(major=major, minor=minor):
        one = QOpenGLVersionProfile()
        one.setVersion(major, minor)
        self.assertEqual(
            (one.version(), one.hasProfiles(), one.isLegacyVersion(),
             one.isValid()), ((major, minor), hasKinds, isOld, True))
    shape = QSurfaceFormat()
    shape.setVersion(4, 1)
    shape.setProfile(kind.CompatibilityProfile)
    one = QOpenGLVersionProfile(shape)
    self.assertEqual((one.version(), one.profile()),
                     ((4, 1), kind.CompatibilityProfile))
    other = QOpenGLVersionProfile(one)
    self.assertNotEqual(
        other.uglySide.getAddress(), one.uglySide.getAddress())
    self.assertTrue(other == one)
    self.assertFalse(other != one)
    other.setProfile(kind.CoreProfile)
    self.assertEqual((one.profile(), other.profile()),
                     (kind.CompatibilityProfile, kind.CoreProfile))
    self.assertTrue(other != one)
    self.assertFalse(other == one)
    last = QOpenGLVersionProfile(one)
    last.setVersion(4, 2)
    self.assertTrue(last != one)
    self.assertFalse(last == one)

  def test_status_of_a_version(self) -> None:
    """Says whether a version is new or old, and compares two."""
    kind = QOpenGLVersionStatus
    status = kind.OpenGLStatus
    empty = kind()
    self.assertEqual(empty.status, status.InvalidStatus)
    self.assertTrue(empty == kind(0, 0, status.InvalidStatus))
    one = kind(3, 1, status.DeprecatedStatus)
    self.assertEqual(one.status, status.DeprecatedStatus)
    #  Two whole numbers, and the status behind them.
    self.assertEqual(
        [*(ctypes.c_int * 3).from_address(one.uglySide.getAddress())],
        [3, 1, status.DeprecatedStatus.value])
    self.assertTrue(one == kind(3, 1, status.DeprecatedStatus))
    self.assertFalse(one != kind(3, 1, status.DeprecatedStatus))
    for given in ((4, 1, status.DeprecatedStatus),
                  (3, 2, status.DeprecatedStatus),
                  (3, 1, status.CoreStatus),
                  (1, 3, status.DeprecatedStatus)):
      self.assertFalse(one == kind(*given))
      self.assertTrue(one != kind(*given))
    other = kind(one)
    self.assertNotEqual(
        other.uglySide.getAddress(), one.uglySide.getAddress())
    self.assertTrue(other == one)
    other.status = status.CoreStatus
    self.assertEqual(one.status, status.DeprecatedStatus)
    self.assertTrue(other != one)
