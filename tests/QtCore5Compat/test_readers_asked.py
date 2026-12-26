"""
TestReadersAsked asks a reader of XML and its handlers what is asked of one
Qt made: through C++, by the class that only names the function, and on
Qt's own reader and handler. By hand: Charon has no object of a class that
is all abstract, and no handler to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts
from tests.charon_test import CharonTest
from tests.noted_test import plain

if 'QtCore5Compat' not in Rituals.getInstalledParts():
  raise SkipTest('QtCore5Compat is not installed here')

from cutienator.QtCore5Compat import QXmlAttributes, QXmlContentHandler
from cutienator.QtCore5Compat import QXmlDeclHandler, QXmlDefaultHandler
from cutienator.QtCore5Compat import QXmlDTDHandler, QXmlEntityResolver
from cutienator.QtCore5Compat import QXmlErrorHandler, QXmlInputSource
from cutienator.QtCore5Compat import QXmlLexicalHandler, QXmlLocator
from cutienator.QtCore5Compat import QXmlParseException, QXmlReader
from cutienator.QtCore5Compat import QXmlSimpleReader

SPACES = 'http://xml.org/sax/features/namespaces'
PREFIXES = 'http://xml.org/sax/features/namespace-prefixes'
#  What a reader has of each handler: the word in 'setXHandler', and the
#  name of the function that gives it.
PLACES = (
    ('EntityResolver', 'entityResolver'), ('DTDHandler', 'DTDHandler'),
    ('ContentHandler', 'contentHandler'), ('ErrorHandler', 'errorHandler'),
    ('LexicalHandler', 'lexicalHandler'), ('DeclHandler', 'declHandler'))


def seen(one: Any) -> Any:
  """Gives what is compared of a thing that is handed over."""
  if isinstance(one, QXmlAttributes):
    return [(one.qName(at), one.uri(at), one.localName(at), one.value(at))
            for at in range(one.count())]
  if isinstance(one, QXmlParseException):
    return (one.message(), one.columnNumber(), one.lineNumber(),
            one.publicId(), one.systemId())
  if isinstance(one, QXmlInputSource):
    return one.data()
  if isinstance(one, QXmlLocator):
    return one.lineNumber(), one.columnNumber()
  if isinstance(one, tuple):
    return tuple(seen(each) for each in one)
  return plain(one)


class Place(QXmlLocator):
  """Says that it reads in line 7, at 9."""

  def lineNumber(self) -> int:
    """Which line."""
    return 7

  def columnNumber(self) -> int:
    """Where in it."""
    return 9


class Hearing(QXmlDefaultHandler):
  """Notes what comes of a text, and goes on."""

  def __init__(self) -> None:
    """Nothing came yet."""
    super().__init__()
    self.heard = []  # type: List[Any]

  def startElement(self, space: str, name: str, whole: str,
                   attributes: QXmlAttributes) -> bool:
    """Notes it."""
    self.heard.append(('start', name, attributes.count()))
    return True

  def characters(self, text: str) -> bool:
    """Notes them."""
    self.heard.append(text)
    return True

  def comment(self, text: str) -> bool:
    """Notes it."""
    self.heard.append(('comment', text))
    return True

  def internalEntityDecl(self, name: str, value: str) -> bool:
    """Notes it."""
    self.heard.append(('entity', name, value))
    return True

  def notationDecl(self, name: str, public: str, system: str) -> bool:
    """Notes it."""
    self.heard.append(('notation', name, public, system))
    return True

  def fatalError(self, wrong: QXmlParseException) -> bool:
    """Notes the line."""
    self.heard.append(('wrong', wrong.lineNumber()))
    return False


class TestReadersAsked(AskedThroughQt, CharonTest):
  """QXmlReader, QXmlSimpleReader and what they tell."""

  @staticmethod
  def source(text: str) -> QXmlInputSource:
    """Gives a text to read."""
    one = QXmlInputSource()
    one.setData(text)
    return one

  def test_handlers(self) -> None:
    """Each function of a handler hands Qt what it is handed, and gives
    what the program answers, a yes and a no."""
    many = QXmlAttributes()
    many.append('x:k', 'urn:x', 'k', 'v')
    many.append('l', '', 'l', 'w')
    wrong = QXmlParseException('no end', 3, 5, 'pub', 'sys')
    for base, name, args in (
        (QXmlContentHandler, 'startDocument', ()),
        (QXmlContentHandler, 'endDocument', ()),
        (QXmlContentHandler, 'startPrefixMapping', ('x', 'urn:x')),
        (QXmlContentHandler, 'endPrefixMapping', ('x',)),
        (QXmlContentHandler, 'startElement', ('urn:x', 'b', 'x:b', many)),
        (QXmlContentHandler, 'endElement', ('urn:x', 'b', 'x:b')),
        (QXmlContentHandler, 'characters', ('needle',)),
        (QXmlContentHandler, 'ignorableWhitespace', (' \n',)),
        (QXmlContentHandler, 'processingInstruction', ('run', 'it')),
        (QXmlContentHandler, 'skippedEntity', ('far',)),
        (QXmlLexicalHandler, 'startDTD', ('a', 'pub', 'sys')),
        (QXmlLexicalHandler, 'endDTD', ()),
        (QXmlLexicalHandler, 'startEntity', ('hay',)),
        (QXmlLexicalHandler, 'endEntity', ('straw',)),
        (QXmlLexicalHandler, 'startCDATA', ()),
        (QXmlLexicalHandler, 'endCDATA', ()),
        (QXmlLexicalHandler, 'comment', ('note',)),
        (QXmlDeclHandler, 'attributeDecl', ('a', 'n', 'CDATA', '', 'one')),
        (QXmlDeclHandler, 'internalEntityDecl', ('hay', 'straw')),
        (QXmlDeclHandler, 'externalEntityDecl', ('far', 'pub', 'sys')),
        (QXmlDTDHandler, 'notationDecl', ('gif', 'pub', 'sys')),
        (QXmlDTDHandler, 'unparsedEntityDecl', ('pic', 'p', 's', 'gif')),
        (QXmlErrorHandler, 'warning', (wrong,)),
        (QXmlErrorHandler, 'error', (wrong,)),
        (QXmlErrorHandler, 'fatalError', (wrong,))):
      self.assertAsked(
          base, (name, args, True), (name, args, False), look=seen)

  def test_words_and_place(self) -> None:
    """Why it stops, and where it is."""
    for base in (QXmlContentHandler, QXmlLexicalHandler, QXmlDeclHandler,
                 QXmlDTDHandler, QXmlErrorHandler, QXmlEntityResolver):
      self.assertAsked(base, ('errorString', (), 'by ' + base.__name__))
    self.assertAsked(QXmlContentHandler,
                     ('setDocumentLocator', (Place(),), None), look=seen)
    self.assertAsked(
        QXmlLocator, ('lineNumber', (), 12), ('columnNumber', (), 34))

  def test_reader_of_a_program(self) -> None:
    """All that a reader has, written by a program and asked through Qt."""
    own = {name: base() for name, base in (
        ('entityResolver', QXmlDefaultHandler),
        ('DTDHandler', QXmlDefaultHandler),
        ('contentHandler', QXmlDefaultHandler),
        ('errorHandler', QXmlDefaultHandler),
        ('lexicalHandler', QXmlDefaultHandler),
        ('declHandler', QXmlDefaultHandler))}
    self.assertAsked(
        QXmlReader,
        ('feature', ('one',), (True, False)),
        ('feature', ('two',), (False, True)),
        ('setFeature', ('one', True), None),
        ('setFeature', ('two', False), None),
        ('hasFeature', ('one',), True), ('hasFeature', ('two',), False),
        ('property', ('one',), (0x1230, True)),
        ('property', ('two',), (None, False)),
        ('setProperty', ('one', 0x4560), None),
        ('setProperty', ('two', None), None),
        ('hasProperty', ('one',), True), ('hasProperty', ('two',), False),
        ('parse', (self.source('<a/>'),), True),
        ('parse', (self.source('<b/>'),), False), ('parse', (None,), True),
        look=seen)
    for word, name in PLACES:
      #  The same object is handed over and comes back, not one like it.
      self.assertAsked(
          QXmlReader, ('set' + word, (own[name],), None),
          ('set' + word, (None,), None), (name, (), own[name]),
          (name, (), None), look=lambda each: each)

  def test_reader_of_qt(self) -> None:
    """The same by the name of the abstract class, on the reader Qt has:
    what one sets, the other sees."""
    one, own = QXmlSimpleReader(), Hearing()
    self.takeForQts(one)
    self.assertEqual(QXmlReader.feature(one, SPACES), (True, True))
    self.assertEqual(QXmlReader.feature(one, PREFIXES), (False, True))
    QXmlReader.setFeature(one, SPACES, False)
    QXmlReader.setFeature(one, PREFIXES, True)
    self.assertEqual(one.feature(SPACES), (False, True))
    self.assertEqual(one.feature(PREFIXES), (True, True))
    self.assertEqual(QXmlReader.feature(one, 'hay'), (False, False))
    self.assertTrue(QXmlReader.hasFeature(one, SPACES))
    self.assertFalse(QXmlReader.hasFeature(one, 'hay'))
    #  It has no property at all.
    QXmlReader.setProperty(one, 'hay', 0x1230)
    self.assertEqual(QXmlReader.property(one, 'hay'), (None, False))
    self.assertFalse(QXmlReader.hasProperty(one, 'hay'))
    for word, name in PLACES:
      with self.subTest(name=name):
        self.assertIsNone(getattr(QXmlReader, name)(one))
        getattr(QXmlReader, 'set' + word)(one, own)
        self.assertIs(getattr(one, name)(), own)
        self.assertIs(getattr(QXmlReader, name)(one), own)
    self.assertTrue(QXmlReader.parse(one, self.source('<a>hay</a>')))
    self.assertEqual(own.heard, [('start', '', 0), 'hay'])

  def test_simple_reader(self) -> None:
    """Qt's own reader has each handler hear its part, and forgets it."""
    one, own = QXmlSimpleReader(), Hearing()
    self.takeForQts(one)
    text = self.source('<!DOCTYPE a [<!ENTITY hay "straw">\n'
                       '<!NOTATION gif PUBLIC "viewer">]>\n'
                       '<a k="v"><!--note-->&hay;</a>')
    parts = {'ContentHandler': [('start', 'a', 1), 'straw'],
             'LexicalHandler': [('comment', 'note')],
             'DeclHandler': [('entity', 'hay', 'straw')],
             'DTDHandler': [('notation', 'gif', 'viewer', '')]}
    for word, wanted in parts.items():
      with self.subTest(word=word):
        del own.heard[:]
        getattr(one, 'set' + word)(own)
        self.assertTrue(one.parse(text, False))
        self.assertEqual(own.heard, wanted)
        #  A source is read once: from its beginning only when told so.
        self.assertFalse(one.parse(text, False))
        text.reset()
        getattr(one, 'set' + word)(None)
        self.assertTrue(one.parse(text, False))
        self.assertEqual(own.heard, wanted)
        text.reset()
    one.setErrorHandler(own)
    del own.heard[:]
    self.assertFalse(one.parse(self.source('<a>\n\n</b>'), False))
    self.assertEqual(own.heard, [('wrong', 3)])
    one.setEntityResolver(own)
    self.assertIs(one.entityResolver(), own)
    #  It has no property, but one a program built on it may.
    one.setProperty('hay', bytearray(8))
    self.assertEqual(one.property('hay'), (None, False))
    self.assertAsked(
        QXmlSimpleReader, ('property', ('hay',), (0x1230, True)),
        ('property', ('pin',), (None, False)),
        ('setProperty', ('hay', 0x4560), None))

  def test_piece_by_piece(self) -> None:
    """Told that more may come, it stops where the text does and goes on
    there; told that all is there, it finds that the end is missing."""
    one, own, text = QXmlSimpleReader(), Hearing(), self.source('<a>one')
    self.takeForQts(one)
    one.setContentHandler(own)
    one.setErrorHandler(own)
    self.assertTrue(one.parse(text, True))
    self.assertEqual(own.heard, [('start', 'a', 0)])
    text.setData(' two</a>')
    self.assertTrue(one.parseContinue())
    self.assertEqual(own.heard, [('start', 'a', 0), 'one two'])
    del own.heard[:]
    self.assertFalse(one.parse(self.source('<a>one'), False))
    self.assertEqual(own.heard[0], ('start', 'a', 0))
    self.assertEqual(own.heard[-1], ('wrong', 1))

  def test_default_handler(self) -> None:
    """Qt's own handler, asked by its name, says yes to all it has no use
    for, and has one word for whatever goes wrong."""
    one, many = QXmlDefaultHandler(), QXmlAttributes()
    self.takeForQts(one)
    self.assertIsNone(one.setDocumentLocator(Place()))
    many.append('l', '', 'l', 'w')
    for name, args in (
        ('startPrefixMapping', ('x', 'urn:x')),
        ('startElement', ('urn:x', 'b', 'x:b', many)),
        ('startDTD', ('a', 'pub', 'sys')), ('startEntity', ('hay',))):
      with self.subTest(name=name):
        self.assertIs(getattr(one, name)(*args), True)
      #  Where a program wrote it, it is the program that is asked.
      self.assertAsked(QXmlDefaultHandler, (name, args, True),
                       (name, args, False), look=seen)
    self.assertAsked(QXmlDefaultHandler,
                     ('setDocumentLocator', (Place(),), None), look=seen)
    self.assertEqual(one.errorString(), 'error triggered by consumer')

  def test_abstract(self) -> None:
    """A program makes no object of a class that is all abstract, and one
    that writes it has nothing of Qt's to hand a call on to."""
    for base, name, args in (
        (QXmlReader, 'hasFeature', ('hay',)),
        (QXmlLocator, 'lineNumber', ()),
        (QXmlContentHandler, 'startDocument', ())):
      with self.subTest(base=base.__name__):
        with self.assertRaises(Exception) as caught:
          base()
        self.assertEqual(
            type(caught.exception).__name__, 'MissingImplementation')
    with self.assertRaises(NotImplementedError):
      QXmlLocator.lineNumber(Place())
    with asQts(Place()) as place:
      self.assertEqual(QXmlLocator.lineNumber(place), 7)
      self.assertEqual(QXmlLocator.columnNumber(place), 9)
