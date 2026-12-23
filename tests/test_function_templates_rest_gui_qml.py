"""
TestFunctionTemplatesRestGuiQml tests templates of Qt written by hand on
2026-12-06 in QtGui and QtQuick: 'nativeInterface' of QScreen,
QOpenGLContext, QOffscreenSurface and QSGTexture, whose type is an
argument, as 'nativeInterface<QNativeInterface::QWaylandScreen>()' is
'nativeInterface(QNativeInterface.QWaylandScreen)'. They run against the
real target files, on the platform the tests run on: a screen and a
context have a native interface only of the platform that made them, and
none on 'offscreen', where None comes back; a texture has its own on
every platform. What Python refuses before C++ is checked everywhere.
Where a check stands on a ritual the target file of the machine does not
have, as one written by hand on 2026-12-06 before the four horsemen
built it, or one of another system, it is skipped, saying so. What stays
a stub is checked to say so, and 'toGenericMatrix(3, 3)', which no
longer is one, to give a QMatrix3x3. The tests of QWindow, of the
native interfaces of a screen in QNativeInterface::Private, and of
QPlatformIntegration's 'call' stood on Qt's private API, out since
2026-12-08: they are in archive/tests/removed_20261212.py. A QWindow
has no native interface in Qt's public API, so 'nativeInterface' of
QWindow refuses every class, and no ritual of it is shipped (the
ledger's P30, 2026-12-14).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Tuple


def _app() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestFunctionTemplatesRestGuiQml(BaseTest):
  """The native interfaces of QScreen, QOpenGLContext, QOffscreenSurface
  and QSGTexture."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a screen and a context want."""
    cls.app = _app()

  def setUp(self) -> None:
    """A screen and a context want an application of QtGui: one made
    before these tests by tests of QtCore alone is none."""
    from cutienator.QtGui import QGuiApplication
    if not isinstance(self.app, QGuiApplication):
      self.skipTest('needs a QGuiApplication, and a QCoreApplication was '
                    'made before these tests')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target file of this machine does not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('the target file here has no ritual for it (the four '
                    'horsemen build it): %s' % str(missing)[:120])

  @staticmethod
  def _orElsewhere(call: Callable) -> Any:
    """Gives what 'call' gives, or NotImplemented where the target file
    of this machine has no ritual for it: Qt declares the native
    interface asked for on another system only."""
    try:
      return call()
    except NotImplementedError:
      return NotImplemented

  @staticmethod
  def _createTexture() -> Any:
    """Gives a QSGTexture of a class of Python, which writes what Qt
    leaves to a class built on it."""
    from cutienator.QtCore import QSize
    from cutienator.QtQuick import QSGTexture

    class Texture(QSGTexture):
      """A texture of 4 by 4 with nothing to draw."""

      def comparisonKey(self) -> int:
        """One key for every texture of this class."""
        return 7

      def textureSize(self) -> QSize:
        """The size of the texture."""
        return QSize(4, 4)

      def hasAlphaChannel(self) -> bool:
        """It has none."""
        return False

      def hasMipmaps(self) -> bool:
        """It has none."""
        return False

    return Texture()

  def test_screen(self) -> None:
    """A screen has the native interface of its platform alone: that of
    Wayland under Wayland, and None elsewhere."""
    from cutienator.QtGui import QNativeInterface
    screen = self.app.primaryScreen()
    wayland = QNativeInterface.QWaylandScreen
    found = self._orElsewhere(lambda: screen.nativeInterface(wayland))
    if self.app.platformName() == 'wayland':
      self.assertIsInstance(found, wayland)
      self.assertIs(screen.nativeInterface(wayland), found)
    else:
      self.assertIn(found, (None, NotImplemented))
    if sys.platform.startswith('linux'):
      self.assertIsNot(found, NotImplemented)

  def test_screen_has_no_private_native_interface(self) -> None:
    """The native interfaces of a QScreen that Qt declares in a private
    header alone (the ledger's P61) have no ritual and no place in
    'nativeInterface': no sigil file of QtGui lists one, the ritual file
    of QScreen reads no private header of Qt, and what is refused names
    the public ones alone."""
    import os
    from cutienator import occult
    from cutienator.occult import Rituals
    from cutienator.QtGui import QScreen
    names = [name for name in Rituals.getSigils('QtGui')
             if name.startswith('ritual_cute_screen_native')]
    self.assertEqual(names, [])
    folder = os.path.dirname(os.path.abspath(occult.__file__))
    path = os.path.join(folder, 'rituals', 'QtGuiRituals', 'q_screen.cpp')
    with open(path) as file:
      lines = [line for line in file if line.startswith('#include')]
    self.assertTrue(lines)
    self.assertEqual([line for line in lines if '_p.h' in line], [])
    screen = self.app.primaryScreen()
    for wrong in (QScreen, int, None, 'QXcbScreen'):
      with self.assertRaises(TypeError) as caught:
        screen.nativeInterface(wrong)
      self.assertIn('QWaylandScreen', str(caught.exception))
      self.assertNotIn('Private', str(caught.exception))

  def test_context(self) -> None:
    """A context has no native interface before 'create', and then that
    of the one way to OpenGL it was made by."""
    from cutienator.QtGui import QNativeInterface, QOpenGLContext
    classes = (QNativeInterface.QEGLContext, QNativeInterface.QGLXContext)
    context = QOpenGLContext()
    for cls in classes:
      found = self._orElsewhere(lambda: context.nativeInterface(cls))
      self.assertIn(found, (None, NotImplemented))
    if not context.create():
      #  The platform has no OpenGL, as 'offscreen' without X11.
      for cls in classes:
        found = self._orElsewhere(lambda: context.nativeInterface(cls))
        self.assertIn(found, (None, NotImplemented))
      return
    there = []
    for cls in classes:
      found = self._orElsewhere(lambda: context.nativeInterface(cls))
      if found is None or found is NotImplemented:
        continue
      self.assertIsInstance(found, cls)
      self.assertIs(context.nativeInterface(cls), found)
      there.append(found)
    self.assertLessEqual(len(there), 1)

  def test_offscreen_surface(self) -> None:
    """Qt declares one native interface for a QOffscreenSurface, on
    Android alone, and cutienator has no cute class of it: every class
    is refused, as the C++ compiler refuses every class there."""
    from cutienator.QtGui import QNativeInterface, QOffscreenSurface
    surface = QOffscreenSurface()
    surface.create()
    wrongs = (QNativeInterface.QWaylandScreen, QNativeInterface.QEGLContext,
              QOffscreenSurface, int, None, 'QAndroidOffscreenSurface')
    for wrong in wrongs:
      with self.assertRaises(TypeError) as caught:
        surface.nativeInterface(wrong)
      self.assertIn('QAndroidOffscreenSurface', str(caught.exception))

  def test_window(self) -> None:
    """Qt declares the native interfaces of a QWindow in a private
    header alone, so every class is refused, saying so, before and after
    'create'; and no sigil file lists a ritual of the template for a
    class of 'QNativeInterface::Private', nor does the ritual file of
    QWindow read a private header of Qt."""
    import os
    from cutienator import occult
    from cutienator.occult import Rituals
    from cutienator.QtGui import QNativeInterface, QWindow
    window = QWindow()
    wrongs = (QNativeInterface.QWaylandScreen, QNativeInterface.QEGLContext,
              QWindow, int, None, 'QXcbWindow')
    for created in (False, True):
      if created:
        window.create()
      for wrong in wrongs:
        with self.assertRaises(TypeError) as caught:
          window.nativeInterface(wrong)
        said = str(caught.exception)
        self.assertIn('private header', said)
        self.assertIn("outside its public API", said)
    with self.assertRaises(TypeError):
      window.nativeInterface()
    private = [name for name in Rituals.getSigils('QtGui')
               if 'nativeInterfaceIN16QNativeInterface7Private' in name]
    self.assertEqual(private, [])
    folder = os.path.dirname(os.path.abspath(occult.__file__))
    path = os.path.join(folder, 'rituals', 'QtGuiRituals', 'q_window.cpp')
    with open(path) as file:
      lines = [line for line in file if line.startswith('#include')]
    self.assertTrue(lines)
    self.assertEqual([line for line in lines if '_p.h' in line], [])

  def test_texture(self) -> None:
    """A texture has a native interface for each way of drawing the Qt
    of the machine has, whatever draws the texture: each is the object
    Qt's own 'resolveInterface' names, one for each class."""
    from cutienator.QtQuick import QNativeInterface
    texture = self._orSkip(self._createTexture)
    names = ('QSGOpenGLTexture', 'QSGVulkanTexture', 'QSGMetalTexture')
    there = []
    for name in names:
      cls = getattr(QNativeInterface, name)
      found = self._orElsewhere(lambda: texture.nativeInterface(cls))
      if found is NotImplemented:
        continue
      self.assertIsInstance(found, cls)
      self.assertIs(texture.nativeInterface(cls), found)
      #  1 is the revision Qt 6.12 declares each of them with.
      self.assertEqual(found.uglySide.getAddress(),
                       texture.resolveInterface(name, 1))
      there.append(found)
    self.assertTrue(there)
    addresses = {found.uglySide.getAddress() for found in there}
    self.assertEqual(len(addresses), len(there))
    if sys.platform.startswith('linux'):
      #  Qt for Linux is built with OpenGL and Vulkan, and without Metal.
      self.assertEqual(len(there), 2)
      with self.assertRaises(NotImplementedError):
        texture.nativeInterface(QNativeInterface.QSGMetalTexture)

  def _holders(self) -> Tuple[Tuple[Any, type], ...]:
    """Gives an object of each class with a 'nativeInterface' of Qt's
    public API, each with a cute class of a native interface Qt declares
    for it, or for another class where cutienator has none."""
    from cutienator.QtGui import QNativeInterface as Gui
    from cutienator.QtGui import QOffscreenSurface, QOpenGLContext
    from cutienator.QtQuick import QNativeInterface as Quick
    texture = self._orElsewhere(self._createTexture)
    holders = (
        (self.app.primaryScreen(), Gui.QWaylandScreen),
        (QOpenGLContext(), Gui.QEGLContext),
        (QOffscreenSurface(), Gui.QX11Application),
        (texture, Quick.QSGOpenGLTexture),
    )
    return (*(pair for pair in holders if pair[0] is not NotImplemented),)

  def test_refusals(self) -> None:
    """What is no cute class of a native interface Qt declares for the
    class at hand is refused with TypeError before C++, and says what Qt
    takes: no class, another class, a native interface of another class,
    and a class of a program built on a right one."""
    holders = self._holders()
    self.assertGreaterEqual(len(holders), 3)
    for place, (holder, right) in enumerate(holders):
      other = holders[place - 1][1]

      class Mine(right):
        """A class of a program built on a cute native interface."""

      for wrong in (int, object, type(holder), other, Mine, 5, None,
                    right.__name__, (right,), right.TypeInfo):
        with self.assertRaises(TypeError) as caught:
          holder.nativeInterface(wrong)
        self.assertIn('QNativeInterface::', str(caught.exception))
      with self.assertRaises(TypeError):
        holder.nativeInterface()
      with self.assertRaises(TypeError):
        holder.nativeInterface(right, right)

  def test_what_stays_a_stub(self) -> None:
    """Where cutienator has no form of the type Qt gives or takes, the
    function still says so: a QGenericMatrix of a size Qt has no name for,
    as 4 by 4, which 'toGenericMatrix' gives, and QJSList, which the
    iterators of QtQml take. 'toGenericMatrix(3, 3)' gives a QMatrix3x3,
    which has a cute class since 2026-12-07, and the seven others Qt names
    since 2026-12-22."""
    from cutienator.QtGui import QMatrix3x3, QMatrix4x4
    from cutienator.QtQml import QJSListForInIterator, QJSListForOfIterator
    corner = QMatrix4x4().toGenericMatrix(3, 3)
    self.assertIsInstance(corner, QMatrix3x3)
    self.assertTrue(corner.isIdentity())
    for columns, rows in ((1, 3), (2, 5), (4, 4)):
      with self.assertRaises(NotImplementedError) as caught:
        QMatrix4x4().toGenericMatrix(columns, rows)
      self.assertIn('has no cute class yet', str(caught.exception))
    with self.assertRaises(NotImplementedError):
      QJSListForInIterator().init([1, 2, 3])
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator().hasNext([1, 2, 3])
    with self.assertRaises(NotImplementedError):
      QJSListForOfIterator().next([1, 2, 3])
