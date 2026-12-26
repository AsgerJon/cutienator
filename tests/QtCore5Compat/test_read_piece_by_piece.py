"""
TestReadPieceByPiece writes XML with QXmlStreamWriter and has it read by
QXmlSimpleReader, which tells a program's handler of each piece. By hand:
Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QXmlStreamReader
from cutienator.QtCore import QXmlStreamAttribute, QXmlStreamAttributes
from cutienator.QtCore import QXmlStreamWriter


def written(*calls: Any) -> str:
  """Gives what a writer makes of calls, each a name and what it takes."""
  data = QByteArray()
  one = QXmlStreamWriter(data)
  for name, *args in calls:
    getattr(one, name)(*args)
  return bytes(data).decode()


class TestReadPieceByPiece(BaseTest):
  """QXmlStreamWriter, QXmlSimpleReader and QXmlDefaultHandler."""

  def test_written(self) -> None:
    """Each piece, as XML has it."""
    begin, end = ('writeStartElement', 'a'), ('writeEndElement',)
    more = QXmlStreamAttributes()
    more.append(QXmlStreamAttribute('x', '1'))
    more.append(QXmlStreamAttribute('y', '2'))
    for call, wanted in (
        (('writeCharacters', 'b < c'), '<a>b &lt; c</a>'),
        (('writeAttribute', 'n', '"1"'), '<a n="&quot;1&quot;"/>'),
        (('writeAttribute', QXmlStreamAttribute('n', '1')), '<a n="1"/>'),
        (('writeAttributes', more), '<a x="1" y="2"/>'),
        (('writeCDATA', 'b < c'), '<a><![CDATA[b < c]]></a>'),
        (('writeComment', 'hay'), '<a><!--hay--></a>'),
        (('writeEmptyElement', 'b'), '<a><b/></a>'),
        (('writeTextElement', 'b', 'c'), '<a><b>c</b></a>'),
        (('writeEntityReference', 'amp'), '<a>&amp;</a>'),
        (('writeProcessingInstruction', 'run', 'it'), '<a><?run it?></a>'),
        (('writeNamespace', 'urn:x', 'x'), '<a xmlns:x="urn:x"/>'),
        (('writeDefaultNamespace', 'urn:x'), '<a xmlns="urn:x"/>')):
      with self.subTest(call=call[0]):
        self.assertEqual(written(begin, call, end), wanted)
    self.assertEqual(
        written(('writeStartDocument',)),
        '<?xml version="1.0" encoding="UTF-8"?>')
    self.assertEqual(
        written(('writeStartDocument', '1.1')),
        '<?xml version="1.1" encoding="UTF-8"?>')
    self.assertEqual(
        written(('writeStartDocument', '1.0', True)),
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
    self.assertEqual(written(('writeDTD', '<!DOCTYPE a>')), '<!DOCTYPE a>')

  def test_written_with_names(self) -> None:
    """Elements and attributes of a namespace."""
    text = written(
        ('writeNamespace', 'urn:x', 'x'),
        ('writeStartElement', 'urn:x', 'a'),
        ('writeAttribute', 'urn:x', 'n', '1'),
        ('writeEmptyElement', 'urn:x', 'b'),
        ('writeTextElement', 'urn:x', 'c', 'd'), ('writeEndElement',))
    reader, seen = QXmlStreamReader(text), []
    while not reader.atEnd():
      reader.readNext()
      if reader.isStartElement():
        seen.append((str(reader.name()), str(reader.namespaceUri()), [
            str(each.value()) for each in reader.attributes()]))
    self.assertFalse(reader.hasError(), reader.errorString())
    self.assertEqual(seen, [
        ('a', 'urn:x', ['1']), ('b', 'urn:x', []), ('c', 'urn:x', [])])

  def test_told(self) -> None:
    """A handler hears of each piece in turn."""
    if 'QtCore5Compat' not in Rituals.getInstalledParts():
      raise SkipTest('QtCore5Compat is not installed here')
    from cutienator.QtCore5Compat import QXmlDefaultHandler
    from cutienator.QtCore5Compat import QXmlInputSource, QXmlSimpleReader

    class Handler(QXmlDefaultHandler):
      """Notes the pieces."""

      def __init__(self) -> None:
        """None yet."""
        super().__init__()
        self.seen = []  # type: Any

      def startDocument(self) -> bool:
        """The begin."""
        self.seen.append('begin')
        return True

      def endDocument(self) -> bool:
        """The end."""
        self.seen.append('end')
        return True

      def startElement(self, space: str, name: str, whole: str,
                       attributes: Any) -> bool:
        """An element, and its attributes."""
        self.seen.append((whole, [
            (attributes.qName(at), attributes.value(at))
            for at in range(attributes.count())]))
        return True

      def endElement(self, space: str, name: str, whole: str) -> bool:
        """Its end."""
        self.seen.append('/' + whole)
        return True

      def characters(self, text: str) -> bool:
        """Words."""
        self.seen.append(text)
        return True

      def comment(self, text: str) -> bool:
        """A comment."""
        self.seen.append('!' + text)
        return True

      def processingInstruction(self, target: str, data: str) -> bool:
        """An instruction."""
        self.seen.append((target, data))
        return True

      def fatalError(self, exception: Any) -> bool:
        """What is wrong."""
        self.seen.append(exception.lineNumber())
        return False

    source, one = QXmlInputSource(), QXmlSimpleReader()
    source.setData(
        '<?xml version="1.0"?><a n="1"><!--c--><?run it?>hay</a>')
    handler = Handler()
    one.setContentHandler(handler)
    one.setLexicalHandler(handler)
    one.setErrorHandler(handler)
    self.assertIsNotNone(one.contentHandler())
    self.assertIsNotNone(one.lexicalHandler())
    self.assertIsNotNone(one.errorHandler())
    self.assertIsNone(one.declHandler())
    self.assertIsNone(one.DTDHandler())
    self.assertIsNone(one.entityResolver())
    self.assertTrue(one.parse(source))
    #  Qt tells of the first line as of an instruction.
    self.assertEqual(handler.seen, [
        'begin', ('xml', "version='1.0'"), ('a', [('n', '1')]), '!c',
        ('run', 'it'), 'hay', '/a', 'end'])
    del handler.seen[:]
    source = QXmlInputSource()
    source.setData('<a>\n<b></a>')
    self.assertFalse(one.parse(source))
    self.assertIn(2, handler.seen)
    spaces = 'http://xml.org/sax/features/namespaces'
    self.assertTrue(one.hasFeature(spaces))
    self.assertEqual(one.feature(spaces), (True, True))
    one.setFeature(spaces, False)
    self.assertEqual(one.feature(spaces), (False, True))
    self.assertFalse(one.hasFeature('none'))
    self.assertFalse(one.hasProperty('none'))
