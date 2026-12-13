"""
TestLedgerByHandQmlListProperty tests the cute QQmlListProperty, written
by hand on 2026-12-07 with its rituals, and the 16 functions of Qt giving
one (group qml-list-property): each gives a cute QQmlListProperty that
reads as a sequence of Python, calls the struct's own function pointers,
refuses what the property does not offer, and holds its object alive.
They run against the real target files. Where a check stands on a ritual
the target files here do not have yet (one written by hand on
2026-12-07), it is skipped, saying so: the four horsemen build them. The
list QQuickItem.transform holds is given objects of a class of Python
built on QQuickTransform: Qt's own QQuickRotation and QQuickScale are in
a private header, out since 2026-12-08.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import unittest
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once: the items of
  QtQuick and the themes of QtGraphs want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


class TestLedgerByHandQmlListProperty(BaseTest):
  """The cute QQmlListProperty and the functions giving one."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _createTransform() -> Any:
    """Gives a QQuickTransform of a class of Python, which writes the
    one function Qt leaves to a class built on it."""
    from cutienator.QtGui import QMatrix4x4
    from cutienator.QtQuick import QQuickTransform

    class Transform(QQuickTransform):
      """A transform that leaves the item where it is."""

      def applyTo(self, matrix: QMatrix4x4) -> None:
        """Leaves the matrix of the item as it is."""

    return Transform()

  def _checkChildren(self, owner: Any, prop: Any) -> None:
    """A list of QObject offering append, count, at and clear, as Qt's
    six-function constructor fills in replace and removeLast from them:
    every call of the sequence, with real objects."""
    from cutienator.QtCore import QObject
    from cutienator.QtQml import QQmlListProperty
    self.assertIsInstance(prop, QQmlListProperty)
    self.assertEqual(self._orSkip(lambda: len(prop)), 0)
    self.assertIs(prop.object(), owner)
    first, second, third = QObject(), QObject(), QObject()
    prop.append(first)
    prop.append(second)
    self.assertEqual(len(prop), 2)
    self.assertEqual(prop.count(), 2)
    self.assertIs(prop[0], first)
    self.assertIs(prop.at(1), second)
    self.assertIs(prop[-1], second)
    self.assertEqual(list(prop), [first, second])
    self.assertIn(first, prop)
    prop.replace(0, third)
    self.assertEqual(list(prop), [third, second])
    prop[1] = first
    self.assertEqual(list(prop), [third, first])
    prop.removeLast()
    self.assertEqual(list(prop), [third])
    prop.append(None)
    self.assertIsNone(prop[1])
    prop.clear()
    self.assertEqual(len(prop), 0)
    with self.assertRaises(IndexError):
      prop.removeLast()
    with self.assertRaises(IndexError):
      prop[0]

  #  QQmlListProperty itself

  def test_not_made_from_python(self) -> None:
    """Python makes no QQmlListProperty: Qt's functions give them."""
    from cutienator.QtQml import QQmlListProperty
    with self.assertRaises(TypeError):
      QQmlListProperty()

  def test_equality(self) -> None:
    """Qt's operator==: the same object and the same functions."""
    from cutienator.QtQuick import QQuickItem
    item, other = QQuickItem(), QQuickItem()
    first = item.transform()
    self.assertTrue(self._orSkip(lambda: first == item.transform()))
    self.assertFalse(first != item.transform())
    self.assertFalse(first == other.transform())
    self.assertTrue(first != other.transform())
    self.assertFalse(first == 5)
    with self.assertRaises(TypeError):
      hash(first)

  def test_transform_of_quick_item(self) -> None:
    """QQuickItem.transform: a list of QQuickTransform, all six
    functions offered, each through Qt's own."""
    from cutienator.QtQuick import QQuickItem
    from cutienator.QtQml import QQmlListProperty
    item = QQuickItem()
    transforms = item.transform()
    self.assertIsInstance(transforms, QQmlListProperty)
    self.assertEqual(self._orSkip(lambda: len(transforms)), 0)
    self.assertIs(transforms.object(), item)
    first, second = self._createTransform(), self._createTransform()
    transforms.append(first)
    transforms.append(second)
    self.assertEqual(len(transforms), 2)
    self.assertIs(transforms[0], first)
    self.assertIs(transforms[-1], second)
    self.assertEqual(list(transforms), [first, second])
    third = self._createTransform()
    transforms.replace(1, third)
    self.assertIs(transforms[1], third)
    self.assertEqual(list(transforms), [first, third])
    transforms.removeLast()
    self.assertEqual(list(transforms), [first])
    transforms.clear()
    self.assertEqual(len(transforms), 0)

  def test_refusals(self) -> None:
    """What C++ would take wrongly never reaches it."""
    from cutienator.QtCore import QObject
    from cutienator.QtQuick import QQuickItem
    item = QQuickItem()
    transforms = item.transform()
    self._orSkip(lambda: len(transforms))
    plain = QObject()
    with self.assertRaises(TypeException):
      transforms.append(plain)
    self.assertFalse(plain.uglySide.isKept())
    with self.assertRaises(TypeException):
      transforms.append(5)
    first, other = self._createTransform(), self._createTransform()
    transforms.append(first)
    for place in (1, 2, -1, 2 ** 70):
      with self.assertRaises(IndexError):
        transforms.at(place)
      with self.assertRaises(IndexError):
        transforms.replace(place, other)
    with self.assertRaises(IndexError):
      transforms[-2]
    with self.assertRaises(TypeError):
      transforms[0:1]
    with self.assertRaises(TypeException):
      transforms['0']
    with self.assertRaises(TypeException):
      transforms.at(0.0)
    for place in (True, False):
      with self.assertRaises(TypeException):
        transforms.at(place)
      with self.assertRaises(TypeException):
        transforms[place]
      with self.assertRaises(TypeException):
        transforms[place] = other
      with self.assertRaises(TypeException):
        transforms.replace(place, other)
    self.assertEqual(list(transforms), [first])

  def test_owner_kept_alive(self) -> None:
    """The QQmlListProperty holds the object it belongs to."""
    from cutienator.QtQuick import QQuickItem
    item = QQuickItem()
    transforms = item.transform()
    held = weakref.ref(item)
    del item
    gc.collect()
    self.assertIsNotNone(held())
    self.assertIs(self._orSkip(transforms.object), held())
    self.assertEqual(len(transforms), 0)

  def test_owner_removed_by_qt(self) -> None:
    """Once Qt has removed the object, every call raises RuntimeError
    and nothing reaches C++."""
    from cutienator.QtCore import QCoreApplication, QEvent
    from cutienator.QtQuick import QQuickItem
    parent = QQuickItem()
    child = QQuickItem(parent)
    transforms = child.transform()
    self._orSkip(lambda: len(transforms))
    parent.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    self.assertTrue(child.uglySide.isGone())
    with self.assertRaises(RuntimeError):
      len(transforms)
    with self.assertRaises(RuntimeError):
      transforms.object()

  #  QtGraphs

  def test_series_children(self) -> None:
    """QAbstractSeries.seriesChildren: append alone, as Qt's."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QLineSeries
    series = QLineSeries()
    children = series.seriesChildren()
    self.assertIs(self._orSkip(children.object), series)
    children.append(QObject())
    for refused in (len, list, lambda prop: prop[0]):
      with self.assertRaises(TypeError):
        refused(children)
    with self.assertRaises(TypeError):
      children.clear()
    with self.assertRaises(TypeError):
      children.removeLast()

  def test_slice_children(self) -> None:
    """QPieSlice.sliceChildren: a list of QPieSlice of QtGraphs, all six
    functions Qt's own lambdas."""
    from cutienator.QtCore import QObject
    from cutienator.QtGraphs import QPieSlice
    pie = QPieSlice()
    slices = pie.sliceChildren()
    self.assertEqual(self._orSkip(lambda: len(slices)), 0)
    first, second = QPieSlice(), QPieSlice()
    slices.append(first)
    slices.append(second)
    self.assertEqual(list(slices), [first, second])
    self.assertEqual(pie.subSlicesCount(), 2)
    slices.removeLast()
    self.assertEqual(list(slices), [first])
    with self.assertRaises(TypeException):
      slices.append(QObject())
    slices.clear()
    self.assertEqual(len(slices), 0)

  #  QtQmlDesignSupport

  def test_registry_data(self) -> None:
    """QAbstractObjectRegistryRef.data: a list of QObject offering all
    six functions."""
    from cutienator.QtQmlDesignSupport import QMultiObjectRegistryRef
    registry = QMultiObjectRegistryRef()
    self._checkChildren(registry, registry.data())

  def test_registry_objects(self) -> None:
    """QMultiObjectRegistryRef.objects: count and at alone, so a list
    QML only reads."""
    from cutienator.QtCore import QObject
    from cutienator.QtQmlDesignSupport import QMultiObjectRegistryRef
    registry = QMultiObjectRegistryRef()
    objects = registry.objects()
    self.assertEqual(self._orSkip(lambda: len(objects)), 0)
    self.assertEqual(list(objects), [])
    for refused in (lambda: objects.append(QObject()), objects.clear,
                    objects.removeLast,
                    lambda: objects.replace(0, None)):
      with self.assertRaises(TypeError):
        refused()

  #  QtWaylandCompositor

  def test_wayland_children(self) -> None:
    """The 'data' of the seven Wayland classes declaring QML children:
    append, count, at, clear, and replace and removeLast of Qt."""
    from cutienator import QtWaylandCompositor as wayland
    for name in ('QWaylandKeymap', 'QWaylandQuickOutput',
                 'QWaylandQuickSurface', 'QWaylandIviSurface',
                 'QWaylandWlShellSurface', 'QWaylandXdgSurface',
                 'QWaylandXdgOutputV1'):
      with self.subTest(name=name):
        owner = self._orSkip(getattr(wayland, name))
        self._checkChildren(owner, owner.data())

  #  QtWebChannelQuick

  def test_web_channel_transports(self) -> None:
    """QQmlWebChannel.transports: a list of QObject, at first empty."""
    from cutienator.QtWebChannelQuick import QQmlWebChannel
    channel = QQmlWebChannel()
    transports = channel.transports()
    self.assertEqual(self._orSkip(lambda: len(transports)), 0)
    self.assertIs(transports.object(), channel)
    self.assertEqual(list(transports), [])
    with self.assertRaises(IndexError):
      transports[0]
