"""
TestFonts asks a font of the machine, whichever it has: what its letters look
like, and what the book of fonts says of it. By hand, as each machine has
others.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QChar, QStandardPaths
from cutienator.QtCore import QStringList
from cutienator.QtGui import QFont, QFontDatabase, QFontInfo
from cutienator.QtGui import QFontMetricsF, QGuiApplication, QImage
from cutienator.QtGui import QRawFont, QTransform

WRITING = QFontDatabase.WritingSystem


class TestFonts(BaseTest):
  """QRawFont and QFontDatabase."""

  @classmethod
  def setUpClass(cls) -> None:
    """Fonts need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])
    #  The first with letters of its own that can be made of any size.
    cls.family = next((
        each for each in QFontDatabase.families(WRITING.Latin)
        if QFontDatabase.isSmoothlyScalable(each)), None)

  def setUp(self) -> None:
    """There may be none."""
    if self.family is None:
      self.skipTest('there is no font here')
    self.font = QFont(self.family, 20)
    self.raw = QRawFont.fromFont(self.font)
    self.assertTrue(self.raw.isValid())

  def test_letters(self) -> None:
    """Their numbers, how wide they are, and their looks."""
    one = self.raw
    numbers = one.glyphIndexesForString('hay')
    self.assertEqual(len(numbers), 3)
    self.assertNotIn(0, [*numbers])
    self.assertLess(max(numbers), one.glyphCount())
    wide = one.advancesForGlyphIndexes(numbers)
    self.assertEqual(len(wide), 3)
    self.assertTrue(all(each.x() > 0 and each.y() == 0 for each in wide))
    laid = one.advancesForGlyphIndexes(
        numbers, QRawFont.LayoutFlags.SeparateAdvances)
    self.assertEqual([*laid], [*wide])
    letter = numbers[0]
    box = one.boundingRect(letter)
    self.assertGreater(box.height(), 0.0)
    path = one.pathForGlyph(letter)
    self.assertFalse(path.isEmpty())
    self.assertAlmostEqual(
        path.boundingRect().height(), box.height(), delta=2.0)
    kind = QRawFont.AntialiasingType
    small = one.alphaMapForGlyph(letter, kind.PixelAntialiasing)
    self.assertFalse(small.isNull())
    self.assertEqual(small.format(), QImage.Format.Format_Alpha8)
    large = one.alphaMapForGlyph(
        letter, kind.PixelAntialiasing, QTransform.fromScale(2.0, 2.0))
    self.assertGreater(large.height(), small.height())
    self.assertIsInstance(one.glyphName(letter), str)
    self.assertTrue(one.supportsCharacter(QChar('h')))
    self.assertTrue(one.supportsCharacter(ord('h')))
    self.assertFalse(one.supportsCharacter(0x10FFFE))
    #  A font may say nothing of it, and Qt has no other way to know.
    for each in one.supportedWritingSystems():
      self.assertIsInstance(each, WRITING)

  def test_measures(self) -> None:
    """How tall and how heavy, beside what QFontMetricsF says."""
    one, other = self.raw, QFontMetricsF(self.font)
    info = QFontInfo(self.font)
    self.assertEqual(one.familyName(), info.family())
    self.assertEqual(one.style(), info.style())
    self.assertEqual(one.weight(), info.weight())
    self.assertIsInstance(one.styleName(), str)
    self.assertEqual(
        one.hintingPreference(), self.font.hintingPreference())
    self.assertGreater(one.pixelSize(), 0.0)
    for name, wanted in (
        ('ascent', other.ascent()), ('descent', other.descent()),
        ('leading', other.leading()), ('xHeight', other.xHeight()),
        ('capHeight', other.capHeight()),
        ('averageCharWidth', other.averageCharWidth()),
        ('maxCharWidth', other.maxWidth()),
        ('lineThickness', other.lineWidth()),
        ('underlinePosition', other.underlinePos())):
      self.assertAlmostEqual(
          getattr(one, name)(), wanted, delta=1.01, msg=name)
    self.assertGreater(one.unitsPerEm(), 15.0)
    before = one.boundingRect(one.glyphIndexesForString('h')[0]).height()
    one.setPixelSize(one.pixelSize() * 2)
    after = one.boundingRect(one.glyphIndexesForString('h')[0]).height()
    self.assertAlmostEqual(after / before, 2.0, delta=.2)

  def test_tables(self) -> None:
    """The parts a font file has, by their names."""
    one = self.raw
    head = one.fontTable('head')
    self.assertEqual(len(head), 54)
    #  A number every such table has in it.
    self.assertEqual(bytes(head)[12:16], b'\x5f\x0f\x3c\xf5')
    self.assertEqual(one.fontTable(QFont.Tag(b'head')), head)
    self.assertEqual(int.from_bytes(bytes(head)[18:20], 'big'),
                     one.unitsPerEm())
    self.assertEqual(len(one.fontTable('none')), 0)

  def test_copies(self) -> None:
    """Two that are the same, and two that swap."""
    one, other = QRawFont(self.raw), QRawFont()
    self.assertTrue(one == self.raw)
    self.assertFalse(one != self.raw)
    self.assertTrue(one != other)
    self.assertFalse(one == other)
    other.swap(one)
    self.assertTrue(other == self.raw)
    self.assertFalse(one.isValid())

  def fontFile(self) -> str:
    """Gives the path of a font file of the machine."""
    places = [*QStandardPaths.standardLocations(
        QStandardPaths.StandardLocation.FontsLocation)]
    places.extend(os.environ.get('CHARON_FONTS', '').split(':'))
    if sys.platform.startswith('linux'):
      places.append('/usr/share/fonts')
      book = os.environ.get('FONTCONFIG_FILE', '')
      if os.path.isfile(book):
        with open(book) as file:
          places.extend(each.partition('</dir>')[0]
                        for each in file.read().split('<dir>')[1:])
    for place in filter(os.path.isdir, places):
      for folder, _, names in os.walk(place):
        for name in sorted(names):
          if name.lower().endswith('.ttf'):
            return os.path.join(folder, name)
    self.skipTest('there is no file of a font here')

  def test_of_a_file(self) -> None:
    """Read from a file, and from what is in it."""
    path, plain = self.fontFile(), QFont.HintingPreference.PreferNoHinting
    with open(path, 'rb') as file:
      data = QByteArray(file.read())
    first, second = QRawFont(path, 16.0), QRawFont(data, 16.0, plain)
    self.assertTrue(first.isValid())
    self.assertTrue(second.isValid())
    self.assertEqual(first.familyName(), second.familyName())
    self.assertEqual(first.pixelSize(), 16.0)
    self.assertEqual(second.hintingPreference(), plain)
    third, fourth = QRawFont(), QRawFont()
    third.loadFromFile(path, 20.0, plain)
    fourth.loadFromData(data, 20.0, plain)
    for one in (third, fourth):
      self.assertTrue(one.isValid())
      self.assertEqual(one.pixelSize(), 20.0)
      self.assertEqual(one.familyName(), first.familyName())
      self.assertEqual(one.glyphCount(), first.glyphCount())
    #  What is not there changes nothing.
    third.loadFromFile('nothing here', 20.0, plain)
    self.assertTrue(third == fourth or third.isValid())
    number = QFontDatabase.addApplicationFontFromData(data)
    self.assertGreaterEqual(number, 0)
    names = [*QFontDatabase.applicationFontFamilies(number)]
    self.assertGreater(len(names), 0)
    for name in names:
      self.assertTrue(QFontDatabase.hasFamily(name))
    self.assertTrue(QFontDatabase.removeApplicationFont(number))
    self.assertFalse(QFontDatabase.removeApplicationFont(number + 9))
    self.assertEqual(
        [*QFontDatabase.applicationFontFamilies(number)], [])
    self.assertGreaterEqual(QFontDatabase.addApplicationFont(path), 0)
    self.assertTrue(QFontDatabase.removeAllApplicationFonts())

  def test_book(self) -> None:
    """What the book of fonts says of a family and its styles."""
    book, family = QFontDatabase, self.family
    self.assertTrue(book.hasFamily(family))
    self.assertFalse(book.isPrivateFamily(family))
    self.assertTrue(book.isScalable(family))
    self.assertFalse(book.isBitmapScalable(family))
    self.assertIn(WRITING.Latin, [*book.writingSystems()])
    self.assertIn(WRITING.Latin, [*book.writingSystems(family)])
    self.assertEqual(
        book.writingSystemSample(WRITING.Latin)[:2], 'Aa')
    styles = [*book.styles(family)]
    self.assertGreater(len(styles), 0)
    for style in styles:
      with self.subTest(style=style):
        given = book.font(family, style, 14)
        self.assertEqual(given.pointSize(), 14)
        self.assertEqual(book.bold(family, style), given.bold())
        self.assertEqual(book.weight(family, style), given.weight())
        self.assertEqual(book.italic(family, style), given.italic())
        self.assertEqual(
            book.isFixedPitch(family, style),
            QFontInfo(given).fixedPitch())
        self.assertEqual(
            [*book.pointSizes(family, style)], [*book.standardSizes()])
        self.assertEqual(
            [*book.smoothSizes(family, style)], [*book.standardSizes()])
    bold = QFont(family, 14)
    bold.setBold(True)
    bold.setItalic(True)
    self.assertEqual(book.styleString(bold), 'Bold Italic')
    self.assertNotEqual(book.styleString(QFontInfo(bold)), '')
    for each in QFontDatabase.SystemFont:
      self.assertGreater(book.systemFont(each).pointSizeF(), 0.0)

  def test_fallbacks(self) -> None:
    """Families that are asked for the letters another one lacks."""
    book, latin = QFontDatabase, QChar.Script.Script_Latin
    before = book.applicationFallbackFontFamilies(latin)
    book.setApplicationFallbackFontFamilies(latin, QStringList(['hay']))
    self.assertEqual(
        [*book.applicationFallbackFontFamilies(latin)], ['hay'])
    book.addApplicationFallbackFontFamily(latin, 'stack')
    self.assertEqual(
        sorted(book.applicationFallbackFontFamilies(latin)),
        ['hay', 'stack'])
    self.assertTrue(book.removeApplicationFallbackFontFamily(latin, 'hay'))
    self.assertFalse(book.removeApplicationFallbackFontFamily(latin, 'hay'))
    book.setApplicationFallbackFontFamilies(latin, before)
    before = book.applicationEmojiFontFamilies()
    book.setApplicationEmojiFontFamilies(QStringList(['hay']))
    book.addApplicationEmojiFontFamily('stack')
    self.assertEqual(
        sorted(book.applicationEmojiFontFamilies()), ['hay', 'stack'])
    self.assertTrue(book.removeApplicationEmojiFontFamily('hay'))
    self.assertFalse(book.removeApplicationEmojiFontFamily('hay'))
    book.setApplicationEmojiFontFamilies(before)
