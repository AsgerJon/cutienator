"""
The ledger's P198: what C++ makes of an argument by itself, as a QKeySequence
of a key, or a QPolygonF of a QPolygon, a cute function takes as well.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QByteArray, QCborArray, QCborValue  # NOQA
from cutienator.QtCore import QKeyCombination, QObject, QPoint  # NOQA
from cutienator.QtCore import QPointF, QRect, QRectF, Qt  # NOQA
from cutienator.QtGui import QAction, QImage, QPainter  # NOQA
from cutienator.QtGui import QPainterPath, QPolygon, QPolygonF  # NOQA
from cutienator.QtGui import QRegion, QShader, QShaderCode  # NOQA
from cutienator.QtGui import QShaderKey, QShaderVersion, QTransform  # NOQA
from cutienator.QtGui import QShortcut  # NOQA
from cutienator.QtWidgets import QApplication, QGraphicsScene  # NOQA
from cutienator.QtWidgets import QMenu, QPushButton, QWidget  # NOQA


class TestConversions(unittest.TestCase):
  """
  Calls C++ takes because Qt declares a constructor without 'explicit'.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """Qt's widgets and shortcuts need an application."""
    cls.app = QApplication.instance() or QApplication(['p198'])

  def test_a_key_is_a_shortcut(self) -> None:
    """A key alone, and one joined with modifiers of either enumerating
    class, is taken where a QKeySequence is."""
    ctrl, shift = Qt.Modifier.CTRL, Qt.Modifier.SHIFT
    held = Qt.KeyboardModifier.ControlModifier
    for given, text in ((Qt.Key.Key_F5, 'F5'),
                        (ctrl | Qt.Key.Key_Q, 'Ctrl+Q'),
                        (Qt.Key.Key_Q | ctrl, 'Ctrl+Q'),
                        (held | Qt.Key.Key_Q, 'Ctrl+Q'),
                        (ctrl | shift | Qt.Key.Key_Q, 'Ctrl+Shift+Q')):
      with self.subTest(text=text):
        action, button = QAction('x', None), QPushButton('x')
        action.setShortcut(given)
        button.setShortcut(given)
        self.assertEqual(action.shortcut().toString(), text)
        self.assertEqual(button.shortcut().toString(), text)

  def test_a_shortcut_of_a_widget_and_of_a_menu(self) -> None:
    """'QShortcut(key, widget)' and 'menu.addAction(text, key)'."""
    widget, menu = QWidget(), QMenu()
    shortcut = QShortcut(Qt.Key.Key_A, widget)
    self.assertEqual(shortcut.key().toString(), 'A')
    action = menu.addAction('Quit', Qt.Modifier.CTRL | Qt.Key.Key_Q)
    self.assertEqual(action.shortcut().toString(), 'Ctrl+Q')

  def test_a_join_with_no_key_is_no_shortcut(self) -> None:
    """A join that holds no key, and a member of another enumerating class,
    are refused, and the shortcut stays as it was."""
    action = QAction('x', None)
    action.setShortcut('Ctrl+B')
    for given in (Qt.Modifier.CTRL | Qt.Modifier.SHIFT,
                  Qt.AlignmentFlag.AlignLeft | Qt.TextFlag.TextWordWrap,
                  Qt.AlignmentFlag.AlignLeft, Qt.PenStyle.DashLine, 2.5):
      with self.subTest(given=given):
        with self.assertRaises(TypeError):
          action.setShortcut(given)
    self.assertEqual(action.shortcut().toString(), 'Ctrl+B')

  def test_a_polygon_of_a_rectangle(self) -> None:
    """A QRect is a QPolygon, and a QRectF or a QPolygon a QPolygonF."""
    path = QPainterPath()
    path.addPolygon(QRectF(1, 1, 4, 4))
    self.assertEqual(path.boundingRect(), QRectF(1, 1, 4, 4))
    corners = [QPoint(0, 0), QPoint(9, 0), QPoint(9, 9)]
    scene = QGraphicsScene()
    item = scene.addPolygon(QPolygon(corners))
    self.assertEqual(len(item.polygon()), 3)
    self.assertEqual(item.polygon()[1], QPointF(9, 0))
    image = QImage(12, 12, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.white)
    painter = QPainter(image)
    painter.setBrush(Qt.GlobalColor.black)
    painter.drawPolygon(QRect(2, 2, 6, 6))
    painter.end()
    self.assertEqual(image.pixelColor(5, 5).red(), 0)
    self.assertEqual(image.pixelColor(10, 10).red(), 255)
    self.assertEqual(
        QPolygonF(QRectF(0, 0, 4, 4)).intersects(QPolygon(corners)), True)

  def test_a_rectangle_is_mapped_to_a_region(self) -> None:
    """'QTransform.map(QRect)' gives a QRegion, as it did."""
    given = QTransform().map(QRect(1, 1, 2, 2))
    self.assertIsInstance(given, QRegion)

  def test_a_shader_of_plain_values(self) -> None:
    """A number is a QShaderVersion, and bytes or a QByteArray the code of
    a shader."""
    key = QShaderKey(QShader.Source.GlslShader, 440)
    self.assertEqual(key.sourceVersion().version(), 440)
    key.setSourceVersion(300)
    self.assertEqual(key.sourceVersion(), QShaderVersion(300))
    shader = QShader()
    for code in (b'void', QByteArray(b'void')):
      with self.subTest(code=code):
        shader.setShader(key, code)
        self.assertIsInstance(shader.shader(key), QShaderCode)
        self.assertEqual(bytes(shader.shader(key).shader()), b'void')

  def test_bytes_are_a_cbor_value(self) -> None:
    """Python's bytes go into a QCborArray as bytes, not as a text."""
    array = QCborArray()
    array.append(b'a\xff\x00z')
    self.assertEqual(array.at(0).type(), QCborValue.Type.ByteArray)
    self.assertEqual(bytes(array.at(0).toByteArray()), b'a\xff\x00z')

  def test_a_byte_array_is_a_text(self) -> None:
    """The names 'dynamicPropertyNames' gives are taken by 'property'; bytes
    that are no UTF-8 are refused."""
    thing = QObject()
    thing.setProperty('mine', 7)
    name = thing.dynamicPropertyNames()[0]
    self.assertIsInstance(name, QByteArray)
    self.assertEqual(thing.property(name).toInt(), (7, True))
    with self.assertRaises(TypeError):
      thing.property(QByteArray(b'\xff\xfe'))

  def test_two_changes_in_one_call(self) -> None:
    """Bytes for a text beside a text for a QKeySequence."""
    widget, taker = QWidget(), QAction('x', None)
    action = widget.addAction('Quit', 'Ctrl+Q', taker, b'1trigger()')
    self.assertEqual(action.shortcut().toString(), 'Ctrl+Q')

  def test_a_class_written_inside_another(self) -> None:
    """'QMediaTimeRange.addTimeRange' takes a 'QMediaTimeRange.Interval',
    whose name in C++ is 'QMediaTimeRange::Interval'."""
    try:
      from cutienator.QtMultimedia import QMediaTimeRange
      times = QMediaTimeRange(0, 100)
    except (ImportError, OSError) as error:
      self.skipTest('no QtMultimedia here: %s' % error)
    times.addTimeRange(QMediaTimeRange.Interval(200, 300))
    self.assertEqual(times.latestTime(), 300)

  def test_a_key_combination_is_taken_still(self) -> None:
    """A QKeyCombination, a number and a text are taken as before."""
    action = QAction('x', None)
    combination = QKeyCombination(
        Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_Q)
    for given, text in ((combination, 'Ctrl+Q'), (0x51, 'Q'),
                        ('Ctrl+B', 'Ctrl+B')):
      with self.subTest(text=text):
        action.setShortcut(given)
        self.assertEqual(action.shortcut().toString(), text)


if __name__ == '__main__':
  unittest.main()
