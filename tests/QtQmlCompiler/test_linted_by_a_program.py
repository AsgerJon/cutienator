"""
TestLintedByAProgram has a plugin of a program look through a document of
QML, as qmllint does with one it loads: its passes are asked for each
element and each value. By hand: Qt hands the manager of the passes to a
plugin alone, and the program 'qmllint' takes none of Python, so a small
piece of C++ written here does with Qt's own library what qmllint does.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import shutil
import subprocess
import sys
import tempfile
from typing import Any, Callable, List
from unittest import SkipTest

from cutienator.QtCore import QLibraryInfo
from cutienator.QtQmlCompiler import QQmlSA
from cutienator.occult import Rituals

from tests.called_by_name import asQts
from tests.kept_test import KeptTest

#  What qmllint does with a document, 'lintFileImpl' of Qt's
#  src/qmllint/qqmljslinter.cpp, without its own passes. A read, a write
#  and a call in a script it finds by a part that is in the program alone:
#  here each is said once, by the functions that part calls.
CODE = r'''
#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#include <QtQmlCompiler/private/qqmljsimportvisitor_p.h>
#include <QtQmlCompiler/private/qqmljslogger_p.h>
#include <QtQmlCompiler/private/qqmljsscope_p.h>
#include <QtQmlCompiler/private/qqmljstyperesolver_p.h>
#include <QtQmlCompiler/private/qqmlsa_p.h>
#include <QtQml/private/qqmljsast_p.h>
#include <QtQml/private/qqmljsengine_p.h>
#include <QtQml/private/qqmljslexer_p.h>
#include <QtQml/private/qqmljsparser_p.h>
#include <cstring>

using namespace QQmlSA;

extern "C" char *cute_lint(const char *path, const char *text,
                           const char *imports, LintPlugin *plugin) {
  const QString code = QString::fromUtf8(text);
  QQmlJS::Engine engine;
  QQmlJSImporter importer({QString::fromUtf8(imports)}, nullptr);
  QQmlJSLogger logger;
  logger.setFilePath(QString::fromUtf8(path));
  logger.setCode(code);
  logger.setSilent(true);
  QQmlJS::Lexer lexer(&engine);
  lexer.setCode(code, 1, true);
  QQmlJS::Parser parser(&engine);
  if (!parser.parse())
    return strdup("not read");
  QQmlJSImportVisitor visitor(
      &importer, &logger, QQmlJSImportVisitor::implicitImportDirectory(
          logger.filePath(), nullptr));
  parser.rootNode()->accept(&visitor);
  QQmlJSTypeResolver resolver(&importer);
  resolver.setParentMode(QQmlJSTypeResolver::UseDocumentParent);
  resolver.setCloneMode(QQmlJSTypeResolver::DoNotCloneTypes);
  resolver.init(&visitor, nullptr);
  PassManager *manager =
      PassManagerPrivate::createPassManager(&visitor, &resolver);
  const Element root = QQmlJSScope::createQQmlSAElement(visitor.result());
  plugin->registerPasses(manager, root);
  manager->analyze(root);
  PassManagerPrivate *inner = PassManagerPrivate::get(manager);
  const QQmlSA::SourceLocation at =
      QQmlSA::SourceLocationPrivate::createQQmlSASourceLocation(
          QQmlJS::SourceLocation(7, 5, 2, 4));
  const Element below = root.propertyBindings(u"inner"_qs)[0].objectType();
  inner->analyzeRead(root, u"count"_qs, below, at);
  inner->analyzeWrite(root, u"count"_qs, below, root, at);
  inner->analyzeCall(root, u"find"_qs, below, at);
  QByteArray said;
  logger.iterateAllMessages([&said](const Message &one) {
    said += one.id.toString().toUtf8() + '|' + one.message.toUtf8() + '|'
        + QByteArray::number(one.loc.startLine) + '|'
        + QByteArray::number(one.loc.startColumn) + '|'
        + (one.fixSuggestion ? one.fixSuggestion->description() : QString())
              .toUtf8() + '\n';
  });
  PassManagerPrivate::deletePassManager(manager);
  return strdup(said.constData());
}

extern "C" void cute_free(char *text) { free(text); }
'''
#  The document that is looked through.
DOCUMENT = '''import QtQml
QtObject {
  id: root
  objectName: "hay"
  property int count: 3
  property QtObject inner: QtObject {
    id: below
    objectName: "needle"
  }
  function find(word) { return word }
  Component.onCompleted: find("x")
}
'''


class Plugin(QQmlSA.LintPlugin):
  """Has a function of a test register its passes."""

  def __init__(self, register: Callable) -> None:
    """It has the function, and nothing went wrong yet."""
    super().__init__()
    self.register, self.failed = register, []  # type: Any

  def registerPasses(self, manager: Any, root: Any) -> None:
    """Hands both on."""
    try:
      self.register(manager, root)
    except BaseException as exception:
      self.failed.append(exception)


class Elements(QQmlSA.ElementPass):
  """Notes the elements it is asked about."""

  def __init__(self, manager: Any, heard: List[Any]) -> None:
    """It notes in a list."""
    super().__init__(manager)
    self.heard = heard

  def shouldRun(self, element: Any) -> bool:
    """Leaves out the one with the id 'below'."""
    name = self.resolveElementToId(element, element)
    self.heard.append(('asked', name))
    return False if name == 'below' else super().shouldRun(element)

  def run(self, element: Any) -> None:
    """Notes it."""
    self.heard.append(('run', element.baseTypeName()))


class Values(QQmlSA.PropertyPass):
  """Notes the values it is told of."""

  def __init__(self, manager: Any, heard: List[Any]) -> None:
    """It notes in a list."""
    super().__init__(manager)
    self.heard = heard

  def onBinding(self, element: Any, name: str, binding: Any, scope: Any,
                value: Any) -> None:
    """A value is bound."""
    super().onBinding(element, name, binding, scope, value)
    self.heard.append((
        'bound', element.internalId(), name, binding.bindingType(),
        scope == element, value.isNull()))

  def onRead(self, element: Any, name: str, scope: Any, at: Any) -> None:
    """A value is read."""
    super().onRead(element, name, scope, at)
    self.heard.append((
        'read', element.sourceLocation().startLine(), name,
        scope.sourceLocation().startLine(), at.offset(), at.length()))

  def onWrite(self, element: Any, name: str, value: Any, scope: Any,
              at: Any) -> None:
    """A value is written."""
    super().onWrite(element, name, value, scope, at)
    self.heard.append((
        'written', element.sourceLocation().startLine(), name,
        value.sourceLocation().startLine(),
        scope.sourceLocation().startLine(), at.startLine()))

  def onCall(self, element: Any, name: str, scope: Any, at: Any) -> None:
    """A function is called."""
    super().onCall(element, name, scope, at)
    self.heard.append((
        'called', element.sourceLocation().startLine(), name,
        scope.sourceLocation().startLine(), at.startColumn()))


class TestLintedByAProgram(KeptTest):
  """QQmlSA: the plugin, the manager, the passes and the elements."""

  @classmethod
  def setUpClass(cls) -> None:
    """Compiles the piece of C++ against Qt's own library."""
    super().setUpClass()
    compiler = shutil.which('clang++') or shutil.which('g++')
    if not sys.platform.startswith('linux') or compiler is None:
      raise SkipTest('no compiler this test knows')
    if 'QtQmlCompiler' not in Rituals.getInstalledParts():
      raise SkipTest('QtQmlCompiler is not installed here')
    headers = Rituals.createPartSummon('QtQmlCompiler').getQtHeaderFolder()
    version = QLibraryInfo.version().toString()
    folders, linked = [headers], []
    for part in ('QtCore', 'QtNetwork', 'QtQml', 'QtQmlCompiler'):
      own = os.path.join(headers, part)
      folders += [own, os.path.join(own, version),
                  os.path.join(own, version, part)]
      linked += [each for each in Rituals.getPartSharedObjects(part)
                 if os.path.basename(each).split('.')[0] ==
                 'libQt6%s' % part[2:]]
    if not os.path.isfile(os.path.join(
        folders[-1], 'private', 'qqmlsa_p.h')):
      raise SkipTest("the headers of Qt's own code are not installed here")
    held = tempfile.TemporaryDirectory()
    cls.addClassCleanup(held.cleanup)
    source = os.path.join(held.name, 'lint.cpp')
    made = os.path.join(held.name, 'liblint.so')
    with open(source, 'w', encoding='utf-8') as file:
      file.write(CODE)
    ran = subprocess.run(
        [compiler, '-std=c++20', '-O0', '-fPIC', '-shared', '-w',
         *('-I%s' % each for each in folders), source, '-o', made,
         '-Wl,--allow-shlib-undefined', *dict.fromkeys(linked),
         '-Wl,-rpath,%s' % os.path.dirname(linked[0])],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if ran.returncode:
      raise AssertionError(ran.stdout.decode('utf-8', 'replace')[:3000])
    cls.library = ctypes.CDLL(made)
    cls.library.cute_lint.restype = ctypes.c_void_p
    cls.library.cute_lint.argtypes = [
        ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_void_p]
    cls.library.cute_free.argtypes = [ctypes.c_void_p]

  def lint(self, register: Callable) -> List[List[str]]:
    """Has a function register passes for the document, runs them, and gives
    what was said: the kind, the text, the line, the column and the way to
    mend it."""
    plugin = Plugin(register)
    imports = QLibraryInfo.path(QLibraryInfo.LibraryPath.QmlImportsPath)
    said = self.library.cute_lint(
        b'/nowhere/Hay.qml', DOCUMENT.encode(), imports.encode(),
        plugin.uglySide.getAddress())
    text = ctypes.string_at(said).decode()
    self.library.cute_free(said)
    for each in plugin.failed:
      raise each
    self.assertNotEqual(text, 'not read')
    return [line.split('|') for line in text.splitlines()]

  def test_element(self) -> None:
    """What the first element of a document knows of itself."""
    def look(manager: Any, root: Any) -> None:
      """Asks it all."""
      seen.append(1)
      self.assertFalse(root.isNull())
      self.assertEqual(root.scopeType(), QQmlSA.ScopeType.QMLScope)
      self.assertEqual(
          root.accessSemantics(), QQmlSA.AccessSemantics.Reference)
      self.assertEqual(root.baseTypeName(), 'QtObject')
      self.assertEqual(root.baseType().internalId(), 'QObject')
      self.assertFalse(root.baseType().isComposite())
      self.assertTrue(root.isComposite())
      self.assertTrue(root.isFileRootComponent())
      self.assertEqual(root.filePath(), '/nowhere/Hay.qml')
      self.assertTrue(root.internalId())
      self.assertNotEqual(root.internalId(), 'QObject')
      where, idAt = root.sourceLocation(), root.idSourceLocation()
      self.assertEqual((where.startLine(), where.startColumn()), (2, 1))
      self.assertEqual((idAt.startLine(), idAt.startColumn()), (3, 7))
      self.assertTrue(root.hasOwnProperty('count'))
      self.assertFalse(root.hasOwnProperty('objectName'))
      self.assertTrue(root.hasProperty('objectName'))
      self.assertEqual(
          [each.methodName() for each in root.ownMethods()
           if each.methodType() == QQmlSA.MethodType.Method], ['find'])

    def below(manager: Any, root: Any) -> None:
      """Asks the element inside the first one."""
      seen.append(2)
      inner = root.propertyBindings('inner')[0].objectType()
      self.assertEqual(inner.sourceLocation().startLine(), 6)
      self.assertEqual(inner.parentScope(), root)
      self.assertNotEqual(inner.parentScope(), inner)
      self.assertFalse(inner.isFileRootComponent())
      self.assertFalse(inner.hasOwnProperty('count'))

    seen = []  # type: List[int]
    for each in (look, below):
      with self.subTest(name=each.__name__):
        self.assertEqual(self.lint(each), [])
    self.assertEqual(seen, [1, 2])

  def test_bindings(self) -> None:
    """The values an element binds, all of them and by a name."""
    kinds = QQmlSA.BindingType

    def look(manager: Any, root: Any) -> None:
      """Counts them."""
      names = [each.propertyName() for each in root.ownPropertyBindings()]
      self.assertEqual(
          sorted(names), ['Component', 'count', 'inner', 'objectName'])
      named = [*root.ownPropertyBindings('objectName')]
      self.assertEqual([(each.stringValue(), each.bindingType())
                        for each in named], [('hay', kinds.StringLiteral)])
      self.assertEqual([*root.ownPropertyBindings('nothing')], [])
      self.assertTrue(root.hasOwnPropertyBindings('count'))
      self.assertFalse(root.hasOwnPropertyBindings('nothing'))
      seen.append(1)

    seen = []  # type: List[int]
    self.lint(look)
    self.assertEqual(seen, [1])

  def test_resolved(self) -> None:
    """What a pass finds by a name, and what it reads of the text."""
    def look(manager: Any, root: Any) -> None:
      """Asks a pass."""
      one = QQmlSA.GenericPass(manager)
      self.assertEqual(
          one.resolveTypeInFileScope('QtObject').internalId(), 'QObject')
      self.assertTrue(one.resolveTypeInFileScope('Rectangle').isNull())
      self.assertEqual(
          one.resolveAttachedInFileScope('Component').internalId(),
          'QQmlComponentAttached')
      self.assertTrue(one.resolveAttachedInFileScope('Timer').isNull())
      self.assertEqual(
          one.resolveType('QtQml', 'Timer').internalId(), 'QQmlTimer')
      self.assertTrue(one.resolveType('QtQml', 'Rectangle').isNull())
      self.assertEqual(
          one.resolveAttached('QtQml', 'Component').internalId(),
          'QQmlComponentAttached')
      self.assertTrue(one.resolveAttached('QtQml', 'Timer').isNull())
      self.assertEqual(one.resolveBuiltinType('bool').internalId(), 'bool')
      self.assertTrue(one.resolveBuiltinType('Timer').isNull())
      literal, = root.ownPropertyBindings('objectName')
      self.assertEqual(
          one.resolveLiteralType(literal).internalId(), 'QString')
      number, = root.ownPropertyBindings('count')
      self.assertEqual(
          one.resolveLiteralType(number).internalId(), 'double')
      below = one.resolveIdToElement('below', root)
      self.assertEqual(below.sourceLocation().startLine(), 6)
      self.assertEqual(one.resolveElementToId(below, root), 'below')
      self.assertEqual(one.resolveElementToId(root, below), 'root')
      self.assertTrue(one.resolveIdToElement('nobody', root).isNull())
      self.assertEqual(one.sourceCode(literal.sourceLocation()), '"hay"')
      self.assertEqual(one.sourceCode(root.idSourceLocation()), 'root')
      seen.append(1)

    seen = []  # type: List[int]
    self.lint(look)
    self.assertEqual(seen, [1])

  def test_warned(self) -> None:
    """What a pass says, with a place and with a way to mend it."""
    kind = QQmlSA.LoggerWarningId('unqualified')
    quiet = QQmlSA.LoggerWarningId('import-file-selector')

    def warn(manager: Any, root: Any) -> None:
      """Says three things."""
      one = QQmlSA.GenericPass(manager)
      self.assertIs(manager.isCategoryEnabled(kind), True)
      self.assertIs(manager.isCategoryEnabled(quiet), False)
      #  Qt keeps no text of the name, and reads it once more at the end.
      one.emitWarning('anywhere', QQmlSA.LoggerWarningId('unqualified'))
      one.emitWarning('here', kind, root.idSourceLocation())
      one.emitWarning('there', kind, root.sourceLocation(),
                      QQmlSA.FixSuggestion(
                          'call it so', root.idSourceLocation()))

    said = self.lint(warn)
    self.assertEqual([each[:2] for each in said], [
        ['unqualified', 'anywhere'], ['unqualified', 'here'],
        ['unqualified', 'there']])
    self.assertEqual([each[2:] for each in said[1:]], [
        ['3', '7', ''], ['2', '1', 'call it so']])

  def test_modules(self) -> None:
    """The manager knows what the document imports."""
    def look(manager: Any, root: Any) -> None:
      """Asks it, and has it find what is not there."""
      self.assertIs(manager.hasImportedModule('QtQml'), True)
      self.assertIs(manager.hasImportedModule('QtQuick'), False)
      one = Values(manager, [])
      held.append(one)
      self.assertIs(
          manager.registerPropertyPass(one, 'QtQml', 'Nothing'), False)
      self.assertIs(
          manager.registerPropertyPass(one, 'QtQml', 'QtObject'), True)
      seen.append(1)

    seen, held = [], []  # type: Any
    self.lint(look)
    self.assertEqual(seen, [1])

  def test_elements_walked(self) -> None:
    """A pass is asked for each element, and has one left out."""
    def look(manager: Any, root: Any) -> None:
      """Registers it, and walks once more itself."""
      held.append(Elements(manager, heard))
      manager.registerElementPass(held[0])
      manager.analyze(root)
      seen.append([*heard])

    heard, seen, held = [], [], []  # type: Any
    self.lint(look)
    once = [('asked', 'root'), ('run', 'QtObject'), ('asked', 'below')]
    self.assertEqual(seen, [once])
    self.assertEqual(heard, once * 2)

  def test_values_walked(self) -> None:
    """A pass is told of each value of one name, or of any."""
    def look(manager: Any, root: Any) -> None:
      """Registers one for a name, and one for all of a class."""
      held.extend([Values(manager, each) for each in (named, every, own)])
      self.assertTrue(manager.registerPropertyPass(
          held[0], 'QtQml', 'QtObject', 'objectName'))
      self.assertTrue(manager.registerPropertyPass(
          held[1], 'QtQml', 'QtObject'))
      self.assertTrue(manager.registerPropertyPass(
          held[2], 'QtQml', 'QtObject', 'objectName', False))
      ids.append(root.internalId())

    named, every, own, ids, held = [], [], [], [], []  # type: Any
    self.lint(look)
    #  Of the class alone, and not of what is built on it: the document has
    #  a name of its own, and an element in it goes by its class's
    #  ('lookupName' of Qt's qqmlsa.cpp).
    self.assertEqual(own, named[1:])
    text = QQmlSA.BindingType.StringLiteral
    self.assertEqual([each[0] for each in named], ['bound', 'bound'])
    self.assertEqual({each[2] for each in named}, {'objectName'})
    self.assertEqual({each[3:] for each in named}, {(text, True, True)})
    self.assertEqual(named[0][1], ids[0])
    self.assertEqual([each for each in every if each[0] != 'bound'], [
        ('read', 2, 'count', 6, 7, 5),
        ('written', 2, 'count', 6, 2, 2),
        ('called', 2, 'find', 6, 4)])
    self.assertIn('count', [each[2] for each in every])

  def test_as_qt_asks(self) -> None:
    """Each function goes through C++ to the pass and comes back."""
    def look(manager: Any, root: Any) -> None:
      """Calls each by its name."""
      below = root.propertyBindings('inner')[0].objectType()
      bound, = root.ownPropertyBindings('count')
      at = root.idSourceLocation()
      heard = []  # type: List[Any]

      class Told(QQmlSA.PropertyPass):
        """Notes what it is told, and hands nothing on."""

        def onBinding(self, *args: Any) -> None:
          """A value is bound."""
          heard.append(args)

        def onRead(self, *args: Any) -> None:
          """A value is read."""
          heard.append(args)

        def onWrite(self, *args: Any) -> None:
          """A value is written."""
          heard.append(args)

        def onCall(self, *args: Any) -> None:
          """A function is called."""
          heard.append(args)

      class Run(QQmlSA.ElementPass):
        """Notes what it is asked."""

        def shouldRun(self, element: Any) -> bool:
          """Only for the first element."""
          return element == root

        def run(self, element: Any) -> None:
          """Notes it."""
          heard.append((element,))

      with asQts(Told(manager)) as one:
        for name, args in (
            ('onBinding', (root, 'count', bound, below, root)),
            ('onRead', (root, 'count', below, at)),
            ('onWrite', (root, 'count', below, root, at)),
            ('onCall', (below, 'find', root, at))):
          with self.subTest(name=name):
            del heard[:]
            getattr(QQmlSA.PropertyPass, name)(one, *args)
            self.assertEqual(heard, [args])
      with asQts(Run(manager)) as one:
        del heard[:]
        asked = QQmlSA.ElementPass.shouldRun
        self.assertIs(asked(one, root), True)
        self.assertIs(asked(one, below), False)
        QQmlSA.ElementPass.run(one, below)
        self.assertEqual(heard, [(below,)])
      plugin = Plugin(lambda *args: heard.append(args))
      with asQts(plugin) as one:
        QQmlSA.LintPlugin.registerPasses(one, manager, below)
      self.assertEqual(plugin.failed, [])
      self.assertEqual(heard[1][1], below)
      self.assertIs(heard[1][0], manager)
      seen.append(1)

    seen = []  # type: List[int]
    self.lint(look)
    self.assertEqual(seen, [1])
