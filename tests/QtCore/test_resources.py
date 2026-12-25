"""
TestResources reads resources and translations that this file makes itself,
byte by byte, as Qt's 'rcc' and 'lrelease' do. By hand: Charon leaves what
works on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
import zlib
from typing import Any, Dict, List, Tuple

from cutienator.QtCore import QByteArray, QCoreApplication, QFile, QFileInfo
from cutienator.QtCore import QIODevice, QLocale, QResource, QTranslator

from tests.in_folder import InFolder

LONG = b'abc ' * 200


def pack(files: Dict[str, bytes]) -> bytes:
  """Gives resources as 'rcc -binary' writes them, those over 100 bytes
  packed; 'files' has what each holds by its path, as 'words/a.txt'."""
  names, data, rows = b'', b'', []  # type: bytes, bytes, List[Any]

  def hashed(name: str) -> int:
    """The number Qt sorts the names of a folder by."""
    out = 0
    for letter in name:
      out = (out << 4) + ord(letter)
      out = (out ^ ((out & 0xf0000000) >> 23)) & 0x0fffffff
    return out

  tree = {}  # type: Dict[str, Any]
  for path, held in files.items():
    at = tree
    *folders, last = path.split('/')
    for folder in folders:
      at = at.setdefault(folder, {})
    at[last] = held
  waiting = [('', tree)]  # type: List[Tuple[str, Any]]
  while waiting:
    name, held = waiting.pop(0)
    place = 0
    if rows:
      place = len(names)
      names += struct.pack('>HI', len(name), hashed(name)) + (
          name.encode('utf-16-be'))
    if isinstance(held, dict):
      first = len(rows) + len(waiting) + 1
      waiting.extend(sorted(held.items(), key=lambda row: hashed(row[0])))
      rows.append(struct.pack('>IHIIQ', place, 2, len(held), first, 0))
      continue
    flags, much = 0, held
    if len(held) > 100:
      flags, much = 1, struct.pack('>I', len(held)) + zlib.compress(held)
    rows.append(struct.pack(
        '>IHHHIQ', place, flags, 0, 1, len(data), 1000000000000))
    data += struct.pack('>I', len(much)) + much
  head = 24
  return b'qres' + struct.pack(
      '>IIIII', 3, head, head + 22 * len(rows),
      head + 22 * len(rows) + len(data), 0) + b''.join(rows) + data + names


def release(language: str,
            words: Dict[Tuple[str, str, str], List[str]]) -> bytes:
  """Gives a translation as 'lrelease' writes it; 'words' has the texts, one
  for each number where there are several, by context, text and comment."""
  places, messages = [], b''
  for (context, text, comment), given in words.items():
    number = 0
    for letter in (text + comment).encode():
      number = (number << 4) + letter
      high = number & 0xf0000000
      number = (number ^ (high >> 24)) & ~high
    places.append((number or 1, len(messages)))
    for each in given:
      raw = each.encode('utf-16-be')
      messages += b'\x03' + struct.pack('>I', len(raw)) + raw
    for tag, part in ((8, comment), (6, text), (7, context)):
      messages += struct.pack('>BI', tag, len(part)) + part.encode()
    messages += b'\x01'
  hashes = b''.join(struct.pack('>II', *each) for each in sorted(places))
  out = bytes.fromhex('3cb86418caef9c95cd211cbf60a1bddd')
  for tag, part in ((0xa7, language.encode()), (0x42, hashes),
                    (0x69, messages)):
    out += struct.pack('>BI', tag, len(part)) + part
  return out


class TestResources(InFolder):
  """QResource and QTranslator."""

  def test_read(self) -> None:
    """A file, a packed one and a folder."""
    data = pack({'words/a.txt': b'abc', 'words/long.txt': LONG, 'b': b''})
    self.assertTrue(QResource.registerResource(data))
    self.addCleanup(QResource.unregisterResource, data)
    kind = QResource.Compression
    one = QResource(':/words/a.txt')
    self.assertTrue(one.isValid())
    self.assertTrue(one.isFile())
    self.assertFalse(one.isDir())
    self.assertEqual(one.fileName(), ':/words/a.txt')
    self.assertEqual(one.absoluteFilePath(), ':/words/a.txt')
    self.assertEqual(one.size(), 3)
    self.assertEqual(bytes(one.data()), b'abc')
    self.assertEqual(one.compressionAlgorithm(), kind.NoCompression)
    self.assertEqual(one.uncompressedSize(), 3)
    self.assertEqual(one.uncompressedData(), QByteArray(b'abc'))
    self.assertEqual(one.lastModified().toSecsSinceEpoch(), 1000000000)
    one.setFileName('/words/long.txt')
    self.assertEqual(one.absoluteFilePath(), ':/words/long.txt')
    self.assertEqual(one.compressionAlgorithm(), kind.ZlibCompression)
    self.assertLess(one.size(), len(LONG))
    self.assertEqual(one.uncompressedSize(), len(LONG))
    self.assertEqual(bytes(one.uncompressedData()), LONG)
    one.setFileName(':/words')
    self.assertTrue(one.isDir())
    self.assertEqual(sorted(one.children()), ['a.txt', 'long.txt'])
    self.assertFalse(QResource(':/none').isValid())
    file = QFile(':/words/long.txt')
    self.assertTrue(file.open(QIODevice.OpenModeFlag.ReadOnly))
    self.assertEqual(bytes(file.readAll()), LONG)
    self.assertTrue(QFileInfo(':/words').isDir())

  def test_of_a_file(self) -> None:
    """Registered below another root, and taken away again."""
    self.write('words.rcc', pack({'a.txt': b'abc'}))
    self.assertTrue(QResource.registerResource('words.rcc', '/below'))
    self.assertEqual(bytes(QResource(':/below/a.txt').data()), b'abc')
    self.assertTrue(QResource.unregisterResource('words.rcc', '/below'))
    self.assertFalse(QResource(':/below/a.txt').isValid())
    self.assertFalse(QResource.registerResource('none.rcc'))
    self.assertFalse(QResource.unregisterResource('words.rcc'))

  def test_language(self) -> None:
    """The one a resource is looked up for."""
    one = QResource('a', QLocale(QLocale.Language.Danish))
    self.assertEqual(one.locale().language(), QLocale.Language.Danish)
    one.setLocale(QLocale(QLocale.Language.German))
    self.assertEqual(one.locale().language(), QLocale.Language.German)

  def test_translated(self) -> None:
    """By the context, the text and the comment."""
    data = release('da', {
        ('Window', 'Open', ''): ['\u00c5bn'],
        ('Window', 'Open', 'a door'): ['Luk op'],
        ('Other', 'Close', ''): ['Luk']})
    one = QTranslator()
    self.assertTrue(one.isEmpty())
    self.write('app_da.qm', data)
    self.assertTrue(one.load('app_da'))
    self.assertFalse(one.isEmpty())
    self.assertEqual(one.language(), 'da')
    self.assertTrue(one.filePath().endswith('app_da.qm'))
    self.assertEqual(one.translate('Window', 'Open'), '\u00c5bn')
    self.assertEqual(one.translate('Window', 'Open', 'a door'), 'Luk op')
    self.assertEqual(one.translate('Other', 'Close'), 'Luk')
    self.assertFalse(one.translate('Window', 'Close'))
    app = QCoreApplication.instance() or QCoreApplication([])
    self.assertIsNotNone(app)
    self.assertTrue(QCoreApplication.installTranslator(one))
    try:
      self.assertEqual(
          QCoreApplication.translate('Window', 'Open'), '\u00c5bn')
      self.assertEqual(
          QCoreApplication.translate('Window', 'Never'), 'Never')
    finally:
      self.assertTrue(QCoreApplication.removeTranslator(one))
    self.assertEqual(QCoreApplication.translate('Window', 'Open'), 'Open')

  def test_found_by_language(self) -> None:
    """A name with the language behind it, in a folder; and from memory."""
    data = release('de', {('Window', 'Open', ''): ['\u00d6ffnen']})
    self.write('sub/app_de.qm', data)
    german = QLocale(QLocale.Language.German, QLocale.Country.Germany)
    one = QTranslator()
    self.assertTrue(one.load(german, 'app', '_', 'sub'))
    self.assertEqual(one.translate('Window', 'Open'), '\u00d6ffnen')
    self.assertFalse(one.load(
        QLocale(QLocale.Language.Danish), 'app', '_', 'sub'))
    self.assertTrue(one.isEmpty())
    self.assertFalse(one.load('app_de'))
    self.assertTrue(one.load(data, len(data)))
    self.assertEqual(one.language(), 'de')
    self.assertEqual(one.filePath(), '')
