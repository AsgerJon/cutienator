"""
TestFontsMeasured measures words in a font, by what the measures have to do
with each other, for no two machines have the same fonts; and names fonts in
place of others. By hand: what Charon would write down is true on one
machine alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import copy
import ctypes
import sys
from typing import Any, Tuple

from cutienator.QtCore import QBuffer, QChar, QDataStream, QDebug, QIODevice
from cutienator.QtCore import QPointF, QRect, QRectF, QString, QStringList
from cutienator.QtCore import Qt
from cutienator.QtGui import QFont, QFontDatabase, QFontInfo, QFontMetrics
from cutienator.QtGui import QFontMetricsF, QFontVariableAxis
from cutienator.QtGui import QGuiApplication, QRawFont, QStaticText
from cutienator.QtGui import QTextOption

from tests.kept_test import KeptTest

TABS = Qt.TextFlag.TextExpandTabs.value


def said(value: Any) -> str:
  """Gives what a QDebug says of a value."""
  text = QString()
  out = value.__rlshift__(QDebug(text))
  del out
  return str(text).strip()


def written(value: Any) -> Tuple[bytes, QDataStream]:
  """Gives the bytes a stream has of a value, and the stream at their
  begin."""
  device = QBuffer()
  device.open(QIODevice.OpenModeFlag.ReadWrite)
  stream = QDataStream(device)
  value.__rlshift__(stream)
  device.seek(0)
  return bytes(device.data()), stream


class TestFontsMeasured(KeptTest):
  """QFont and its Tag, QFontMetrics, QFontMetricsF, QFontInfo,
  QFontVariableAxis, QRawFont, QStaticText and QFontDatabase."""

  @classmethod
  def setUpClass(cls) -> None:
    """Fonts need an application, and there have to be some."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """One font of twenty dots, and its measures in both classes."""
    if not [*QFontDatabase.families()]:
      self.skipTest('this machine has no fonts')
    self.font = QFont('Serif')
    self.font.setPixelSize(20)
    self.exact = QFontMetricsF(self.font)
    self.whole = QFontMetrics(self.font)
    self.both = ((self.exact, QRectF), (self.whole, QRect))

  def test_steps(self) -> None:
    """How far the pen goes for a letter, for some of a word, and for a tab
    as wide as asked."""
    option = QTextOption()
    option.setTabStopDistance(200.0)
    for one, _ in self.both:
      with self.subTest(one=type(one).__name__):
        step = one.horizontalAdvance('a')
        self.assertGreater(step, 0)
        self.assertEqual(one.horizontalAdvance(QChar('a')), step)
        self.assertGreater(one.horizontalAdvance(QChar('W')),
                           one.horizontalAdvance(QChar('a')) - 1)
        self.assertEqual(one.horizontalAdvance('naaa', 1),
                         one.horizontalAdvance('n'))
        self.assertGreater(one.horizontalAdvance('naaa'),
                           one.horizontalAdvance('naaa', 2))
        self.assertAlmostEqual(
            one.horizontalAdvance('\ta', option), 200 + step, delta=1)
    self.assertTrue(self.exact.inFont(QChar('a')))
    self.assertAlmostEqual(self.exact.horizontalAdvance('needle'),
                           self.whole.horizontalAdvance('needle'), delta=1)

  def test_boxes(self) -> None:
    """The box around a word, and the one that fits tight."""
    option = QTextOption()
    option.setTabStopDistance(200.0)
    for one, _ in self.both:
      with self.subTest(one=type(one).__name__):
        box, tight = one.boundingRect('gn'), one.tightBoundingRect('gn')
        self.assertAlmostEqual(box.height(), one.height(), delta=1)
        self.assertAlmostEqual(box.top(), -one.ascent(), delta=1)
        self.assertLess(tight.height(), box.height())
        self.assertAlmostEqual(
            box.width(), one.horizontalAdvance('gn'), delta=6)
        letter = one.boundingRect(QChar('n'))
        self.assertAlmostEqual(letter.height(), one.xHeight(), delta=3)
        self.assertGreater(one.boundingRect(QChar('l')).height(),
                           letter.height())
        #  The tab reaches to 80 where nobody says otherwise.
        for name in ('boundingRect', 'tightBoundingRect'):
          plain, wide = (getattr(one, name)('\tn'),
                         getattr(one, name)('\tn', option))
          self.assertAlmostEqual(
              wide.width() - plain.width(), 120, delta=1, msg=name)

  def test_places(self) -> None:
    """Where a word comes to lie in a box, and how large lines are."""
    flags = Qt.AlignmentFlag
    corner = (flags.AlignRight | flags.AlignBottom).value
    for one, make in self.both:
      with self.subTest(one=type(one).__name__):
        wide, high = one.horizontalAdvance('hay'), one.height()
        large = make(10, 20, 300, 200)
        found = one.boundingRect(large, corner, 'hay')
        self.assertAlmostEqual(found.width(), wide, delta=1)
        self.assertAlmostEqual(found.height(), high, delta=1)
        self.assertAlmostEqual(found.x() + found.width(), 310, delta=1)
        self.assertAlmostEqual(found.y() + found.height(), 220, delta=1)
        stops = array.array('i', [170, 0])
        found = one.boundingRect(large, TABS, '\thay', 0, stops)
        self.assertAlmostEqual(found.width(), 170 + wide, delta=2)
        two = one.size(0, 'hay\nhay')
        self.assertAlmostEqual(two.width(), wide, delta=1)
        self.assertAlmostEqual(
            two.height(), one.lineSpacing() + high, delta=1)
        self.assertAlmostEqual(
            one.size(TABS, '\thay', 90).width(), 90 + wide, delta=1)
        self.assertAlmostEqual(one.size(
            TABS, '\thay', 0, (ctypes.c_int * 2)(130, 0)).width(),
            130 + wide, delta=1)

  def test_found(self) -> None:
    """What the font is that Qt found for the one asked for."""
    #  Qt keeps a font it has made for whoever asks for one as large, with
    #  the points it had on the device it was made for: so no other test asks
    #  for this size.
    font = QFont('Serif')
    font.setPixelSize(37)
    info, raw = QFontInfo(font), QRawFont.fromFont(font)
    if not raw.isValid():
      self.skipTest('this machine has no font that can be made any size')
    self.assertEqual(info.pixelSize(), 37)
    dots = QFontMetricsF(font).fontDpi()
    self.assertAlmostEqual(info.pointSizeF(), 37 * 72 / dots, delta=.01)
    self.assertEqual(info.pointSize(), round(info.pointSizeF()))
    self.assertEqual(info.styleName(), raw.styleName())
    self.assertEqual(info.family(), raw.familyName())

  def test_glyphs(self) -> None:
    """The step of a glyph, written into a place of the program."""
    raw = QRawFont.fromFont(self.font)
    if not raw.isValid():
      self.skipTest('this machine has no font that can be made any size')
    way = QRawFont.LayoutFlag.SeparateAdvances
    glyphs = raw.glyphIndexesForString('W')
    self.assertEqual(len(glyphs), 1)
    step, numbers = QPointF(), (ctypes.c_uint32 * 1)(glyphs[0])
    self.assertTrue(raw.advancesForGlyphIndexes(numbers, step, 1, way))
    self.assertGreater(step.x(), 0.0)
    self.assertEqual(step, raw.advancesForGlyphIndexes(glyphs, way)[0])

  def test_text_that_stays(self) -> None:
    """A text that is laid out once says how large it came out."""
    one, two = QStaticText('hay'), QStaticText('hay<br>stack')
    one.prepare(font=self.font)
    two.prepare(font=self.font)
    wide = self.exact.horizontalAdvance
    self.assertAlmostEqual(one.size().width(), wide('hay'), delta=2)
    self.assertAlmostEqual(one.size().height(), self.exact.height(), delta=2)
    self.assertAlmostEqual(two.size().width(), wide('stack'), delta=2)
    self.assertGreater(two.size().height(), 1.7 * one.size().height())

  def test_in_place_of_others(self) -> None:
    """Which fonts are taken for one that is not there."""
    name = 'Needle of a test'
    self.addCleanup(QFont.removeSubstitutions, name)
    self.assertEqual([*QFont.substitutes(name)], [])
    self.assertEqual(QFont.substitute(name), name)
    QFont.insertSubstitution(name, 'Hay')
    QFont.insertSubstitutions(name, QStringList(['Stack', 'Hay', 'Barn']))
    #  Qt keeps them in small letters, each once.
    found = [each.lower() for each in QFont.substitutes(name)]
    self.assertEqual(found, ['hay', 'stack', 'barn'])
    self.assertEqual(QFont.substitute(name).lower(), 'hay')
    self.assertIn(name.lower(), [
        each.lower() for each in QFont.substitutions()])
    QFont.removeSubstitutions(name)
    self.assertEqual([*QFont.substitutes(name)], [])
    default = self.font.defaultFamily()
    if default:
      self.assertTrue(QFontDatabase.hasFamily(default), default)

  def test_tags(self) -> None:
    """The four letters a setting of a font is called by."""
    Tag = QFont.Tag
    one, none = Tag('wght'), Tag()
    self.assertFalse(none.isValid())
    self.assertEqual(none.value(), 0)
    self.assertTrue(one.isValid())
    #  Four letters are the four bytes of a number.
    number = int.from_bytes(b'wght', 'big')
    self.assertEqual(one.value(), number)
    self.assertTrue(Tag.fromValue(number) == one)
    self.assertIsNone(Tag.fromValue(0))
    self.assertTrue(Tag(one) == one)
    self.assertFalse(Tag(one) != one)
    less = Tag('wdth')
    self.assertTrue(less != one)
    self.assertTrue(less < one and less <= one and one <= one)
    self.assertTrue(one > less and one >= less and one >= one)
    self.assertFalse(less > one or less >= one or one < less or one <= less)
    self.assertFalse(one < one or one > one)
    self.assertIn('wght', said(one))
    data, stream = written(one)
    self.assertEqual(data, b'wght')
    self.assertTrue(stream >> Tag == one)

  def test_axes(self) -> None:
    """A setting of a font, set and taken away; and what a font says of
    one."""
    weight, width, one = QFont.Tag('wght'), QFont.Tag('wdth'), QFont('Serif')
    self.assertFalse(one.isVariableAxisSet(weight))
    one.setVariableAxis(weight, 333.0)
    one.setVariableAxis(width, 75.0)
    self.assertTrue(one.isVariableAxisSet(weight))
    self.assertEqual(one.variableAxisValue(weight), 333.0)
    one.unsetVariableAxis(weight)
    self.assertFalse(one.isVariableAxisSet(weight))
    self.assertTrue(one.isVariableAxisSet(width))
    axis = QFontVariableAxis()
    self.assertFalse(axis.tag().isValid())
    axis.setTag(weight)
    self.assertTrue(axis.tag() == weight)
    axis.setMinimumValue(100.0)
    axis.setMaximumValue(900.0)
    axis.setDefaultValue(400.0)
    text = said(axis)
    for part in ('wght', '100', '900', '400'):
      self.assertIn(part, text)

  def test_kept(self) -> None:
    """A font that is written is read as the same one."""
    self.font.setStrikeOut(True)
    self.font.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, 3.0)
    _, stream = written(self.font)
    found = stream >> QFont
    self.assertTrue(found == self.font)
    self.assertEqual((found.pixelSize(), found.strikeOut()), (20, True))
    self.assertEqual(found.letterSpacing(), 3.0)
    self.assertIn('Serif', said(self.font))
    self.assertIn('20', said(self.font))

  def test_the_table_of_fonts(self) -> None:
    """One made by itself says what the class does."""
    for one in (QFontDatabase(), copy.copy(QFontDatabase())):
      self.assertEqual(
          [*one.families()], [*QFontDatabase.families()])
