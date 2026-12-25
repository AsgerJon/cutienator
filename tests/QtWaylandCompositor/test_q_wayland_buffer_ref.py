"""
TestQWaylandBufferRef asks each function of QWaylandBufferRef what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtWaylandCompositor import QWaylandBufferRef, QWaylandSurface

from tests.charon_test import CharonTest


class TestQWaylandBufferRef(CharonTest):
  """The functions of QWaylandBufferRef."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandBufferRef()
    self.other = QWaylandBufferRef()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QWaylandBufferRef::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_has_buffer(self) -> None:
    """What 'hasBuffer' answers."""
    one, other = self.one, self.other
    #  bool QWaylandBufferRef::hasBuffer() const
    self.assertAnswer(one.hasBuffer(), False)
    self.assertAnswer(other.hasBuffer(), False)

  def test_has_content(self) -> None:
    """What 'hasContent' answers."""
    one, other = self.one, self.other
    #  bool QWaylandBufferRef::hasContent() const
    self.assertAnswer(one.hasContent(), False)
    self.assertAnswer(other.hasContent(), False)

  def test_has_protected_content(self) -> None:
    """What 'hasProtectedContent' answers."""
    one, other = self.one, self.other
    #  bool QWaylandBufferRef::hasProtectedContent() const
    self.assertAnswer(one.hasProtectedContent(), False)
    self.assertAnswer(other.hasProtectedContent(), False)

  def test_is_destroyed(self) -> None:
    """What 'isDestroyed' answers."""
    one, other = self.one, self.other
    #  bool QWaylandBufferRef::isDestroyed() const
    self.assertAnswer(one.isDestroyed(), False)
    self.assertAnswer(other.isDestroyed(), False)

  def test_wl_buffer(self) -> None:
    """What 'wl_buffer' answers."""
    one, other = self.one, self.other
    #  struct wl_resource *QWaylandBufferRef::wl_buffer() const
    self.assertIsNone(one.wl_buffer())
    self.assertIsNone(other.wl_buffer())

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandBufferRef::size() const
    self.assertAnswer(one.size(), QSize(-1, -1))
    self.assertAnswer(other.size(), QSize(-1, -1))

  def test_origin(self) -> None:
    """What 'origin' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface::Origin QWaylandBufferRef::origin() const
    self.assertAnswer(one.origin(), QWaylandSurface.Origin.OriginBottomLeft)
    self.assertAnswer(
        other.origin(), QWaylandSurface.Origin.OriginBottomLeft)

  def test_buffer_type(self) -> None:
    """What 'bufferType' answers."""
    one, other = self.one, self.other
    #  BufferType QWaylandBufferRef::bufferType() const
    self.assertAnswer(
        one.bufferType(), QWaylandBufferRef.BufferType.BufferType_Null)
    self.assertAnswer(
        other.bufferType(), QWaylandBufferRef.BufferType.BufferType_Null)

  def test_buffer_format_egl(self) -> None:
    """What 'bufferFormatEgl' answers."""
    one, other = self.one, self.other
    #  BufferFormatEgl QWaylandBufferRef::bufferFormatEgl() const
    self.assertAnswer(
        one.bufferFormatEgl(),
        QWaylandBufferRef.BufferFormatEgl.BufferFormatEgl_Null)
    self.assertAnswer(
        other.bufferFormatEgl(),
        QWaylandBufferRef.BufferFormatEgl.BufferFormatEgl_Null)

  def test_is_shared_memory(self) -> None:
    """What 'isSharedMemory' answers."""
    one, other = self.one, self.other
    #  bool QWaylandBufferRef::isSharedMemory() const
    self.assertAnswer(one.isSharedMemory(), False)
    self.assertAnswer(other.isSharedMemory(), False)

  def test_image(self) -> None:
    """What 'image' answers."""
    one, other = self.one, self.other
    #  QImage QWaylandBufferRef::image() const
    self.assertAnswer(one.image(), QImage())
    self.assertAnswer(other.image(), QImage())

  def test_to_open_gltexture(self) -> None:
    """What 'toOpenGLTexture' answers."""
    one, other = self.one, self.other
    #  QOpenGLTexture *QWaylandBufferRef::toOpenGLTexture(int plane) const
    self.assertIsNone(one.toOpenGLTexture(2))
    self.assertIsNone(other.toOpenGLTexture(3))
    self.assertIsNone(one.toOpenGLTexture())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QWaylandBufferRef &lhs, const QWaylandBufferRef
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWaylandBufferRef(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QWaylandBufferRef &lhs, const QWaylandBufferRef
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWaylandBufferRef(), False)

  def test_made(self) -> None:
    """What a new QWaylandBufferRef answers."""
    one, other = self.one, self.other
    #  QWaylandBufferRef::QWaylandBufferRef()
    made = QWaylandBufferRef()
    #  QWaylandBufferRef::QWaylandBufferRef(const QWaylandBufferRef &ref)
    made = QWaylandBufferRef(other)
    made = QWaylandBufferRef(one)
