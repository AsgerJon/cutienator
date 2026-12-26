"""
TestQWindow asks each function of QWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QObject, QPoint, QRect, QSize, Qt
from cutienator.QtGui import QCursor, QGuiApplication, QIcon, QRegion
from cutienator.QtGui import QScreen, QSurface, QSurfaceFormat, QWindow

from tests.charon_test import CharonTest


class TestQWindow(CharonTest):
  """The functions of QWindow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWindow()
    self.other = QWindow()

  def test_surface_type(self) -> None:
    """What 'surfaceType' answers."""
    one, other = self.one, self.other
    #  SurfaceType QWindow::surfaceType() const
    self.assertAnswer(one.surfaceType(), QSurface.SurfaceType.RasterSurface)
    self.assertAnswer(
        other.surfaceType(), QSurface.SurfaceType.RasterSurface)

  def test_visibility(self) -> None:
    """What 'visibility' answers."""
    one, other = self.one, self.other
    #  Visibility QWindow::visibility() const
    self.assertAnswer(one.visibility(), QWindow.Visibility.Hidden)
    self.assertAnswer(other.visibility(), QWindow.Visibility.Hidden)

  def test_modality(self) -> None:
    """What 'modality' answers."""
    one, other = self.one, self.other
    #  Qt::WindowModality QWindow::modality() const
    self.assertAnswer(one.modality(), Qt.WindowModality.NonModal)
    self.assertAnswer(other.modality(), Qt.WindowModality.NonModal)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat QWindow::format() const
    given = one.format()
    self.assertIs(type(given), QSurfaceFormat)
    given = other.format()
    self.assertIs(type(given), QSurfaceFormat)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Qt::WindowFlags QWindow::flags() const
    self.assertAnswer(one.flags(), Qt.WindowFlags.Window)
    self.assertAnswer(other.flags(), Qt.WindowFlags.Window)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QWindow::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QWindow::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_mask(self) -> None:
    """What 'mask' answers."""
    one, other = self.one, self.other
    #  QRegion QWindow::mask() const
    self.assertAnswer(one.mask(), QRegion())
    self.assertAnswer(other.mask(), QRegion())

  def test_window_state(self) -> None:
    """What 'windowState' answers."""
    one, other = self.one, self.other
    #  Qt::WindowState QWindow::windowState() const
    self.assertAnswer(one.windowState(), Qt.WindowState.WindowNoState)
    self.assertAnswer(other.windowState(), Qt.WindowState.WindowNoState)

  def test_window_states(self) -> None:
    """What 'windowStates' answers."""
    one, other = self.one, self.other
    #  Qt::WindowStates QWindow::windowStates() const
    self.assertAnswer(one.windowStates(), Qt.WindowStates.WindowNoState)
    self.assertAnswer(other.windowStates(), Qt.WindowStates.WindowNoState)

  def test_transient_parent(self) -> None:
    """What 'transientParent' answers."""
    one, other = self.one, self.other
    #  QWindow *QWindow::transientParent() const
    self.assertIsNone(one.transientParent())
    self.assertIsNone(other.transientParent())

  def test_minimum_width(self) -> None:
    """What 'minimumWidth' answers."""
    one, other = self.one, self.other
    #  int QWindow::minimumWidth() const
    self.assertAnswer(one.minimumWidth(), 0)
    self.assertAnswer(other.minimumWidth(), 0)

  def test_minimum_height(self) -> None:
    """What 'minimumHeight' answers."""
    one, other = self.one, self.other
    #  int QWindow::minimumHeight() const
    self.assertAnswer(one.minimumHeight(), 0)
    self.assertAnswer(other.minimumHeight(), 0)

  def test_maximum_width(self) -> None:
    """What 'maximumWidth' answers."""
    one, other = self.one, self.other
    #  int QWindow::maximumWidth() const
    self.assertAnswer(one.maximumWidth(), 16777215)
    self.assertAnswer(other.maximumWidth(), 16777215)

  def test_maximum_height(self) -> None:
    """What 'maximumHeight' answers."""
    one, other = self.one, self.other
    #  int QWindow::maximumHeight() const
    self.assertAnswer(one.maximumHeight(), 16777215)
    self.assertAnswer(other.maximumHeight(), 16777215)

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWindow::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWindow::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(16777215, 16777215))
    self.assertAnswer(other.maximumSize(), QSize(16777215, 16777215))

  def test_base_size(self) -> None:
    """What 'baseSize' answers."""
    one, other = self.one, self.other
    #  QSize QWindow::baseSize() const
    self.assertAnswer(one.baseSize(), QSize(-1, -1))
    self.assertAnswer(other.baseSize(), QSize(-1, -1))

  def test_size_increment(self) -> None:
    """What 'sizeIncrement' answers."""
    one, other = self.one, self.other
    #  QSize QWindow::sizeIncrement() const
    self.assertAnswer(one.sizeIncrement(), QSize(-1, -1))
    self.assertAnswer(other.sizeIncrement(), QSize(-1, -1))

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRect QWindow::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 0))

  def test_frame_position(self) -> None:
    """What 'framePosition' answers."""
    one, other = self.one, self.other
    #  QPoint QWindow::framePosition() const
    self.assertAnswer(one.framePosition(), QPoint(0, 0))
    self.assertAnswer(other.framePosition(), QPoint(0, 0))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QWindow::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QWindow::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  int QWindow::x() const
    self.assertAnswer(one.x(), 0)
    self.assertAnswer(other.x(), 0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  int QWindow::y() const
    self.assertAnswer(one.y(), 0)
    self.assertAnswer(other.y(), 0)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPoint QWindow::position() const
    self.assertAnswer(one.position(), QPoint(0, 0))
    self.assertAnswer(other.position(), QPoint(0, 0))

  def test_file_path(self) -> None:
    """What 'filePath' answers."""
    one, other = self.one, self.other
    #  QString QWindow::filePath() const
    self.assertAnswer(one.filePath(), '')
    self.assertAnswer(other.filePath(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QIcon QWindow::icon() const
    given = one.icon()
    self.assertIs(type(given), QIcon)
    given = other.icon()
    self.assertIs(type(given), QIcon)

  def test_screen(self) -> None:
    """What 'screen' answers."""
    one, other = self.one, self.other
    #  QScreen *QWindow::screen() const
    self.assertIs(type(one.screen()), QScreen)
    self.assertIs(type(other.screen()), QScreen)

  def test_cursor(self) -> None:
    """What 'cursor' answers."""
    one, other = self.one, self.other
    #  QCursor QWindow::cursor() const
    given = one.cursor()
    self.assertIs(type(given), QCursor)
    given = other.cursor()
    self.assertIs(type(given), QCursor)

  def test_vulkan_instance(self) -> None:
    """What 'vulkanInstance' answers."""
    one, other = self.one, self.other
    #  QVulkanInstance *QWindow::vulkanInstance() const
    self.assertIsNone(one.vulkanInstance())
    self.assertIsNone(other.vulkanInstance())

  def test_set_surface_type(self) -> None:
    """What 'setSurfaceType' answers."""
    one, other = self.one, self.other
    #  void QWindow::setSurfaceType(SurfaceType surfaceType)
    one.setSurfaceType(QSurface.SurfaceType.OpenGLSurface)
    self.assertAnswer(one.surfaceType(), QSurface.SurfaceType.OpenGLSurface)
    other.setSurfaceType(QSurface.SurfaceType.Direct3DSurface)
    self.assertAnswer(
        other.surfaceType(), QSurface.SurfaceType.Direct3DSurface)

  def test_set_visibility(self) -> None:
    """What 'setVisibility' answers."""
    one, other = self.one, self.other
    #  void QWindow::setVisibility(Visibility v)
    one.setVisibility(QWindow.Visibility.AutomaticVisibility)
    self.assertAnswer(one.visibility(), QWindow.Visibility.Windowed)
    other.setVisibility(QWindow.Visibility.FullScreen)
    self.assertAnswer(other.visibility(), QWindow.Visibility.FullScreen)
    self.assertAnswer(other.windowState(), Qt.WindowState.WindowFullScreen)
    self.assertAnswer(other.windowStates(), Qt.WindowStates.WindowFullScreen)

  def test_set_modality(self) -> None:
    """What 'setModality' answers."""
    one, other = self.one, self.other
    #  void QWindow::setModality(Qt::WindowModality modality)
    one.setModality(Qt.WindowModality.WindowModal)
    self.assertAnswer(one.modality(), Qt.WindowModality.WindowModal)
    other.setModality(Qt.WindowModality.ApplicationModal)
    self.assertAnswer(other.modality(), Qt.WindowModality.ApplicationModal)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QWindow::setFormat(const QSurfaceFormat &format)
    one.setFormat(QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers))
    other.setFormat(QSurfaceFormat())

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QWindow::setFlags(Qt::WindowFlags flags)
    one.setFlags(Qt.WindowFlags.Window)
    other.setFlags(Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(
        other.flags(), Qt.WindowFlags.WindowFullscreenButtonHint)

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QWindow::setOpacity(qreal level)
    one.setOpacity(1.5)
    self.assertAnswer(one.opacity(), 1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_set_mask(self) -> None:
    """What 'setMask' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMask(const QRegion &region)
    one.setMask(QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(one.mask(), QRegion(QRect(2, 3, 40, 30)))
    other.setMask(QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(other.mask(), QRegion(QRect(-5, 10, 25, 15)))

  def test_set_window_state(self) -> None:
    """What 'setWindowState' answers."""
    one, other = self.one, self.other
    #  void QWindow::setWindowState(Qt::WindowState state)
    one.setWindowState(Qt.WindowState.WindowMinimized)
    self.assertAnswer(one.windowState(), Qt.WindowState.WindowMinimized)
    self.assertAnswer(one.windowStates(), Qt.WindowStates.WindowMinimized)
    other.setWindowState(Qt.WindowState.WindowActive)

  def test_set_window_states(self) -> None:
    """What 'setWindowStates' answers."""
    one, other = self.one, self.other
    #  void QWindow::setWindowStates(Qt::WindowStates states)
    one.setWindowStates(Qt.WindowStates.WindowMinimized)
    self.assertAnswer(one.windowState(), Qt.WindowState.WindowMinimized)
    self.assertAnswer(one.windowStates(), Qt.WindowStates.WindowMinimized)
    other.setWindowStates(Qt.WindowStates.WindowActive)

  def test_set_transient_parent(self) -> None:
    """What 'setTransientParent' answers."""
    one, other = self.one, self.other
    #  void QWindow::setTransientParent(QWindow *parent)
    parent = QWindow()
    one.setTransientParent(parent)
    parent2 = QWindow()
    other.setTransientParent(parent2)

  def test_set_minimum_size(self) -> None:
    """What 'setMinimumSize' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMinimumSize(const QSize &size)
    one.setMinimumSize(QSize(30, 20))
    self.assertAnswer(one.minimumWidth(), 30)
    self.assertAnswer(one.minimumHeight(), 20)
    self.assertAnswer(one.minimumSize(), QSize(30, 20))
    self.assertAnswer(one.geometry(), QRect(0, 0, 30, 20))
    self.assertAnswer(one.width(), 30)
    self.assertAnswer(one.height(), 20)
    other.setMinimumSize(QSize(7, 45))
    self.assertAnswer(other.minimumWidth(), 7)
    self.assertAnswer(other.minimumHeight(), 45)
    self.assertAnswer(other.minimumSize(), QSize(7, 45))
    self.assertAnswer(other.geometry(), QRect(0, 0, 7, 45))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 45)

  def test_set_maximum_size(self) -> None:
    """What 'setMaximumSize' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMaximumSize(const QSize &size)
    one.setMaximumSize(QSize(30, 20))
    self.assertAnswer(one.maximumWidth(), 30)
    self.assertAnswer(one.maximumHeight(), 20)
    self.assertAnswer(one.maximumSize(), QSize(30, 20))
    other.setMaximumSize(QSize(7, 45))
    self.assertAnswer(other.maximumWidth(), 7)
    self.assertAnswer(other.maximumHeight(), 45)
    self.assertAnswer(other.maximumSize(), QSize(7, 45))

  def test_set_base_size(self) -> None:
    """What 'setBaseSize' answers."""
    one, other = self.one, self.other
    #  void QWindow::setBaseSize(const QSize &size)
    one.setBaseSize(QSize(30, 20))
    self.assertAnswer(one.baseSize(), QSize(30, 20))
    other.setBaseSize(QSize(7, 45))
    self.assertAnswer(other.baseSize(), QSize(7, 45))

  def test_set_size_increment(self) -> None:
    """What 'setSizeIncrement' answers."""
    one, other = self.one, self.other
    #  void QWindow::setSizeIncrement(const QSize &size)
    one.setSizeIncrement(QSize(30, 20))
    self.assertAnswer(one.sizeIncrement(), QSize(30, 20))
    other.setSizeIncrement(QSize(7, 45))
    self.assertAnswer(other.sizeIncrement(), QSize(7, 45))

  def test_set_frame_position(self) -> None:
    """What 'setFramePosition' answers."""
    one, other = self.one, self.other
    #  void QWindow::setFramePosition(const QPoint &point)
    one.setFramePosition(QPoint(3, -4))
    self.assertAnswer(one.geometry(), QRect(3, -4, 0, 0))
    self.assertAnswer(one.framePosition(), QPoint(3, -4))
    self.assertAnswer(one.x(), 3)
    self.assertAnswer(one.y(), -4)
    self.assertAnswer(one.position(), QPoint(3, -4))
    other.setFramePosition(QPoint(-7, 5))
    self.assertAnswer(other.geometry(), QRect(-7, 5, 0, 0))
    self.assertAnswer(other.framePosition(), QPoint(-7, 5))
    self.assertAnswer(other.x(), -7)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.position(), QPoint(-7, 5))
    #  void QWindow::setFramePosition(int x, int y)
    one.setFramePosition(2, 3)
    self.assertAnswer(one.geometry(), QRect(2, 3, 0, 0))
    self.assertAnswer(one.framePosition(), QPoint(2, 3))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.position(), QPoint(2, 3))
    other.setFramePosition(3, 5)
    self.assertAnswer(other.geometry(), QRect(3, 5, 0, 0))
    self.assertAnswer(other.framePosition(), QPoint(3, 5))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.position(), QPoint(3, 5))

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QWindow::setPosition(const QPoint &pt)
    one.setPosition(QPoint(3, -4))
    self.assertAnswer(one.geometry(), QRect(3, -4, 0, 0))
    self.assertAnswer(one.framePosition(), QPoint(3, -4))
    self.assertAnswer(one.x(), 3)
    self.assertAnswer(one.y(), -4)
    self.assertAnswer(one.position(), QPoint(3, -4))
    other.setPosition(QPoint(-7, 5))
    self.assertAnswer(other.geometry(), QRect(-7, 5, 0, 0))
    self.assertAnswer(other.framePosition(), QPoint(-7, 5))
    self.assertAnswer(other.x(), -7)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.position(), QPoint(-7, 5))
    #  void QWindow::setPosition(int posx, int posy)
    one.setPosition(2, 3)
    self.assertAnswer(one.geometry(), QRect(2, 3, 0, 0))
    self.assertAnswer(one.framePosition(), QPoint(2, 3))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.position(), QPoint(2, 3))
    other.setPosition(3, 5)
    self.assertAnswer(other.geometry(), QRect(3, 5, 0, 0))
    self.assertAnswer(other.framePosition(), QPoint(3, 5))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.position(), QPoint(3, 5))

  def test_set_file_path(self) -> None:
    """What 'setFilePath' answers."""
    one, other = self.one, self.other
    #  void QWindow::setFilePath(const QString &filePath)
    one.setFilePath('Hello World')
    self.assertAnswer(one.filePath(), 'Hello World')
    other.setFilePath('abcdefgh')
    self.assertAnswer(other.filePath(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QWindow::setIcon(const QIcon &icon)
    one.setIcon(QIcon())
    other.setIcon(QIcon())

  def test_set_cursor(self) -> None:
    """What 'setCursor' answers."""
    one, other = self.one, self.other
    #  void QWindow::setCursor(const QCursor &a0)
    one.setCursor(QCursor(Qt.CursorShape.CrossCursor))
    other.setCursor(QCursor(Qt.CursorShape.WaitCursor))

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QWindow::setTitle(const QString &a0)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QWindow::setX(int arg)
    one.setX(2)
    self.assertAnswer(one.geometry(), QRect(2, 0, 0, 0))
    self.assertAnswer(one.framePosition(), QPoint(2, 0))
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.position(), QPoint(2, 0))
    other.setX(3)
    self.assertAnswer(other.geometry(), QRect(3, 0, 0, 0))
    self.assertAnswer(other.framePosition(), QPoint(3, 0))
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.position(), QPoint(3, 0))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QWindow::setY(int arg)
    one.setY(2)
    self.assertAnswer(one.geometry(), QRect(0, 2, 0, 0))
    self.assertAnswer(one.framePosition(), QPoint(0, 2))
    self.assertAnswer(one.y(), 2)
    self.assertAnswer(one.position(), QPoint(0, 2))
    other.setY(3)
    self.assertAnswer(other.geometry(), QRect(0, 3, 0, 0))
    self.assertAnswer(other.framePosition(), QPoint(0, 3))
    self.assertAnswer(other.y(), 3)
    self.assertAnswer(other.position(), QPoint(0, 3))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QWindow::setWidth(int arg)
    one.setWidth(2)
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 0))
    self.assertAnswer(one.width(), 2)
    other.setWidth(3)
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 0))
    self.assertAnswer(other.width(), 3)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QWindow::setHeight(int arg)
    one.setHeight(2)
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 2))
    self.assertAnswer(one.height(), 2)
    other.setHeight(3)
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 3))
    self.assertAnswer(other.height(), 3)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QWindow::setGeometry(int posx, int posy, int w, int h)
    one.setGeometry(2, 3, 5, 7)
    self.assertAnswer(one.geometry(), QRect(2, 3, 5, 7))
    self.assertAnswer(one.framePosition(), QPoint(2, 3))
    self.assertAnswer(one.width(), 5)
    self.assertAnswer(one.height(), 7)
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(one.position(), QPoint(2, 3))
    other.setGeometry(3, 5, 7, 2)
    self.assertAnswer(other.geometry(), QRect(3, 5, 7, 2))
    self.assertAnswer(other.framePosition(), QPoint(3, 5))
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(other.height(), 2)
    self.assertAnswer(other.x(), 3)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(other.position(), QPoint(3, 5))
    #  void QWindow::setGeometry(const QRect &rect)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    self.assertAnswer(one.width(), 40)
    self.assertAnswer(one.height(), 30)
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))
    self.assertAnswer(other.framePosition(), QPoint(-5, 10))
    self.assertAnswer(other.width(), 25)
    self.assertAnswer(other.height(), 15)
    self.assertAnswer(other.x(), -5)
    self.assertAnswer(other.y(), 10)
    self.assertAnswer(other.position(), QPoint(-5, 10))

  def test_set_minimum_width(self) -> None:
    """What 'setMinimumWidth' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMinimumWidth(int w)
    one.setMinimumWidth(2)
    self.assertAnswer(one.minimumWidth(), 2)
    self.assertAnswer(one.minimumSize(), QSize(2, 0))
    self.assertAnswer(one.geometry(), QRect(0, 0, 2, 0))
    self.assertAnswer(one.width(), 2)
    other.setMinimumWidth(3)
    self.assertAnswer(other.minimumWidth(), 3)
    self.assertAnswer(other.minimumSize(), QSize(3, 0))
    self.assertAnswer(other.geometry(), QRect(0, 0, 3, 0))
    self.assertAnswer(other.width(), 3)

  def test_set_minimum_height(self) -> None:
    """What 'setMinimumHeight' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMinimumHeight(int h)
    one.setMinimumHeight(2)
    self.assertAnswer(one.minimumHeight(), 2)
    self.assertAnswer(one.minimumSize(), QSize(0, 2))
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 2))
    self.assertAnswer(one.height(), 2)
    other.setMinimumHeight(3)
    self.assertAnswer(other.minimumHeight(), 3)
    self.assertAnswer(other.minimumSize(), QSize(0, 3))
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 3))
    self.assertAnswer(other.height(), 3)

  def test_set_maximum_width(self) -> None:
    """What 'setMaximumWidth' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMaximumWidth(int w)
    one.setMaximumWidth(2)
    self.assertAnswer(one.maximumWidth(), 2)
    self.assertAnswer(one.maximumSize(), QSize(2, 16777215))
    other.setMaximumWidth(3)
    self.assertAnswer(other.maximumWidth(), 3)
    self.assertAnswer(other.maximumSize(), QSize(3, 16777215))

  def test_set_maximum_height(self) -> None:
    """What 'setMaximumHeight' answers."""
    one, other = self.one, self.other
    #  void QWindow::setMaximumHeight(int h)
    one.setMaximumHeight(2)
    self.assertAnswer(one.maximumHeight(), 2)
    self.assertAnswer(one.maximumSize(), QSize(16777215, 2))
    other.setMaximumHeight(3)
    self.assertAnswer(other.maximumHeight(), 3)
    self.assertAnswer(other.maximumSize(), QSize(16777215, 3))

  def test_made(self) -> None:
    """What a new QWindow answers."""
    #  QWindow::QWindow(QWindow *parent)
    parent3 = QWindow()
    made = QWindow(parent3)
    parent4 = QWindow()
    made = QWindow(parent4)

  def test_unset_cursor(self) -> None:
    """What 'unsetCursor' answers."""
    one, other = self.one, self.other
    #  void QWindow::unsetCursor()
    one.unsetCursor()
    other.unsetCursor()

  def test_modality_changed(self) -> None:
    """What 'modalityChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::modalityChanged(Qt::WindowModality modality)
    self.assertEmits(
        one.modalityChanged,
        (Qt.WindowModality.WindowModal,),
        (Qt.WindowModality.WindowModal,))
    self.assertEmits(
        other.modalityChanged,
        (Qt.WindowModality.ApplicationModal,),
        (Qt.WindowModality.ApplicationModal,))

  def test_flags_changed(self) -> None:
    """What 'flagsChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::flagsChanged(Qt::WindowFlags flags)
    self.assertEmits(
        one.flagsChanged, (Qt.WindowFlags.Window,), (Qt.WindowFlags.Window,))
    self.assertEmits(
        other.flagsChanged,
        (Qt.WindowFlags.WindowFullscreenButtonHint,),
        (Qt.WindowFlags.WindowFullscreenButtonHint,))

  def test_window_state_changed(self) -> None:
    """What 'windowStateChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::windowStateChanged(Qt::WindowState windowState)
    self.assertEmits(
        one.windowStateChanged,
        (Qt.WindowState.WindowMinimized,),
        (Qt.WindowState.WindowMinimized,))
    self.assertEmits(
        other.windowStateChanged,
        (Qt.WindowState.WindowActive,),
        (Qt.WindowState.WindowActive,))

  def test_window_title_changed(self) -> None:
    """What 'windowTitleChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::windowTitleChanged(const QString &title)
    self.assertEmits(
        one.windowTitleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.windowTitleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_x_changed(self) -> None:
    """What 'xChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::xChanged(int arg)
    self.assertEmits(one.xChanged, (2,), (2,))
    self.assertEmits(other.xChanged, (3,), (3,))

  def test_y_changed(self) -> None:
    """What 'yChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::yChanged(int arg)
    self.assertEmits(one.yChanged, (2,), (2,))
    self.assertEmits(other.yChanged, (3,), (3,))

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::widthChanged(int arg)
    self.assertEmits(one.widthChanged, (2,), (2,))
    self.assertEmits(other.widthChanged, (3,), (3,))

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::heightChanged(int arg)
    self.assertEmits(one.heightChanged, (2,), (2,))
    self.assertEmits(other.heightChanged, (3,), (3,))

  def test_minimum_width_changed(self) -> None:
    """What 'minimumWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::minimumWidthChanged(int arg)
    self.assertEmits(one.minimumWidthChanged, (2,), (2,))
    self.assertEmits(other.minimumWidthChanged, (3,), (3,))

  def test_minimum_height_changed(self) -> None:
    """What 'minimumHeightChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::minimumHeightChanged(int arg)
    self.assertEmits(one.minimumHeightChanged, (2,), (2,))
    self.assertEmits(other.minimumHeightChanged, (3,), (3,))

  def test_maximum_width_changed(self) -> None:
    """What 'maximumWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::maximumWidthChanged(int arg)
    self.assertEmits(one.maximumWidthChanged, (2,), (2,))
    self.assertEmits(other.maximumWidthChanged, (3,), (3,))

  def test_maximum_height_changed(self) -> None:
    """What 'maximumHeightChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::maximumHeightChanged(int arg)
    self.assertEmits(one.maximumHeightChanged, (2,), (2,))
    self.assertEmits(other.maximumHeightChanged, (3,), (3,))

  def test_safe_area_margins_changed(self) -> None:
    """What 'safeAreaMarginsChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::safeAreaMarginsChanged(QMargins arg)
    self.assertEmits(
        one.safeAreaMarginsChanged,
        (QMargins(1, 2, 3, 4),),
        (QMargins(1, 2, 3, 4),))
    self.assertEmits(
        other.safeAreaMarginsChanged,
        (QMargins(9, 7, 5, 6),),
        (QMargins(9, 7, 5, 6),))

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::visibleChanged(bool arg)
    self.assertEmits(one.visibleChanged, (True,), (True,))
    self.assertEmits(other.visibleChanged, (False,), (False,))

  def test_visibility_changed(self) -> None:
    """What 'visibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::visibilityChanged(QWindow::Visibility visibility)
    self.assertEmits(
        one.visibilityChanged,
        (QWindow.Visibility.AutomaticVisibility,),
        (QWindow.Visibility.AutomaticVisibility,))
    self.assertEmits(
        other.visibilityChanged,
        (QWindow.Visibility.FullScreen,),
        (QWindow.Visibility.FullScreen,))

  def test_active_changed(self) -> None:
    """What 'activeChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::activeChanged()
    self.assertEmits(one.activeChanged, (), ())
    self.assertEmits(other.activeChanged, (), ())

  def test_content_orientation_changed(self) -> None:
    """What 'contentOrientationChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::contentOrientationChanged(Qt::ScreenOrientation
    #      orientation)
    self.assertEmits(
        one.contentOrientationChanged,
        (Qt.ScreenOrientation.PortraitOrientation,),
        (Qt.ScreenOrientation.PortraitOrientation,))
    self.assertEmits(
        other.contentOrientationChanged,
        (Qt.ScreenOrientation.InvertedLandscapeOrientation,),
        (Qt.ScreenOrientation.InvertedLandscapeOrientation,))

  def test_focus_object_changed(self) -> None:
    """What 'focusObjectChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::focusObjectChanged(QObject *object)
    object = QObject()
    self.assertEmits(one.focusObjectChanged, (object,), (object,))
    object2 = QObject()
    self.assertEmits(other.focusObjectChanged, (object2,), (object2,))

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::opacityChanged(qreal opacity)
    self.assertEmits(one.opacityChanged, (1.5,), (1.5,))
    self.assertEmits(other.opacityChanged, (0.25,), (0.25,))

  def test_transient_parent_changed(self) -> None:
    """What 'transientParentChanged' answers."""
    one, other = self.one, self.other
    #  void QWindow::transientParentChanged(QWindow *transientParent)
    transientParent = QWindow()
    self.assertEmits(
        one.transientParentChanged, (transientParent,), (transientParent,))
    transientParent2 = QWindow()
    self.assertEmits(
        other.transientParentChanged,
        (transientParent2,),
        (transientParent2,))

class TestQWindowOfQt(TestQWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
