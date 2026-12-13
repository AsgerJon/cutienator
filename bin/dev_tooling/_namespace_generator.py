"""NamespaceGenerator writes the files of the enumerating classes of a
namespace of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import CuteName, DependencyTree, EnumGenerator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Names = Tuple[str, ...]
  Pairs = Tuple[Tuple[str, str], ...]


class NamespaceGenerator:
  """
  Writes the Python files of the enumerating classes of a namespace of
  Qt, as 'Qt': one file for each enum Qt writes directly in the
  namespace, in the package of that namespace (his rule of 2026-12-13:
  a namespace is a package, and each enumerating class has a file of
  its own in it).

    generator = NamespaceGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName('QtCore')
    generator.setNamespaceName('Qt')
    generator.setWorkFolder('src/cutienator')
    generator.getEntries()   # (('AlignmentFlag', '_alignment_flag'),
                             #  ('Alignment', '_alignment_flag'), ...)
    generator.getMembers()   # (('AlignLeft', 'AlignmentFlag'), ...)
    generator.write()        # src/cutienator/QtCore/Qt/_alignment_flag.py
                             # and one more for each other

  What to expect
  --------------

  - It writes no '__init__.py'. 'PackageGenerator' writes the package of
    the namespace, and lists there what 'getEntries' and 'getMembers'
    give: each enumerating class, each name Qt has for the combinations
    of one, as 'Qt::Alignment', and each member C++ has as a name of
    the namespace itself, as 'Qt::AlignLeft'.
  - Each file is what 'EnumGenerator' writes for its enum; see
    'EnumGenerator.getFileText'.
  - Where the folders lie follows 'CuteName.getSpaceFolders': a
    namespace that has the name of its part, as 'QtConcurrent', is the
    package of that part, and its files lie there.
  - The files are of the enums of the namespace that lie in the part it
    is told. A namespace with enums in two parts, as 'QtPrivate' in
    QtCore and in QtMultimedia, has files in each.
  - An enum 'EnumGenerator' refuses has no file, as everywhere.
  - Functions that Qt writes in the namespace are not written.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  __dependency_tree__ = None  # type: Optional[DependencyTree]
  __part_name__ = None  # type: Optional[str]
  __namespace_name__ = None  # type: Optional[str]
  __work_folder__ = None  # type: Optional[str]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDependencyTree(self) -> DependencyTree:
    """Gives the tree the enums are taken from."""
    if self.__dependency_tree__ is None:
      raise MissingVariable(self, '__dependency_tree__', DependencyTree)
    return self.__dependency_tree__

  def getNamespaceName(self) -> str:
    """Gives the full name of the namespace, as 'Qt'."""
    if self.__namespace_name__ is None:
      raise MissingVariable(self, '__namespace_name__', str)
    return self.__namespace_name__

  def getWorkFolder(self) -> str:
    """Gives the folder of the cutienator package."""
    if self.__work_folder__ is None:
      raise MissingVariable(self, '__work_folder__', str)
    return self.__work_folder__

  def getEnumGenerator(self, enumName: str) -> EnumGenerator:
    """Gives a generator for one enum of the namespace, with the same
    tree and folder."""
    generator = EnumGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    generator.setPartName(self._getEnumParts()[enumName])
    generator.setEnumName(enumName)
    generator.setWorkFolder(self.getWorkFolder())
    return generator

  def _getEnumParts(self) -> Dict[str, str]:
    """Gives the part of each enum Qt writes directly in the namespace
    in the part told, under its full name."""
    tree, namespaceName = self.getDependencyTree(), self.getNamespaceName()
    ownPart = self.getPartName()
    found = dict()  # type: Dict[str, str]
    for partName, enumName in tree.getEnumRecordNames():
      record = tree.getEnumRecord(enumName, partName)
      if record['insideClass'] or record['ownerName'] != namespaceName:
        continue
      if record['partName'] != ownPart:
        continue
      found.setdefault(enumName, partName)
    return found

  def getEnumNames(self) -> Names:
    """
    Gives the full name of each enum that gets a file, in alphabetical
    order: every enum Qt writes directly in the namespace, in the part,
    that 'EnumGenerator' does not refuse. None where Qt writes no such
    enum there, or 'EnumGenerator' refuses each.
    """
    enumNames = []  # type: List[str]
    for enumName in sorted(self._getEnumParts()):
      if self.getEnumGenerator(enumName).findRefusal() is None:
        enumNames.append(enumName)
    return (*enumNames,)

  def getPartName(self) -> str:
    """Gives the part of Qt whose enums of the namespace are written,
    as 'QtCore'."""
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    return self.__part_name__

  def getSpaceFolder(self) -> str:
    """Gives the full path of the folder of the package of the
    namespace, as '/some/folder/QtCore/Qt'; see
    'CuteName.getSpaceFolders'. Having the path does not mean the
    folder is there; 'write' makes it."""
    folders = CuteName.getSpaceFolders(
        self.getPartName(), self.getNamespaceName())
    return os.path.join(self.getWorkFolder(), self.getPartName(), *folders)

  def getEntries(self) -> Pairs:
    """
    Gives every name the files bind, each with the stem of its file,
    for the package of the namespace to list, in the order of
    'getEnumNames': each enumerating class, as ('AlignmentFlag',
    '_alignment_flag'), and after it the name Qt has for its
    combinations where Qt writes that in the namespace too, as
    ('Alignment', '_alignment_flag').
    """
    entries = []  # type: List[Tuple[str, str]]
    for enumName in self.getEnumNames():
      generator = self.getEnumGenerator(enumName)
      stem = generator.getFileStem()
      entries.append((generator.getOwnName(), stem))
      flagsName = generator.getBesideFlagsName()
      if flagsName is not None:
        entries.append((flagsName.rpartition('::')[2], stem))
    return (*entries,)

  def getMembers(self) -> Pairs:
    """
    Gives each member C++ has as a name of the namespace itself, with
    the name of its enumerating class, as ('AlignLeft',
    'AlignmentFlag'), in the order of 'getEnumNames' and then as Qt
    writes them. The members of a scoped enum are not among them: C++
    keeps them inside the enum.
    """
    members = []  # type: List[Tuple[str, str]]
    for enumName in self.getEnumNames():
      generator = self.getEnumGenerator(enumName)
      ownName = generator.getOwnName()
      members.extend((name, ownName) for name in generator.getHandedNames())
    return (*members,)

  def getFiles(self) -> Names:
    """Gives the full path of each file 'write' writes, in the order of
    'getEnumNames'."""
    return (*(
        self.getEnumGenerator(enumName).getEnumFile()
        for enumName in self.getEnumNames()),)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDependencyTree(self, dependencyTree: DependencyTree) -> None:
    """Tells the generator which tree to take the enums from."""
    if not isinstance(dependencyTree, DependencyTree):
      raise TypeException('dependencyTree', dependencyTree, DependencyTree)
    self.__dependency_tree__ = dependencyTree

  def setPartName(self, partName: str) -> None:
    """Tells the generator which part of Qt the enums of the file lie
    in, as 'QtCore'."""
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    self.__part_name__ = partName

  def setNamespaceName(self, namespaceName: str) -> None:
    """Tells the generator which namespace to write, as 'Qt'."""
    if not isinstance(namespaceName, str):
      raise TypeException('namespaceName', namespaceName, str)
    self.__namespace_name__ = namespaceName

  def setWorkFolder(self, workFolder: str) -> None:
    """
    Tells the generator where the cutienator package is, as
    'src/cutienator'.

    Raises
    ------

    FileNotFoundError
      There is no folder at the path.
    """
    if not isinstance(workFolder, str):
      raise TypeException('workFolder', workFolder, str)
    workFolder = os.path.abspath(workFolder)
    if not os.path.isdir(workFolder):
      infoSpec = """There is no folder at '%s'."""
      raise FileNotFoundError(infoSpec % workFolder)
    self.__work_folder__ = workFolder

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def write(self) -> Names:
    """
    Writes the file of each enumerating class of the namespace,
    replacing those written before, and makes the folder of the package
    of the namespace when there is none.

    Returns
    -------

    Names
      The full path of each file written.
    """
    return (*(
        self.getEnumGenerator(enumName).write()
        for enumName in self.getEnumNames()),)
