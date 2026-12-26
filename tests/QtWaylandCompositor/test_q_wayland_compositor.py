"""
TestQWaylandCompositor asks each function of QWaylandCompositor what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandCompositor, QWaylandOutput
from cutienator.QtWaylandCompositor import QWaylandSurface

from tests.charon_test import CharonTest


class TestQWaylandCompositor(CharonTest):
  """The functions of QWaylandCompositor."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandCompositor()
    self.other = QWaylandCompositor()

  def test_socket_name(self) -> None:
    """What 'socketName' answers."""
    one, other = self.one, self.other
    #  QByteArray QWaylandCompositor::socketName() const
    self.assertAnswer(one.socketName(), QByteArray(b''))
    self.assertAnswer(other.socketName(), QByteArray(b''))

  def test_default_output(self) -> None:
    """What 'defaultOutput' answers."""
    one, other = self.one, self.other
    #  QWaylandOutput *QWaylandCompositor::defaultOutput() const
    self.assertIsNone(one.defaultOutput())
    self.assertIsNone(other.defaultOutput())

  def test_retained_selection_enabled(self) -> None:
    """What 'retainedSelectionEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWaylandCompositor::retainedSelectionEnabled() const
    self.assertAnswer(one.retainedSelectionEnabled(), False)
    self.assertAnswer(other.retainedSelectionEnabled(), False)

  def test_use_hardware_integration_extension(self) -> None:
    """What 'useHardwareIntegrationExtension' answers."""
    one, other = self.one, self.other
    #  bool QWaylandCompositor::useHardwareIntegrationExtension() const
    self.assertAnswer(one.useHardwareIntegrationExtension(), True)
    self.assertAnswer(other.useHardwareIntegrationExtension(), True)

  def test_additional_shm_formats(self) -> None:
    """What 'additionalShmFormats' answers."""
    one, other = self.one, self.other
    #  QVector<ShmFormat> QWaylandCompositor::additionalShmFormats() const
    self.assertAnswer(
        one.additionalShmFormats(), QList[QWaylandCompositor.ShmFormat]([]))
    self.assertAnswer(
        other.additionalShmFormats(),
        QList[QWaylandCompositor.ShmFormat]([]))

  def test_set_socket_name(self) -> None:
    """What 'setSocketName' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::setSocketName(const QByteArray &name)
    one.setSocketName(QByteArray(b'Hello World'))
    self.assertAnswer(one.socketName(), QByteArray(b'Hello World'))
    other.setSocketName(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.socketName(), QByteArray(b'abcdefgh'))

  def test_set_default_output(self) -> None:
    """What 'setDefaultOutput' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::setDefaultOutput(QWaylandOutput *output)
    output = QWaylandOutput()
    one.setDefaultOutput(output)
    output2 = QWaylandOutput()
    other.setDefaultOutput(output2)

  def test_set_retained_selection_enabled(self) -> None:
    """What 'setRetainedSelectionEnabled' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::setRetainedSelectionEnabled(bool enabled)
    one.setRetainedSelectionEnabled(True)
    self.assertAnswer(one.retainedSelectionEnabled(), True)
    other.setRetainedSelectionEnabled(False)

  def test_set_use_hardware_integration_extension(self) -> None:
    """What 'setUseHardwareIntegrationExtension' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::setUseHardwareIntegrationExtension(bool use)
    one.setUseHardwareIntegrationExtension(True)
    other.setUseHardwareIntegrationExtension(False)
    self.assertAnswer(other.useHardwareIntegrationExtension(), False)

  def test_made(self) -> None:
    """What a new QWaylandCompositor answers."""
    #  QWaylandCompositor::QWaylandCompositor(QObject *parent)
    parent = QObject()
    made = QWaylandCompositor(parent)
    parent2 = QObject()
    made = QWaylandCompositor(parent2)
    made = QWaylandCompositor()

  def test_created_changed(self) -> None:
    """What 'createdChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::createdChanged()
    self.assertEmits(one.createdChanged, (), ())
    self.assertEmits(other.createdChanged, (), ())

  def test_socket_name_changed(self) -> None:
    """What 'socketNameChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::socketNameChanged(const QByteArray
    #      &socketName)
    self.assertEmits(
        one.socketNameChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.socketNameChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_retained_selection_changed(self) -> None:
    """What 'retainedSelectionChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::retainedSelectionChanged(bool
    #      retainedSelection)
    self.assertEmits(one.retainedSelectionChanged, (True,), (True,))
    self.assertEmits(other.retainedSelectionChanged, (False,), (False,))

  def test_surface_created(self) -> None:
    """What 'surfaceCreated' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::surfaceCreated(QWaylandSurface *surface)
    surface = QWaylandSurface()
    self.assertEmits(one.surfaceCreated, (surface,), (surface,))
    surface2 = QWaylandSurface()
    self.assertEmits(other.surfaceCreated, (surface2,), (surface2,))

  def test_surface_about_to_be_destroyed(self) -> None:
    """What 'surfaceAboutToBeDestroyed' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::surfaceAboutToBeDestroyed(QWaylandSurface
    #      *surface)
    surface = QWaylandSurface()
    self.assertEmits(one.surfaceAboutToBeDestroyed, (surface,), (surface,))
    surface2 = QWaylandSurface()
    self.assertEmits(
        other.surfaceAboutToBeDestroyed, (surface2,), (surface2,))

  def test_subsurface_changed(self) -> None:
    """What 'subsurfaceChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::subsurfaceChanged(QWaylandSurface *child,
    #      QWaylandSurface *parent)
    child = QWaylandSurface()
    parent = QWaylandSurface()
    self.assertEmits(one.subsurfaceChanged, (child, parent), (child, parent))
    child2 = QWaylandSurface()
    parent2 = QWaylandSurface()
    self.assertEmits(
        other.subsurfaceChanged, (child2, parent2), (child2, parent2))

  def test_default_output_changed(self) -> None:
    """What 'defaultOutputChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::defaultOutputChanged()
    self.assertEmits(one.defaultOutputChanged, (), ())
    self.assertEmits(other.defaultOutputChanged, (), ())

  def test_use_hardware_integration_extension_changed(self) -> None:
    """What 'useHardwareIntegrationExtensionChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::useHardwareIntegrationExtensionChanged()
    self.assertEmits(one.useHardwareIntegrationExtensionChanged, (), ())
    self.assertEmits(other.useHardwareIntegrationExtensionChanged, (), ())

  def test_output_added(self) -> None:
    """What 'outputAdded' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::outputAdded(QWaylandOutput *output)
    output = QWaylandOutput()
    self.assertEmits(one.outputAdded, (output,), (output,))
    output2 = QWaylandOutput()
    self.assertEmits(other.outputAdded, (output2,), (output2,))

  def test_output_removed(self) -> None:
    """What 'outputRemoved' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::outputRemoved(QWaylandOutput *output)
    output = QWaylandOutput()
    self.assertEmits(one.outputRemoved, (output,), (output,))
    output2 = QWaylandOutput()
    self.assertEmits(other.outputRemoved, (output2,), (output2,))

  def test_additional_shm_formats_changed(self) -> None:
    """What 'additionalShmFormatsChanged' answers."""
    one, other = self.one, self.other
    #  void QWaylandCompositor::additionalShmFormatsChanged()
    self.assertEmits(one.additionalShmFormatsChanged, (), ())
    self.assertEmits(other.additionalShmFormatsChanged, (), ())

class TestQWaylandCompositorOfQt(TestQWaylandCompositor):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
