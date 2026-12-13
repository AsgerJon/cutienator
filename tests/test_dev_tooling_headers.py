"""Regression tests of the group 'headers' (core review 2026-12-12,
findings 29, 30, 31, 40, 94, and the nits of their verifier):
HeaderFolder, HeaderReader and DependencyTree. Read-only on Qt's source
in tmp/keep/qt_source, skipped where that is not there; no compiler
runs.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
import unittest
from typing import TYPE_CHECKING

#  The repository, and its 'bin', where the tooling lives, beside 'src'.
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(REPO, 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import (DependencyTree, HeaderFolder,  # noqa: E402
                         HeaderReader)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

SOURCE = os.path.join(
    REPO, 'tmp', 'keep', 'qt_source', 'everywhere',
    'qt-everywhere-src-6.12.0', 'qtbase')


def _folder() -> HeaderFolder:
  """A HeaderFolder of Qt's source, made nowhere; the test is skipped
  where Qt's source is not in the repository's 'tmp/keep'."""
  if not os.path.isdir(SOURCE):
    raise unittest.SkipTest("Qt's source is not at %s" % SOURCE)
  folder = HeaderFolder()
  folder.setSourceFolder(SOURCE)
  return folder


class TestEverywhereHeaders(unittest.TestCase):
  """Finding 30: the main list of a part of QML is read."""

  def test_qml_parts_list_their_headers(self) -> None:
    """QtQml and QtQuick name their public header files."""
    folder = _folder()
    qml = folder._findEverywhereHeaders('QtQml')
    quick = folder._findEverywhereHeaders('QtQuick')
    for name in ('qqmlengine.h', 'qjsvalue.h', 'qqmlcomponent.h'):
      self.assertIn(name, qml)
    for name in ('qquickitem.h', 'qquickview.h', 'qquickwindow.h'):
      self.assertIn(name, quick)

  def test_qtcore_unchanged(self) -> None:
    """A part of 'qt_internal_add_module' still lists its own."""
    found = _folder()._findEverywhereHeaders('QtCore')
    self.assertIn('qobject.h', found)
    self.assertNotIn('qwineventnotifier.h', found)


class TestConfigureFile(unittest.TestCase):
  """Finding 29: 'CONFIGURE_FILE_PATH' names a part's switches."""

  def test_scxml_global_takes_the_repository_file(self) -> None:
    """QtScxmlGlobal's switches come from 'qtscxml/configure.cmake'."""
    folder = _folder()
    path = folder.getConfigureFile('QtScxmlGlobal')
    expected = os.path.normpath(os.path.join(
        SOURCE, '..', 'qtscxml', 'configure.cmake'))
    self.assertEqual(path, expected)
    for name in ('scxml', 'scxml_qml', 'scxml_ecmascriptdatamodel',
                 'statemachine', 'statemachine_qml', 'qeventtransition'):
      self.assertEqual(
          folder.getSwitchOwner(name), ('QtScxmlGlobal', True), name)
    self.assertEqual(folder.getSwitchOwner('http'), ('QtNetwork', False))

  def test_other_parts_take_their_own(self) -> None:
    """A part naming none takes the file in its own folder."""
    folder = _folder()
    for partName in ('QtCore', 'QtNetwork', 'QtQml', 'QtWaylandGlobal'):
      self.assertEqual(
          folder.getConfigureFile(partName),
          os.path.join(folder.getPartFolder(partName), 'configure.cmake'))

  def test_missing_named_file_raises(self) -> None:
    """A named file that is not there, or a word of CMake, raises."""
    folder = _folder()
    for written in ('"${CMAKE_CURRENT_SOURCE_DIR}/../nothere.cmake"',
                    '"${SOME_OTHER_DIR}/configure.cmake"'):
      with tempfile.TemporaryDirectory() as here:
        with open(os.path.join(here, 'CMakeLists.txt'), 'w') as file:
          file.write(
              'qt_internal_add_module(ScxmlGlobalPrivate\n'
              '    INTERNAL_MODULE\n    CONFIGURE_FILE_PATH %s\n)\n'
              % written)
        folder.getPartFolder = lambda partName: here
        with self.assertRaises(LookupError) as caught:
          folder.getConfigureFile('QtScxmlGlobal')
        said = ' '.join(str(caught.exception).split())
        if 'SOME_OTHER_DIR' in written:
          self.assertIn('word of CMake that is not known here', said)
          self.assertNotIn('no such file', said)
        else:
          self.assertIn('there is no such file', said)
          self.assertIn(os.path.join(os.path.dirname(here), 'nothere'),
                        said)


