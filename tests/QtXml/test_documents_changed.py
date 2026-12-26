"""
TestDocumentsChanged reads a document in the old ways that give the error by
itself, takes parts of it out, and writes it. By hand: Charon has no text to
be filled, and takes what is removed for files.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from cutienator.QtCore import QByteArray, QString, QTextStream
from cutienator.QtCore import QStringConverter, QXmlStreamReader
from cutienator.QtXml import QDomDocument, QDomImplementation, QDomNode

from worktoy.work_test import BaseTest

GOOD = '<a x="1" y="2"><b/></a>'
BAD = '<a>\n<b></a>'
SPACE = '<a xmlns:s="urn:s" s:x="1" y="2"/>'


class TestDocumentsChanged(BaseTest):
  """QDomDocument, QDomElement, QDomNamedNodeMap and QDomNode."""

  def test_read_in_the_old_ways(self) -> None:
    """Whether it went well, the words of the error, and its place."""
    for make in (str, lambda text: QByteArray(text.encode()),
                 lambda text: QXmlStreamReader(text)):
      with self.subTest(make=make):
        one, words = QDomDocument(), QString()
        args = (False,) if isinstance(make(GOOD), QXmlStreamReader) else ()
        self.assertEqual(
            one.setContent(make(GOOD), *args, words), (True, 0, 0))
        self.assertEqual(str(words), '')
        self.assertEqual(one.documentElement().tagName(), 'a')
        isGood, line, column = one.setContent(make(BAD), *args, words)
        self.assertEqual((isGood, line), (False, 2))
        self.assertGreater(column, 0)
        self.assertNotEqual(str(words), '')

  def test_read_from_a_reader(self) -> None:
    """With the names taken apart, or not."""
    options = QDomDocument.ParseOption
    one, reader = QDomDocument(), QXmlStreamReader(SPACE)
    found = one.setContent(reader, options.UseNamespaceProcessing)
    self.assertTrue(found)
    self.assertEqual(found.errorLine, 0)
    held = one.documentElement().attributes()
    #  What stands for the space is no attribute then.
    self.assertEqual(held.count(), 2)
    self.assertEqual(held.namedItemNS('urn:s', 'x').nodeValue(), '1')
    self.assertTrue(held.namedItem('s:x').isNull())
    one, reader = QDomDocument(), QXmlStreamReader(SPACE)
    reader.setNamespaceProcessing(False)
    self.assertTrue(one.setContent(reader, options.Default))
    held = one.documentElement().attributes()
    self.assertEqual(held.count(), 3)
    self.assertEqual(held.namedItem('s:x').nodeValue(), '1')
    self.assertEqual(held.namedItem('xmlns:s').nodeValue(), 'urn:s')
    self.assertTrue(held.namedItemNS('urn:s', 'x').isNull())
    self.assertFalse(one.setContent(QXmlStreamReader(BAD), options.Default))

  def test_result(self) -> None:
    """What reading gives, and a copy of it."""
    kind = QDomDocument.ParseResult
    self.assertTrue(kind())
    self.assertEqual((kind().errorLine, kind().errorColumn), (0, 0))
    found = QDomDocument().setContent(BAD)
    self.assertFalse(found)
    copy = kind(found)
    self.assertFalse(copy)
    self.assertEqual(
        (copy.errorLine, copy.errorColumn, copy.errorMessage),
        (found.errorLine, found.errorColumn, found.errorMessage))
    self.assertEqual(copy.errorLine, 2)

  def test_taken_out(self) -> None:
    """An attribute goes by its name, or by that of its space."""
    one = QDomDocument()
    self.assertTrue(one.setContent(GOOD))
    root = one.documentElement()
    root.removeAttribute('x')
    root.removeAttribute('none')
    self.assertFalse(root.hasAttribute('x'))
    self.assertEqual(root.attribute('y'), '2')
    gone = root.attributes().removeNamedItem('y')
    self.assertEqual((gone.nodeName(), gone.nodeValue()), ('y', '2'))
    self.assertFalse(root.hasAttribute('y'))
    self.assertTrue(root.attributes().removeNamedItem('y').isNull())
    use = QDomDocument.ParseOption.UseNamespaceProcessing
    for isMap in (False, True):
      with self.subTest(isMap=isMap):
        self.assertTrue(one.setContent(SPACE, use))
        root = one.documentElement()
        self.assertEqual(root.attributeNS('urn:s', 'x'), '1')
        if isMap:
          gone = root.attributes().removeNamedItemNS('urn:s', 'x')
          self.assertEqual(gone.nodeValue(), '1')
          self.assertTrue(root.attributes().removeNamedItemNS(
              'urn:s', 'x').isNull())
        else:
          root.removeAttributeNS('urn:s', 'x')
        self.assertFalse(root.hasAttributeNS('urn:s', 'x'))
        self.assertEqual(root.attribute('y'), '2')

  def test_written(self) -> None:
    """Into a text, each step further in."""
    one, policy = QDomDocument(), QDomNode.EncodingPolicy
    self.assertTrue(one.setContent('<a><b>\u00e6</b><c/></a>'))
    for indent, wanted in (
        (3, '<a>\n   <b>\u00e6</b>\n   <c/>\n</a>\n'),
        (-1, '<a><b>\u00e6</b><c/></a>')):
      text = QString()
      stream = QTextStream(text)
      one.save(stream, indent)
      stream.flush()
      self.assertEqual(str(text), wanted)
    #  The first line of a document says how the bytes are to be read. Told
    #  so, it writes them as the stream has it.
    one = QDomDocument()
    self.assertTrue(one.setContent(
        '<?xml version="1.0" encoding="ISO-8859-1"?><a>\u00e6</a>'))
    for each, wanted in (
        (policy.EncodingFromDocument, b'\xe6'),
        (policy.EncodingFromTextStream, b'\xc3\xa6')):
      data = QByteArray()
      stream = QTextStream(data)
      stream.setEncoding(QStringConverter.Encoding.Utf8)
      one.save(stream, 1, each)
      stream.flush()
      self.assertIn(b'<a>' + wanted + b'</a>', bytes(data))

  def test_names_that_are_none(self) -> None:
    """What a document does with a name that XML does not allow."""
    kinds = QDomImplementation.InvalidDataPolicy
    before = QDomImplementation.invalidDataPolicy()
    self.addCleanup(QDomImplementation.setInvalidDataPolicy, before)
    for policy, wanted in ((kinds.AcceptInvalidChars, 'a b'),
                           (kinds.DropInvalidChars, 'ab'),
                           (kinds.ReturnNullNode, None)):
      with self.subTest(policy=policy):
        QDomImplementation.setInvalidDataPolicy(policy)
        self.assertEqual(QDomImplementation.invalidDataPolicy(), policy)
        one = QDomDocument().createElement('a b')
        self.assertIs(one.isNull(), wanted is None)
        if wanted is not None:
          self.assertEqual(one.tagName(), wanted)
