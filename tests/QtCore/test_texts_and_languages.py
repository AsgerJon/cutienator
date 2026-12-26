"""
TestTextsAndLanguages compares texts with single characters and with bytes,
puts them together from what C++ keeps in memory, and asks languages how
they write numbers and days. By hand: the answers of a language are those of
the machine for Charon, and a text in memory it has not to give.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import operator
from array import array
from typing import Any

from worktoy.work_test import BaseTest

from cutienator.QtCore import QByteArray, QByteArrayView, QChar
from cutienator.QtCore import QLatin1String, QList, QLocale, QMimeData
from cutienator.QtCore import QProcessEnvironment, QString, QStringView
from cutienator.QtCore import QUrl, QUrlQuery, Qt

#  What each of six languages says of itself, as C++ gives it with Qt 6.12:
#  script, land, its own name for itself and for the land, then the signs of
#  numbers, the first day of a week, the halves of a day and where it begins.
LATIN, ARABIC = QLocale.Script.LatinScript, QLocale.Script.ArabicScript
LANDS, DAYS = QLocale.Country, Qt.DayOfWeek
SAID = {
    'da_DK': (LATIN, LANDS.Denmark, 'dansk', 'Danmark', ',', '.', '%', '0',
              '-', '+', 'E', DAYS.Monday, 'AM', 'PM', False),
    'ar_EG': (ARABIC, LANDS.Egypt,
              '\u0627\u0644\u0639\u0631\u0628\u064a\u0629',
              '\u0645\u0635\u0631', '\u066b', '\u066c', '\u066a\u061c',
              '\u0660', '\u061c-', '\u061c+', '\u0623\u0633',
              DAYS.Saturday, '\u0635', '\u0645', True),
    'en_US': (LATIN, LANDS.UnitedStates, 'American English',
              'United States', '.', ',', '%', '0', '-', '+', 'E',
              DAYS.Sunday, 'AM', 'PM', False),
    'zh_TW': (QLocale.Script.TraditionalHanScript, LANDS.Taiwan,
              '\u7e41\u9ad4\u4e2d\u6587', '\u53f0\u7063', '.', ',', '%',
              '0', '-', '+', 'E', DAYS.Sunday, '\u4e0a\u5348',
              '\u4e0b\u5348', False)}


class TestTextsAndLanguages(BaseTest):
  """QString, QStringView, QLocale and the removers of texts."""

  def ordered(self, less: Any, more: Any, same: Any) -> None:
    """Checks the six ways to compare, 'same' being equal to 'less'."""
    said = '%r %r' % (less, more)
    for compare, answers in (
        (operator.lt, (True, False)), (operator.le, (True, True)),
        (operator.gt, (False, False)), (operator.ge, (False, True)),
        (operator.eq, (False, True)), (operator.ne, (True, False))):
      self.assertIs(compare(less, more), answers[0], said)
      self.assertIs(compare(less, same), answers[1], said)

  def test_compared_with_others(self) -> None:
    """With a character, and with bytes as UTF-8."""
    for make in (QString, QStringView):
      with self.subTest(make=make.__name__):
        less = make('b')
        self.ordered(less, QChar('c'), QChar('b'))
        #  Longer than the character it begins with.
        self.assertTrue(make('ba') > QChar('b'))
        self.assertFalse(make('ba') <= QChar('b'))
        self.ordered(less, QByteArray(b'c'), QByteArray(b'b'))
        self.ordered(less, QByteArrayView(b'c'), QByteArrayView(b'b'))
        other = make('\u00e6')
        self.ordered(other, QByteArray('\u00f8'.encode()),
                     QByteArray('\u00e6'.encode()))

  def test_compared_as_people_do(self) -> None:
    """By the language of the machine, of which any sorts 'a' first."""
    for one in (QString('a'), QStringView('a')):
      self.assertLess(one.localeAwareCompare('b'), 0)
      self.assertEqual(one.localeAwareCompare('a'), 0)
      self.assertGreater(type(one)('b').localeAwareCompare('a'), 0)
    self.assertLess(QString.localeAwareCompare('a', 'b'), 0)

  def test_from_bytes(self) -> None:
    """Latin-1, UTF-8 and what the machine writes."""
    self.assertEqual(QString.fromLatin1(b'\xe6b'), '\u00e6b')
    self.assertEqual(QString.fromUtf8(b'\xc3\xa6b'), '\u00e6b')
    self.assertEqual(QString.fromLocal8Bit(b'abc'), 'abc')
    #  Zero bytes are part of what is given, as its length says.
    self.assertEqual(QString.fromUtf8(b'a\0b'), 'a\0b')
    raw = array('H', [0x61, 0xe6, 0x62])
    self.assertEqual(QString.fromRawData(raw, 2), 'a\u00e6')

  def test_no_text_at_all(self) -> None:
    """None is C++'s 'nullptr' for a text, which adds nothing."""
    one = QString('x')
    self.assertEqual(one.append(None), 'x')
    self.assertEqual(one.prepend(None), 'x')
    self.assertEqual(one.insert(1, None), 'x')
    one += None
    self.assertEqual(one, 'x')

  def test_put_together(self) -> None:
    """Pieces changed, taken away and numbers put in."""
    one = QString('a-b-B')
    self.assertEqual(one.remove('b'), 'a--B')
    self.assertEqual(
        one.remove('b', Qt.CaseSensitivity.CaseInsensitive), 'a--')
    one = QString('abcabc')
    self.assertEqual(one.replace(QChar('b'), 1, QChar('x'), 1), 'axcaxc')
    self.assertEqual(
        one.replace(QChar('X'), 1, QChar('y'), 1,
                    Qt.CaseSensitivity.CaseInsensitive), 'aycayc')
    self.assertEqual(
        one.replace(QChar('Y'), 1, QChar('z'), 1), 'aycayc')
    self.assertEqual(QString('%1 %2').arg(True), '1 %2')
    self.assertEqual(QString('%1').arg(1 << 40, 0, 16), '10000000000')
    self.assertEqual(QString('%1').arg(-(1 << 40)), '-1099511627776')
    self.assertEqual(
        QString('%1').arg(7, 5, 2, QChar('0')), '00111')
    self.assertEqual(
        QString(4, Qt.Initialization.Uninitialized).size(), 4)
    #  A text of Python crosses as a copy, which shares nothing.
    self.assertFalse(one.isSharedWith('aycayc'))

  def test_taken_out_of_others(self) -> None:
    """What is removed by its name is gone, and the rest stays."""
    query = QUrlQuery('a=1&b=2&a=3')
    query.removeQueryItem('a')
    self.assertEqual(query.toString(), 'b=2&a=3')
    query.addQueryItem('b', '4')
    query.removeAllQueryItems('b')
    self.assertEqual(query.toString(), 'a=3')
    data = QMimeData()
    data.setText('t')
    data.setData('x/y', QByteArray(b'z'))
    data.removeFormat('text/plain')
    self.assertEqual([*data.formats()], ['x/y'])
    around = QProcessEnvironment()
    around.insert('ONE', '1')
    around.insert('TWO', '2')
    around.remove('ONE')
    self.assertEqual([*around.toStringList()], ['TWO=2'])

  def test_places_written(self) -> None:
    """A place on the web with some parts left out."""
    one = QUrl('http://me:secret@host.org:80/a%20b/../c/?q=%C3%A6#part')
    part, whole = QUrl.UrlFormattingOption, QUrl.ComponentFormattingOption
    self.assertEqual(
        one.url(part.RemovePassword | part.RemoveFragment),
        'http://me@host.org:80/a b/../c/?q=\u00e6')
    self.assertEqual(
        one.url(whole.FullyEncoded),
        'http://me:secret@host.org:80/a%20b/../c/?q=%C3%A6#part')
    self.assertEqual(
        one.toDisplayString(part.RemoveQuery | part.RemoveFragment),
        'http://me@host.org:80/a b/../c/')
    self.assertEqual(
        one.toEncoded(part.RemoveUserInfo | part.RemovePort),
        QByteArray(b'http://host.org/a%20b/../c/?q=%C3%A6#part'))
    self.assertEqual(
        one.adjusted(part.NormalizePathSegments | part.RemoveQuery
                     | part.RemoveFragment | part.StripTrailingSlash),
        QUrl('http://me:secret@host.org:80/c'))
    self.assertTrue(one.matches(
        QUrl('http://me:secret@host.org:80/a%20b/../c/?q=%C3%A6'),
        part.RemoveFragment))
    self.assertFalse(one.matches(QUrl('http://host.org'),
                                 part.RemoveFragment))
    self.assertEqual(
        [*QUrl.toStringList(QList[QUrl]([one, QUrl('file:///x#y')]),
                            part.RemoveScheme | part.RemoveAuthority
                            | part.RemoveQuery | part.RemoveFragment)],
        ['/a b/../c/', '///x'])

  def test_languages(self) -> None:
    """Each says what C++ says that it says."""
    for name, said in SAID.items():
      with self.subTest(name=name):
        one = QLocale(name)
        self.assertEqual(
            (one.script(), one.country(), one.nativeLanguageName(),
             one.nativeTerritoryName(), one.decimalPoint(),
             one.groupSeparator(), one.percent(), one.zeroDigit(),
             one.negativeSign(), one.positiveSign(), one.exponential(),
             one.firstDayOfWeek(), one.amText(), one.pmText(),
             one.textDirection() == Qt.LayoutDirection.RightToLeft), said)
        self.assertEqual(one.nativeCountryName(), one.nativeTerritoryName())
        self.assertEqual(one.collation(), one)

  def test_languages_and_lands(self) -> None:
    """A land by its letters, and the lands of a language."""
    self.assertEqual(QLocale.codeToTerritory('DK'), LANDS.Denmark)
    self.assertEqual(QLocale.codeToTerritory('dk'), LANDS.Denmark)
    self.assertEqual(QLocale.codeToTerritory('??').value, 0)
    self.assertEqual(
        [*QLocale.countriesForLanguage(QLocale.Language.Danish)],
        [LANDS.Denmark, LANDS.Greenland])

  def test_options_of_numbers(self) -> None:
    """What is set is what is had, and what is written by it."""
    one, option = QLocale('da_DK'), QLocale.NumberOption
    self.assertEqual(one.numberOptions(), option.DefaultNumberOptions)
    self.assertEqual(one.toString(1234567), '1.234.567')
    one.setNumberOptions(option.OmitGroupSeparator)
    self.assertEqual(one.numberOptions(), option.OmitGroupSeparator)
    self.assertEqual(one.toString(1234567), '1234567')

  def test_language_of_the_program(self) -> None:
    """The one that QLocale() is, until another is set."""
    before = QLocale()
    try:
      for name in ('da_DK', 'zh_TW'):
        QLocale.setDefault(QLocale(name))
        self.assertEqual(QLocale().name(), name)
    finally:
      QLocale.setDefault(before)
    self.assertEqual(QLocale(), before)
    self.assertEqual(QLocale.system(), QLocale.system())
    self.assertRegex(QLocale.system().name(), '^(C|[a-z]{2,3}_[A-Z0-9]+)$')

  def test_latin_replaced(self) -> None:
    """Pieces in Latin-1 by others."""
    one = QString('abab')
    self.assertEqual(
        one.replace(QLatin1String(b'b'), QLatin1String(b'cd')), 'acdacd')