class TestSplitDependencies(unittest.TestCase):
  """Finding 31: clang's '-M' list is read as 'make' reads it."""

  def test_escapes(self) -> None:
    """Spaces, '#', '$' and Windows paths are kept whole."""
    split = HeaderReader._splitDependencies
    self.assertEqual(
        split('-.o: a/sp\\ ace/h.h \\\n  b/q.h\n'),
        ['-.o:', 'a/sp ace/h.h', 'b/q.h'])
    self.assertEqual(
        split('-.o: C:\\Program\\ Files\\LLVM\\stddef.h C:\\Qt\\q.h\n'),
        ['-.o:', 'C:\\Program Files\\LLVM\\stddef.h', 'C:\\Qt\\q.h'])
    self.assertEqual(
        split('-.o: odd\\#dir/a$$b.h'), ['-.o:', 'odd#dir/a$b.h'])
    #  A backslash right before a space of the path: clang writes three.
    self.assertEqual(split('-.o: x\\\\\\ y.h'), ['-.o:', 'x\\ y.h'])
    self.assertEqual(
        split('-.o: \\\r\n  a.h \\\r\n  b.h\r\n'), ['-.o:', 'a.h', 'b.h'])

  def test_long_windows_list_is_quick(self) -> None:
    """The verifier's new problem 1 of the group: a list of 5000 paths
    with backslashes is read in time that grows with its length, not
    with its square (2 to 3 seconds before, on one core)."""
    paths = [
        'C:\\Program Files\\Microsoft Visual Studio\\2022\\VC'
        '\\Qt\\6.12.0\\msvc\\include\\QtWidgets\\q_%04d.h' % index
        for index in range(5000)]
    text = '-.o:' + ''.join(
        ' \\\n  %s' % path.replace(' ', '\\ ') for path in paths) + '\n'
    began = time.time()
    words = HeaderReader._splitDependencies(text)
    took = time.time() - began
    self.assertEqual(words, ['-.o:', *paths])
    self.assertLess(took, 0.5)

  def _reader(self, stdout: str, code: int = 0) -> HeaderReader:
    """A HeaderReader whose compiler gives 'stdout' and 'code'."""
    reader = HeaderReader()
    done = subprocess.CompletedProcess([], code, stdout=stdout,
                                       stderr='refused')
    reader._runCompiler = lambda feed, *arguments: done
    reader.getPartName = lambda: 'QtTest'
    return reader

  def test_list_files_read_with_spaces(self) -> None:
    """A path with a space is one file read."""
    with tempfile.TemporaryDirectory() as here:
      path = os.path.join(here, 'Program Files', 'stddef.h')
      os.makedirs(os.path.dirname(path))
      with open(path, 'w') as file:
        file.write('\n')
      text = '-.o: \\\n  %s\n' % path.replace(' ', '\\ ')
      found = self._reader(text)._listFilesRead('#include <x>\n')
      self.assertEqual(found, {os.path.realpath(path)})

  def test_unknown_file_is_no_refusal(self) -> None:
    """A listed file that is not there raises ValueError, which
    '_findOutside' does not take for a refusal; a refusal stays a
    RuntimeError."""
    with self.assertRaises(ValueError):
      self._reader('-.o: /no/such/file.h\n')._listFilesRead('x\n')
    with self.assertRaises(ValueError):
      self._reader('no target\n')._listFilesRead('x\n')
    with self.assertRaises(RuntimeError):
      self._reader('', 1)._listFilesRead('x\n')


class _Skipping(HeaderReader):
  """Stands for a part whose header files 'a.h' and 'b.h' are fed, of
  which 'b.h' pulls in a file from outside Qt."""

  def __init__(self, here: str, outside: str) -> None:
    """Keeps the folder of the part and the file from outside."""
    self.here, self.outside = here, outside

  def getPartName(self) -> str:
    """Gives the part, QtTest."""
    return 'QtTest'

  def getHeaderPaths(self) -> Any:
    """Gives the two header files, 'a.h' and 'b.h'."""
    return (os.path.join(self.here, 'a.h'), os.path.join(self.here, 'b.h'))

  def _getIncludeLine(self, headerPath: str) -> str:
    """Gives the line including a header file of QtTest."""
    return '#include <QtTest/%s>\n' % os.path.basename(headerPath)

  def _findOutside(self, headerPath: str, known: Any) -> Any:
    """Gives the file from outside Qt, for 'b.h' alone."""
    if headerPath.endswith('b.h'):
      return {os.path.realpath(self.outside)}
    return set()


