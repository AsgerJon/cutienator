"""The layout of packages and namespaces, as he ruled on 2026-12-13 (the
ledger's P75), tested on the package 'cutienator' as it lies on disk and
as Python brings it in:

1. A namespace of C++ is a package, a folder with an '__init__.py'. Each
   class has a file of its own there, its name beginning with an
   underscore, and so has each enumerating class.
2. A namespace that has the name of its part is the package of that part:
   'cutienator/QtConcurrent/_median.py', and no folder
   'QtConcurrent/QtConcurrent'.
3. '__all__' lists everything public: classes, enumerating classes and
   their members.
4. A member of an enumerating class is had through the package, as C++
   has it: 'Qt.AlignLeft', 'from cutienator.QtCore import QtDebugMsg'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import importlib
import os
import pickle
import unittest
from typing import TYPE_CHECKING

import cutienator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterator, List, Tuple

ROOT = os.path.dirname(os.path.abspath(cutienator.__file__))
TABLES = (
    '__all__', '__class_files__', '__enumerating_files__',
    '__member_classes__', '__space_packages__', '__also_in__',
    '__late_names__', '__qt_space__')
#  A table only the package of a namespace with constants binds.
CONSTANTS = '__constant_values__'


def _readTables(path: str) -> Dict[str, Any]:
  """Reads the tables an '__init__.py' binds, without running it."""
  with open(path, encoding='utf-8') as file:
    text = file.read()
  found = dict()  # type: Dict[str, Any]
  for node in ast.walk(ast.parse(text, path)):
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
      name = getattr(node.targets[0], 'id', None)
      if name in TABLES or name == CONSTANTS:
        found[name] = ast.literal_eval(node.value)
  return found


def _getStem(qtName: str) -> str:
  """Gives a name of Qt in small letters, with an underscore before each
  word, as the layout before wrote it into the name of a class file:
  'qt3_d_core__q_entity' for 'Qt3DCore::QEntity'."""
  stem = []  # type: List[str]
  for letter in qtName.replace('::', '__'):
    if letter.isupper() and stem and stem[-1] != '_':
      stem.append('_')
    stem.append(letter.lower())
  return ''.join(stem)


def _findPackages() -> Iterator[Tuple[str, Tuple[str, ...], str]]:
  """Gives every package of a part of Qt and of a namespace inside one:
  its part, the folders inside the part, and its folder."""
  for partName in sorted(os.listdir(ROOT)):
    folder = os.path.join(ROOT, partName)
    if not partName.startswith('Qt') or not os.path.isfile(
        os.path.join(folder, '__init__.py')):
      continue
    for here, inner, names in os.walk(folder):
      inner[:] = sorted(name for name in inner if name != '__pycache__')
      if '__init__.py' not in names:
        continue
      pieces = os.path.relpath(here, folder).split(os.sep)
      yield partName, (*(p for p in pieces if p != '.'),), here


class TestLedgerP75PackageLayout(unittest.TestCase):
  """The rule of 2026-12-13, on the files and through Python."""

  def test_no_namespace_folder_of_the_name_of_its_part(self) -> None:
    """The namespace that has the name of its part is the package of
    that part: no part holds a folder of its own name."""
    found = []  # type: List[str]
    for partName, pieces, here in _findPackages():
      if pieces and pieces[0] == partName:
        found.append(here)
    self.assertEqual(found, [])

  def test_every_package_says_what_it_holds(self) -> None:
    """Every package binds every table, and its '__all__' is its
    classes, its enumerating classes, their members, its constants (the
    colors of QColorConstants) and the namespaces inside it, each once."""
    for partName, pieces, here in _findPackages():
      tables = _readTables(os.path.join(here, '__init__.py'))
      with self.subTest(package='.'.join((partName, *pieces))):
        for name in TABLES:
          self.assertIn(name, tables)
        expected = [
            *tables['__class_files__'], *tables['__enumerating_files__'],
            *tables['__member_classes__'],
            *tables.get(CONSTANTS, ()),
            *tables['__space_packages__']]
        self.assertEqual([*tables['__all__']], expected)
        self.assertEqual(len(set(expected)), len(expected))
        for member, owner in tables['__member_classes__'].items():
          self.assertIn(owner, tables['__enumerating_files__'])

  def test_a_package_says_its_namespace(self) -> None:
    """The package of a namespace says the namespace as Qt writes it;
    the package of a part says the namespace of its own name, or ''."""
    for partName, pieces, here in _findPackages():
      tables = _readTables(os.path.join(here, '__init__.py'))
      said = tables['__qt_space__']
      with self.subTest(package='.'.join((partName, *pieces))):
        if not pieces:
          self.assertIn(said, ('', partName))
          continue
        self.assertIn(said, (
            '::'.join(pieces), '::'.join((partName, *pieces))))

  def test_each_file_lies_in_its_package(self) -> None:
    """Each file a package lists that is there lies in the folder of
    that package, under a name beginning with an underscore; and no file
    of the layout before lies in any: none whose name says a namespace
    with two underscores after the first letter of a word, as
    '_qt3_d_core__q_entity.py', where a namespace of that name is a
    package, and no '_top_enums.py'."""
    old = []  # type: List[str]
    spaces = dict()  # type: Dict[str, List[str]]
    for partName, pieces, here in _findPackages():
      tables = _readTables(os.path.join(here, '__init__.py'))
      stems = {
          *tables['__class_files__'].values(),
          *tables['__enumerating_files__'].values()}
      for stem in stems:
        with self.subTest(package=here, stem=stem):
          self.assertTrue(stem.startswith('_'))
          self.assertNotIn('.', stem)
      if os.path.isfile(os.path.join(here, '_top_enums.py')):
        old.append(os.path.join(here, '_top_enums.py'))
      if tables['__qt_space__']:
        spaces.setdefault(partName, []).append(tables['__qt_space__'])
    for partName, names in spaces.items():
      folder = os.path.join(ROOT, partName)
      for spaceName in names:
        before = '_%s__' % _getStem(spaceName)
        alone = '_%s.py' % _getStem(spaceName)
        old.extend(
            os.path.join(folder, name) for name in sorted(os.listdir(folder))
            if name.startswith(before) or name == alone)
    self.assertEqual(old, [])

  def test_each_enumerating_class_has_a_file_of_its_own(self) -> None:
    """A file of an enumerating class holds one class, and after it at
    most the name Qt has for its combinations."""
    for partName, pieces, here in _findPackages():
      tables = _readTables(os.path.join(here, '__init__.py'))
      byStem = dict()  # type: Dict[str, List[str]]
      for name, stem in tables['__enumerating_files__'].items():
        byStem.setdefault(stem, []).append(name)
      for stem, names in byStem.items():
        path = os.path.join(here, '%s.py' % stem)
        if not os.path.isfile(path):
          continue
        with open(path, encoding='utf-8') as file:
          body = ast.parse(file.read(), path).body
        classes = [n.name for n in body if isinstance(n, ast.ClassDef)]
        with self.subTest(file=path):
          self.assertEqual(len(classes), 1)
          self.assertIn(classes[0], names)
          self.assertLessEqual(len(names), 2)

  def test_the_package_is_the_namespace(self) -> None:
    """'from cutienator.QtConcurrent import Median': the class of the
    namespace 'QtConcurrent' is a name of the package, and there is no
    'cutienator.QtConcurrent.QtConcurrent'."""
    from cutienator import QtConcurrent
    from cutienator.QtConcurrent import Median, ThreadFinished
    from cutienator.QtConcurrent import ThreadFunctionResult
    self.assertIs(QtConcurrent.Median, Median)
    self.assertIs(ThreadFinished, ThreadFunctionResult.ThreadFinished)
    self.assertEqual(Median.__module__, 'cutienator.QtConcurrent._median')
    self.assertEqual(Median.__qt_class__, 'QtConcurrent::Median')
    self.assertEqual(QtConcurrent.__qt_space__, 'QtConcurrent')
    with self.assertRaises(AttributeError):
      getattr(QtConcurrent, 'QtConcurrent')
    with self.assertRaises(ImportError):
      importlib.import_module('cutienator.QtConcurrent.QtConcurrent')
    for name in ('Median', 'ThreadFunctionResult', 'ThreadFinished'):
      self.assertIn(name, QtConcurrent.__all__)
    #  A scoped enumerating class keeps its members to itself.
    self.assertIn('FutureResult', QtConcurrent.__all__)
    self.assertNotIn('Ignore', QtConcurrent.__all__)

  def test_a_namespace_of_another_name_is_a_package_inside(self) -> None:
    """'Qt' of QtCore is the package 'cutienator.QtCore.Qt', which hands
    out its enumerating classes and their members, each from a file of
    its own."""
    from cutienator.QtCore import Qt
    self.assertEqual(Qt.__name__, 'cutienator.QtCore.Qt')
    self.assertEqual(Qt.__qt_space__, 'Qt')
    self.assertIs(Qt.AlignLeft, Qt.AlignmentFlag.AlignLeft)
    self.assertIs(Qt.Alignment, Qt.AlignmentFlag)
    self.assertEqual(
        Qt.AlignmentFlag.__module__, 'cutienator.QtCore.Qt._alignment_flag')
    self.assertEqual(Qt.AlignmentFlag.getQtName(), 'Qt.AlignmentFlag')
    self.assertEqual(Qt.AlignmentFlag.getSpaceName(), 'Qt')
    for name in ('AlignmentFlag', 'Alignment', 'AlignLeft', 'Key_A'):
      self.assertIn(name, Qt.__all__)
    self.assertIs(pickle.loads(pickle.dumps(Qt.Key_A)), Qt.Key_A)
    joined = Qt.AlignLeft | Qt.AlignTop
    self.assertEqual(pickle.loads(pickle.dumps(joined)), joined)

  def test_members_at_the_top_of_a_part(self) -> None:
    """An enumerating class Qt writes in no class and no namespace has
    its file in the package of its part, and its members are names of
    that package: 'from cutienator.QtCore import QtDebugMsg'."""
    from cutienator import QtCore
    from cutienator.QtCore import QtDebugMsg, QtMsgType
    self.assertIs(QtDebugMsg, QtMsgType.QtDebugMsg)
    self.assertEqual(QtMsgType.__module__, 'cutienator.QtCore._qt_msg_type')
    self.assertEqual(QtMsgType.getQtName(), 'QtMsgType')
    self.assertIn('QtDebugMsg', QtCore.__all__)
    self.assertIn('QtMsgType', QtCore.__all__)

  def test_a_class_of_a_namespace_inside_a_part(self) -> None:
    """A class of a namespace of another name than its part lies in the
    package of that namespace, and goes by the name Qt has for it."""
    from cutienator.cute import CuteSpace, MetaCute
    from cutienator.QtQmlCompiler import QQmlSA
    binding = QQmlSA.Binding
    self.assertEqual(
        binding.__module__, 'cutienator.QtQmlCompiler.QQmlSA._binding')
    self.assertEqual(binding.__qt_class__, 'QQmlSA::Binding')
    self.assertEqual(
        MetaCute.getLateName(
            'Binding', binding.__module__, binding.__qualname__),
        'QQmlSA.Binding')
    self.assertIs(
        CuteSpace.findInPart('QtQmlCompiler', 'QQmlSA.Binding'), binding)

  def test_a_name_of_qt_finds_its_class(self) -> None:
    """A name Qt writes with '::' is read through the packages; where
    its first name is the name of the part, that is the package
    itself."""
    from cutienator.cute import CuteSpace
    from cutienator.Qt3DCore import QEntity
    from cutienator.QtCore import Qt
    self.assertIs(CuteSpace.findInPart('Qt3DCore', 'Qt3DCore.QEntity'),
                  QEntity)
    self.assertIs(CuteSpace.findInPart('Qt3DCore', 'QEntity'), QEntity)
    self.assertIs(CuteSpace.findInPart('QtCore', 'Qt.FocusPolicy'),
                  Qt.FocusPolicy)
    with self.assertRaises(AttributeError):
      CuteSpace.findInPart('QtCore', 'Qt3DCore.QEntity')
    self.assertEqual(QEntity.__module__, 'cutienator.Qt3DCore._q_entity')

  def test_a_namespace_inside_a_namespace(self) -> None:
    """A namespace Qt writes inside another lies inside the package of
    that one, and says the whole of its name: 'QOpcUa::NodeIds' is
    'cutienator.QtOpcUa.QOpcUa.NodeIds'. One inside the namespace that
    has the name of its part would lie right inside the package of the
    part; 'test_dev_tooling_package_generator' tests that, as no part
    has one with a file in it."""
    from cutienator.QtOpcUa import QOpcUa
    nodeIds = QOpcUa.NodeIds
    self.assertEqual(nodeIds.__name__, 'cutienator.QtOpcUa.QOpcUa.NodeIds')
    self.assertEqual(nodeIds.__qt_space__, 'QOpcUa::NodeIds')
    self.assertIn('NodeIds', QOpcUa.__all__)

  def test_the_same_namespace_in_another_part(self) -> None:
    """A namespace two parts write in is a package in each; the one asks
    the other for what it does not hold itself."""
    from cutienator import Qt3DRender
    from cutienator.Qt3DQuickScene2D import Qt3DRender as inScene2D
    self.assertEqual(
        inScene2D.__name__, 'cutienator.Qt3DQuickScene2D.Qt3DRender')
    self.assertEqual(inScene2D.__qt_space__, 'Qt3DRender')
    self.assertEqual(inScene2D.__also_in__, ('...Qt3DRender',))
    self.assertIs(inScene2D.QCamera, Qt3DRender.QCamera)


if __name__ == '__main__':
  unittest.main()
