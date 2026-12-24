"""
TestValuesOfQt tests that a value of a class of Qt reaches a slot or a
property of 'object' as itself, and not inside of a closed QVariant.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.cute import Property, Signal, Slot  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QByteArray, QDate, QDateTime  # NOQA
from cutienator.QtCore import QObject, QPointF, QRectF, Qt, QUrl  # NOQA
from cutienator.QtCore import QVariant  # NOQA
from cutienator.QtGui import QColor, QFont, QKeySequence, QPen  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


class Host(QObject):
  """Tells, hears and holds values."""

  told = Signal(object)
  many = Signal(list)
  named = Signal(dict)
  pair = Signal(tuple)
  heldChanged = Signal(object)

  def __init__(self, parent: Any = None) -> None:
    """Nothing is held at first."""
    super().__init__(parent)
    self.seen = []
    self._held = None

  def _getHeld(self) -> Any:
    """Read by Qt and QML."""
    return self._held

  def _setHeld(self, value: Any) -> None:
    """Written by Qt and QML."""
    self._held = value

  held = Property(object, _getHeld, _setHeld, notify=heldChanged)

  @Slot(object)
  def take(self, value: Any) -> None:
    """Called by a signal, or by QML."""
    self.seen.append(value)


class TestValuesOfQt(BaseTest):
  """The ledger's P284."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  VALUES = (QPointF(1, 2), QRectF(1, 2, 3, 4), QColor('red'),
            QDate(2026, 12, 24), QUrl('file:///a'), QPen(QColor('blue'), 3),
            QKeySequence('Ctrl+A'))

  def test_a_signal_of_object(self) -> None:
    """At once, and by the queue."""
    host = Host()
    for kind in (Qt.ConnectionType.DirectConnection,
                 Qt.ConnectionType.QueuedConnection):
      with self.subTest(kind=str(kind)):
        host.seen.clear()
        link = host.told.connect(host.take, kind)
        for value in self.VALUES:
          host.told.emit(value)
        self.app.processEvents()
        host.told.disconnect(link)
        self.assertEqual([type(one) for one in host.seen],
                         [type(one) for one in self.VALUES])
        self.assertEqual(host.seen, list(self.VALUES))

  def test_values_in_lists_and_dicts(self) -> None:
    """Each item too, however deep."""
    host, seen = Host(), []
    for signal in (host.told, host.many, host.named, host.pair):
      signal.connect(seen.append)
    point, color = QPointF(1, 2), QColor('red')
    host.many.emit([point, 'text', [color], None])
    host.named.emit({'point': point, 'more': {'color': color}})
    host.pair.emit((point, 5))
    host.told.emit([{'point': point}])
    self.assertEqual(seen, [
        [point, 'text', [color], None],
        {'point': point, 'more': {'color': color}}, (point, 5),
        [{'point': point}]])
    #  A QVariant is equal to what it holds.
    for value in (seen[0][0], seen[1]['point'], seen[2][0],
                  seen[3][0]['point']):
      self.assertIs(type(value), QPointF)
    for value in (seen[0][2][0], seen[1]['more']['color']):
      self.assertIs(type(value), QColor)

  def test_what_came_as_itself_before(self) -> None:
    """Python's own, a QObject, and what a QVariant holds."""
    host, thing = Host(), object()
    host.told.connect(host.take)
    values = [5, 1.5, 'text', True, None, host, thing, Qt.Key.Key_A, b'ab']
    for value in values:
      host.told.emit(value)
    self.assertEqual(host.seen, values)
    self.assertIs(host.seen[5], host)
    self.assertIs(host.seen[6], thing)
    host.told.emit(QVariant(QPointF(3, 4)))
    self.assertEqual(host.seen[-1], QPointF(3, 4))

  def test_a_property_of_object(self) -> None:
    """Written by its name."""
    host = Host()
    for value in self.VALUES:
      self.assertTrue(host.setProperty('held', value))
      self.assertIs(type(host.held), type(value))
      self.assertEqual(host.held, value)

  def test_values_from_qml(self) -> None:
    """Written into a property, and handed to a slot."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      self.skipTest('QtQuick is not here')
    from cutienator.QtQml import QQmlComponent, QQmlEngine, qmlRegisterType
    qmlRegisterType(Host, 'ValuesOfQt', 1, 0, 'Host')
    engine = QQmlEngine()
    for text, wanted in (
        ('Qt.point(1, 2)', QPointF), ('Qt.rect(1, 2, 3, 4)', QRectF),
        ('Qt.rgba(1, 0, 0, 1)', QColor), ('new Date(0)', QDateTime),
        ('Qt.font({family: "x"})', QFont), ('"red"', str), ('5', int),
        ('[Qt.point(1, 2)]', list), ('({p: Qt.point(1, 2)})', dict)):
      with self.subTest(text=text):
        component = QQmlComponent(engine)
        source = ('import QtQuick; import ValuesOfQt; Host { held: %s; '
                  'Component.onCompleted: take(%s) }' % (text, text))
        component.setData(QByteArray(source.encode()), QUrl())
        host = component.create()
        if host is None:
          self.skipTest(component.errorString())
        self.assertIs(type(host.held), wanted)
        self.assertIs(type(host.seen[0]), wanted)
        if wanted is list:
          self.assertEqual(host.held, [QPointF(1, 2)])
        if wanted is dict:
          self.assertEqual(host.seen[0], {'p': QPointF(1, 2)})
        host.deleteLater()
    self.app.processEvents()


if __name__ == '__main__':
  unittest.main()
