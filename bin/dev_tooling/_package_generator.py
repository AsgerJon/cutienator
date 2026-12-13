"""PackageGenerator writes the package of one part of Qt: the file that
says which cute classes the part has, and in which file each is."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
import re
import textwrap
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import CuteName, DependencyTree, NamespaceGenerator
from . import TopEnumGenerator
from ._class_generator import ClassGenerator
from .class_tables import LISTED_FIRST

#  The width of a line of code; an entry of '__late_names__' longer than
#  that takes three lines.
_WIDTH = 77

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  Key = Tuple[str, str]
  Entries = Tuple[Tuple[str, str], ...]


class PackageGenerator:
  """
  Writes the package of one part of Qt, the '__init__.py' of its folder
  in cutienator, as 'cutienator/QtWidgets/__init__.py'. The package
  says every name the part has, and in which file each is: the cute
  classes, and the names Qt has for the kinds of list that hold one, as
  'QObjectList'. A class is brought in the first time it is asked for,
  with the files it needs and no others, so bringing in the package
  costs nothing.

    generator = PackageGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName('QtWidgets')
    generator.setCuteNames(('QtCore', 'QObject'), ...)
    generator.setWorkFolder('/some/folder/cutienator')
    generator.getEntries()       # (('QWidget', '_q_widget'), ...)
    generator.getPackageText()   # the text of the file
    generator.write()            # writes '.../QtWidgets/__init__.py'

  You provide
  -----------

  - 'setDependencyTree': the tree of the parts of Qt. Required.
  - 'setPartName': the part of Qt, as 'QtWidgets'. Required.
  - 'setCuteNames': every class of Qt that has, or is about to get, a
    cute class, each by its part and its name, as for 'ClassGenerator'.
    Required.
  - 'setWorkFolder': the folder of the package 'cutienator'. Required.

  What it writes
  --------------

  One text for the package of a part and for the package of a namespace
  inside it, see 'writeText' (his rule of 2026-12-13: a namespace of
  C++ is a package, each class and each enumerating class in a file of
  its own there, and '__all__' lists everything public):

  - '__all__', every public name of the package: its cute classes, its
    enumerating classes with the names Qt has for their combinations,
    the members C++ has as names of the package itself, as
    'Qt.AlignLeft' and 'QtDebugMsg', and the namespaces right inside
    it.
  - Under 'if TYPE_CHECKING:', the import of each, for a type checker.
    Python never runs those lines.
  - Under 'else:', the tables: '__class_files__', the file of each cute
    class; '__enumerating_files__', the file of each enumerating class;
    '__member_classes__', the enumerating class of each member;
    '__space_packages__', the namespaces right inside, each a package
    of its own; '__also_in__', the same namespace in the other parts
    that write in it; and '__late_names__', the name each class of the
    package goes by where it is not the name of its class statement,
    as 'Qt3DCore.QEntity' for 'QEntity'; see 'getLateNames'. Python
    brings in a package before any file in it, so
    'MetaCute.getLateName' finds the table there before the body of
    any class of the package runs.
  - A '__getattr__' of the module that brings in the file of a name the
    first time the name is asked for, as 'from cutienator.QtWidgets
    import QWidget', and keeps what it gave.
  - A namespace that has the name of its part, as 'QtConcurrent' and
    'Qt3DCore', is the package of that part: what Qt writes in it is
    listed by the package of the part, beside what Qt writes in no
    namespace. See 'CuteName.getSpaceFolders'.

  What to expect
  --------------

  - The names come in this order: first those of 'LISTED_FIRST', which
    no generator of classes writes; then each name the package of the
    folder of 'ClassGenerator.setKeptFolder' lists whose class file
    there a hand wrote whole, as 'QFuture'; then each cute class Qt
    writes in no class, in the order the tree makes them; then the
    names of the lists. A class Qt writes inside another is not listed:
    it is found through the class around it.
  - The docstring of a package written before is kept as it is, since
    a person may have chosen its example; so is that of the package of
    the folder of 'ClassGenerator.setKeptFolder', where the folder of
    this one has none yet. A new package gets one.
  - A part with no name left to list, no cute class and no namespace,
    gets a package listing nothing, under a new docstring, see
    'getEmptyHeading', so that the package written before, which names
    files now gone, is replaced.
  - An enumerating class a hand wrote whole, of members Qt writes in a
    namespace without one, is listed with its members from the package
    written before; see 'getKeptEnumerating'.
  - 'getStaleFiles' names each file of the dev tooling in the folder,
    however deep, that neither the package nor the package of one of
    its namespaces lists any longer, and the package of each namespace
    the part no longer has. A file a hand wrote whole is never named.
    'getMissingFiles' names each class a package lists whose file is
    not in its folder. Nothing is removed.
  - The getters decide and write nothing. Only 'write' touches a file,
    and it replaces the file whole.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _isWrittenByHand(path: str) -> bool:
    """Says whether a hand wrote a file whole: its first comment names
    no generator of the dev tooling; see 'ClassGenerator.readHeading'."""
    with open(path) as file:
      writer, _ = ClassGenerator.readHeading(file.read())
    return writer == 'hand'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  __dependency_tree__ = None  # type: Optional[DependencyTree]
  __part_name__ = None  # type: Optional[str]
  __cute_names__ = None  # type: Optional[Tuple[Key, ...]]
  __work_folder__ = None  # type: Optional[str]
  __package_entries__ = None  # type: Optional[Entries]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDependencyTree(self) -> DependencyTree:
    """
    Gives the tree of the parts of Qt.

    Provided by you, through 'setDependencyTree'.

    Raises
    ------

    MissingVariable
      'setDependencyTree' has not been called.
    """
    if self.__dependency_tree__ is None:
      raise MissingVariable(self, '__dependency_tree__', DependencyTree)
    return self.__dependency_tree__

  def getPartName(self) -> str:
    """
    Gives the part of Qt, as 'QtWidgets'.

    Provided by you, through 'setPartName'.

    Raises
    ------

    MissingVariable
      'setPartName' has not been called.
    """
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    return self.__part_name__

  def getCuteNames(self) -> Tuple[Key, ...]:
    """
    Gives every class of Qt that has, or is about to get, a cute class,
    each by its part and its name.

    Provided by you, through 'setCuteNames'.

    Raises
    ------

    MissingVariable
      'setCuteNames' has not been called.
    """
    if self.__cute_names__ is None:
      raise MissingVariable(self, '__cute_names__', tuple)
    return self.__cute_names__

  def getWorkFolder(self) -> str:
    """
    Gives the folder of the package 'cutienator'.

    Provided by you, through 'setWorkFolder'.

    Raises
    ------

    MissingVariable
      'setWorkFolder' has not been called.
    """
    if self.__work_folder__ is None:
      raise MissingVariable(self, '__work_folder__', str)
    return self.__work_folder__

  def getPackageFolder(self) -> str:
    """Gives the folder of the package of the part, in cutienator, as
    '.../cutienator/QtWidgets'."""
    return os.path.join(self.getWorkFolder(), self.getPartName())

  def getPackageFile(self) -> str:
    """Gives the path of the file 'write' writes, the '__init__.py' of
    the package of the part."""
    return os.path.join(self.getPackageFolder(), '__init__.py')

  def _createClassGenerator(self, className: str) -> ClassGenerator:
    """Gives a 'ClassGenerator' of a class of the part, set up as this
    generator is."""
    generator = ClassGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    generator.setPartName(self.getPartName())
    generator.setClassName(className)
    generator.setCuteNames(*self.getCuteNames())
    return generator

  def getClassNames(self) -> Tuple[str, ...]:
    """
    Gives the cute classes of the part that Qt writes in no class, in
    the order the tree makes them: those the package lists. A class Qt
    writes inside another is found through that class.
    """
    tree, partName = self.getDependencyTree(), self.getPartName()
    cuteKeys = {*self.getCuteNames()}
    return (*(
        name for part, name in tree.getMakeOrder()
        if part == partName and '::' not in name
        and (part, name) in cuteKeys),)

  def _createViewer(self) -> ClassGenerator:
    """Gives a 'ClassGenerator' of the part, of no class, which says what
    a name of Qt is, a class or a namespace; see 'CuteName'."""
    viewer = ClassGenerator()
    viewer.setDependencyTree(self.getDependencyTree())
    viewer.setPartName(self.getPartName())
    viewer.setCuteNames(*self.getCuteNames())
    return viewer

  def getSpaceClasses(self) -> Dict[str, Tuple[str, ...]]:
    """
    Gives, for each namespace of the part, the cute classes Qt writes
    right inside it and inside no class, in the order the tree makes
    them: {'Qt3DCore': ('Qt3DCore::QNode', 'Qt3DCore::QEntity', ...)}.
    """
    tree, partName = self.getDependencyTree(), self.getPartName()
    cuteKeys, viewer = {*self.getCuteNames()}, self._createViewer()
    found = dict()  # type: Dict[str, List[str]]
    for part, name in tree.getMakeOrder():
      if part != partName or '::' not in name or (
          (part, name) not in cuteKeys):
        continue
      cuteName = viewer.getCuteName(name)
      if not cuteName.isNested():
        found.setdefault(cuteName.getSpaceName(), []).append(name)
    return {space: (*names,) for space, names in found.items()}

  def getEnumSpaces(self) -> Tuple[str, ...]:
    """Gives each namespace Qt writes enums directly in, in the part,
    in alphabetical order, as 'Qt' for QtCore and 'QSsl' for QtNetwork;
    see 'DependencyTree.getEnumSpaces'."""
    return self.getDependencyTree().getEnumSpaces(self.getPartName())

  def _createTopEnumGenerator(self) -> TopEnumGenerator:
    """Gives the 'TopEnumGenerator' of the file of the enums Qt writes at
    the top of the part, with the same tree and folder."""
    generator = TopEnumGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    generator.setPartName(self.getPartName())
    generator.setWorkFolder(self.getWorkFolder())
    return generator

  def _createNamespaceGenerator(self, spaceName: str) -> NamespaceGenerator:
    """Gives the 'NamespaceGenerator' of the file of the enums one
    namespace has in the part, with the same tree and folder."""
    generator = NamespaceGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    generator.setPartName(self.getPartName())
    generator.setNamespaceName(spaceName)
    generator.setWorkFolder(self.getWorkFolder())
    return generator

  def getSpaceNames(self) -> Tuple[str, ...]:
    """
    Gives every namespace of the part that is a package, in alphabetical
    order: each that holds a cute class, each that Qt writes enums
    directly in, as 'Qt' and 'QSsl', and each namespace around those,
    as 'QV4' around 'QV4::Heap'. The namespace that has the name of the
    part is among them where the part has it; its package is that of
    the part.
    """
    spaces = [*self.getSpaceClasses(), *self.getEnumSpaces()]
    found = set()
    for space in spaces:
      pieces = space.split('::')
      found.update('::'.join(pieces[:n]) for n in range(1, len(pieces) + 1))
    return (*sorted(found),)

  def getSpaceFolders(self, spaceName: str) -> Tuple[str, ...]:
    """Gives the folders of the package of a namespace of the part,
    inside the folder of the part; none for no namespace, and none for
    the namespace that has the name of the part. See
    'CuteName.getSpaceFolders'."""
    return CuteName.getSpaceFolders(self.getPartName(), spaceName)

  def getFolderSpaces(self) -> Tuple[str, ...]:
    """Gives each namespace of the part that has a folder of its own,
    in alphabetical order: every one of 'getSpaceNames' but the one
    that has the name of the part."""
    partName = self.getPartName()
    return (*(n for n in self.getSpaceNames() if n != partName),)

  def getInnerSpaces(self, spaceName: str) -> Tuple[str, ...]:
    """
    Gives the own name of each namespace whose folder lies right inside
    the package of a namespace, in alphabetical order; right inside the
    package of the part for ''. The package of the part holds the
    namespaces Qt writes in no namespace, and those right inside the
    namespace that has the name of the part, as 'Render' of
    'Qt3DRender::Render' in Qt3DRender.
    """
    folders = self.getSpaceFolders(spaceName)
    found = []  # type: List[str]
    for name in self.getFolderSpaces():
      inner = self.getSpaceFolders(name)
      if inner[:-1] == folders and inner[-1] not in found:
        found.append(inner[-1])
    return (*found,)

  def getSpaceFile(self, spaceName: str) -> str:
    """Gives the path of the '__init__.py' of the package of a namespace
    of the part, as '.../cutienator/QtQml/QV4/Heap/__init__.py'; that
    of the part itself for the namespace that has its name."""
    return os.path.join(
        self.getPackageFolder(), *self.getSpaceFolders(spaceName),
        '__init__.py')

  def getEntries(self) -> Entries:
    """
    Gives every cute class the package of the part lists that Qt writes
    in no namespace, and every kind of list Qt gave a name, each with
    the stem of its file, as ('QWidget', '_q_widget'), in the order
    written.

    Decided for you, at the first call, and kept.
    """
    if self.__package_entries__ is not None:
      return self.__package_entries__
    entries = [*LISTED_FIRST.get(self.getPartName(), ())]
    for entry in self.getKeptEntries():
      if entry not in entries:
        entries.append(entry)
    generators = [
        self._createClassGenerator(name) for name in self.getClassNames()]
    for generator in generators:
      className = generator.getClassName()
      entry = (className, generator.getFileStem(className))
      if entry not in entries:
        entries.append(entry)
    #  A kind of list Qt gave a name is found in the file of its class.
    for generator in generators:
      stem = generator.getFileStem(generator.getClassName())
      entries.extend((name, stem) for name in generator.getNamedLists())
    self.__package_entries__ = (*entries,)
    return self.__package_entries__

  def getSpaceEntries(self, spaceName: str) -> Entries:
    """Gives every cute class Qt writes right inside a namespace of the
    part and inside no class, each by the name Python has for it and
    the stem of its file, as ('QEntity', '_q_entity') for
    'Qt3DCore::QEntity', in the order the tree makes them."""
    viewer = self._createViewer()
    return (*(
        (viewer.getCuteName(name).getPythonName(), viewer.getFileStem(name))
        for name in self.getSpaceClasses().get(spaceName, ())),)

  def getClassEntries(self, spaceName: str) -> Entries:
    """
    Gives every cute class the package of a namespace lists, each with
    the stem of its file; those of the package of the part for '': what
    'getEntries' gives, and then the classes of the namespace that has
    the name of the part.

    Raises
    ------

    ValueError
      The namespace has the name of the part: its package is that of
      the part, asked for with ''.
    """
    partName = self.getPartName()
    if spaceName == partName:
      infoSpec = """The namespace '%s' is the package of the part itself;
      ask for the names of ''."""
      raise ValueError(' '.join((infoSpec % partName).split()))
    if spaceName:
      return self.getSpaceEntries(spaceName)
    return (*self.getEntries(), *self.getSpaceEntries(partName))

  def _getEnumeratingGenerators(self, spaceName: str) -> List[Any]:
    """Gives the generators of the enumerating classes whose files lie
    in the package of a namespace, each a 'TopEnumGenerator' or a
    'NamespaceGenerator'; for '', that of the top of the part and that
    of the namespace that has the name of the part."""
    partName, enumSpaces = self.getPartName(), self.getEnumSpaces()
    generators = []  # type: List[Any]
    if not spaceName:
      generators.append(self._createTopEnumGenerator())
      if partName in enumSpaces:
        generators.append(self._createNamespaceGenerator(partName))
    elif spaceName in enumSpaces:
      generators.append(self._createNamespaceGenerator(spaceName))
    return generators

  def getEnumeratingEntries(self, spaceName: str) -> Entries:
    """Gives every enumerating class the package of a namespace lists,
    and every name Qt has for the combinations of one, each with the
    stem of its file, as ('AlignmentFlag', '_alignment_flag'); those of
    the package of the part for ''. After those 'EnumGenerator' writes
    come those a hand wrote; see 'getKeptEnumerating'."""
    entries = []  # type: List[Tuple[str, str]]
    for generator in self._getEnumeratingGenerators(spaceName):
      entries.extend(generator.getEntries())
    for entry in self.getKeptEnumerating(spaceName)[0]:
      if entry not in entries:
        entries.append(entry)
    return (*entries,)

  def getMemberEntries(self, spaceName: str) -> Entries:
    """Gives every member C++ has as a name of a namespace itself, each
    with the name of its enumerating class, as ('AlignLeft',
    'AlignmentFlag'); those of the package of the part for ''. After
    those of the enumerating classes 'EnumGenerator' writes come those
    of the ones a hand wrote; see 'getKeptEnumerating'."""
    members = []  # type: List[Tuple[str, str]]
    for generator in self._getEnumeratingGenerators(spaceName):
      members.extend(generator.getMembers())
    for entry in self.getKeptEnumerating(spaceName)[1]:
      if entry not in members:
        members.append(entry)
    return (*members,)

  def getKeptEnumerating(self, spaceName: str) -> Tuple[Entries, Entries]:
    """
    Gives each enumerating class the package of a namespace in the
    folder of 'ClassGenerator.setKeptFolder' lists whose file there a
    hand wrote whole, its first comment naming no generator, with the
    stem of its file, as ('ReduceQueueLimits', '_reduce_queue_limits')
    of QtConcurrent; and each member that package hands out of one of
    those, with the name of its enumerating class. Of the package of
    the part for ''. No generator writes these: Qt writes the enum
    without a name in the namespace, so the tree has no enum of it, and
    the package lists them all the same, as it does the class files a
    hand wrote whole; see 'getKeptEntries'. Nothing where no folder is
    set or it has no such package.
    """
    folder = ClassGenerator.getKeptFolder()
    if folder is None:
      return (), ()
    here = os.path.join(
        folder, self.getPartName(), *self.getSpaceFolders(spaceName))
    path = os.path.join(here, '__init__.py')
    if not os.path.isfile(path):
      return (), ()
    with open(path) as file:
      text = file.read()
    listed = dict()  # type: Dict[str, Dict[str, str]]
    for node in ast.walk(ast.parse(text, path)):
      if not isinstance(node, ast.Assign):
        continue
      for one in node.targets:
        name = getattr(one, 'id', None)
        if name in ('__enumerating_files__', '__member_classes__'):
          listed[name] = ast.literal_eval(node.value)
    entries = []  # type: List[Tuple[str, str]]
    for name, stem in listed.get('__enumerating_files__', dict()).items():
      enumFile = os.path.join(here, '%s.py' % stem)
      if os.path.isfile(enumFile) and self._isWrittenByHand(enumFile):
        entries.append((name, stem))
    kept = {name for name, _ in entries}
    members = [
        (member, owner) for member, owner in listed.get(
            '__member_classes__', dict()).items() if owner in kept]
    return (*entries,), (*members,)

  def getAlsoIn(self, spaceName: str) -> Tuple[str, ...]:
    """
    Gives the package of the same namespace in each other part that
    writes a cute class in it, as 'Qt3DRender' in Qt3DRender and in
    Qt3DQuickScene2D, each as the package of this one reaches it,
    '...Qt3DQuickScene2D.Qt3DRender': a name the package of this
    namespace does not hold is asked of theirs. None for '', unless the
    part has a namespace of its own name.
    """
    partName = self.getPartName()
    spaceName = spaceName or (
        partName if partName in self.getSpaceNames() else '')
    if not spaceName:
      return ()
    others = sorted({
        otherPart for otherPart, name in self.getCuteNames()
        if otherPart != partName and name.startswith(spaceName + '::')})
    up = '.' * (len(self.getSpaceFolders(spaceName)) + 2)
    return (*(
        '%s%s' % (up, '.'.join(
            (other, *CuteName.getSpaceFolders(other, spaceName))))
        for other in others),)

  def _getKeptPackageFile(self) -> Optional[str]:
    """Gives the path of the package of the part in the folder of
    'ClassGenerator.setKeptFolder', where there is one; else None."""
    folder = ClassGenerator.getKeptFolder()
    if folder is None:
      return None
    path = os.path.join(folder, self.getPartName(), '__init__.py')
    return path if os.path.isfile(path) else None

  def getKeptEntries(self) -> Tuple[Tuple[str, str], ...]:
    """
    Gives each name the package of the part in the folder of
    'ClassGenerator.setKeptFolder' lists in its '__class_files__' whose
    class file there a hand wrote whole, its first comment naming no
    generator, as ('QFuture', '_q_future'), in the order listed there:
    no generator writes these, and the package lists them all the same.
    Nothing where no folder is set or it has no package of the part.
    """
    path = self._getKeptPackageFile()
    if path is None:
      return ()
    with open(path) as file:
      text = file.read()
    listed = dict()  # type: Dict[str, str]
    for node in ast.walk(ast.parse(text, path)):
      if isinstance(node, ast.Assign) and any(
          getattr(one, 'id', None) == '__class_files__'
          for one in node.targets):
        listed = ast.literal_eval(node.value)
    folder = os.path.dirname(path)
    found = []  # type: List[Tuple[str, str]]
    for name, stem in listed.items():
      classFile = os.path.join(folder, '%s.py' % stem)
      if not os.path.isfile(classFile):
        continue
      with open(classFile) as file:
        writer, _ = ClassGenerator.readHeading(file.read())
      if writer == 'hand':
        found.append((name, stem))
    return (*found,)

  def getLateNames(self, spaceName: str = '') -> Dict[Key, str]:
    """
    Gives the name each cute class of the package of a namespace goes
    by where it is not the name of its class statement, by the stem of
    its file and its qualified name, in alphabetical order:
    {('_q_entity', 'QEntity'): 'Qt3DCore.QEntity'}; those of the
    package of the part for ''. The package writes it as
    '__late_names__', and 'MetaCute.getLateName' reads it there.

    A class goes by the name a 'WAIT' names it by: the name Qt has for
    it with dots for '::', and where another part of Qt has a class of
    that name too, its part before a colon, as 'QtCharts:QBarSeries'.
    That is what its body says, in '__qt_class__' and '__qt_part__',
    as ClassText writes them. A class written inside another goes by
    the dotted name of both, as 'QFont.Tag', and so does a class of a
    namespace, as 'Qt3DCore.QEntity'. The file a hand wrote whole in
    the folder of 'ClassGenerator.setKeptFolder' is read for its
    classes instead; see 'getKeptEntries'.
    """
    tree, partName = self.getDependencyTree(), self.getPartName()
    shared, viewer = tree.getSharedNames(), self._createViewer()
    folders = self.getSpaceFolders(spaceName)
    kept, keptNames = (set(), dict()) if folders else (
        self._getKeptLateNames())
    found = dict(keptNames)  # type: Dict[Key, str]
    stems = set()  # type: Set[str]
    for part, name in self.getCuteNames():
      if part != partName:
        continue
      cuteName = viewer.getCuteName(name)
      if self.getSpaceFolders(cuteName.getSpaceName()) != folders:
        continue
      stem = viewer.getFileStem(name)
      if stem in kept:
        continue
      stems.add(stem)
      lateName = name.replace('::', '.')
      if name in shared:
        lateName = '%s:%s' % (partName, lateName)
      if lateName != cuteName.getPythonName():
        found[stem, cuteName.getLocalName()] = lateName
    #  A class a hand wrote inside a class file, which the tree knows
    #  nothing of, goes by what its own body says as well.
    for key, lateName in self._getInnerHandLateNames(folders, stems):
      found.setdefault(key, lateName)
    return {key: found[key] for key in sorted(found)}

  def _getInnerHandLateNames(
      self,
      folders: Tuple[str, ...],
      stems: Set[str],
  ) -> List[Tuple[Key, str]]:
    """
    Gives the name each class goes by that a hand wrote inside a class
    file ClassGenerator writes, by the stem of the file and its
    qualified name, read from the bodies of the class files in the
    folder of 'ClassGenerator.setKeptFolder': a class inside another
    whose own '__qt_class__' names it, as the hand's
    'QByteArray.const_reverse_iterator', C++'s 'std::reverse_iterator',
    which the tree has as no class. 'getLateNames' takes each the tree
    did not give already. Nothing where no folder is set.

    Parameters
    ----------

    folders : Tuple[str, ...]
      The folders of the package of the namespace, inside the folder of
      the part; see 'getSpaceFolders'.

    stems : Set[str]
      The stems of the class files of that package.
    """
    keptFolder = ClassGenerator.getKeptFolder()
    if keptFolder is None:
      return []
    found = []  # type: List[Tuple[Key, str]]
    for stem in sorted(stems):
      classFile = os.path.join(
          keptFolder, self.getPartName(), *folders, '%s.py' % stem)
      if not os.path.isfile(classFile):
        continue
      with open(classFile) as file:
        text = file.read()
      #  Only a class inside another names its class of Qt this deep.
      if re.search(r"^ {4,}__qt_class__ = ", text, re.M) is None:
        continue
      body = ast.parse(text, classFile).body
      for qualName, lateName in self._readLateNames(body, ()):
        if '.' in qualName:
          found.append(((stem, qualName), lateName))
    return found

  def _getKeptLateNames(self) -> Tuple[Set[str], Dict[Key, str]]:
    """Gives the stem of each file a hand wrote whole, as
    'getKeptEntries' names them, and the name each class of those files
    goes by where it is not the name of its class statement, read from
    the bodies; see 'getLateNames'."""
    path = self._getKeptPackageFile()
    if path is None:
      return set(), dict()
    folder = os.path.dirname(path)
    stems, found = set(), dict()  # type: Set[str], Dict[Key, str]
    for _, stem in self.getKeptEntries():
      stems.add(stem)
      classFile = os.path.join(folder, '%s.py' % stem)
      with open(classFile) as file:
        body = ast.parse(file.read(), classFile).body
      for qualName, lateName in self._readLateNames(body, ()):
        found[stem, qualName] = lateName
    return stems, found

  @classmethod
  def _readLateNames(
      cls,
      body: List[ast.stmt],
      outer: Tuple[str, ...],
  ) -> List[Tuple[str, str]]:
    """Gives the qualified name and the late name of each class a
    body of a file writes, however deep, whose own '__qt_class__' and
    '__qt_part__' say a late name other than the name of its class
    statement."""
    found = []  # type: List[Tuple[str, str]]
    for node in body:
      if isinstance(node, ast.If):
        found.extend(cls._readLateNames(node.body, outer))
        found.extend(cls._readLateNames(node.orelse, outer))
      if not isinstance(node, ast.ClassDef):
        continue
      qualName = (*outer, node.name)
      said = dict()  # type: Dict[str, str]
      for line in node.body:
        if isinstance(line, ast.Assign) and len(line.targets) == 1:
          target, value = line.targets[0], line.value
          if isinstance(target, ast.Name) and isinstance(
              value, ast.Constant) and isinstance(value.value, str):
            said[target.id] = value.value
      if '__qt_class__' in said:
        lateName = said['__qt_class__'].replace('::', '.')
        if '__qt_part__' in said:
          lateName = '%s:%s' % (said['__qt_part__'], lateName)
        if lateName != node.name:
          found.append(('.'.join(qualName), lateName))
      found.extend(cls._readLateNames(node.body, qualName))
    return found

  @staticmethod
  def writeLateNames(lateNames: Dict[Key, str]) -> List[str]:
    """
    Gives the lines of the package that bind '__late_names__', under
    'else:': the name each class of the package goes by, as
    'getLateNames' gives it. An entry too long for one line takes
    three.
    """
    infoSpec = """The name each class of the package goes by where it is
    not the name of its class statement, by its file and its qualified
    name, as a 'WAIT' names it; see 'MetaCute.getLateName'."""
    about = ' '.join(infoSpec.split())
    lines = ['  #  %s' % line for line in textwrap.wrap(about, _WIDTH - 5)]
    if not lateNames:
      lines.append('  __late_names__ = {}')
      return lines
    lines.append('  __late_names__ = {')
    for (stem, qualName), lateName in lateNames.items():
      line = "      ('%s', '%s'): '%s'," % (stem, qualName, lateName)
      if len(line) <= _WIDTH:
        lines.append(line)
        continue
      lines.extend((
          "      ('%s'," % stem,
          "       '%s'):" % qualName,
          "          '%s'," % lateName,
      ))
    lines.append('  }')
    return lines

  @staticmethod
  def _writeTable(name: str, pairs: Entries, about: str) -> List[str]:
    """Gives the lines that bind one table of a package, under 'else:',
    after a comment that says what it is."""
    lines = ['  #  %s' % line for line in textwrap.wrap(about, _WIDTH - 5)]
    if not pairs:
      lines.append('  %s = {}' % name)
      return lines
    lines.append('  %s = {' % name)
    for key, value in pairs:
      line = "      '%s': '%s'," % (key, value)
      if len(line) > _WIDTH:
        lines.extend(("      '%s':" % key, "          '%s'," % value))
        continue
      lines.append(line)
    lines.append('  }')
    return lines

  @staticmethod
  def _writeNames(
      name: str,
      names: Tuple[str, ...],
      about: str,
  ) -> List[str]:
    """Gives the lines that bind one tuple of names of a package, under
    'else:', after a comment that says what it is."""
    lines = ['  #  %s' % line for line in textwrap.wrap(about, _WIDTH - 5)]
    if not names:
      lines.append('  %s = ()' % name)
      return lines
    lines.append('  %s = (' % name)
    lines.extend("      '%s'," % one for one in names)
    lines.append('  )')
    return lines

  @classmethod
  def writeText(
      cls,
      heading: List[str],
      dotted: str,
      qtSpace: str,
      classes: Entries,
      enumerating: Entries,
      members: Entries,
      spaces: Tuple[str, ...],
      alsoIn: Tuple[str, ...],
      lateNames: Dict[Key, str],
  ) -> str:
    """
    Gives the whole text of the '__init__.py' of a package of
    cutienator that holds what Qt writes in a part or in a namespace:
    the one text both have. 'getPackageText' and 'getSpaceText' call
    this with what the tree says.

    Parameters
    ----------

    heading : List[str]
      The lines at the top, the docstring through 'from __future__
      import annotations'.

    dotted : str
      The package as Python names it, as 'cutienator.QtCore.Qt'.

    qtSpace : str
      The namespace of Qt the package stands for, as Qt writes it, as
      'Qt' or 'Qt3DRender::Render'; for the package of a part, the
      namespace of its own name where Qt has one, else ''.

    classes : Entries
      Each cute class, and each kind of list Qt gave a name, with the
      stem of its file in the folder of the package.

    enumerating : Entries
      Each enumerating class, and each name Qt has for the combinations
      of one, with the stem of its file.

    members : Entries
      Each member C++ has as a name of the namespace itself, with the
      name of its enumerating class.

    spaces : Tuple[str, ...]
      The namespaces whose packages lie right inside this one.

    alsoIn : Tuple[str, ...]
      The package of the same namespace in each other part that writes
      in it, as this package reaches it.

    lateNames : Dict[Key, str]
      See 'getLateNames'.

    Raises
    ------

    ValueError
      Two things of the package have one name, or a member names an
      enumerating class that is not listed.
    """
    names = [
        *(name for name, _ in classes), *(name for name, _ in enumerating),
        *(name for name, _ in members), *spaces]
    seen = set()  # type: Set[str]
    for name in names:
      if name in seen:
        infoSpec = """The package '%s' would hold two things named '%s'."""
        raise ValueError(infoSpec % (dotted, name))
      seen.add(name)
    listed = {name for name, _ in enumerating}
    for member, owner in members:
      if owner not in listed:
        infoSpec = """The member '%s' of the package '%s' names the
        enumerating class '%s', which the package does not list."""
        info = infoSpec % (member, dotted, owner)
        raise ValueError(' '.join(info.split()))
    shown = names[0] if names else ''
    lines = ['', 'import importlib', 'from typing import TYPE_CHECKING', '']
    if names:
      lines.append('__all__ = (')
      lines.extend("    '%s'," % name for name in names)
      lines.extend((')', ''))
    else:
      lines.extend(('__all__ = ()', ''))
    #  The cute things, for whoever reads the file without running it.
    lines.append('if TYPE_CHECKING:  # pragma: no cover, no mutate')
    lines.append('  from typing import Any, List')
    shownLines = []  # type: List[str]
    for name, stem in (*classes, *enumerating):
      line = '  from .%s import %s' % (stem, name)
      if len(line) > _WIDTH:
        #  As 'QNormalDiffuseSpecularMapMaterial' of Qt3DExtras.
        shownLines.extend(('  from .%s import (' % stem, '      %s)' % name))
        continue
      shownLines.append(line)
    shownLines.extend('  from . import %s' % name for name in spaces)
    if shownLines:
      lines.extend(('', *shownLines))
    if members:
      lines.append('')
      for member, owner in members:
        line = '  %s = %s.%s' % (member, owner, member)
        if len(line) > _WIDTH:
          line = '  %s = (\n      %s.%s)' % (member, owner, member)
        lines.extend(line.split('\n'))
    #  The ugly things, for Python when it runs.
    lines.append('else:')
    infoSpec = """The namespace of Qt this package stands for, as Qt
    writes it; '' for a part of Qt that has no namespace of its own
    name."""
    lines.extend('  #  %s' % line for line in textwrap.wrap(
        ' '.join(infoSpec.split()), _WIDTH - 5))
    lines.append("  __qt_space__ = '%s'" % qtSpace)
    lines.extend(cls._writeTable(
        '__class_files__', classes,
        'Where each class is: the file that is brought in the first time '
        'the class is asked for.'))
    lines.extend(cls._writeTable(
        '__enumerating_files__', enumerating,
        'Where each enumerating class is, the same way, and each name Qt '
        'has for the combinations of one.'))
    lines.extend(cls._writeTable(
        '__member_classes__', members,
        'The enumerating class of each member that C++ has as a name of '
        "this package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of "
        "'Qt::AlignmentFlag'."))
    lines.extend(cls._writeNames(
        '__space_packages__', spaces,
        'The namespaces right inside this package, each a package of its '
        'own.'))
    lines.extend(cls._writeNames(
        '__also_in__', alsoIn,
        'The same namespace in the other parts of Qt that write in it: a '
        'name this package does not hold is asked of theirs.'))
    lines.extend(cls.writeLateNames(lateNames))
    infoSpec = """Brings in a name of this package the first time it is
    asked for, as by 'from %s import %s'. Python calls this for a name the
    package does not hold yet. A class is brought in with its file, which
    brings in the files that class needs and no others. A namespace is a
    package of its own. A member of an enumerating class is taken from
    that class: C++ has it as a name of the package itself. What this
    gives is kept here for the next time."""
    about = ' '.join((infoSpec % (dotted, shown or 'QWidget')).split())
    lines.extend((
        '', '',
        '  def __getattr__(name: str) -> Any:',
        '    """',
        *('    %s' % line for line in textwrap.wrap(about, _WIDTH - 4)),
        '',
        '    Raises',
        '    ------',
        '',
        '    AttributeError',
        '      The package has nothing of that name.',
        '    """',
        '    if name in __space_packages__:',
        "      value = importlib.import_module('.%s' % name, __name__)",
        '    elif name in __class_files__:',
        '      fileName = __class_files__[name]',
        "      module = importlib.import_module('.%s' % fileName, __name__)",
        '      value = getattr(module, name)',
        '    elif name in __enumerating_files__:',
        '      fileName = __enumerating_files__[name]',
        "      module = importlib.import_module('.%s' % fileName, __name__)",
        '      value = getattr(module, name)',
        '    elif name in __member_classes__:',
        '      value = getattr(__getattr__(__member_classes__[name]), name)',
        '    else:',
        '      #  The same namespace in another part may hold it.',
        '      for other in __also_in__:',
        '        space = importlib.import_module(other, __name__)',
        '        if name in space.__dir__():',
        '          value = getattr(space, name)',
        '          break',
        '      else:',
        "        infoSpec = \"\"\"module '%s' has no attribute '%s'\"\"\"",
        '        raise AttributeError(infoSpec % (__name__, name)) '
        'from None',
        '    globals()[name] = value',
        '    return value',
        '', '',
        '  def __dir__() -> List[str]:',
        '    """Names everything of the package, brought in or not."""',
        '    return [*__all__]',
    ))
    return '%s\n%s\n' % ('\n'.join(heading), '\n'.join(lines))

  def getHeading(self) -> List[str]:
    """
    Gives the lines at the top of the file, its docstring through the
    line 'from __future__ import annotations'.

    The heading of a package written before is kept as it is, since a
    person may have chosen its example; so is that of the package of
    the folder of 'ClassGenerator.setKeptFolder', where the folder of
    this one has none yet. A new package gets one naming its first two
    classes.
    """
    marker = 'from __future__ import annotations'
    for packageFile in (self.getPackageFile(), self._getKeptPackageFile()):
      if packageFile is None or not os.path.isfile(packageFile):
        continue
      with open(packageFile) as file:
        held = file.read()
      if marker in held:
        return held[:held.index(marker) + len(marker)].split('\n')
    partName = self.getPartName()
    infoSpec = """The 'cutienator.%s' package provides the cute classes of
    the part of Qt named %s, under the name PySide6 has for it."""
    info = ' '.join((infoSpec % (partName, partName)).split())
    lines = ['"""', *textwrap.wrap(info, 72)]
    named = [name for name, _ in self.getEntries()][:2]
    if named:
      lines.extend(('', '  from cutienator.%s import %s' % (
          partName, ', '.join(named))))
    infoSpec = """A class is brought in the first time it is asked for,
    with the files it needs and no others. So bringing in the package
    costs nothing, and a program pays for the classes it uses."""
    lines.extend(('', *textwrap.wrap(' '.join(infoSpec.split()), 72)))
    lines.extend((
        '"""', '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen', marker))
    return lines

  def getPackageText(self) -> str:
    """
    Gives the whole text of the file of the package of the part, without
    writing it; see 'writeText'. A part with no name to list lists
    nothing, and its heading is always new then, since the one written
    before names classes the part no longer has.
    """
    partName = self.getPartName()
    classes = self.getClassEntries('')
    enumerating = self.getEnumeratingEntries('')
    spaces = self.getInnerSpaces('')
    heading = self.getHeading()
    if not classes and not enumerating and not spaces:
      heading = self.getEmptyHeading()
    qtSpace = partName if partName in self.getSpaceNames() else ''
    return self.writeText(
        heading, 'cutienator.%s' % partName, qtSpace, classes, enumerating,
        self.getMemberEntries(''), spaces, self.getAlsoIn(''),
        self.getLateNames(''))

  def getEmptyHeading(self) -> List[str]:
    """Gives the lines at the top of the file of a part with no name to
    list, no cute class and no namespace."""
    partName = self.getPartName()
    infoSpec = """cutienator has no cute class of the part of Qt named
    %s, and no namespace of it, so the package lists nothing. A name
    asked of it raises AttributeError, and 'from cutienator.%s import'
    of one raises ImportError."""
    info = ' '.join((infoSpec % (partName, partName)).split())
    return [
        '"""', *textwrap.wrap(info, 72), '"""',
        '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen',
        'from __future__ import annotations',
    ]

  def getSpaceHeading(self, spaceName: str) -> List[str]:
    """Gives the lines at the top of the file of the package of a
    namespace of the part, which says who wrote it."""
    entries = [
        *self.getClassEntries(spaceName),
        *self.getEnumeratingEntries(spaceName),
        *self.getMemberEntries(spaceName)]
    return self.writeSpaceHeading(
        self.getPartName(), spaceName, entries[0][0] if entries else '')

  @staticmethod
  def writeSpaceHeading(
      partName: str,
      spaceName: str,
      shown: str,
  ) -> List[str]:
    """Gives the lines at the top of the file of the package of a
    namespace of a part, which says who wrote it; 'shown' is a name of
    the namespace for its example, or ''."""
    folders = CuteName.getSpaceFolders(partName, spaceName)
    infoSpec = """The namespace '%s' of Qt, a package of 'cutienator.%s':
    what Qt writes inside it, under the names C++ has for it."""
    info = ' '.join((infoSpec % (spaceName, partName)).split())
    lines = ['"""', *textwrap.wrap(info, 72), '']
    lines.append('  from cutienator.%s import %s' % (partName, folders[0]))
    if shown:
      lines.append('  %s.%s' % ('.'.join(folders), shown))
    infoSpec = """A class is brought in the first time it is asked
    for."""
    lines.extend(('', ' '.join(infoSpec.split())))
    lines.extend((
        '"""', '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen',
        '#  Written by dev_tooling.PackageGenerator. Changes made here are',
        '#  lost.',
        'from __future__ import annotations'))
    return lines

  def getSpaceText(self, spaceName: str) -> str:
    """
    Gives the whole text of the '__init__.py' of the package of one
    namespace of the part, without writing it; see 'writeText'. The
    package holds the cute classes Qt writes right inside the
    namespace, each in a file of its own there; its enumerating
    classes, the same way, and their members, as 'Qt.AlignLeft'; and
    the namespaces right inside it, each a package of its own.

    Raises
    ------

    ValueError
      The part has no such namespace, or the namespace has the name of
      the part: its package is that of the part, see 'getPackageText'.
    """
    partName = self.getPartName()
    if spaceName not in self.getFolderSpaces():
      infoSpec = """The part '%s' has no namespace '%s' with a folder of
      its own."""
      info = infoSpec % (partName, spaceName)
      raise ValueError(' '.join(info.split()))
    dotted = '.'.join(
        ('cutienator', partName, *self.getSpaceFolders(spaceName)))
    return self.writeText(
        self.getSpaceHeading(spaceName), dotted, spaceName,
        self.getClassEntries(spaceName),
        self.getEnumeratingEntries(spaceName),
        self.getMemberEntries(spaceName), self.getInnerSpaces(spaceName),
        self.getAlsoIn(spaceName), self.getLateNames(spaceName))

  def getKnownFiles(self) -> Tuple[str, ...]:
    """
    Gives each file of the folder of the package that the package, or
    the package of one of its namespaces, lists or brings in, as 'write'
    writes them, each by its path inside that folder, in alphabetical
    order: the '__init__.py' of the part and of each namespace with a
    folder of its own, as 'Qt/__init__.py'; the file of each cute
    class, as '_q_widget.py', or 'QQmlSA/_binding.py' for
    'QQmlSA::Binding'; and the file of each enumerating class, as
    'Qt/_alignment_flag.py'. Having the name does not mean the file is
    there; see 'getMissingFiles'.
    """
    known = {'__init__.py'}
    for spaceName in ('', *self.getFolderSpaces()):
      folders = self.getSpaceFolders(spaceName)
      known.add(os.path.join(*folders, '__init__.py'))
      entries = (
          *self.getClassEntries(spaceName),
          *self.getEnumeratingEntries(spaceName))
      known.update(
          os.path.join(*folders, '%s.py' % stem) for _, stem in entries)
    return (*sorted(known),)

  def getStaleFiles(self) -> Tuple[str, ...]:
    """
    Gives the full path of each file of the dev tooling in the folder of
    the package, however deep, that neither the package nor the package
    of one of its namespaces lists or brings in any longer, as 'write'
    writes them, in alphabetical order: every file of 'getKnownFiles'
    is live. Named are each file of a class or of an enumerating class
    the part no longer has, and the '__init__.py' of each package of a
    namespace the part no longer has, as
    'QtGui/QNativeInterface/Private/__init__.py'.

    A file a hand wrote whole, whose first comment names no generator
    of the dev tooling, is never named, whether a package lists it or
    not: the classes a hand wrote, as 'QFuture', the helpers of QtDBus.
    A file the dev tooling wrote and a hand changed, whose heading says
    what it keeps by hand, is named all the same where nothing lists it
    any longer; its line in 'by_hand.txt' says what that hand work was.

    Nothing is removed; a file the dev tooling no longer writes stays
    until a person removes it.

    Raises
    ------

    ValueError
      The heading of a file keeps by hand something that is no name;
      see 'ClassGenerator.readHeading'.
    """
    folder = self.getPackageFolder()
    if not os.path.isdir(folder):
      return ()
    known = {*self.getKnownFiles()}
    stale = []  # type: List[str]
    for here, inner, names in os.walk(folder):
      inner[:] = [name for name in inner if name != '__pycache__']
      for name in names:
        path = os.path.join(here, name)
        if not name.endswith('.py'):
          continue
        if os.path.relpath(path, folder) in known:
          continue
        if not self._isWrittenByHand(path):
          stale.append(path)
    return (*sorted(stale),)

  def getMissingFiles(self) -> Tuple[Tuple[str, str], ...]:
    """
    Gives each class the package of the part, or the package of one of
    its namespaces, lists whose file is not in its folder, by the name
    Python has for it and the full path of the file, in the order
    listed: each name that raises ModuleNotFoundError where it is asked
    for, as 'QShaderBaker' after its file was moved away. Nothing is
    written or removed.
    """
    folder = self.getPackageFolder()
    missing = []  # type: List[Tuple[str, str]]
    for spaceName in ('', *self.getFolderSpaces()):
      folders = self.getSpaceFolders(spaceName)
      for name, stem in self.getClassEntries(spaceName):
        path = os.path.join(folder, *folders, '%s.py' % stem)
        if not os.path.isfile(path) and (name, path) not in missing:
          missing.append((name, path))
    return (*missing,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDependencyTree(self, dependencyTree: DependencyTree) -> None:
    """
    Sets the tree of the parts of Qt.

    Raises
    ------

    TypeException
      The tree is not a 'DependencyTree'.
    """
    if not isinstance(dependencyTree, DependencyTree):
      raise TypeException('dependencyTree', dependencyTree, DependencyTree)
    self.__dependency_tree__ = dependencyTree
    self.__package_entries__ = None

  def setPartName(self, partName: str) -> None:
    """
    Sets the part of Qt, as 'QtWidgets'.

    Raises
    ------

    TypeException
      The name is not a text.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    self.__part_name__ = partName
    self.__package_entries__ = None

  def setCuteNames(self, *cuteKeys: Key) -> None:
    """Sets every class of Qt that has, or is about to get, a cute class,
    each by its part and its name."""
    self.__cute_names__ = (*cuteKeys,)
    self.__package_entries__ = None

  def setWorkFolder(self, workFolder: str) -> None:
    """
    Sets the folder of the package 'cutienator'.

    Raises
    ------

    FileNotFoundError
      There is no folder there.
    """
    if not os.path.isdir(workFolder):
      raise FileNotFoundError("There is no folder at '%s'." % workFolder)
    self.__work_folder__ = workFolder

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def write(self) -> str:
    """
    Writes the package of the part, replacing the file written before,
    and makes its folder when there is none; also the package of each
    of its namespaces that has a folder of its own, and the file of
    each enumerating class Qt writes at the top of the part or in one
    of its namespaces, which 'EnumGenerator' writes.

    Returns
    -------

    str
      The full path of the file, which now exists.
    """
    text = self.getPackageText()
    spaces = {
        name: self.getSpaceText(name) for name in self.getFolderSpaces()}
    os.makedirs(self.getPackageFolder(), exist_ok=True)
    with open(self.getPackageFile(), 'w') as file:
      file.write(text)
    for spaceName, spaceText in spaces.items():
      spaceFile = self.getSpaceFile(spaceName)
      os.makedirs(os.path.dirname(spaceFile), exist_ok=True)
      with open(spaceFile, 'w') as file:
        file.write(spaceText)
    #  The enumerating classes, each in the file its package brings in.
    for spaceName in ('', *self.getFolderSpaces()):
      for generator in self._getEnumeratingGenerators(spaceName):
        generator.write()
    return self.getPackageFile()
