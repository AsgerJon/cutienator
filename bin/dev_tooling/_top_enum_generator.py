"""TopEnumGenerator writes the files of the enumerating classes of the enums
Qt writes at the top of a part, inside no class and no namespace."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import DependencyTree, EnumGenerator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  Names = Tuple[str, ...]
  Pairs = Tuple[Tuple[str, str], ...]


class TopEnumGenerator:
  """
  Writes the Python files of the enumerating classes of the enums Qt
  writes at the top of a part, inside no class and no namespace, as
  'QtMsgType' and 'QCborTag' of QtCore: one file for each, in the
  package of the part (his rule of 2026-12-13: each enumerating class
  has a file of its own), which that package lists, as PySide6 has them
  ('from cutienator.QtCore import QtMsgType').

    generator = TopEnumGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName('QtCore')
    generator.setWorkFolder('src/cutienator')
    generator.getEnumNames()   # ('QCborSimpleType', 'QCborTag', ...)
    generator.getEntries()     # (('QtMsgType', '_qt_msg_type'), ...)
    generator.getMembers()     # (('QtDebugMsg', 'QtMsgType'), ...)
    generator.write()          # src/cutienator/QtCore/_qt_msg_type.py
                               # and one more for each other

  What to expect
  --------------

  - It writes no '__init__.py'. 'PackageGenerator' writes the package of
    the part, and lists there what 'getEntries' and 'getMembers' give:
    each enumerating class, each name Qt has for the combinations of
    one, and each member C++ has as a name at the top of the part
    itself, as 'QtDebugMsg'.
  - Each file is what 'EnumGenerator' writes for its enum; see
    'EnumGenerator.getFileText'.
  - An enum 'EnumGenerator' refuses has no file, as everywhere.
  - A part with no such enum has no files; 'getEnumNames' is empty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  __dependency_tree__ = None  # type: Optional[DependencyTree]
  __part_name__ = None  # type: Optional[str]
  __work_folder__ = None  # type: Optional[str]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDependencyTree(self) -> DependencyTree:
    """Gives the tree the enums are taken from."""
    if self.__dependency_tree__ is None:
      raise MissingVariable(self, '__dependency_tree__', DependencyTree)
    return self.__dependency_tree__

  def getPartName(self) -> str:
    """Gives the part of Qt whose enums are written, as 'QtCore'."""
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    return self.__part_name__

  def getWorkFolder(self) -> str:
    """Gives the folder of the cutienator package."""
    if self.__work_folder__ is None:
      raise MissingVariable(self, '__work_folder__', str)
    return self.__work_folder__

  def getEnumGenerator(self, enumName: str) -> EnumGenerator:
    """Gives a generator for one enum of the top of the part, with the
    same tree, part and folder."""
    generator = EnumGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    generator.setPartName(self.getPartName())
    generator.setEnumName(enumName)
    generator.setWorkFolder(self.getWorkFolder())
    return generator

  def getEnumNames(self) -> Names:
    """Gives the name of each enum that gets a file, in alphabetical
    order: every enum Qt writes at the top of the part, inside no class
    and no namespace, that 'EnumGenerator' does not refuse."""
    tree, partName = self.getDependencyTree(), self.getPartName()
    found = []  # type: List[str]
    for enumPart, enumName in tree.getEnumRecordNames():
      if enumPart != partName:
        continue
      record = tree.getEnumRecord(enumName, enumPart)
      if record['insideClass'] or record['ownerName']:
        continue
      if record['partName'] != partName:
        continue
      if self.getEnumGenerator(enumName).findRefusal() is None:
        found.append(enumName)
    return (*sorted(set(found)),)

  def getEntries(self) -> Pairs:
    """
    Gives every name the files bind, each with the stem of its file,
    for the package of the part to list, in the order of
    'getEnumNames': each enumerating class, as ('QtMsgType',
    '_qt_msg_type'), and after it the name Qt has for its combinations
    where Qt writes that at the top of the part too.
    """
    entries = []  # type: List[Tuple[str, str]]
    for enumName in self.getEnumNames():
      generator = self.getEnumGenerator(enumName)
      stem = generator.getFileStem()
      entries.append((enumName, stem))
      flagsName = generator.getBesideFlagsName()
      if flagsName is not None:
        entries.append((flagsName, stem))
    return (*entries,)

  def getMembers(self) -> Pairs:
    """
    Gives each member C++ has as a name at the top of the part itself,
    with the name of its enumerating class, as ('QtDebugMsg',
    'QtMsgType'), in the order of 'getEnumNames' and then as Qt writes
    them. The members of a scoped enum are not among them: C++ keeps
    them inside the enum.
    """
    members = []  # type: List[Tuple[str, str]]
    for enumName in self.getEnumNames():
      generator = self.getEnumGenerator(enumName)
      members.extend((name, enumName) for name in generator.getHandedNames())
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
    """Tells the generator which part of Qt to write, as 'QtCore'."""
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    self.__part_name__ = partName

  def setWorkFolder(self, workFolder: str) -> None:
    """
    Tells the generator where the cutienator package is.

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
    Writes the file of each enumerating class of the top of the part,
    replacing those written before.

    Returns
    -------

    Names
      The full path of each file written.
    """
    return (*(
        self.getEnumGenerator(enumName).write()
        for enumName in self.getEnumNames()),)
