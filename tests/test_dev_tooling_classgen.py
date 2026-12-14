"""Regression tests for the classgen fixes of the core review of
2026-12-12, rounds two and three: findings 19 and 20 (ClassText,
DefaultValue, FunctionPlan), 22 (the one-letter check) and 39
(ClassTester). The tooling is found in 'bin' of the repository."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import json
import os
import sys
import tempfile
import textwrap
import unittest
from typing import TYPE_CHECKING

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import (ClassTester, ClassText, DefaultValue,  # noqa: E402
                         FunctionPlan)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


class _Tree:
  """A dependency tree knowing the ancestors of a few classes."""

  def __init__(self, ancestors: Dict[str, List[str]]) -> None:
    """Keeps the ancestors of each class, by its name."""
    self.ancestors = ancestors

  def getAncestors(self, className: str, partName: str) -> List[Tuple]:
    """Gives the ancestors as (part, class)."""
    return [(partName, one) for one in self.ancestors.get(className, ())]


class _Rituals:
  """A RitualGenerator leaving nothing open."""

  def getOverridable(self) -> List[Any]:
    """Gives none."""
    return []


class _Viewer:
  """The few answers of a 'ClassGenerator' the code under test asks."""

  def __init__(self, className: str, application: bool = False,
               ancestors: Any = None,
               deleteRitual: Optional[str] = 'ritual_D1Ev') -> None:
    """Keeps the class, its tree and the answers to give."""
    self.className = className
    self.application = application
    self.tree = _Tree(ancestors or dict())
    self.deleteRitual = deleteRitual

  def getClassName(self) -> str:
    """Gives the class name."""
    return self.className

  def getLocalName(self) -> str:
    """Gives the class name."""
    return self.className

  def getPartName(self) -> str:
    """Gives the part."""
    return 'QtCore'

  def isApplication(self) -> bool:
    """Says whether it is the application."""
    return self.application

  def getDependencyTree(self) -> _Tree:
    """Gives the tree."""
    return self.tree

  def getDeleteRitual(self) -> Optional[str]:
    """Gives the ritual removing an object, or None."""
    return self.deleteRitual

  def getRitualGenerator(self) -> _Rituals:
    """Gives the rituals."""
    return _Rituals()

  def _getPartNames(self) -> List[Tuple[str, str]]:
    """Gives none."""
    return []


def _constructor(*passed: str, memory: bool = False) -> Dict[str, Any]:
  """A constructor as FunctionPlan plans it, with what each parameter
  hands the ritual."""
  parameters = [dict(passed=one, kind='x', nullable=False, default=None,
                     name='a%d' % index)
                for index, one in enumerate(passed)]
  if memory:
    parameters.append(dict(
        passed='data[0]', memory='self._memoryOf(data, None, False)',
        kind='memory', nullable=True, default=None, name='data'))
  return dict(
      kind='constructor', parameters=parameters, gives=dict(
          kind='nothing'), signatures=[('x',)], plan=dict(
          function='X::X()', ritualName='ritual_make'))


class MadeAtOnceTest(unittest.TestCase):
  """Finding 19: a constructor handed what Python may change after the
  call makes its C++ object at once, where Python removes it."""

  def test_reads_at_creation(self) -> None:
    """A cute object by value or address, a list, a map or memory."""
    reads = ClassText._readsAtCreation
    self.assertTrue(reads(_constructor('self._valueOf(topleft)')))
    self.assertTrue(reads(_constructor("self._addressOf(o, 'QObject')")))
    self.assertTrue(reads(_constructor('CuteMixin._lentAddressOf(d)')))
    self.assertTrue(reads(_constructor(
        "self._sharedOf(p, 'QtCore', 'tag')")))
    self.assertTrue(reads(_constructor(
        'None if v is None else self._valueOf(v)')))
    self.assertTrue(reads(_constructor('w', memory=True)))
    self.assertFalse(reads(_constructor('left', 'top', 'width')))
    self.assertFalse(reads(_constructor(
        'self._bytesOf(s)', 'mode.value', 'text')))

  def test_made_at_once(self) -> None:
    """The application and a QObject at once whatever they are handed;
    any other class where it reads at creation and Python removes
    it."""
    text = ClassText()
    numbers, value = _constructor('x', 'y'), _constructor(
        'self._valueOf(p)')
    text.setViewer(_Viewer('QRect'))
    self.assertFalse(text._isWatched())
    self.assertFalse(text._isMadeAtOnce(numbers))
    self.assertTrue(text._isMadeAtOnce(value))
    text.setViewer(_Viewer('QTimer', ancestors={'QTimer': ['QObject']},
                           deleteRitual=None))
    self.assertTrue(text._isWatched())
    self.assertTrue(text._isMadeAtOnce(numbers))
    text.setViewer(_Viewer('QObject', deleteRitual=None))
    self.assertTrue(text._isWatched())
    text.setViewer(_Viewer('QCoreApplication', application=True,
                           deleteRitual=None))
    self.assertTrue(text._isMadeAtOnce(numbers))

  def test_never_removed_waits(self) -> None:
    """The regression of round two: a 'QSignalBlocker' or 'QReadLocker',
    which Python never removes, waits for the first use, or its block or
    lock would last for good."""
    text = ClassText()
    for className in ('QSignalBlocker', 'QReadLocker'):
      text.setViewer(_Viewer(className, deleteRitual=None))
      handed = _constructor("self._addressOf(o, 'QObject')")
      self.assertTrue(text._readsAtCreation(handed))
      self.assertFalse(text._isMadeAtOnce(handed))
      body = text._writeBody(handed)
      self.assertNotIn('    self._getUglySide()', body, body)
      self.assertTrue(any('_noteCreation' in line for line in body))

  def test_body_made_at_once(self) -> None:
    """A value Python removes is made in '__init__' where it is handed
    a cute object; not where it is handed numbers alone."""
    text = ClassText()
    text.setViewer(_Viewer('QRect'))
    body = text._writeBody(_constructor('self._valueOf(p)'))
    self.assertEqual(body[-1], '    self._getUglySide()', body)
    body = text._writeBody(_constructor('x', 'y'))
    self.assertNotIn('    self._getUglySide()', body, body)


class LetterTest(unittest.TestCase):
  """Finding 22: a C 'char' parameter takes a 'str' of one letter, and
  other text is refused before it reaches 'ctypes'."""

  @staticmethod
  def _method(name: str) -> Dict[str, Any]:
    """A method taking one letter, as FunctionPlan plans it."""
    letter = dict(
        name=name, kind='letter', entry='str', annotation='str',
        passed="%s.encode('latin-1')" % name, nullable=False,
        default=None, late=False)
    return dict(
        kind='method', parameters=[letter], gives=dict(kind='number'),
        signatures=[('str',)], pythonName='contains', plan=dict(
            function='bool QByteArray::contains(char c) const',
            ritualName='ritual_ZNK10QByteArray8containsEc'))

  def _run(self, body: List[str], value: str) -> Any:
    """Runs the lines of a body with the letter bound, and the ritual
    giving back what it was handed."""
    lines = ['def f(self, %s):' % 'c'] + [line[2:] for line in body]
    space = dict()  # type: Dict[str, Any]

    class Ugly:
      """Gives back what the ritual is handed."""

      def call(self, ritualName: str, *args: Any) -> Any:
        """Gives the arguments."""
        return args

    class Self:
      """An object with an ugly side."""
      uglySide = Ugly()

    exec('\n'.join(lines), space)
    return space['f'](Self(), value)

  def test_refused(self) -> None:
    """One letter is passed on as its byte; other text raises
    ValueError, as does a letter Latin-1 has not."""
    text = ClassText()
    text.setViewer(_Viewer('QByteArray'))
    body = text._writeBody(self._method('c'))
    self.assertIn('    if len(c) != 1:', body)
    self.assertEqual(self._run(body, 'l'), (b'l',))
    self.assertEqual(self._run(body, '\xe9'), (b'\xe9',))
    for wrong in ('ell', ''):
      with self.assertRaises(ValueError) as caught:
        self._run(body, wrong)
      self.assertIn("'c' takes a 'str' of one letter", str(caught.exception))
    with self.assertRaises(ValueError):
      self._run(body, '€')

  def test_long_name_wraps(self) -> None:
    """A long name keeps the lines to 77 letters."""
    text = ClassText()
    text.setViewer(_Viewer('QByteArray'))
    body = text._writeBody(self._method('averyveryverylongletter'))
    self.assertTrue(all(len(line) <= 77 for line in body), body)
    self.assertIn('      raise ValueError(', body)
    ast.parse('def f(self, averyveryverylongletter):\n%s' % '\n'.join(
        line[2:] for line in body), feature_version=(3, 7))


class NullTextTest(unittest.TestCase):
  """Finding 20: text Qt fills in as a null QString is None, taken only
  where it is left out."""

  def _default(self, node: Dict[str, Any], kind: str = 'text') -> Any:
    """What DefaultValue says for a 'const QString &' made so."""
    default = DefaultValue()
    default.setArgument(dict(default=node))
    default.setParameter(dict(kind=kind, annotation='str', entry='str'))
    default.setViewer(object())
    return default.findPython()

  def test_null_string(self) -> None:
    """'QString()' and '{}' made of nothing are Qt's null QString."""
    for kind in ('CXXConstructExpr', 'CXXTemporaryObjectExpr'):
      found = self._default(dict(kind=kind, inner=[]))
      self.assertEqual(found, dict(text='None', null=True))
    wrapped = dict(kind='MaterializeTemporaryExpr', inner=[
        dict(kind='CXXConstructExpr', inner=[])])
    self.assertEqual(self._default(wrapped), dict(text='None', null=True))

  def test_literal_text(self) -> None:
    """Text written out stays what it is, also when empty."""
    literal = dict(kind='CXXConstructExpr', inner=[
        dict(kind='StringLiteral', value='"_."')])
    self.assertEqual(self._default(literal), dict(text="'_.'"))
    empty = dict(kind='CXXConstructExpr', inner=[
        dict(kind='StringLiteral', value='""')])
    self.assertEqual(self._default(empty), dict(text="''"))

  def test_no_none_signature(self) -> None:
    """A 'leftNull' parameter adds no NoneType signature; an address
    still does."""
    text = dict(
        name='suffix', kind='text', entry='str', nullable=True,
        leftNull=True, default=dict(text='None', null=True))
    address = dict(
        name='parent', kind='address', entry='QObject', nullable=True,
        default=None)
    function = dict(parameters=[
        dict(name='name', kind='text', entry='str', nullable=False,
             default=None), text])
    FunctionPlan._createSignatures(function)
    self.assertEqual(function['signatures'], [('str',), ('str', 'str')])
    function = dict(parameters=[address])
    FunctionPlan._createSignatures(function)
    self.assertEqual(function['signatures'], [
        ('QObject',), ('NoneType',)])

  @staticmethod
  def _words(kind: str) -> str:
    """The docstring ClassText writes for a function whose one parameter
    of the kind given Qt fills in as made of nothing, '{}'."""
    parameter = dict(
        name='name', kind=kind, annotation='str', entry='str',
        nullable=True, words='Passed on.', passed='name', late=False,
        default=dict(text='None', null=True))
    if kind == 'text':
      parameter['leftNull'] = True
    function = dict(
        kind='static method', parameters=[parameter], gives=dict(
            kind='nothing', words=''), signatures=[(), ('str',)],
        pythonName='f', plan=dict(
            function='void QThing::f(const char *name = {})',
            ritualName='ritual_f', name='f'))
    text = ClassText()
    text.setViewer(_Viewer('QThing'))
    return ' '.join(' '.join(text._writeDocstring(function)).split())

  def test_chars_words(self) -> None:
    """Text as C has it, made of nothing, is no text, not a null
    QString; text of Qt so made is a null QString."""
    chars = self._words('chars')
    self.assertIn('None is passed on as no text. May be left out, as in '
                  'Qt: it is then None.', chars)
    self.assertNotIn('QString', chars)
    text = self._words('text')
    self.assertIn('passed on as a null QString', text)
    self.assertNotIn('None is passed on as no text', text)

  def test_annotation(self) -> None:
    """Optional where None is taken or where it stands for what is left
    out; plain where only a caller's None would be meant."""
    takes = ClassText._takesNone
    text = dict(nullable=True, leftNull=True)
    self.assertTrue(takes(text, dict(text='None', null=True)))
    self.assertFalse(takes(text, None))
    self.assertTrue(takes(dict(nullable=True), None))
    self.assertTrue(takes(dict(nullable=False), dict(
        text='None', made='QPoint()')))
    self.assertFalse(takes(dict(nullable=False), dict(text="''")))


