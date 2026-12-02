"""TopEnumGenerator writes the cute file of the enums Qt writes at the top
of a part, inside no class and no namespace."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import textwrap
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import DependencyTree, HeaderReader, EnumGenerator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  Names = Tuple[str, ...]


class TopEnumGenerator:
  """
  Writes the Python file of the enums Qt writes at the top of a part,
  inside no class and no namespace, as 'QtMsgType' and 'QCborTag' of
  QtCore: each enum a class at the top of the file, which the package of
  the part lists, as PySide6 has them ('from cutienator.QtCore import
  QtMsgType').

    generator = TopEnumGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName('QtCore')
    generator.setWorkFolder('src/cutienator')
    generator.getEnumNames()       # ('QCborSimpleType', 'QCborTag', ...)
    generator.write()              # src/cutienator/QtCore/_top_enums.py

  What to expect
  --------------

  - The classes are what 'EnumGenerator' writes for each enum, at the
    top of the file instead of in the body of a class or namespace.
  - Where Qt names a type for the combinations of a flags enum at the
    top of the part as well, that name holds the same class.
  - An enum 'EnumGenerator' refuses is left out, as everywhere.
  - A part with no such enum has no file; 'getEnumNames' is empty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The stem of the file, in the folder of every part that has one.
  __file_stem__ = '_top_enums'

  #  Private Variables
  __dependency_tree__ = None  # type: Optional[DependencyTree]
  __part_name__ = None  # type: Optional[str]
  __work_folder__ = None  # type: Optional[str]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getFileStem(cls) -> str:
    """Gives the name of the file without its ending, '_top_enums'."""
    return cls.__file_stem__

  def getDependencyTree(self) -> DependencyTree:
    """Gives the tree the enums are taken from."""
    if self.__dependency_tree__ is None:
      raise MissingVariable(self, '__dependency_tree__', DependencyTree)
    return self.__dependency_tree__

  def getPartName(self) -> str:
    """Gives the part of Qt whose enums the file holds, as 'QtCore'."""
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    return self.__part_name__

  def getWorkFolder(self) -> str:
    """Gives the folder of the cutienator package."""
    if self.__work_folder__ is None:
      raise MissingVariable(self, '__work_folder__', str)
    return self.__work_folder__

  def getEnumGenerator(self, enumName: str) -> EnumGenerator:
    """Gives a generator for one enum of the file, with the same tree,
    part and folder."""
    generator = EnumGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    generator.setPartName(self.getPartName())
    generator.setEnumName(enumName)
    generator.setWorkFolder(self.getWorkFolder())
    return generator

  def getEnumNames(self) -> Names:
    """Gives the name of each enum the file holds, in alphabetical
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

  def getNames(self) -> Names:
    """Gives every name the file binds, for the package of the part to
    list: each enum, and each name Qt has for the combinations of a
    flags enum at the top of the part."""
    names = []  # type: List[str]
    for enumName in self.getEnumNames():
      names.append(enumName)
      flagsName = self.getEnumGenerator(enumName).getFlagsName()
      if flagsName is not None and '::' not in flagsName:
        names.append(flagsName)
    return (*names,)

  def getEnumFile(self) -> str:
    """Gives the full path of the file, as '/some/folder/QtCore/
    _top_enums.py'. Having the path does not mean the file is there;
    'write' makes it."""
    name = '%s.py' % self.getFileStem()
    return os.path.join(self.getWorkFolder(), self.getPartName(), name)

  def getEnumText(self) -> str:
    """
    Gives the whole text of the file, without writing it.

    Raises
    ------

    ValueError
      The part has no enum at its top.
    """
    partName = self.getPartName()
    enumNames = self.getEnumNames()
    if not enumNames:
      infoSpec = """Qt writes no enum at the top of %s."""
      raise ValueError(infoSpec % partName)
    bases, classes, flagsCount = set(), [], 0
    for enumName in enumNames:
      generator = self.getEnumGenerator(enumName)
      bases.add('CuteFlags' if generator.isFlags() else 'CuteNum')
      classes.extend(('', ''))
      #  The lines stand in the body of a class there, two letters in.
      for line in generator.getNestedLines(79):
        classes.append(line[2:] if line.startswith('  ') else line)
      flagsName = generator.getFlagsName()
      if flagsName is not None and '::' not in flagsName:
        classes.extend(('', '%s = %s' % (flagsName, enumName)))
        flagsCount += 1
    imports = []
    if 'CuteNum' in bases:
      imports.extend(('from worktoy.keenum import Kee', ''))
    imports.append('from ..cute import %s' % ', '.join(sorted(bases)))
    infoSpec = """Written by dev_tooling.TopEnumGenerator from the records
    of Qt %s. Changes made here are lost."""
    heading = ' '.join((infoSpec % HeaderReader.getQtVersion()).split())
    infoSpec = """The %d enums Qt writes at the top of %s, inside no
    class and no namespace, each a class here."""
    about = infoSpec % (len(enumNames), partName)
    if flagsCount:
      infoSpec = """%s Also the %d names Qt has for the combinations of
      a flags enum among them, each holding the class of that enum."""
      about = infoSpec % (about, flagsCount)
    about = ' '.join(about.split())
    lines = [
      '"""',
      *textwrap.wrap(about, 77),
      '"""',
      '#  Apache-2.0 license',
      '#  Copyright (c) 2026 Asger Jon Vistisen',
      *('#  %s' % line for line in textwrap.wrap(heading, 73)),
      'from __future__ import annotations',
      '',
      *imports,
      *classes,
    ]
    return '%s\n' % '\n'.join(lines)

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
    Writes the file, replacing the one written before.

    Returns
    -------

    Names
      The full path of the file written.
    """
    enumFile = self.getEnumFile()
    with open(enumFile, 'w') as file:
      file.write(self.getEnumText())
    return (enumFile,)