class TestSkipOutside(unittest.TestCase):
  """The place the compiler names a file at, on every system: a path
  with spaces, as Windows has them, is found at the start of a line."""

  def test_path_with_space(self) -> None:
    """'b.h' is skipped for a file the refusal names under a folder
    with a space, which a pattern of '/' and no space missed."""
    with tempfile.TemporaryDirectory() as here:
      outside = os.path.join(here, 'Program Files', 'X11', 'X.h')
      os.makedirs(os.path.dirname(outside))
      with open(outside, 'w') as file:
        file.write('\n')
      said = (
          'In file included from <stdin>:2:\n'
          '%s:179:9: error: expected identifier\n'
          '  179 | #define Expose 12\n' % outside)
      reader = _Skipping(here, outside)
      complaints = dict()  # type: Dict[str, str]
      feed = '#include <QtTest/a.h>\n#include <QtTest/b.h>\n'
      left = reader._skipOutside(feed, set(), said, complaints)
      self.assertEqual(left, '#include <QtTest/a.h>\n')
      self.assertEqual([*complaints], [os.path.join(here, 'b.h')])

  def test_windows_places(self) -> None:
    """A place on Windows, with its drive, backslashes and spaces."""
    said = (
        'In file included from <stdin>:1:\n'
        'C:\\Program Files (x86)\\Windows Kits\\10\\Include\\'
        'um\\winnt.h:12:3: error: redefinition\n'
        '   12 | #define interface struct\n'
        'C:\\Qt\\include\\QtCore\\qobject.h:40:1: note: here\n')
    self.assertEqual(
        HeaderReader.__said_line_place__.findall(said),
        ['C:\\Program Files (x86)\\Windows Kits\\10\\Include\\um'
         '\\winnt.h', 'C:\\Qt\\include\\QtCore\\qobject.h'])

  def test_linux_places_unchanged(self) -> None:
    """A place written with '/' is still found anywhere."""
    said = 'x /usr/include/X11/X.h:179:9: error\n'
    self.assertEqual(
        HeaderReader.__said_place__.findall(said),
        ['/usr/include/X11/X.h'])


class _HeaderFile:
  """Stands for a HeaderFile that was read, with records given."""

  def __init__(self, path: str, records: List[Any]) -> None:
    """Keeps the path and the records."""
    self.path, self.records = path, records

  def wasRead(self) -> bool:
    """Says it was read."""
    return True

  def getHeaderPath(self) -> str:
    """Gives the path."""
    return self.path

  def getContents(self) -> List[Any]:
    """Gives the records."""
    return self.records

  def forgetContents(self) -> None:
    """Keeps the records, as there is nothing to read again."""
    pass


class _Part(HeaderReader):
  """Stands for a read part of Qt with records given."""

  def __init__(self, partName: str, files: List[_HeaderFile]) -> None:
    """Keeps the name of the part and its header files."""
    self.partNameGiven, self.files = partName, files

  def getPartName(self) -> str:
    """Gives the name of the part."""
    return self.partNameGiven

  def getHeaderFiles(self, **kwargs: Any) -> Any:
    """Gives the header files."""
    return (*self.files,)

  def getIncludeLines(self, headerPath: str) -> str:
    """Gives the line including a header file of the part."""
    return '#include <%s/%s>\n' % (
        self.partNameGiven, os.path.basename(headerPath))

  def hasPrivate(self) -> bool:
    """Says the part has no private header files."""
    return False


def _constant(name: str, value: Any = None) -> Dict[str, Any]:
  """A record of a constant of an enum, of a value or none."""
  inner = [] if value is None else [{'kind': 'ConstantExpr',
                                     'value': str(value)}]
  return {'kind': 'EnumConstantDecl', 'name': name, 'inner': inner}


def _records() -> List[Any]:
  """QGraphicsItem with its anonymous and its named enum, a class with
  none, and an anonymous enum in a namespace."""
  return [
      {'kind': 'CXXRecordDecl', 'id': '0x1', 'name': 'QGraphicsItem',
       'tagUsed': 'class', 'completeDefinition': True, 'inner': [
           {'kind': 'AccessSpecDecl', 'access': 'public'},
           {'kind': 'EnumDecl', 'id': '0x2', 'inner': [
               _constant('Type', 1), _constant('UserType', 65536)]},
           {'kind': 'EnumDecl', 'id': '0x3', 'name': 'CacheMode',
            'inner': [_constant('NoCache'), _constant('ItemCache')]},
       ]},
      {'kind': 'CXXRecordDecl', 'id': '0x4', 'name': 'QOther',
       'tagUsed': 'struct', 'completeDefinition': True, 'inner': []},
      {'kind': 'NamespaceDecl', 'id': '0x5', 'name': 'QtSpace', 'inner': [
          {'kind': 'EnumDecl', 'id': '0x6', 'inner': [
              _constant('Five', 5)]}]},
  ]


