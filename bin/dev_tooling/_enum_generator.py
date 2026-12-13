"""EnumGenerator writes the cute file of one enum of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import keyword
import os
import textwrap
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import CuteName, DependencyTree, HeaderReader
from .class_tables import PYTHON_WORDS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]
  Members = Tuple[Tuple[str, int], ...]


class EnumGenerator:
  """
  Writes the class of one enum of Qt: a class based on 'CuteNum', or on
  'CuteFlags' for an enum Qt combines into flags, holding every name Qt
  gives in the enum with its number. The class is written inside the
  class or namespace Qt writes the enum inside, where C++, PySide6 and
  PyQt have it, as 'Qt.AlignmentFlag' and 'QWidget.RenderFlag'.

    generator = EnumGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName('QtCore')
    generator.setEnumName('Qt::AlignmentFlag')
    generator.getNestedLines()    # the lines of 'class AlignmentFlag'

  What to expect
  --------------

  - For an enum Qt writes inside a class it writes no file:
    'ClassGenerator' puts the lines of 'getNestedLines' into the body of
    that class. The class is named as Qt names the enum, and has no
    other name anywhere.
  - For an enum Qt writes inside a namespace, or at the top of a part
    inside nothing, it writes a file of the enumerating class alone, in
    the package of that namespace or part, as
    'cutienator/QtCore/Qt/_alignment_flag.py' and
    'cutienator/QtCore/_qt_msg_type.py' (his rule of 2026-12-13: each
    enumerating class has a file of its own); see 'getFileText' and
    'write'. 'NamespaceGenerator' and 'TopEnumGenerator' say which
    there are.
  - The names are written as Qt writes them, in its order. Where a
    name is a word of Python, the word of C stands in: 'NULL', 'TRUE',
    'FALSE'.
  - An enum is a flags enum when Qt names a type for its combinations,
    as 'Qt::Alignment' for 'Qt::AlignmentFlag'. Its numbers are written
    as Qt mostly writes them, in base 16.
  - A flags class says which C++ number it is when that is not 'int'.
    The header says it for some enums; for the others it follows from
    the numbers, as the compiler has it: no sign when a number needs
    the last bit.
  - An enum whose numbers the compiler did not write down as whole
    numbers is refused; 'findRefusal' says why. One Qt keeps for its
    class, private or protected, is written as any other.
  - The numbers are what the compiler wrote down when the headers were
    read. 'EnumTester' asks the compiler again and compares.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getStem(cppName: str) -> str:
    """
    Gives a name of Qt in small letters, with an underscore before each
    word: 'QMessageBox' gives 'q_message_box', and 'Qt' gives 'qt'.
    """
    stem = []
    for letter in cppName.replace('::', '__'):
      if letter.isupper() and stem and stem[-1] != '_':
        stem.append('_')
      stem.append(letter.lower())
    return ''.join(stem)

  @staticmethod
  def writeMemberLine(
      name: str,
      number: int,
      flags: bool,
      width: int = 77,
  ) -> str:
    """
    Gives the line of the class body that declares one name, two
    letters in, as the class of the enum has it. 'writeNestedLines' puts
    it two letters further in, where it is at most 'width' letters
    long: a line too long takes two, the number on the second; where
    the first is still too long, the value on the second, after 'name
    = ('; and where that is still too long, the name stands alone on
    the first, with ' \\' after it, and '= value' on the second, two
    letters shorter than 'name = ('.

    A name too long even for that, as some of
    'QOpcUa::NodeIds::Namespace0', stands so on a line past the width:
    Python cannot split a name.
    """
    room = width - 2
    if flags:
      value = hex(number) if number >= 0 else str(number)
    else:
      value = 'Kee[int](%d)' % number
    line = '  %s = %s' % (name, value)
    if len(line) <= room:
      return line
    if not flags:
      first = '  %s = Kee[int](' % name
      if len(first) <= room:
        return '%s\n      %d)' % (first, number)
    first = '  %s = (' % name
    if len(first) <= room:
      return '%s\n      %s)' % (first, value)
    return '  %s \\\n      = %s' % (name, value)

  @staticmethod
  def writeNestedLines(
      ownName: str,
      statement: str,
      about: str,
      members: Members,
      width: int = 77,
  ) -> List[str]:
    """
    Gives the class of an enum as the lines that stand in the body of a
    class, two letters in, each at most 'width' letters long; see
    'getNestedLines', which calls this with what the tree says.

    Parameters
    ----------

    ownName : str
      The name of the enum without its owner, as 'AlignmentFlag'.

    statement : str
      What the class statement says in its brackets; see
      'getStatement'.

    about : str
      The docstring of the class, as one line; see 'getAbout'.

    members : Members
      Each name of the enum as the file writes it, with its number.

    width : int
      The most letters of a line.
    """
    flags = statement.startswith('CuteFlags')
    lines = ['  class %s(%s):' % (ownName, statement)]
    if len(lines[0]) > width:
      #  As 'class InterceptorCapability(CuteFlags, number='unsigned long
      #  long', scoped=True):'.
      lines = ['  class %s(' % ownName, '      %s):' % statement]
    wrapped = textwrap.wrap(about, width - 4)
    if len(wrapped) == 1 and len(wrapped[0]) <= width - 10:
      lines.append('    """%s"""' % wrapped[0])
    else:
      lines.append('    """')
      lines.extend('    %s' % line for line in wrapped)
      lines.append('    """')
    lines.append('')
    for name, number in members:
      written = EnumGenerator.writeMemberLine(name, number, flags, width)
      lines.extend('  %s' % line for line in written.split('\n'))
    return lines

  @staticmethod
  def writeFileText(
      nested: List[str],
      enumName: str,
      partName: str,
      flagsName: Optional[str],
      qtVersion: str,
      width: int = 77,
  ) -> str:
    """
    Gives the whole text of the file of one enumerating class, of an
    enum Qt writes inside a namespace or at the top of a part, from the
    lines of its class as they stand in the body of a class; see
    'getFileText', which calls this with what the tree says.

    Parameters
    ----------

    nested : List[str]
      The lines of the class, two letters in, as 'getNestedLines' gives
      them.

    enumName : str
      The full name of the enum, as 'Qt::AlignmentFlag' or 'QtMsgType'.

    partName : str
      The part of Qt the file is written in, as 'QtCore'.

    flagsName : Optional[str]
      The full name Qt has for the combinations of the enum where it
      writes that name beside the enum, as 'Qt::Alignment'; else None.

    qtVersion : str
      The version of Qt the records are of, as '6.12.0'.

    width : int
      The most letters of a line.

    What it writes
    --------------

    - The class statement says the namespace of the enum, as
      "inside='Qt'": no class is around it in a file of its own; see
      'ShortNameMeta.getQtName' of cutienator.
    - The name Qt has for the combinations is bound after the class, to
      the class itself.
    - The imports are relative to where the file lies; see
      'CuteName.getSpaceFolders'.
    """
    spaceName, _, ownName = enumName.rpartition('::')
    lines = [line[2:] if line.startswith('  ') else line for line in nested]
    end = 0
    while not lines[end].rstrip().endswith('):'):
      end += 1
    statement = ''.join(line.strip() for line in lines[:end + 1])
    inside = statement[len('class %s(' % ownName):-2]
    if spaceName:
      inside = "%s, inside='%s'" % (inside, spaceName)
    first = 'class %s(%s):' % (ownName, inside)
    if len(first) > width:
      first = 'class %s(\n    %s):' % (ownName, inside)
    flags = inside.startswith('CuteFlags')
    depth = len(CuteName.getSpaceFolders(partName, spaceName))
    imports = []
    if not flags:
      imports.extend(('from worktoy.keenum import Kee', ''))
    imports.append('from %scute import %s' % (
        '.' * (depth + 2), 'CuteFlags' if flags else 'CuteNum'))
    if spaceName:
      infoSpec = """%s is the enumerating class of '%s' of Qt, which Qt
      writes in the namespace '%s'."""
      about = infoSpec % (ownName, enumName, spaceName)
    else:
      infoSpec = """%s is the enumerating class of '%s' of Qt, which Qt
      writes at the top of %s, in no class and no namespace."""
      about = infoSpec % (ownName, enumName, partName)
    infoSpec = """Written by dev_tooling.EnumGenerator from the records of
    Qt %s. Changes made here are lost."""
    heading = ' '.join((infoSpec % qtVersion).split())
    text = [
        '"""',
        *textwrap.wrap(' '.join(about.split()), width),
        '"""',
        '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen',
        *('#  %s' % line for line in textwrap.wrap(heading, width - 4)),
        'from __future__ import annotations',
        '',
        *imports,
        '',
        '',
        *first.split('\n'),
        *lines[end + 1:],
    ]
    if flagsName is not None:
      infoSpec = """The name Qt has for the combinations of %s, '%s'."""
      said = infoSpec % (ownName, flagsName)
      text.extend((
          '', '',
          *('#  %s' % line for line in textwrap.wrap(said, width - 4)),
          '%s = %s' % (flagsName.rpartition('::')[2], ownName)))
    return '%s\n' % '\n'.join(text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The C++ numbers a flags class may be, as 'CuteFlagsSpace' has them:
  #  how many bits, and whether there is a sign.
  __number_layouts__ = {
    'signed char'       : (8, True),
    'unsigned char'     : (8, False),
    'short'             : (16, True),
    'unsigned short'    : (16, False),
    'int'               : (32, True),
    'unsigned int'      : (32, False),
    'long long'         : (64, True),
    'unsigned long long': (64, False),
  }

  #  Private Variables
  __dependency_tree__ = None  # type: Optional[DependencyTree]
  __enum_name__ = None  # type: Optional[str]
  __part_name__ = None  # type: Optional[str]
  __work_folder__ = None  # type: Optional[str]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDependencyTree(self) -> DependencyTree:
    """Gives the tree the enum is taken from; see 'setDependencyTree'."""
    if self.__dependency_tree__ is None:
      raise MissingVariable(self, '__dependency_tree__', DependencyTree)
    return self.__dependency_tree__

  def getEnumName(self) -> str:
    """Gives the full name of the enum, as 'Qt::AlignmentFlag'."""
    if self.__enum_name__ is None:
      raise MissingVariable(self, '__enum_name__', str)
    return self.__enum_name__

  def getWorkFolder(self) -> str:
    """Gives the folder of the cutienator package; see 'setWorkFolder'."""
    if self.__work_folder__ is None:
      raise MissingVariable(self, '__work_folder__', str)
    return self.__work_folder__

  def getEnumRecord(self) -> Record:
    """
    Gives what the tree says of the enum; see
    'DependencyTree.getEnumRecord'.

    Raises
    ------

    ValueError
      The tree holds no enum of that name with names in it.
    """
    return self.getDependencyTree().getEnumRecord(
        self.getEnumName(), self.getPartName())

  def getPartName(self) -> str:
    """
    Gives the part of Qt the enum is written in, as 'QtCore'; every
    name the generator meets is seen from it, as 'DependencyTree' has
    it. Provided by you, through 'setPartName'.

    Raises
    ------

    MissingVariable
      'setPartName' has not been called.
    """
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    return self.__part_name__

  def getOwnerName(self) -> str:
    """
    Gives the class or namespace Qt writes the enum inside, as 'Qt' or
    'QPainter', or '' for an enum written inside nothing.
    """
    return self.getEnumRecord()['ownerName']

  def getOwnName(self) -> str:
    """Gives the name of the enum without its owner: 'AlignmentFlag'."""
    return self.getEnumRecord()['ownName']

  def getFlagsName(self) -> Optional[str]:
    """
    Gives the full name Qt has for the combinations of the enum, as
    'Qt::Alignment' for 'Qt::AlignmentFlag', or None for an enum Qt
    does not combine.

    Found for you among the other names for types that the tree keeps:
    Qt declares such a name as 'QFlags' of the enum.
    """
    wanted = 'QFlags<%s>' % self.getEnumName()
    aliasTypes = self.getDependencyTree().getAliasTypes(self.getPartName())
    found = [
        aliasName for aliasName in sorted(aliasTypes)
        if aliasTypes[aliasName] == wanted]
    #  The name the class or namespace of the enum declares comes first:
    #  'QtMocConstants::MetaObjectFlags', not the second name
    #  'QMetaObjectBuilder::MetaObjectFlags' another class gives it.
    owner = self.getEnumRecord()['ownerName']
    for aliasName in found:
      if aliasName.rpartition('::')[0] == owner:
        return aliasName
    return found[0] if found else None

  def isFlags(self) -> bool:
    """Says whether Qt combines the names of the enum into flags."""
    return False if self.getFlagsName() is None else True

  def getBesideFlagsName(self) -> Optional[str]:
    """Gives the full name Qt has for the combinations of the enum where
    Qt writes that name beside the enum, in the same class, namespace or
    top of a part, as 'Qt::Alignment' beside 'Qt::AlignmentFlag'; None
    where it has none, or writes it elsewhere."""
    flagsName = self.getFlagsName()
    if flagsName is None:
      return None
    if flagsName.rpartition('::')[0] != self.getOwnerName():
      return None
    return flagsName

  def getFileStem(self) -> str:
    """Gives the name of the file of the enumerating class without its
    ending, as '_alignment_flag' for 'Qt::AlignmentFlag'."""
    return '_%s' % self.getStem(self.getOwnName())

  def getSpaceFolders(self) -> Tuple[str, ...]:
    """Gives the folders of the package the file lies in, inside the
    folder of the part: those of the namespace Qt writes the enum in;
    see 'CuteName.getSpaceFolders'."""
    return CuteName.getSpaceFolders(self.getPartName(), self.getOwnerName())

  def getEnumFile(self) -> str:
    """
    Gives the full path of the file of the enumerating class, as
    '/some/folder/QtCore/Qt/_alignment_flag.py'. Having the path does
    not mean the file is there; 'write' makes it.

    Raises
    ------

    ValueError
      Qt writes the enum inside a class: it has no file of its own.
    """
    if self.getEnumRecord()['insideClass']:
      infoSpec = """Qt writes the enum '%s' inside a class, so it has no
      file of its own: it stands in the class file of that class."""
      raise ValueError(' '.join((infoSpec % self.getEnumName()).split()))
    return os.path.join(
        self.getWorkFolder(), self.getPartName(), *self.getSpaceFolders(),
        '%s.py' % self.getFileStem())

  def getHandedNames(self) -> Tuple[str, ...]:
    """
    Gives the name of each member that C++ has as a name of whatever
    the enum is written in as well, as 'AlignLeft' of 'Qt', in the
    order written: every name of the enum, and none for a scoped one,
    whose names C++ keeps inside it. The package of a namespace hands
    these out as its own names.
    """
    if self.getEnumRecord()['scoped']:
      return ()
    return (*(name for name, _ in self.getMembers()),)

  def getFileText(self) -> str:
    """Gives the whole text of the file of the enumerating class,
    without writing it; see 'writeFileText'."""
    return self.writeFileText(
        self.getNestedLines(79), self.getEnumName(), self.getPartName(),
        self.getBesideFlagsName(), HeaderReader.getQtVersion())

  def getNumberName(self) -> str:
    """
    Gives the C++ number the names of the enum are kept as, in the
    words the sigil files of the rituals use, as 'int' or 'unsigned
    int'.

    Found for you: the number the header fixes for the enum, as the
    compiler reads it, or else what follows from the numbers.

    Raises
    ------

    ValueError
      The header fixes a C++ number that is not the same on every
      system, as 'long'.
    """
    enumName = self.getEnumName()
    fixedTypes = self.getDependencyTree().getEnumTypes(self.getPartName())
    if enumName in fixedTypes:
      numberName = fixedTypes[enumName][1]
      if numberName not in self.__number_layouts__:
        infoSpec = """The enum '%s' is kept as the C++ number '%s', which
        is not one a flags class may be."""
        info = infoSpec % (enumName, numberName)
        raise ValueError(' '.join(info.split()))
      return numberName
    numbers = [number for _, number in self.getEnumRecord()['members']]
    low, high = min(numbers), max(numbers)
    if low < 0:
      fits = -(1 << 31) <= low and high < (1 << 31)
      return 'int' if fits else 'long long'
    if high < (1 << 31):
      return 'int'
    return 'unsigned int' if high < (1 << 32) else 'unsigned long long'

  def getMembers(self) -> Members:
    """
    Gives each name of the enum as the file writes it, with its number,
    in the order Qt writes them.

    Raises
    ------

    ValueError
      A name is a word of Python that no word stands in for, or two
      names would be written alike.
    """
    enumName, members, seen = self.getEnumName(), [], set()
    for name, number in self.getEnumRecord()['members']:
      if keyword.iskeyword(name):
        if name not in PYTHON_WORDS:
          infoSpec = """'%s::%s' is a word of Python, and no word is
          decided to stand in for it."""
          info = infoSpec % (enumName, name)
          raise ValueError(' '.join(info.split()))
        name = PYTHON_WORDS[name]
      if name in seen:
        infoSpec = """Two names of '%s' would both be written '%s'."""
        raise ValueError(infoSpec % (enumName, name))
      seen.add(name)
      members.append((name, number))
    return (*members,)

  def findRefusal(self) -> Optional[str]:
    """
    Says why the enum is not written, or gives None for one that is.

    Returns
    -------

    Optional[str]
      'numbers not known' for an enum whose numbers the compiler did not
      write down as whole numbers; 'None names a flag' for a flags enum
      with a flag named 'None', which Python writes 'NULL', the name a
      flags class keeps for 0; 'not of Qt's public API' for one Qt
      keeps out of it (see 'DependencyTree.isPublicEnum'; his decision
      of 2026-12-08), as one it declares private in its class; or
      None. One Qt declares protected is written as any other.
    """
    tree = self.getDependencyTree()
    if not tree.isPublicEnum(self.getEnumName(), self.getPartName()):
      return "not of Qt's public API"
    record = self.getEnumRecord()
    if self.isFlags() and any(
        PYTHON_WORDS.get(name) == 'NULL' and number != 0
        for name, number in record['members']):
      #  'None' is a word of Python, written 'NULL', and a flags class
      #  keeps 'NULL' for the number 0: 'FileInfoThread::UpdateType'
      #  names its first flag 'None'.
      return 'None names a flag'
    if record['unsure'] is not None:
      return 'numbers not known'
    return None

  def _getHeading(self) -> str:
    """Says who wrote a file, from what, and that it is written anew."""
    headerPath = self.getEnumRecord()['headerPath']
    relative = os.path.relpath(headerPath, HeaderReader.getQtHeaderFolder())
    infoSpec = """Written by dev_tooling.EnumGenerator from the records
    of %s, Qt %s. Changes made here are lost."""
    info = infoSpec % (relative, HeaderReader.getQtVersion())
    return ' '.join(info.split())

  def _getMemberLine(self, name: str, number: int, width: int = 77) -> str:
    """Gives the line of the class body that declares one name, two
    letters in; see 'writeMemberLine'."""
    return self.writeMemberLine(name, number, self.isFlags(), width)

  def getStatement(self) -> str:
    """Gives what the class statement of the enumerating class says in
    its brackets, as 'CuteNum' or "CuteFlags, number='unsigned int',
    scoped=True": the class it is built on, the C++ number of a flags
    class that is not 'int', and whether C++ keeps the names inside the
    enum."""
    statement = 'CuteNum'
    if self.isFlags():
      statement = 'CuteFlags'
      numberName = self.getNumberName()
      if numberName != 'int':
        statement = """CuteFlags, number='%s'""" % numberName
    if self.getEnumRecord()['scoped']:
      statement = '%s, scoped=True' % statement
    return statement

  def getAbout(self) -> str:
    """Gives the docstring of the enumerating class, as one line."""
    enumName, flagsName = self.getEnumName(), self.getFlagsName()
    kind = 'enum' if flagsName is None else 'flags enum'
    infoSpec = """The %s '%s' of Qt, with the %d names Qt gives in it."""
    about = infoSpec % (kind, enumName, len(self.getMembers()))
    if flagsName is not None:
      infoSpec = """%s Qt names the type of its combinations '%s'."""
      about = infoSpec % (about, flagsName)
    if self.getEnumRecord()['scoped']:
      infoSpec = """%s C++ keeps these names inside the enum, so the
      class that holds the enum does not have them."""
      about = ' '.join((infoSpec % about).split())
    return about

  def getNestedLines(self, width: int = 77) -> List[str]:
    """
    Gives the class of the enum as the lines that stand in the body of
    the class Qt writes the enum inside, where C++, PySide6 and PyQt
    have it: 'QCalendarWidget.VerticalHeaderFormat'. Each line is at
    most 'width' letters long, two letters in, the class statement too;
    but for the line of a name too long for any, see 'writeMemberLine'.

    Raises
    ------

    ValueError
      The enum is not written; see 'findRefusal'.
    """
    refusal = self.findRefusal()
    if refusal is not None:
      infoSpec = """The enum '%s' is not written: %s."""
      raise ValueError(infoSpec % (self.getEnumName(), refusal))
    return self.writeNestedLines(
        self.getOwnName(), self.getStatement(), self.getAbout(),
        self.getMembers(), width)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDependencyTree(self, dependencyTree: DependencyTree) -> None:
    """
    Tells the generator which tree to take the enum from.

    Required before everything else. Calling it again replaces the tree
    given before.

    Raises
    ------

    TypeException
      'dependencyTree' is not a 'DependencyTree'.
    """
    if not isinstance(dependencyTree, DependencyTree):
      raise TypeException('dependencyTree', dependencyTree, DependencyTree)
    self.__dependency_tree__ = dependencyTree

  def setEnumName(self, enumName: str) -> None:
    """
    Tells the generator which enum to write, by its full name, as
    'Qt::AlignmentFlag'.

    Raises
    ------

    TypeException
      'enumName' is not text.
    """
    if not isinstance(enumName, str):
      raise TypeException('enumName', enumName, str)
    self.__enum_name__ = enumName

  def setPartName(self, partName: str) -> None:
    """
    Tells the generator which part of Qt the enum is written in, as
    'QtCore': two parts may each write an enum by one name.

    Raises
    ------

    TypeException
      'partName' is not text.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    self.__part_name__ = partName

  def setWorkFolder(self, workFolder: str) -> None:
    """
    Tells the generator where the cutienator package is, as
    'src/cutienator'. The file is written into the folder of its part
    of Qt inside it, which has to exist.

    Raises
    ------

    TypeException
      'workFolder' is not text.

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
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    try:
      enumName = self.getEnumName()
    except MissingVariable:
      return '<EnumGenerator, no enum named yet>'
    return '<EnumGenerator of %s>' % enumName

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def write(self) -> str:
    """
    Writes the file of the enumerating class, replacing the one written
    before, and makes its folder when there is none.

    Returns
    -------

    str
      The full path of the file, which now exists.
    """
    enumFile, text = self.getEnumFile(), self.getFileText()
    os.makedirs(os.path.dirname(enumFile), exist_ok=True)
    with open(enumFile, 'w') as file:
      file.write(text)
    return enumFile
