"""Regression tests of PackageGenerator, on a tree that stands in for the
real one (no readings needed): finding 41 and the new problem its
verifier found (getStaleFiles named the live file of each class Qt writes
in a namespace), and the layout of his rule of 2026-12-13 (a namespace is
a package, the namespace that has the name of its part is the package of
that part, and a package lists its classes, its enumerating classes and
their members)."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
import sys
import tempfile
import unittest
from typing import Any, Dict, Tuple

#  The tooling lives in 'bin' of the repository, beside 'src'.
BIN = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'bin')
if BIN not in sys.path:
  sys.path.insert(0, BIN)

from dev_tooling import (ClassGenerator, DependencyTree,  # noqa: E402
                         PackageGenerator)

GENERATED = (
    '"""Old."""\n'
    '#  Apache-2.0 license\n'
    '#  Written by dev_tooling.%s from the records of\n'
    '#  QtX/qx.h, Qt 6.12.0. Changes made here are lost.\n'
    'from __future__ import annotations\n')
KEPT_BY_HAND = (
    '"""Old."""\n'
    '#  Written by dev_tooling.ClassGenerator from the records of\n'
    "#  QtX/qx.h, Qt 6.12.0. Changes made here are lost, save 'run',\n"
    '#  kept by hand.\n'
    'from __future__ import annotations\n')
BY_HAND = (
    '"""A class a hand wrote whole."""\n'
    '#  Apache-2.0 license\n'
    'from __future__ import annotations\n')


class _Tree(DependencyTree):
  """A tree with no class, whose part writes enums in the namespaces
  given."""

  __enum_spaces__ = ()

  def getMakeOrder(self, **kwargs: Any) -> Tuple:
    """Gives no class to make."""
    return ()

  def getEnumSpaces(self, partName: str) -> Tuple[str, ...]:
    """Gives the namespaces the part writes enums in."""
    return self.__enum_spaces__

  def getSharedNames(self) -> frozenset:
    """Gives no name shared by parts."""
    return frozenset()

  def getEnumRecordNames(self) -> Tuple:
    """Gives no enum record."""
    return ()


class _Name:
  """The name of a class of a namespace, as 'CuteName' gives it."""

  def __init__(self, name: str) -> None:
    self.name = name

  def getPythonName(self) -> str:
    """Gives the name Python has for the class."""
    return self.name.rpartition('::')[2]

  def getSpaceName(self) -> str:
    """Gives the namespace Qt writes the class in."""
    return self.name.rpartition('::')[0]

  def getLocalName(self) -> str:
    """Gives the name the file of the class reaches it by."""
    return self.getPythonName()


class _Viewer:
  """Gives the file of a class of a namespace as ClassGenerator does,
  '_q_thing' for 'QNs::QThing', in the package of its namespace."""

  def getFileStem(self, name: str) -> str:
    """Gives the stem of the class file of a class of a namespace."""
    return {'QNs::QThing': '_q_thing',
            'QNs::QInner::QDeep': '_q_deep'}[name]

  def getCuteName(self, name: str) -> _Name:
    """Gives the name of a class of a namespace."""
    return _Name(name)


class _Spaced(PackageGenerator):
  """A part whose every class Qt writes in a namespace, as Qt3DCore and
  QtQmlCompiler: the package of the part lists none of them, unless the
  namespace has the name of the part."""

  def getSpaceClasses(self) -> Dict[str, Tuple[str, ...]]:
    """Gives the classes of each namespace of the part."""
    return {'QNs': ('QNs::QThing',),
            'QNs::QInner': ('QNs::QInner::QDeep',)}

  def _createViewer(self) -> Any:
    """Gives the viewer naming the class files."""
    return _Viewer()


class TestPackageGenerator(unittest.TestCase):
  """Finding 41 and its new problem."""

  def setUp(self) -> None:
    """A folder of parts of the test's own, removed after it."""
    self.work = tempfile.mkdtemp()
    self.addCleanup(self._clean)
    self.addCleanup(ClassGenerator.setKeptFolder, None)

  def _clean(self) -> None:
    """Removes the folder of the test, file by file."""
    for here, dirs, names in os.walk(self.work, topdown=False):
      for name in names:
        os.remove(os.path.join(here, name))
      for name in dirs:
        os.rmdir(os.path.join(here, name))
    os.rmdir(self.work)

  def _generator(
      self,
      partName: str,
      spaces: Tuple[str, ...] = (),
      cls: type = PackageGenerator,
  ) -> Any:
    """Gives a PackageGenerator of a part in the test's folder."""
    tree = _Tree()
    tree.__enum_spaces__ = spaces
    generator = cls()
    generator.setDependencyTree(tree)
    generator.setPartName(partName)
    generator.setCuteNames()
    generator.setWorkFolder(self.work)
    return generator

  def _put(self, *pieces: str, text: str = '') -> str:
    """Writes a file in the test's folder, and gives its path."""
    path = os.path.join(self.work, *pieces)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as file:
      file.write(text)
    return path

  def test_empty_part_is_written(self) -> None:
    """A part with nothing left to list gets a package listing nothing,
    replacing the one written before, which named files now gone."""
    old = self._put('QtEmptyPart', '__init__.py', text=(
        '"""Old."""\nfrom __future__ import annotations\n'
        "__all__ = ('QGone',)\n"))
    generator = self._generator('QtEmptyPart')
    self.assertEqual(generator.write(), old)
    with open(old) as file:
      text = file.read()
    self.assertNotIn('QGone', text)
    sys.path.insert(0, self.work)
    try:
      module = importlib.import_module('QtEmptyPart')
      self.assertEqual(module.__all__, ())
      self.assertEqual(module.__class_files__, {})
      self.assertEqual(module.__late_names__, {})
      self.assertNotIn('QGone', dir(module))
      with self.assertRaises(AttributeError):
        getattr(module, 'QGone')
      exec('from QtEmptyPart import *', dict())
      with self.assertRaises(ImportError):
        exec('from QtEmptyPart import QGone', dict())
    finally:
      sys.path.remove(self.work)
      sys.modules.pop('QtEmptyPart', None)
    for line in text.split('\n'):
      self.assertLessEqual(len(line), 77, line)

  def test_stale_namespace_packages(self) -> None:
    """A namespace package the part no longer has is named stale, with
    each package inside it, and the namespaces it has are not."""
    head = GENERATED % 'PackageGenerator'
    kept = self._put('QtSpaced', 'Qt3DRender', '__init__.py', text=head)
    gone = self._put(
        'QtSpaced', 'Qt3DRender', 'Render', '__init__.py', text=head)
    deep = self._put(
        'QtSpaced', 'Qt3DRender', 'Render', 'JobTypes', '__init__.py',
        text=head)
    other = self._put('QtSpaced', 'Old', '__init__.py', text=head)
    self._put('QtSpaced', '__pycache__', 'x.pyc')
    self._put('QtSpaced', 'NotAPackage', 'notes.txt')
    generator = self._generator('QtSpaced', ('Qt3DRender',))
    stale = generator.getStaleFiles()
    self.assertIn(gone, stale)
    self.assertIn(deep, stale)
    self.assertIn(other, stale)
    self.assertNotIn(kept, stale)
    self.assertEqual(list(stale), sorted(stale))

  def test_hand_namespace_package_not_named(self) -> None:
    """A package a hand made in the folder of the part is not named."""
    hand = self._put('QtSpaced', 'Helpers', '__init__.py', text=BY_HAND)
    self.assertNotIn(hand, self._generator('QtSpaced').getStaleFiles())

  def test_stale_class_files_still_named(self) -> None:
    """A file the dev tooling wrote that the package no longer lists
    stays named stale, whatever its name; one it changed by hand too;
    a helper a hand wrote is not."""
    gone = self._put(
        'QtSpaced', '_q_gone.py', text=GENERATED % 'ClassGenerator')
    noQ = self._put(
        'QtSpaced', '_match_candidate.py',
        text=GENERATED % 'ClassGenerator')
    handEdited = self._put('QtSpaced', '_q_edited.py', text=KEPT_BY_HAND)
    topEnums = self._put(
        'QtSpaced', '_top_enums.py', text=GENERATED % 'TopEnumGenerator')
    helper = self._put('QtSpaced', '_helper.py', text=BY_HAND)
    stale = self._generator('QtSpaced').getStaleFiles()
    self.assertEqual(stale, (*sorted((gone, noQ, handEdited, topEnums)),))
    self.assertNotIn(helper, stale)

  def test_namespace_class_files_are_live(self) -> None:
    """The new problem of 41: the file of each class Qt writes in a
    namespace, which only the package of that namespace lists, as
    'Qt3DCore.QEntity' and every class of QtQmlCompiler, is not named;
    the package of a namespace gone is."""
    head = GENERATED % 'ClassGenerator'
    thing = self._put('QtSpaced', 'QNs', '_q_thing.py', text=head)
    deep = self._put('QtSpaced', 'QNs', 'QInner', '_q_deep.py', text=head)
    gone = self._put('QtSpaced', 'QNs', '_q_gone.py', text=head)
    #  Where the layout before 2026-12-13 had the file of 'QNs::QThing'.
    before = self._put('QtSpaced', '_q_ns__q_thing.py', text=head)
    package = GENERATED % 'PackageGenerator'
    space = self._put('QtSpaced', 'QNs', '__init__.py', text=package)
    inner = self._put(
        'QtSpaced', 'QNs', 'QInner', '__init__.py', text=package)
    old = self._put('QtSpaced', 'Old', '__init__.py', text=package)
    generator = self._generator('QtSpaced', cls=_Spaced)
    stale = generator.getStaleFiles()
    for live in (thing, deep, space, inner):
      self.assertNotIn(live, stale)
    self.assertEqual(stale, (*sorted((gone, before, old)),))
    known = generator.getKnownFiles()
    self.assertIn(os.path.join('QNs', '_q_thing.py'), known)
    self.assertIn(os.path.join('QNs', 'QInner', '_q_deep.py'), known)
    self.assertEqual(
        generator.getMissingFiles(), ())

  def test_hand_class_files_not_named_without_kept_folder(self) -> None:
    """A class file a hand wrote whole, as 'QFuture', is not named where
    no folder is set by 'ClassGenerator.setKeptFolder', though no
    package lists it then."""
    ClassGenerator.setKeptFolder(None)
    future = self._put('QtSpaced', '_q_future.py', text=BY_HAND)
    self.assertNotIn(future, self._generator('QtSpaced').getStaleFiles())

  def test_known_files_are_sorted(self) -> None:
    """'getKnownFiles' names the package of each namespace, and none of
    the files the layout before 2026-12-13 had for enumerating
    classes."""
    generator = self._generator('QtSpaced', ('Qt', 'QSsl'))
    known = generator.getKnownFiles()
    self.assertEqual(known, (*sorted(known),))
    self.assertIn(os.path.join('Qt', '__init__.py'), known)
    self.assertIn(os.path.join('QSsl', '__init__.py'), known)
    self.assertNotIn('_qt.py', known)
    self.assertNotIn('_q_ssl.py', known)
    self.assertNotIn('_top_enums.py', known)

  def test_missing_files(self) -> None:
    """Each name the package lists whose file the folder lacks."""
    generator = self._generator('QtSpaced', ('Qt3DRender',))
    os.makedirs(os.path.join(self.work, 'QtSpaced'))
    generator.__package_entries__ = (
        ('QHere', '_q_here'), ('QGone', '_q_gone'))
    self._put('QtSpaced', '_q_here.py')
    missing = generator.getMissingFiles()
    self.assertEqual(missing, (
        ('QGone', os.path.join(self.work, 'QtSpaced', '_q_gone.py')),))

  def test_namespace_of_the_name_of_its_part(self) -> None:
    """The namespace that has the name of its part is the package of
    that part: its classes are listed there, by files in the folder of
    the part, and it has no folder of its own."""
    generator = self._generator('QNs', cls=_Spaced)
    self.assertEqual(generator.getSpaceFolders('QNs'), ())
    self.assertEqual(generator.getSpaceFolders('QNs::QInner'), ('QInner',))
    self.assertEqual(generator.getFolderSpaces(), ('QNs::QInner',))
    self.assertEqual(generator.getInnerSpaces(''), ('QInner',))
    self.assertEqual(
        generator.getClassEntries(''), (('QThing', '_q_thing'),))
    known = generator.getKnownFiles()
    self.assertIn('_q_thing.py', known)
    self.assertIn(os.path.join('QInner', '_q_deep.py'), known)
    self.assertNotIn(os.path.join('QNs', '__init__.py'), known)
    text = generator.getPackageText()
    self.assertIn("__qt_space__ = 'QNs'", text)
    self.assertIn("'QThing': '_q_thing',", text)
    with self.assertRaises(ValueError):
      generator.getSpaceText('QNs')
    inner = generator.getSpaceText('QNs::QInner')
    self.assertIn("__qt_space__ = 'QNs::QInner'", inner)
    self.assertIn('from cutienator.QNs import QInner', inner)

  def test_package_hands_out_members(self) -> None:
    """A package written by 'writeText' gives a class, an enumerating
    class, the name of its combinations and a member of it by
    '__getattr__', lists each in '__all__', and says its namespace."""
    self._put('QtMade', '_q_thing.py', text='class QThing:\n  pass\n')
    self._put('QtMade', 'Space', '_shade.py', text=(
        'class Shade:\n  Dark = 1\n  Light = 2\n\n\nShades = Shade\n'))
    heading = ['"""Made."""', 'from __future__ import annotations']
    text = PackageGenerator.writeText(
        heading, 'QtMade', '', (('QThing', '_q_thing'),), (), (),
        ('Space',), (), dict())
    self._put('QtMade', '__init__.py', text=text)
    text = PackageGenerator.writeText(
        heading, 'QtMade.Space', 'Space', (),
        (('Shade', '_shade'), ('Shades', '_shade')),
        (('Dark', 'Shade'), ('Light', 'Shade')), (), (), dict())
    self._put('QtMade', 'Space', '__init__.py', text=text)
    for line in text.split('\n'):
      self.assertLessEqual(len(line), 77, line)
    sys.path.insert(0, self.work)
    try:
      module = importlib.import_module('QtMade')
      self.assertEqual(module.__all__, ('QThing', 'Space'))
      self.assertEqual(module.__qt_space__, '')
      space = module.Space
      self.assertEqual(space.__qt_space__, 'Space')
      self.assertEqual(
          space.__all__, ('Shade', 'Shades', 'Dark', 'Light'))
      self.assertEqual(space.Light, 2)
      self.assertIs(space.Shades, space.Shade)
      self.assertEqual(space.Dark, space.Shade.Dark)
      self.assertEqual(module.QThing.__name__, 'QThing')
      found = dict()
      exec('from QtMade.Space import *', found)
      self.assertEqual(found['Dark'], 1)
      with self.assertRaises(AttributeError):
        getattr(space, 'Bright')
    finally:
      sys.path.remove(self.work)
      for name in [*sys.modules]:
        if name == 'QtMade' or name.startswith('QtMade.'):
          sys.modules.pop(name, None)

  def test_enumerating_class_a_hand_wrote_stays_listed(self) -> None:
    """An enumerating class a hand wrote whole, of members Qt writes in
    a namespace without one, as 'ReduceQueueLimits' of QtConcurrent, is
    listed again with its members from the package in the folder of
    'ClassGenerator.setKeptFolder'; one 'EnumGenerator' wrote there, and
    now writes no more, is not."""
    heading = ['"""Made."""', 'from __future__ import annotations']
    kept = PackageGenerator.writeText(
        heading, 'cutienator.QtSpaced', '', (),
        (('Limits', '_limits'), ('Gone', '_gone')),
        (('Low', 'Limits'), ('Lost', 'Gone')), (), (), dict())
    self._put('kept', 'QtSpaced', '__init__.py', text=kept)
    self._put('kept', 'QtSpaced', '_limits.py', text=BY_HAND)
    self._put(
        'kept', 'QtSpaced', '_gone.py', text=GENERATED % 'EnumGenerator')
    ClassGenerator.setKeptFolder(os.path.join(self.work, 'kept'))
    generator = self._generator('QtSpaced')
    self.assertEqual(
        generator.getEnumeratingEntries(''), (('Limits', '_limits'),))
    self.assertEqual(generator.getMemberEntries(''), (('Low', 'Limits'),))
    text = generator.getPackageText()
    self.assertIn("'Limits': '_limits',", text)
    self.assertIn("'Low': 'Limits',", text)
    self.assertNotIn('Gone', text)
    self.assertIn('_limits.py', generator.getKnownFiles())

  def test_class_a_hand_wrote_inside_a_class_file(self) -> None:
    """A class a hand wrote inside a class file ClassGenerator writes,
    which the tree knows nothing of, goes by what its own body says in
    '__qt_class__', and the table of late names has it (the ledger's
    P71); one whose body names no class of Qt is not listed, nor is
    anything without a folder set by 'ClassGenerator.setKeptFolder'."""
    text = '\n'.join((
        '"""Made."""',
        '#  Written by dev_tooling.ClassGenerator. Changes made here are',
        "#  lost, save 'walker', kept by hand.",
        'class QThing:',
        "  __qt_class__ = 'QNs::QThing'",
        '',
        '  class walker:',
        "    __qt_class__ = 'QNs::QThing::walker'",
        '',
        '  class helper:',
        '    pass',
        ''))
    self._put('kept', 'QtSpaced', 'QNs', '_q_thing.py', text=text)
    generator = self._generator('QtSpaced', cls=_Spaced)
    generator.setCuteNames(
        ('QtSpaced', 'QNs::QThing'), ('QtSpaced', 'QNs::QInner::QDeep'))
    before = generator.getLateNames('QNs')
    self.assertEqual(before, {('_q_thing', 'QThing'): 'QNs.QThing'})
    ClassGenerator.setKeptFolder(os.path.join(self.work, 'kept'))
    after = generator.getLateNames('QNs')
    self.assertEqual(after, {
        ('_q_thing', 'QThing'): 'QNs.QThing',
        ('_q_thing', 'QThing.walker'): 'QNs.QThing.walker'})
    self.assertEqual([*after], sorted(after))

  def test_a_long_name_takes_two_lines(self) -> None:
    """The line that shows a type checker a class of a long name, as
    'QNormalDiffuseSpecularMapMaterial' of Qt3DExtras, takes two lines,
    so no line of the package is longer than 77 letters."""
    name = 'QNormalDiffuseSpecularMapMaterial'
    stem = '_q_normal_diffuse_specular_map_material'
    heading = ['"""Made."""', 'from __future__ import annotations']
    lines = PackageGenerator.writeText(
        heading, 'cutienator.QtMade', '', ((name, stem),), (), (), (), (),
        dict()).split('\n')
    for line in lines:
      self.assertLessEqual(len(line), 77, line)
    self.assertIn('  from .%s import (' % stem, lines)
    self.assertIn('      %s)' % name, lines)

  def test_two_things_of_one_name_are_refused(self) -> None:
    """A package cannot hold a class and a member of one name, nor a
    member whose enumerating class it does not list."""
    heading = ['"""Made."""', 'from __future__ import annotations']
    with self.assertRaises(ValueError):
      PackageGenerator.writeText(
          heading, 'QtMade', '', (('Dark', '_dark'),),
          (('Shade', '_shade'),), (('Dark', 'Shade'),), (), (), dict())
    with self.assertRaises(ValueError):
      PackageGenerator.writeText(
          heading, 'QtMade', '', (), (), (('Dark', 'Shade'),), (), (),
          dict())


if __name__ == '__main__':
  unittest.main()