def _tree() -> DependencyTree:
  """A DependencyTree of QtWidgets with the records of '_records'."""
  tree = DependencyTree()
  tree.setHeaderReaders(_Part('QtWidgets', [
      _HeaderFile('/x/qgraphicsitem.h', _records())]))
  return tree


class TestAnonymousEnums(unittest.TestCase):
  """Finding 40: an enum with no name is kept, as constants."""

  def test_records(self) -> None:
    """The names of each enum with no name, under its owner."""
    tree = _tree()
    self.assertEqual(
        tree.getAnonymousOwners(),
        (('QtWidgets', 'QGraphicsItem'), ('QtWidgets', 'QtSpace')))
    records = tree.getAnonymousRecords('QGraphicsItem', 'QtWidgets')
    self.assertEqual(len(records), 1)
    record = records[0]
    self.assertEqual(record['members'], (('Type', 1), ('UserType', 65536)))
    self.assertEqual(record['access'], 'public')
    self.assertTrue(record['insideClass'])
    self.assertIsNone(record['unsure'])
    self.assertEqual(record['ownerName'], 'QGraphicsItem')
    space = tree.getAnonymousRecords('QtSpace', 'QtWidgets')
    self.assertEqual(space[0]['members'], (('Five', 5),))
    self.assertFalse(space[0]['insideClass'])
    self.assertEqual(tree.getAnonymousRecords('QOther', 'QtWidgets'), ())

  def test_named_enums_unchanged(self) -> None:
    """A named enum is an enum record as before, the other is none."""
    tree = _tree()
    self.assertEqual(
        tree.getEnumRecordNames(),
        (('QtWidgets', 'QGraphicsItem::CacheMode'),))


class TestCopyable(unittest.TestCase):
  """Finding 94: the copyability question falls back loudly."""

  def test_part_refused_raises(self) -> None:
    """A refusal naming no line raises with what the compiler said."""
    tree = _tree()
    tree._askCopyable = lambda lines, private: (None, 'error: Foo\n')
    with self.assertRaises(RuntimeError) as caught:
      tree.getCopyableNames()
    self.assertIn('error: Foo', str(caught.exception))

  def test_forty_rounds_raise(self) -> None:
    """A refusal naming a new line forty times raises."""
    tree = DependencyTree()
    tree.setHeaderReaders(_Part('QtWidgets', [
        _HeaderFile('/x/q%d.h' % index, [{
            'kind': 'CXXRecordDecl', 'id': '0x%d' % index,
            'name': 'QClass%d' % index, 'tagUsed': 'struct',
            'completeDefinition': True, 'inner': []}])
        for index in range(45)]))
    calls = []

    def ask(lines: List[str], private: List[str]) -> Any:
      """Refuses every round, counting them."""
      calls.append(1)
      return None, '/t/copyable.cpp:1:1: error: again\n'
    tree._askCopyable = ask
    with self.assertRaises(RuntimeError) as caught:
      tree.getCopyableNames()
    self.assertIn('forty rounds', str(caught.exception))
    self.assertEqual(len(calls), 40)

  def test_blocked_class_is_named(self) -> None:
    """A class whose line is taken out is named, with why."""
    tree = _tree()
    calls = []

    def ask(lines: List[str], private: List[str]) -> Any:
      """Fails the first round, then answers which can be copied."""
      calls.append(1)
      if len(calls) == 1:
        return None, '/t/copyable.cpp:1:10: fatal error: boom\n'
      letters = b''.join(
          b'1' if line.startswith("    char('0'") else b'0'
          for line in lines
          if line.startswith("    char('0'") or line == "    '0',")
      return letters + b'\x00', ''
    tree._askCopyable = ask
    self.assertEqual(tree.getCopyableNames(), frozenset())
    notAsked = tree.getNotAskedCopyable()
    self.assertEqual(
        sorted(notAsked),
        [('QtWidgets', 'QGraphicsItem'), ('QtWidgets', 'QOther')])
    self.assertIn('did not compile among the others',
                  notAsked[('QtWidgets', 'QGraphicsItem')])

  def test_all_asked(self) -> None:
    """With nothing refused, no class is named."""
    tree = _tree()
    tree._askCopyable = lambda lines, private: (b'10\x00', '')
    self.assertEqual(
        tree.getCopyableNames(), frozenset({('QtWidgets', 'QGraphicsItem')}))
    self.assertEqual(tree.getNotAskedCopyable(), dict())


if __name__ == '__main__':
  unittest.main()