class CallFromTest(unittest.TestCase):
  """Finding 39: ClassTester sees the rituals a file calls through
  'Rituals.callFrom', and checks those of other ritual files against
  the sigil files of the part named."""

  source = textwrap.dedent('''
      class QThing:
        def __init__(self, a, b):
          self._noteCreation(QThing, lambda: Rituals.callFrom(
              'QtCore', 'ritual_make', self._valueOf(a), b))
        def width(self):
          return self.uglySide.call('ritual_width')
        @staticmethod
        def maker(x):
          return Rituals.callFrom('QtCore', 'ritual_maker', x, x)
        def lent(self):
          return Rituals.callFrom('QtGui', 'ritual_other', self)
        def lentWrong(self):
          return Rituals.callFrom('QtGui', 'ritual_other2', self, 1)
        def lentLost(self):
          return Rituals.callFrom('QtGui', 'ritual_nowhere', self)
        def sibling(self):
          return Rituals.callFrom('QtCore', 'ritual_sibling', self)
        def siblingWrong(self):
          return Rituals.callFrom('QtCore', 'ritual_sibling')
        def nopart(self):
          return Rituals.callFrom('QtNone', 'ritual_none', self)
        def wrong(self):
          return Rituals.callFrom('QtGui', 'ritual_width', self)
        def unread(self):
          return Rituals.callFrom(PART, 'ritual_lost')
        def picked(self, n):
          ritual = 'ritual_one'
          return Rituals.callFrom('QtCore', ritual, n)
  ''')

  def setUp(self) -> None:
    """A package folder with ritual files of QtCore and QtGui."""
    self.folder = tempfile.TemporaryDirectory()
    rituals = os.path.join(self.folder.name, 'occult', 'rituals')
    files = {
        ('QtGuiRituals', 'q_other.json'): dict(
            ritual_other=['nothing', 'address'],
            ritual_other2=['nothing', 'address']),
        ('QtCoreRituals', 'q_sibling.json'): dict(
            ritual_sibling=['int', 'address']),
    }
    for (partFolder, name), sigils in files.items():
      os.makedirs(os.path.join(rituals, partFolder), exist_ok=True)
      with open(os.path.join(rituals, partFolder, name), 'w') as file:
        json.dump(dict(about=[], sigils=sigils), file)

  def tearDown(self) -> None:
    """Removes the folder."""
    self.folder.cleanup()

  def _tester(self, sigils: Dict[str, Any],
              kept: Optional[str]) -> ClassTester:
    """A tester whose generator has the sigils given and leaves out
    nothing, and the package folder given."""

    class Rituals:
      """Gives the plans."""

      def getWritten(self) -> List[Dict[str, Any]]:
        """Gives one plan for each sigil."""
        return [dict(kind='method', ritualName=name, sigil=sigil,
                     function=name) for name, sigil in sigils.items()]

    class Generator:
      """Answers what '_checkCalls' asks."""

      def getClassName(self) -> str:
        """Gives the class."""
        return 'QThing'

      def getPartName(self) -> str:
        """Gives the part."""
        return 'QtCore'

      def getAllGenerators(self) -> List[Any]:
        """Gives itself."""
        return [self]

      def getRitualGenerator(self) -> Any:
        """Gives the plans."""
        return Rituals()

      def getFurtherBaseNames(self) -> List[str]:
        """Gives none."""
        return []

      def getLeftOut(self) -> List[Tuple[str, str]]:
        """Gives none."""
        return []

      def getKeptFolder(self) -> Optional[str]:
        """Gives the package folder."""
        return kept

    tester = ClassTester()
    tester.__class_generator__ = Generator()
    return tester

  sigils = dict(
      ritual_make=['address', 'address', 'int'],
      ritual_width=['int', 'address'],
      ritual_maker=['address', 'int'],
      ritual_one=['nothing', 'int'],
      ritual_kept=['nothing'])

  def test_found(self) -> None:
    """Each call, with its part and what it hands over."""
    found = ClassTester._findCalls(ast.parse(self.source))
    self.assertIn(('ritual_make', 2, False, 'QtCore'), found)
    self.assertIn(('ritual_width', 0, True, ''), found)
    self.assertIn(('ritual_maker', 2, False, 'QtCore'), found)
    self.assertIn(('ritual_other', 1, False, 'QtGui'), found)
    self.assertIn(('ritual_lost', 0, False, None), found)
    self.assertIn(('ritual_one', 1, False, 'QtCore'), found)

  def test_checked(self) -> None:
    """A count unlike the sigil and a ritual no ritual file has are
    faults, in the class's file, in another of its part and in one of
    another part; one of the class's own seen from another part, or
    from a part named by no text, is a fault."""
    faults = []  # type: List[str]
    tester = self._tester(self.sigils, self.folder.name)
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    self.assertIn("hands the ritual 'ritual_maker' 2 things", said)
    self.assertNotIn("'ritual_make' 2", said)
    self.assertIn("calls the ritual 'ritual_width' as the part 'QtGui'",
                  said)
    self.assertIn("'ritual_lost' as the part it names by no text", said)
    self.assertNotIn("'ritual_other' ", said)
    self.assertNotIn("'ritual_sibling' as", said)
    self.assertIn("hands the ritual 'ritual_other2' of the part 'QtGui' "
                  "2 things, and its sigil says it takes 1", said)
    self.assertIn("hands the ritual 'ritual_sibling' of the part "
                  "'QtCore' 0 things, and its sigil says it takes 1",
                  said)
    self.assertIn("calls the ritual 'ritual_nowhere' as the part 'QtGui' "
                  "sees it, and no ritual file of that part has it", said)
    self.assertIn("calls the ritual 'ritual_none' as the part 'QtNone' "
                  "sees it, which is not of the class's ritual file", said)
    self.assertIn("The ritual 'ritual_kept' is neither called", said)
    for name in ('ritual_make', 'ritual_maker', 'ritual_one'):
      self.assertNotIn("'%s' is neither called" % name, said)
    self.assertEqual(len(faults), 8, said)

  def test_starred_call_has_no_count(self) -> None:
    """A call with a starred argument hands over a number of things
    known only when it is made: its count is None, and no fault says how
    many things it hands the ritual (the ledger's P28)."""
    source = textwrap.dedent('''
        class QThing:
          def grab(self, given, held):
            return self.uglySide.call('ritual_width', *given, *held)
          def made(self, more):
            return Rituals.callFrom('QtCore', 'ritual_maker', 1, *more)
    ''')
    tree = ast.parse(source)
    found = ClassTester._findCalls(tree)
    self.assertIn(('ritual_width', None, True, ''), found)
    self.assertIn(('ritual_maker', None, False, 'QtCore'), found)
    call = tree.body[0].body[0].body[0].value
    self.assertIsNone(ClassTester._countHanded(call.args))
    self.assertEqual(ClassTester._countHanded([]), 0)
    with self.assertRaises(TypeError):
      ClassTester._countHanded((1, 2))
    faults = []  # type: List[str]
    tester = self._tester(self.sigils, self.folder.name)
    tester._checkCalls(tree, faults)
    said = '\n'.join(faults)
    self.assertNotIn("hands the ritual 'ritual_width'", said)
    self.assertNotIn("hands the ritual 'ritual_maker'", said)

  def test_no_folder(self) -> None:
    """With no package folder set, a ritual of another ritual file
    cannot be checked, and that is a fault, never passed over."""
    faults = []  # type: List[str]
    tester = self._tester(self.sigils, None)
    tester._checkCalls(ast.parse(self.source), faults)
    said = '\n'.join(faults)
    self.assertIn("calls the ritual 'ritual_other' as the part 'QtGui' "
                  "sees it, which is not of the class's ritual file", said)
    self.assertIn("'ClassGenerator.setKeptFolder'", said)

  def test_bad_folder_type(self) -> None:
    """A folder that is no 'str' is refused."""
    with self.assertRaises(TypeError):
      ClassTester._readPartSigils(7)


if __name__ == '__main__':
  unittest.main()
