"""
TestHandlersOfAProgram has a program write each of the handlers that hear
what a reader of XML finds. By hand: Charon makes no
class of a program, and all of these are nothing without one.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable, List, Tuple
from unittest import SkipTest

from cutienator.QtCore import QBuffer
from cutienator.occult import Rituals

from tests.noted_test import NotedTest

if 'QtCore5Compat' not in Rituals.getInstalledParts():
  raise SkipTest('QtCore5Compat is not installed here')

from cutienator.QtCore5Compat import QXmlAttributes, QXmlContentHandler
from cutienator.QtCore5Compat import QXmlDeclHandler, QXmlDefaultHandler
from cutienator.QtCore5Compat import QXmlDTDHandler, QXmlEntityResolver
from cutienator.QtCore5Compat import QXmlErrorHandler, QXmlInputSource
from cutienator.QtCore5Compat import QXmlLexicalHandler, QXmlLocator
from cutienator.QtCore5Compat import QXmlNamespaceSupport
from cutienator.QtCore5Compat import QXmlParseException, QXmlSimpleReader

WHOLE = """<?run it?>
<!DOCTYPE a PUBLIC "pub" "sys" [
<!ENTITY hay "straw">
<!ENTITY far PUBLIC "from" "far.xml">
<!NOTATION gif PUBLIC "viewer">
<!ENTITY pic SYSTEM "pic.gif" NDATA gif>
<!ATTLIST a n CDATA "one">
]>
<a xmlns:x="urn:x" x:k="v"><!--note--><![CDATA[<raw>]]>&hay;<x:b/>&far;</a>
"""
QT = 'http://qt-project.org/xml/features/'

#  Each handler, with its functions.
HANDLERS = {
    QXmlContentHandler: (
        'startDocument', 'endDocument', 'startPrefixMapping',
        'endPrefixMapping', 'startElement', 'endElement', 'characters',
        'ignorableWhitespace', 'processingInstruction', 'skippedEntity'),
    QXmlLexicalHandler: (
        'startDTD', 'endDTD', 'startEntity', 'endEntity', 'startCDATA',
        'endCDATA', 'comment'),
    QXmlDeclHandler: (
        'attributeDecl', 'internalEntityDecl', 'externalEntityDecl'),
    QXmlDTDHandler: ('notationDecl', 'unparsedEntityDecl'),
    QXmlErrorHandler: ('warning', 'error', 'fatalError')}


def told(one: Any) -> Any:
  """Gives what is kept of what a handler hears."""
  if isinstance(one, QXmlAttributes):
    return [(one.qName(at), one.localName(at), one.uri(at), one.value(at))
            for at in range(one.count())]
  if isinstance(one, QXmlParseException):
    return one.lineNumber(), one.message()
  return one


def handler(base: type, heard: List[Any], *stops: str) -> Any:
  """
  Gives an object of a class of a program that writes all of a handler.

  Parameters
  ----------

  base : type
    The handler.

  heard : List[Any]
    Where it notes what it hears.

  *stops : str
    The functions that say that it is not to go on.
  """

  def write(name: str) -> Callable:
    """Gives the function for a name."""

    def own(self, *args: Any) -> bool:
      """Notes what came."""
      heard.append((name,) + tuple(told(each) for each in args))
      return name not in stops

    own.__name__ = name
    return own

  def setDocumentLocator(self, locator: QXmlLocator) -> None:
    """Keeps who knows the place."""
    self.locator = locator

  space = {name: write(name) for name in HANDLERS[base]}
  space.update({
      '__module__': __name__, '__qualname__': 'Own',
      'errorString': lambda self: 'stopped by ' + base.__name__})
  if base is QXmlContentHandler:
    space['setDocumentLocator'] = setDocumentLocator
  return type(base)('Own', (base,), space)()


class Finder(QXmlEntityResolver):
  """Finds what lies elsewhere."""

  def __init__(self, text: str = '') -> None:
    """Has the text of it, if any."""
    super().__init__()
    self.text, self.asked = text, []  # type: Any

  def resolveEntity(self, public: str, system: str) -> Tuple[bool, Any]:
    """Gives the text, or says that it has none."""
    self.asked.append((public, system))
    if self.text == 'stop':
      return False, None
    if not self.text:
      return True, None
    #  Qt reads until nothing more comes, which only a device tells.
    self.file = QBuffer()
    self.file.setData(self.text.encode())
    return True, QXmlInputSource(self.file)

  def errorString(self) -> str:
    """Why it stops."""
    return 'not to be found'


class TestHandlersOfAProgram(NotedTest):
  """QXmlSimpleReader and its handlers."""

  def read(self, text: str, reader: QXmlSimpleReader) -> bool:
    """Has a reader go through a text."""
    source = QXmlInputSource()
    source.setData(text)
    return reader.parse(source)

  def heard_by_all(self, *features: str) -> List[Any]:
    """Gives what five handlers of a program hear of a text."""
    heard, reader = [], QXmlSimpleReader()  # type: List[Any], Any
    for name in features:
      reader.setFeature(name, True)
    held = [handler(base, heard) for base in HANDLERS]
    for set_, one in zip((
        reader.setContentHandler, reader.setLexicalHandler,
        reader.setDeclHandler, reader.setDTDHandler,
        reader.setErrorHandler), held):
      set_(one)
    self.assertTrue(self.read(WHOLE, reader))
    return heard

  def test_all_is_heard(self) -> None:
    """Each piece of a text comes to its handler, in the order of it. Of
    an attribute Qt gives no more than the two names."""
    self.assertEqual(self.heard_by_all(), [
        ('startDocument',), ('processingInstruction', 'run', 'it'),
        ('startDTD', 'a', 'pub', 'sys'),
        ('internalEntityDecl', 'hay', 'straw'),
        ('externalEntityDecl', 'far', 'from', 'far.xml'),
        ('notationDecl', 'gif', 'viewer', ''),
        ('unparsedEntityDecl', 'pic', '', 'pic.gif', 'gif'),
        ('attributeDecl', 'a', 'n', '', '', ''), ('endDTD',),
        ('startPrefixMapping', 'x', 'urn:x'),
        ('startElement', '', 'a', 'a', [('x:k', 'k', 'urn:x', 'v')]),
        ('comment', 'note'), ('startCDATA',), ('characters', '<raw>'),
        ('endCDATA',), ('characters', 'straw'),
        ('startElement', 'urn:x', 'b', 'x:b', []),
        ('endElement', 'urn:x', 'b', 'x:b'), ('skippedEntity', 'far'),
        ('endElement', '', 'a', 'a'), ('endPrefixMapping', 'x'),
        ('endDocument',)])

  def test_entities_are_heard(self) -> None:
    """Where one begins and ends is told only to who asks for it."""
    heard = self.heard_by_all(QT + 'report-start-end-entity')
    at = heard.index(('startEntity', 'hay'))
    self.assertEqual(heard[at:at + 3], [
        ('startEntity', 'hay'), ('characters', 'straw'),
        ('endEntity', 'hay')])

  def test_stopped(self) -> None:
    """A handler that says no ends it, with the words it has for it. For a
    no to 'unparsedEntityDecl' Qt asks another handler for the words, and
    ended the program where there is none (the ledger's P376)."""
    for base, name in (
        (QXmlContentHandler, 'startDocument'),
        (QXmlContentHandler, 'processingInstruction'),
        (QXmlContentHandler, 'startPrefixMapping'),
        (QXmlContentHandler, 'startElement'),
        (QXmlContentHandler, 'characters'),
        (QXmlContentHandler, 'skippedEntity'),
        (QXmlContentHandler, 'endElement'),
        (QXmlContentHandler, 'endPrefixMapping'),
        (QXmlContentHandler, 'endDocument'),
        (QXmlLexicalHandler, 'startDTD'), (QXmlLexicalHandler, 'comment'),
        (QXmlLexicalHandler, 'endDTD'), (QXmlLexicalHandler, 'startCDATA'),
        (QXmlLexicalHandler, 'endCDATA'),
        (QXmlDeclHandler, 'internalEntityDecl'),
        (QXmlDeclHandler, 'externalEntityDecl'),
        (QXmlDeclHandler, 'attributeDecl'),
        (QXmlDTDHandler, 'notationDecl'),
        (QXmlDTDHandler, 'unparsedEntityDecl')):
      with self.subTest(name=name):
        heard, wrong, reader = [], [], QXmlSimpleReader()  # type: Any
        one = handler(base, heard, name)
        watch = handler(QXmlErrorHandler, wrong)
        getattr(reader, 'set' + base.__name__[4:])(one)
        reader.setErrorHandler(watch)
        self.assertFalse(self.read(WHOLE, reader))
        self.assertEqual(heard[-1][0], name)
        self.assertEqual([each[0] for each in wrong], ['fatalError'])
        self.assertEqual(wrong[0][1][1], 'stopped by ' + base.__name__)
        if base is not QXmlDeclHandler:
          self.assertIsNone(reader.declHandler())

  def test_place(self) -> None:
    """While it reads, a handler can ask where that is."""
    places, reader = [], QXmlSimpleReader()

    class Own(QXmlDefaultHandler):
      """Notes where each element begins."""

      def setDocumentLocator(self, locator: QXmlLocator) -> None:
        """Keeps it, for as long as it is read."""
        super().setDocumentLocator(locator)
        self.locator = locator

      def startElement(self, space: str, name: str, whole: str,
                       attributes: QXmlAttributes) -> bool:
        """Notes the place."""
        places.append((name, self.locator.lineNumber(),
                       self.locator.columnNumber()))
        return super().startElement(space, name, whole, attributes)

    own = Own()
    reader.setContentHandler(own)
    self.assertTrue(self.read('<a>\n\n   <b/>\n<c/></a>', reader))
    #  It has read as far as the end of the name, and one further.
    self.assertEqual(places, [('a', 1, 3), ('b', 3, 6), ('c', 4, 3)])

  def test_found_elsewhere(self) -> None:
    """What lies elsewhere a program finds, or not."""
    for text, wanted in (('', ('skippedEntity', 'far')),
                         ('needle', ('characters', 'needle'))):
      with self.subTest(text=text):
        heard, reader, finder = [], QXmlSimpleReader(), Finder(text)
        held = handler(QXmlContentHandler, heard)
        reader.setContentHandler(held)
        reader.setEntityResolver(finder)
        self.assertIs(reader.entityResolver(), finder)
        self.assertTrue(self.read(WHOLE, reader))
        self.assertEqual(finder.asked, [('from', 'far.xml')])
        self.assertIn(wanted, heard)
    reader, finder, wrong = QXmlSimpleReader(), Finder('stop'), []
    watch = handler(QXmlErrorHandler, wrong)
    reader.setEntityResolver(finder)
    reader.setErrorHandler(watch)
    self.assertFalse(self.read(WHOLE, reader))
    self.assertEqual(wrong[0][1][1], 'not to be found')

  def test_wrong_text(self) -> None:
    """The first error ends it, and says in which line it is."""
    wrong, reader = [], QXmlSimpleReader()
    watch = handler(QXmlErrorHandler, wrong)
    reader.setErrorHandler(watch)
    self.assertFalse(self.read('<a>\n<b></a>', reader))
    self.assertEqual(len(wrong), 1)
    self.assertEqual((wrong[0][0], wrong[0][1][0]), ('fatalError', 2))
    self.assertNotEqual(wrong[0][1][1], '')

  def test_handed_on(self) -> None:
    """What Qt's own handler and reader do with what is handed on: go on."""
    kind = self.noting(
        QXmlDefaultHandler, 'setDocumentLocator', 'startPrefixMapping',
        'startElement', 'startDTD', 'startEntity')
    one, reader = kind(), self.noting(
        QXmlSimpleReader, 'property', 'setProperty', 'setEntityResolver',
        'setDTDHandler', 'setDeclHandler')()
    reader.setFeature(QT + 'report-start-end-entity', True)
    for name in ('Content', 'Lexical', 'Decl', 'DTD', 'Error'):
      getattr(reader, 'set%sHandler' % name)(one)
    reader.setEntityResolver(one)
    for name in ('contentHandler', 'lexicalHandler', 'declHandler',
                 'DTDHandler', 'errorHandler', 'entityResolver'):
      self.assertIs(getattr(reader, name)(), one, name)
    self.assertTrue(self.read(WHOLE, reader))
    self.assertNoted(one, 'startPrefixMapping', 'x', 'urn:x', gives=True)
    self.assertNoted(one, 'startElement', '', 'a', 'a', 'QXmlAttributes',
                     gives=True)
    self.assertNoted(one, 'startDTD', 'a', 'pub', 'sys', gives=True)
    self.assertNoted(one, 'startEntity', 'hay', gives=True)
    self.assertEqual(kind.notes[0][0], 'setDocumentLocator')
    reader.setProperty('hay', None)
    self.assertEqual(reader.property('hay'), (None, False))
    self.assertFalse(reader.hasProperty('hay'))

  def test_names(self) -> None:
    """A name with a prefix, taken apart."""
    one = QXmlNamespaceSupport()
    one.setPrefix('x', 'urn:x')
    one.setPrefix('', 'urn:all')
    self.assertEqual(one.splitName('x:k', '', ''), ('x', 'k'))
    self.assertEqual(one.splitName('k', '', ''), ('k', ''))
    self.assertEqual(one.processName('x:k', True, '', ''), ('urn:x', 'k'))
    #  Only an element has the namespace of all that have no prefix.
    self.assertEqual(one.processName('k', True, '', ''), ('', 'k'))
    self.assertEqual(one.processName('k', False, '', ''), ('urn:all', 'k'))
    many = QXmlAttributes()
    many.append('x:k', 'urn:x', 'k', 'v')
    many.append('l', '', 'l', 'w')
    self.assertEqual(
        [(many.localName(at), many.uri(at)) for at in range(2)],
        [('k', 'urn:x'), ('l', '')])
