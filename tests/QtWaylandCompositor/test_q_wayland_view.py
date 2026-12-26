"""
TestQWaylandView asks each function of QWaylandView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRect
from cutienator.QtGui import QGuiApplication, QRegion
from cutienator.QtWaylandCompositor import QWaylandBufferRef, QWaylandOutput
from cutienator.QtWaylandCompositor import QWaylandSurface, QWaylandView

from tests.charon_test import CharonTest


class TestQWaylandView(CharonTest):
  """The functions of QWaylandView."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandView()
    self.other = QWaylandView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWaylandView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWaylandView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_render_object(self) -> None:
    """What 'renderObject' answers."""
    one, other = self.one, self.other
    #  QObject *QWaylandView::renderObject() const
    self.assertIsNone(one.renderObject())
    self.assertIsNone(other.renderObject())

  def test_surface(self) -> None:
    """What 'surface' answers."""
    one, other = self.one, self.other
    #  QWaylandSurface *QWaylandView::surface() const
    self.assertIsNone(one.surface())
    self.assertIsNone(other.surface())

  def test_output(self) -> None:
    """What 'output' answers."""
    one, other = self.one, self.other
    #  QWaylandOutput *QWaylandView::output() const
    self.assertIsNone(one.output())
    self.assertIsNone(other.output())

  def test_is_buffer_locked(self) -> None:
    """What 'isBufferLocked' answers."""
    one, other = self.one, self.other
    #  bool QWaylandView::isBufferLocked() const
    self.assertAnswer(one.isBufferLocked(), False)
    self.assertAnswer(other.isBufferLocked(), False)

  def test_allow_discard_front_buffer(self) -> None:
    """What 'allowDiscardFrontBuffer' answers."""
    one, other = self.one, self.other
    #  bool QWaylandView::allowDiscardFrontBuffer() const
    self.assertAnswer(one.allowDiscardFrontBuffer(), False)
    self.assertAnswer(other.allowDiscardFrontBuffer(), False)

  def test_is_primary(self) -> None:
    """What 'isPrimary' answers."""
    one, other = self.one, self.other
    #  bool QWaylandView::isPrimary() const
    self.assertAnswer(one.isPrimary(), False)
    self.assertAnswer(other.isPrimary(), False)

  def test_surface_resource(self) -> None:
    """What 'surfaceResource' answers."""
    one, other = self.one, self.other
    #  struct wl_resource *QWaylandView::surfaceResource() const
    self.assertIsNone(one.surfaceResource())
    self.assertIsNone(other.surfaceResource())

  def test_set_surface(self) -> None:
    """What 'setSurface' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::setSurface(QWaylandSurface *surface)
    surface = QWaylandSurface()
    one.setSurface(surface)
    self.assertAnswer(one.isPrimary(), True)
    surface2 = QWaylandSurface()
    other.setSurface(surface2)
    self.assertAnswer(other.isPrimary(), True)

  def test_set_output(self) -> None:
    """What 'setOutput' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::setOutput(QWaylandOutput *output)
    output = QWaylandOutput()
    one.setOutput(output)
    output2 = QWaylandOutput()
    other.setOutput(output2)

  def test_set_buffer_locked(self) -> None:
    """What 'setBufferLocked' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::setBufferLocked(bool locked)
    one.setBufferLocked(True)
    self.assertAnswer(one.isBufferLocked(), True)
    other.setBufferLocked(False)

  def test_set_allow_discard_front_buffer(self) -> None:
    """What 'setAllowDiscardFrontBuffer' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::setAllowDiscardFrontBuffer(bool discard)
    one.setAllowDiscardFrontBuffer(True)
    self.assertAnswer(one.allowDiscardFrontBuffer(), True)
    other.setAllowDiscardFrontBuffer(False)

  def test_set_primary(self) -> None:
    """What 'setPrimary' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::setPrimary()
    one.setPrimary()
    other.setPrimary()

  def test_made(self) -> None:
    """What a new QWaylandView answers."""
    #  QWaylandView::QWaylandView(QObject *renderObject, QObject *parent)
    renderObject = QObject()
    parent = QObject()
    made = QWaylandView(renderObject, parent)
    renderObject2 = QObject()
    parent2 = QObject()
    made = QWaylandView(renderObject2, parent2)
    made = QWaylandView()
    renderObject3 = QObject()
    made = QWaylandView(renderObject3)

  def test_buffer_committed(self) -> None:
    """What 'bufferCommitted' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::bufferCommitted(const QWaylandBufferRef &buffer,
    #      const QRegion &damage)
    one.bufferCommitted(QWaylandBufferRef(), QRegion(QRect(2, 3, 40, 30)))
    other.bufferCommitted(
        QWaylandBufferRef(), QRegion(QRect(-5, 10, 25, 15)))

  def test_advance(self) -> None:
    """What 'advance' answers."""
    one, other = self.one, self.other
    #  bool QWaylandView::advance()
    self.assertAnswer(one.advance(), False)
    self.assertAnswer(other.advance(), False)

  def test_discard_current_buffer(self) -> None:
    """What 'discardCurrentBuffer' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::discardCurrentBuffer()
    one.discardCurrentBuffer()
    other.discardCurrentBuffer()

  def test_current_buffer(self) -> None:
    """What 'currentBuffer' answers."""
    one, other = self.one, self.other
    #  QWaylandBufferRef QWaylandView::currentBuffer()
    given = one.currentBuffer()
    self.assertIs(type(given), QWaylandBufferRef)
    given = other.currentBuffer()
    self.assertIs(type(given), QWaylandBufferRef)

  def test_current_damage(self) -> None:
    """What 'currentDamage' answers."""
    one, other = self.one, self.other
    #  QRegion QWaylandView::currentDamage()
    self.assertAnswer(one.currentDamage(), QRegion())
    self.assertAnswer(other.currentDamage(), QRegion())

  def test_surface_changed(self) -> None:
    """What 'surfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::surfaceChanged()
    self.assertEmits(one.surfaceChanged, (), ())
    self.assertEmits(other.surfaceChanged, (), ())

  def test_surface_destroyed(self) -> None:
    """What 'surfaceDestroyed' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::surfaceDestroyed()
    self.assertEmits(one.surfaceDestroyed, (), ())
    self.assertEmits(other.surfaceDestroyed, (), ())

  def test_output_changed(self) -> None:
    """What 'outputChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::outputChanged()
    self.assertEmits(one.outputChanged, (), ())
    self.assertEmits(other.outputChanged, (), ())

  def test_buffer_locked_changed(self) -> None:
    """What 'bufferLockedChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::bufferLockedChanged()
    self.assertEmits(one.bufferLockedChanged, (), ())
    self.assertEmits(other.bufferLockedChanged, (), ())

  def test_allow_discard_front_buffer_changed(self) -> None:
    """What 'allowDiscardFrontBufferChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandView::allowDiscardFrontBufferChanged()
    self.assertEmits(one.allowDiscardFrontBufferChanged, (), ())
    self.assertEmits(other.allowDiscardFrontBufferChanged, (), ())

class TestQWaylandViewOfQt(TestQWaylandView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
