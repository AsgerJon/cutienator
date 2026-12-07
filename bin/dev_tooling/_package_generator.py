"""PackageGenerator writes the package of one part of Qt: the file that
says which cute classes the part has, and in which file each is."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
import textwrap
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import DependencyTree, NamespaceGenerator, TopEnumGenerator
from ._class_generator import ClassGenerator
from .class_tables import LISTED_FIRST

#  The width of a line of code; an entry of '__late_names__' longer than
#  that takes three lines.
_WIDTH = 77

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Set, Tuple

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

  - '__all__', every name of the part, in the order of 'getEntries'.
  - Under 'if TYPE_CHECKING:', the import of each, for a type checker.
    Python never runs those lines.
  - Under 'else:', '__class_files__', the file of each name, and a
    '__getattr__' of the module that brings in that file the first time
    the name is asked for, as 'from cutienator.QtWidgets import
    QWidget', and keeps what it gave.
  - Under 'else:' too, '__late_names__', the name each class of the
    part goes by where it is not the name of its class statement, as
    'Qt3DCore.QEntity' for 'QEntity'; see 'getLateNames'. Python brings
    in the package before any file in it, so 'MetaCute.getLateName'
    finds it there before the body of any class of the part runs.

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
  - 'getStaleFiles' names each file of a class in the folder that the
    package no longer lists. Nothing is removed.
  - The getters decide and write nothing. Only 'write' touches a file,
    and it replaces the file whole.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    as 'QV4' around 'QV4::Heap'.
    """
    spaces = [*self.getSpaceClasses(), *self.getEnumSpaces()]
    found = set()
    for space in spaces:
      pieces = space.split('::')
      found.update('::'.join(pieces[:n]) for n in range(1, len(pieces) + 1))
    return (*sorted(found),)

  def getSpaceFile(self, spaceName: str) -> str:
    """Gives the path of the '__init__.py' of the package of a namespace
    of the part, as '.../cutienator/QtQml/QV4/Heap/__init__.py'."""
    return os.path.join(
        self.getPackageFolder(), *spaceName.split('::'), '__init__.py')

  def getEntries(self) -> Entries:
    """
    Gives every name the package lists, each with the stem of its file,
    as ('QWidget', '_q_widget'), in the order written.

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
    #  The enums Qt writes at the top of the part, in a file of their own.
    topEnums = self._createTopEnumGenerator()
    entries.extend(
        (name, topEnums.getFileStem()) for name in topEnums.getNames())
    self.__package_entries__ = (*entries,)
    return self.__package_entries__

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

  def getLateNames(self) -> Dict[Key, str]:
    """
    Gives the name each cute class of the part goes by where it is not
    the name of its class statement, by the stem of its file and its
    qualified name, in alphabetical order:
    {('_qt3_d_core__q_entity', 'QEntity'): 'Qt3DCore.QEntity'}. The
    package writes it as '__late_names__', and 'MetaCute.getLateName'
    reads it there.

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
    kept, keptNames = self._getKeptLateNames()
    found = dict(keptNames)  # type: Dict[Key, str]
    for part, name in self.getCuteNames():
      if part != partName:
        continue
      stem = viewer.getFileStem(name)
      if stem in kept:
        continue
      cuteName = viewer.getCuteName(name)
      lateName = name.replace('::', '.')
      if name in shared:
        lateName = '%s:%s' % (partName, lateName)
      if lateName != cuteName.getPythonName():
        found[stem, cuteName.getLocalName()] = lateName
    return {key: found[key] for key in sorted(found)}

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
    'else:': the name each class of the part goes by, as 'getLateNames'
    gives it. An entry too long for one line takes three.
    """
    lines = [
        '  #  The name each class of the part goes by where it is not the',
        '  #  name of its class statement, by its file and its qualified',
        "  #  name, as a 'WAIT' names it; see 'MetaCute.getLateName'.",
        '  __late_names__ = {',
    ]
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
    Gives the whole text of the file, without writing it.

    Raises
    ------

    ValueError
      The part has no name to list: no cute class and no namespace.
      A part whose every class Qt writes in a namespace, as Qt3DCore,
      lists its namespaces alone.
    """
    files, partName = self.getEntries(), self.getPartName()
    spaces = [n for n in self.getSpaceNames() if '::' not in n]
    if not files and not spaces:
      infoSpec = """The part '%s' has no cute class and no namespace to
      list."""
      raise ValueError(' '.join((infoSpec % partName).split()))
    #  The name the docstring of '__getattr__' shows, as one it brings in.
    shownName = files[-1][0] if files else spaces[-1]
    lines = ['', 'import importlib', 'from typing import TYPE_CHECKING', '']
    lines.append('__all__ = (')
    lines.extend("    '%s'," % name for name, _ in files)
    lines.extend("    '%s'," % name for name in spaces)
    lines.extend((')', ''))
    #  The cute things, for whoever reads the file without running it.
    lines.append('if TYPE_CHECKING:  # pragma: no cover, no mutate')
    lines.append('  from typing import Any, List')
    lines.append('')
    lines.extend(
        '  from .%s import %s' % (stem, name) for name, stem in files)
    lines.extend('  from . import %s' % name for name in spaces)
    #  The ugly things, for Python when it runs.
    lines.extend((
        'else:',
        '  #  Where each class is: the file that is brought in the first',
        '  #  time the class is asked for.', '  __class_files__ = {'))
    lines.extend("      '%s': '%s'," % pair for pair in files)
    lines.append('  }')
    if spaces:
      lines.extend((
          '  #  The namespaces of the part, each a package of its own.',
          '  __space_packages__ = (%s)' % ''.join(
              "'%s', " % name for name in spaces).rstrip()))
    lines.extend(self.writeLateNames(self.getLateNames()))
    lines.extend((
        '', '',
        '  def __getattr__(name: str) -> Any:',
        '    """',
        '    Brings in a class of this part the first time it is asked for,',
        "    as by 'from cutienator.%s import %s'. Python calls" % (
            partName, shownName),
        '    this for a name the package does not hold yet. The file of the',
        '    class is brought in, which brings in the files that class'
        ' needs',
        '    and no others, and the class is kept here for the next time.',
        '',
        '    Raises',
        '    ------',
        '',
        '    AttributeError',
        '      The part has no class of that name.',
        '    """',
        *(() if not spaces else (
            '    if name in __space_packages__:',
            "      value = importlib.import_module('.%s' % name, __name__)",
            '      globals()[name] = value',
            '      return value',
        )),
        '    try:',
        '      fileName = __class_files__[name]',
        '    except KeyError:',
        "      infoSpec = \"\"\"module '%s' has no attribute '%s'\"\"\"",
        '      raise AttributeError(infoSpec % (__name__, name)) from None',
        "    module = importlib.import_module('.%s' % fileName, __name__)",
        '    value = getattr(module, name)',
        '    globals()[name] = value',
        '    return value',
        '', '',
        '  def __dir__() -> List[str]:',
        '    """Names every class of the part, brought in or not."""',
        '    return [*__all__]',
    ))
    heading = '\n'.join(self.getHeading())
    return '%s\n%s\n' % (heading, '\n'.join(lines))

  def getSpaceText(self, spaceName: str) -> str:
    """
    Gives the whole text of the '__init__.py' of the package of one
    namespace of the part, without writing it. The package holds the
    cute classes Qt writes right inside the namespace, each brought in
    from its file in the folder of the part the first time it is asked
    for, as 'Qt3DCore.QEntity'; the namespaces right inside it, each a
    package of its own; and, for a namespace Qt writes enums in, its
    enums and the names of their members, as 'Qt.AlignLeft', from the
    file 'NamespaceGenerator' writes of them.

    Raises
    ------

    ValueError
      The part has no such namespace.
    """
    if spaceName not in self.getSpaceNames():
      infoSpec = """The part '%s' has no namespace '%s'."""
      raise ValueError(infoSpec % (self.getPartName(), spaceName))
    partName, depth = self.getPartName(), spaceName.count('::') + 1
    dotted, up = spaceName.replace('::', '.'), '.' * (depth + 1)
    viewer = self._createViewer()
    files = [
        (viewer.getCuteName(name).getPythonName(), viewer.getFileStem(name))
        for name in self.getSpaceClasses().get(spaceName, ())]
    inner = [
        name.rpartition('::')[2] for name in self.getSpaceNames()
        if name.rpartition('::')[0] == spaceName]
    enumStem = ''
    if spaceName in self.getEnumSpaces():
      enumStem = self._createNamespaceGenerator(spaceName).getFileStem()
    ownName = spaceName.split('::')[-1]
    outermost = spaceName.split('::')[0]
    #  The same namespace in the other parts that write in it, as
    #  'Qt3DRender' in Qt3DRender and in Qt3DQuickRender: a name this
    #  part's package does not hold is asked of theirs.
    others = sorted({
        otherPart for otherPart, name in self.getCuteNames()
        if otherPart != partName and name.startswith(spaceName + '::')})
    alsoIn = ['%s%s.%s' % ('.' * (depth + 2), other, dotted)
              for other in others]
    example = '%s.%s' % (dotted, files[0][0]) if files else ''
    lines = [
        '"""',
        "The namespace '%s' of Qt, a package of 'cutienator.%s':" % (
            spaceName, partName),
        'what Qt writes inside it, under the names C++ has for it.',
        '',
        '  from cutienator.%s import %s' % (partName, outermost),
        *(('  %s' % example,) if example else ()),
        '',
        'A class is brought in the first time it is asked for.',
        '"""',
        '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen',
        '#  Written by dev_tooling.PackageGenerator. Changes made here are',
        '#  lost.',
        'from __future__ import annotations',
        '',
        'import importlib',
        'from typing import TYPE_CHECKING',
        '',
    ]
    if enumStem:
      lines.extend((
          'from %s%s import %s as _Enums' % (up, enumStem, ownName),
          '',
          '#  The enums of the namespace, and the names of their',
          '#  members, as names of the package itself, where C++ has',
          "#  them: 'Qt.AlignLeft'.",
          'globals().update({',
          '    name: value for name, value in _Enums.__dict__.items()',
          "    if not name.startswith('_')})",
          '',
      ))
    lines.append('__all__ = (')
    lines.extend("    '%s'," % name for name, _ in files)
    lines.extend("    '%s'," % name for name in inner)
    lines.extend((')', ''))
    lines.append('if TYPE_CHECKING:  # pragma: no cover, no mutate')
    lines.append('  from typing import Any, List')
    lines.append('')
    lines.extend(
        '  from %s%s import %s' % (up, stem, name) for name, stem in files)
    lines.extend('  from . import %s' % name for name in inner)
    lines.extend((
        'else:',
        '  #  Where each class is: the file in the folder of the part',
        '  #  that is brought in the first time the class is asked for.',
        '  __class_files__ = {'))
    lines.extend("      '%s': '%s'," % pair for pair in files)
    lines.extend((
        '  }',
        '  #  The namespaces right inside this one, each a package.',
        '  __space_packages__ = (%s)' % ''.join(
            "'%s', " % name for name in inner).rstrip(),
        '  #  The same namespace in the other parts that write in it.',
        *(['  __also_in__ = ('] + ["      '%s'," % name for name in alsoIn]
          + ['  )'] if alsoIn else ['  __also_in__ = ()']),
        '', '',
        '  def __getattr__(name: str) -> Any:',
        '    """',
        *('    %s' % line for line in textwrap.wrap(
            "Brings in a class or a namespace of this namespace the first "
            "time it is asked for, as by '%s'. Python calls this for a "
            "name the package does not hold yet, and what it gives is "
            "kept here for the next time." % (
                example or 'from cutienator.%s import %s' % (
                    partName, outermost)), 73)),
        '',
        '    Raises',
        '    ------',
        '',
        '    AttributeError',
        '      The namespace has nothing of that name.',
        '    """',
        '    if name in __space_packages__:',
        "      value = importlib.import_module('.%s' % name, __name__)",
        '    elif name in __class_files__:',
        "      module = importlib.import_module("
        "'%s%%s' %% __class_files__[name], __name__)" % up,
        '      value = getattr(module, name)',
        '    else:',
        '      #  The same namespace in another part may hold it.',
        '      for other in __also_in__:',
        '        space = importlib.import_module(other, __name__)',
        '        if name in space.__dir__():',
        '          value = getattr(space, name)',
        '          break',
        '      else:',
        "        infoSpec = \"\"\"module '%s' has no attribute '%s'\"\"\"",
        '        raise AttributeError(infoSpec % (__name__, name))',
        '    globals()[name] = value',
        '    return value',
        '', '',
        '  def __dir__() -> List[str]:',
        '    """Names everything of the namespace, brought in or not."""',
    ))
    if enumStem:
      lines.extend((
          '    return [*__all__, *(',
          '        name for name in _Enums.__dict__'
          " if not name.startswith('_'))]",
      ))
    else:
      lines.append('    return [*__all__]')
    return '%s\n' % '\n'.join(lines)

  def getStaleFiles(self) -> Tuple[str, ...]:
    """
    Gives the full path of each file of a class in the folder of the
    package that the package no longer lists, in alphabetical order.
    Nothing is removed; a file of a class the dev tooling no longer
    writes stays until a person removes it.
    """
    folder = self.getPackageFolder()
    if not os.path.isdir(folder):
      return ()
    known = {'%s.py' % stem for _, stem in self.getEntries()}
    #  The file of the enums of each namespace of the part.
    known.update(
        '%s.py' % self._createNamespaceGenerator(space).getFileStem()
        for space in self.getEnumSpaces())
    known.add('%s.py' % TopEnumGenerator.getFileStem())
    return (*(
        os.path.join(folder, name) for name in sorted(os.listdir(folder))
        if name.startswith('_q') and name.endswith('.py')
        and name not in known),)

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
    of its namespaces, and the file of the enums of each namespace Qt
    writes enums in, which 'NamespaceGenerator' writes.

    Returns
    -------

    str
      The full path of the file, which now exists.
    """
    text = self.getPackageText()
    spaces = {name: self.getSpaceText(name) for name in self.getSpaceNames()}
    enumTexts = dict()  # type: Dict[str, str]
    for spaceName in self.getEnumSpaces():
      generator = self._createNamespaceGenerator(spaceName)
      enumTexts[generator.getNamespaceFile()] = generator.getNamespaceText()
    os.makedirs(self.getPackageFolder(), exist_ok=True)
    with open(self.getPackageFile(), 'w') as file:
      file.write(text)
    for spaceName, spaceText in spaces.items():
      spaceFile = self.getSpaceFile(spaceName)
      os.makedirs(os.path.dirname(spaceFile), exist_ok=True)
      with open(spaceFile, 'w') as file:
        file.write(spaceText)
    #  The enums of each namespace, which its package brings in.
    for enumFile, enumText in enumTexts.items():
      with open(enumFile, 'w') as file:
        file.write(enumText)
    #  The enums Qt writes at the top of the part, which it lists.
    topEnums = self._createTopEnumGenerator()
    if topEnums.getEnumNames():
      topEnums.write()
    return self.getPackageFile()
