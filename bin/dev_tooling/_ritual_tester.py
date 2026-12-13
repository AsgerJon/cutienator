"""RitualTester verifies the ritual file a RitualGenerator wrote."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import subprocess
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.occult import System

from . import HeaderFolder, HeaderReader, Machine, RitualGenerator
from .ritual_experts import ListExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  Record = Dict[str, Any]
  Faults = Tuple[str, ...]


class RitualTester:
  """
  Verifies the ritual file a 'RitualGenerator' wrote. This is the
  tester side of the tooling. It takes nothing the generator says on
  trust: it compiles the file, looks at what came out, and reads the
  record of the class itself.

    tester = RitualTester()
    tester.setRitualGenerator(generator)   # after 'generator.write()'
    tester.test()
    tester.passed()      # True when no fault was found
    tester.getFaults()   # each fault, in words

  Terms
  -----

  - A fault is one thing found wrong, said in a sentence.
  - The target file is the shared object the ritual file is compiled
    into, beside the ritual file, as 'libq_object.so' on Linux. It is
    built as 'Rituals.summon' builds a part, with what cutienator's
    'System' tells 'clang++' on the system: so it offers rituals to
    others and nothing else.

  You provide
  -----------

  - 'setInstalledFolder': the folder of an installed Qt of the version
    read, as 'tmp/scratch/kit/qt_linux/6.12.0/gcc_64', which holds
    'include', 'lib' and 'mkspecs'. Every ritual file is compiled
    against that Qt and nothing else. Once, for every 'RitualTester'.
    Required.
  - 'setRitualGenerator': the generator whose ritual file is to be
    verified, with its three setters called and 'write' done. Required.

  What it checks
  --------------

  1. The ritual file on disk is what the generator would write now,
     and so is the sigil file beside it, which reads back as the sigils
     the generator decided.
  2. 'clang++' compiles it against the header files of the installed
     Qt, and finds every Qt function it calls in that Qt's shared
     objects. A ritual handing a Qt function a wrong type does not
     compile, and neither does one calling a function that Qt declares
     and offers nowhere.
  3. The target file offers the rituals the generator says it wrote,
     and nothing besides. A ritual that stands between Qt's own '#if'
     lines is rightly missing where one of them does not hold for the
     installed Qt; the compiler of that Qt is asked which hold. Any
     other ritual has to be there.
  4. Every ritual is named after a function the class really has, as
     the record of the class has it: the ritual of a function once more
     with a list in the place of an address and a count, as
     'ritual_listed_ZN8QPainter10drawPointsEPK7QPointFi', after that
     function too. The ritual reading or writing a data member is named
     after a data member the class has, as
     'ritual_get_9QTextEdit14ExtraSelection6cursor', and so is every
     reason given for one.
  5. Every function the header declares for the class is accounted
     for: written, or not written with a reason. More are expected for
     what the compiler writes itself: the destructor of a class C++ can
     copy that declares none; the plain constructor of a class that
     declares no constructor; the copying one of a class C++ can copy
     that declares none. A data member is no function, and neither is
     a function once more with a list: each such ritual counts nothing,
     written or not. One not written is told from a function of the
     header by nothing but its words, so the generator says which they
     are ('RitualGenerator.getNotWrittenListed'): no more of them,
     written or not, than the header has functions taking an address
     and a count, and each an entry of those not written.

  What to expect
  --------------

  - 'test' takes one to three seconds, most of it compiling.
  - No Qt that the generator read is used here: only the installed Qt
    given to 'setInstalledFolder', as a user's machine has one.
  - A fault is never raised. It is listed, and 'passed' is then False.
    'test' raises only when it cannot test at all.
  - What is not checked yet: that calling a ritual does what calling
    the Qt function does. That needs the same steps run both ways and
    compared.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _run(*command: str, **kwargs) -> Tuple[int, str, str]:
    """
    Runs one program to its end and gives its return code, what it
    printed and what it complained about. A failure is given, not
    raised. The keyword 'given' is text handed to the program as its
    input.

    On Windows a long command of 'clang++' is handed over in a file:
    see 'Machine.handOver'. The command of a ritual file names every
    folder of headers of the installed Qt, some six hundred with every
    part.

    Raises
    ------

    FileNotFoundError
      The program is not installed on this machine.
    """
    try:
      with Machine.handOver(command) as words:
        done = subprocess.run(
            words, input=kwargs.get('given', None), capture_output=True,
            text=True)
    except FileNotFoundError as fileNotFoundError:
      infoSpec = """The program '%s' is needed and is not installed."""
      raise FileNotFoundError(infoSpec % command[0]) from fileNotFoundError
    return done.returncode, done.stdout, done.stderr

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What the compiler calls the functions of a class, templates among
  #  them. Kept here on its own, apart from what the generator knows.
  __counted_kinds__ = (
      'CXXConstructorDecl', 'CXXDestructorDecl', 'CXXMethodDecl',
      'CXXConversionDecl', 'FunctionTemplateDecl',
  )
  #  The words a reason for a data member is given in, as 'FieldExpert'
  #  writes them, for the member itself or for the ritual reading or
  #  writing it: 'the data member QTextCursor QTextEdit::ExtraSelection'
  #  '::cursor'. The name of the member is the last word, after '::'.
  __member_reason__ = re.compile(
      r'^(?:(?:reads|writes) )?the data member .*::(\w*)$')


  #  Fallback Variables

  #  The folder of the installed Qt every ritual file is compiled
  #  against, and what its compiler said of each '#if' asked so far:
  #  whether it holds. Kept for every 'RitualTester'.
  __installed_folder__ = None  # type: Optional[str]
  __installed_spec__ = None  # type: Optional[str]
  __held_conditions__ = dict()  # type: Dict[str, bool]

  #  Private Variables
  __ritual_generator__ = None  # type: Optional[RitualGenerator]
  __found_faults__ = None  # type: Optional[Faults]
  __compiler_said__ = None  # type: Optional[str]
  __offered_names__ = None  # type: Optional[Tuple[str, ...]]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getInstalledFolder(cls) -> str:
    """
    Gives the folder of the installed Qt every ritual file is compiled
    against, as 'tmp/scratch/kit/qt_linux/6.12.0/gcc_64'.

    Provided by you, through 'setInstalledFolder'.

    Raises
    ------

    MissingVariable
      'setInstalledFolder' has not been called.
    """
    if cls.__installed_folder__ is None:
      raise MissingVariable(cls, '__installed_folder__', str)
    return cls.__installed_folder__

  @classmethod
  def setInstalledFolder(cls, installedFolder: str) -> None:
    """
    Tells which installed Qt the ritual files are compiled and linked
    against. It has to be of the version the header files were read
    from.

    Raises
    ------

    TypeException
      The path is not text.

    FileNotFoundError
      The folder lacks 'include', 'lib' or 'mkspecs', or holds no
      header files of the version read: no folder of that name where
      cutienator's 'System' says the system keeps the headers of
      QtCore Qt calls private, 'include/QtCore/6.12.0' on Linux and
      Windows, 'lib/QtCore.framework/Headers/6.12.0' on macOS.
    """
    if not isinstance(installedFolder, str):
      raise TypeException('installedFolder', installedFolder, str)
    installedFolder = os.path.abspath(installedFolder)
    version = HeaderReader.getQtVersion()
    include = os.path.join(installedFolder, 'include')
    library = os.path.join(installedFolder, 'lib')
    versioned = [
        os.path.relpath(folder, installedFolder)
        for folder in System.getHere().getPrivateFolders(
            include, library, version, 'QtCore')
        if os.path.basename(folder) == version
    ]
    for needed in ('include', 'lib', 'mkspecs', *versioned[:1]):
      if not os.path.isdir(os.path.join(installedFolder, needed)):
        infoSpec = """'%s' is no folder of an installed Qt %s: it has no
        '%s'."""
        info = infoSpec % (installedFolder, version, needed)
        raise FileNotFoundError(' '.join(info.split()))
    cls.__installed_folder__ = installedFolder
    cls.__installed_spec__ = None
    cls.__held_conditions__ = dict()

  def getIncludeFolders(self) -> Tuple[str, ...]:
    """
    Gives the folders the compiler looks in for header files, all in
    the installed Qt: its 'include'; for each part, its folder there,
    as 'include/QtCore', and the folders its headers Qt calls private
    pull others in from, where cutienator's 'System' says the system
    keeps them: on Linux 'include/QtCore/6.12.0', its 'QtCore' and the
    'private' in that, on macOS the same inside 'QtCore.framework'; and
    the folder in 'mkspecs' that 'getInstalledSpec' names, where Qt
    keeps 'qplatformdefs.h', as 'mkspecs/linux-g++'.
    """
    folder = self.getInstalledFolder()
    include = os.path.join(folder, 'include')
    library = os.path.join(folder, 'lib')
    version = HeaderReader.getQtVersion()
    system = System.getHere()
    found = [include]
    #  First the part and the parts it needs, the nearest first, then
    #  the others in the order of the alphabet, as 'Rituals.summon'
    #  builds every part: the compiler takes the first file it finds by
    #  a name, and two parts may each have one, as
    #  'private/qabstractseries_p.h' of QtCharts and of QtGraphs, or
    #  'QTransform' of Qt3DCore and of QtGui, which QtCanvasPainter's
    #  'qcpaint_p.h' names, meaning QtGui's.
    generator = self.getRitualGenerator()
    order = HeaderReader.getNeededParts(generator.getPartName())
    names = set()  # type: Set[str]
    if os.path.isdir(include):
      names.update(os.listdir(include))
    if os.path.isdir(library):
      #  On macOS each part of Qt is a framework, with its headers.
      names.update(
          name[:-len('.framework')] for name in os.listdir(library)
          if name.endswith('.framework'))
    ordered = [
        *(name for name in order if name in names),
        *(name for name in sorted(names) if name not in order)]
    for name in ordered:
      #  The folder of each part, as a build of a module that uses it
      #  has, so that '#include "qqmlintegration.h"' finds that of
      #  QtQmlIntegration, a part with no private headers.
      candidates = [os.path.join(include, name)]
      candidates.extend(
          system.getPrivateFolders(include, library, version, name))
      for candidate in candidates:
        if os.path.isdir(candidate) and candidate not in found:
          found.append(candidate)
    found.append(os.path.join(folder, 'mkspecs', self.getInstalledSpec()))
    return (*found,)

  @classmethod
  def getInstalledSpec(cls) -> str:
    """
    Gives the folder in 'mkspecs' of the installed Qt that holds what
    it knows of the system and the compiler it was built for, as
    'linux-g++', 'macx-clang' or, for the Qt of Visual Studio,
    'win32-msvc'. The 'qmake6' of that Qt is asked, as cutienator's
    'Summon' asks it: 'qmake6 -query QMAKE_SPEC'. Asked once, for every
    'RitualTester'.

    Raises
    ------

    FileNotFoundError
      The installed Qt has no 'qmake6' in its 'bin'.

    RuntimeError
      'qmake6' gave no answer.
    """
    if cls.__installed_spec__ is None:
      qmake = os.path.join(cls.getInstalledFolder(), 'bin', 'qmake6')
      returnCode, said, complained = cls._run(
          qmake, '-query', 'QMAKE_SPEC')
      if returnCode or not said.strip():
        infoSpec = """'%s -query QMAKE_SPEC' gave no answer: %s"""
        info = infoSpec % (qmake, complained.strip())
        raise RuntimeError(' '.join(info.split()))
      cls.__installed_spec__ = said.strip()
    return cls.__installed_spec__

  def _findHeld(self, conditions: Set[str]) -> Dict[str, bool]:
    """
    Gives, for each '#if' condition, whether it holds for the installed
    Qt: its preprocessor reads every one once, after the header files
    that answer them, the public and the private one, of the part of
    the class, of every part it needs, and of every part whose switch
    a condition asks, and says which lines it kept. The answers are
    kept for every 'RitualTester'.

    Those parts only: a header file of a part sees no other, and Qt
    refuses some parts in one file, as QtGraphs with QtCharts.

    Raises
    ------

    RuntimeError
      The preprocessor refused the conditions. Its message is kept.
    """
    kept = self.__held_conditions__
    asked = sorted(c for c in conditions if c not in kept)
    if asked:
      generator = self.getRitualGenerator()
      tree = generator.getDependencyTree()
      held = {reader.getPartName() for reader in tree.getHeaderReaders()}
      wanted, at = [generator.getPartName()], 0
      while at < len(wanted):
        try:
          needs = HeaderFolder.getPartNeeds(wanted[at])
        except LookupError:
          needs = ()
        wanted.extend(need for need in needs if need not in wanted)
        at += 1
      wanted.reverse()
      folder = HeaderReader.getHeaderFolder()
      for condition in asked:
        for switch in re.findall(r'QT_CONFIG\((\w+)\)', condition):
          owner = folder.getSwitchOwner(switch)
          if owner is not None and owner[0] not in wanted:
            wanted.append(owner[0])
      lines = []  # type: List[str]
      for partName in wanted:
        if partName not in held:
          continue
        lines.append('#include <%s/%s>' % (
            partName, HeaderFolder.getGlobalHeader(partName)))
        if not HeaderFolder.getPrivateGlobalHeader(partName):
          #  A part with no private switches of its own, as QtXml.
          continue
        lines.append('#include <%s/private/%s>' % (
            partName, HeaderFolder.getPrivateGlobalHeader(partName)))
      for index, condition in enumerate(asked):
        lines.extend((
            '#if %s' % condition, 'cutienator_held_%d' % index, '#endif'))
      #  Told what 'getCommand' tells the compiler, as on macOS '-F'
      #  with the folder of the frameworks, where alone the header
      #  files of most parts lie there.
      library = os.path.join(self.getInstalledFolder(), 'lib')
      command = (
          'clang++', '-std=gnu++17', '-x', 'c++', '-E', '-P',
          *System.getHere().getCompilerFlags(library),
          *('-I%s' % one for one in self.getIncludeFolders()), '-')
      returnCode, said, complained = self._run(
          *command, given='\n'.join(lines))
      if returnCode:
        infoSpec = """The preprocessor of the installed Qt refused the
        '#if' lines asked of it: %s"""
        info = infoSpec % ' '.join(complained.split())[:1200]
        raise RuntimeError(' '.join(info.split()))
      for index, condition in enumerate(asked):
        found = re.search(r'\bcutienator_held_%d\b' % index, said)
        kept[condition] = found is not None
    return {condition: kept[condition] for condition in conditions}

  def getRitualGenerator(self) -> RitualGenerator:
    """
    Gives the generator whose ritual file is verified.

    Provided by you, through 'setRitualGenerator'. Nothing fills it in
    for you.

    Raises
    ------

    MissingVariable
      'setRitualGenerator' has not been called.
    """
    if self.__ritual_generator__ is None:
      raise MissingVariable(self, '__ritual_generator__', RitualGenerator)
    return self.__ritual_generator__

  def getTargetFile(self) -> str:
    """
    Gives the full path of the target file: the shared object of the
    name 'Machine.getLibraryName' gives, beside the ritual file, as
    'libq_object.so' on Linux.

    Found for you. Having the path does not mean the file is there;
    'test' makes it.
    """
    generator = self.getRitualGenerator()
    name = Machine.getLibraryName(generator.getFileStem())
    return os.path.join(generator.getWorkFolder(), name)

  def getCommand(self) -> Tuple[str, ...]:
    """
    Gives the exact 'clang++' command 'test' compiles with, without
    running it.

    Found for you. The compiler and its '-std' are those the headers
    were read with: see 'HeaderReader.getCompilerCommand'. A header may
    give a class other functions for another compiler or another
    standard, as Qt's 'qfloat16.h' does, and a ritual written from what
    one of them read would then not compile with the other. Header
    files and shared objects are those of the installed Qt, and what
    the system adds is what cutienator's 'System' tells 'Summon' there,
    so the target file is built as 'Rituals.summon' builds a part.

    Returns
    -------

    Tuple[str, ...]
      One argument per entry: 'clang++', then
      '-std=gnu++17', the standard the headers were read by;
      '-shared', to make a shared object and not a program;
      '-O2', so the compiler tidies the result;
      '-fno-access-control', so the compiler lets a ritual call a
      function C++ marks 'private' or 'protected';
      '-DQT_USE_QSTRINGBUILDER', as cutienator's 'Summon' tells it;
      what 'System.getCompilerFlags' and 'System.getLinkerFlags' give,
      as on Linux '-fPIC', the two '-fvisibility' flags, so the target
      file offers nothing but rituals, and '-Wl,--no-undefined', so a
      ritual calling a function that no Qt shared object offers stops
      the build;
      '-I' with each folder of 'getIncludeFolders';
      the path of the ritual file;
      '-o' with the path of the target file;
      the installed Qt's shared object of each part of the tree, in
      the order the part of the class sees them, its own first: a name
      two parts offer, as a function of QtGraphs' 'QBarSeries' and of
      QtCharts' one, is found in the first.
    """
    generator = self.getRitualGenerator()
    tree = generator.getDependencyTree()
    partNames = tree.getPartOrder(generator.getPartName())
    library = os.path.join(self.getInstalledFolder(), 'lib')
    system = System.getHere()
    return (
        'clang++', '-std=gnu++17', '-shared', '-O2', '-fno-access-control',
        '-DQT_USE_QSTRINGBUILDER',
        *system.getCompilerFlags(library),
        *system.getLinkerFlags(library),
        *('-I%s' % folder for folder in self.getIncludeFolders()),
        generator.getRitualFile(),
        '-o', self.getTargetFile(),
        *(path for path in (
            os.path.join(library, system.getQtFileName(partName))
            for partName in partNames)
          #  A part that is header files alone, as QtQmlIntegration,
          #  has no shared object.
          if os.path.isfile(path)),
    )

  def _createFaults(self, ) -> None:
    """Runs every check and keeps the faults found."""
    generator = self.getRitualGenerator()
    ritualFile = generator.getRitualFile()
    self.__compiler_said__ = ''
    self.__offered_names__ = ()
    if not os.path.isfile(ritualFile):
      infoSpec = """There is no ritual file at '%s'. Call 'write' on the
      generator first."""
      raise FileNotFoundError(' '.join((infoSpec % ritualFile).split()))
    faults = []  # type: List[str]
    with open(ritualFile) as file:
      onDisk = file.read()
    if onDisk != generator.getRitualText():
      infoSpec = """The ritual file '%s' is not what the generator would
      write now. It was changed by hand, or written from other
      records."""
      faults.append(' '.join((infoSpec % ritualFile).split()))
    sigilFile = generator.getSigilFile()
    onDisk = None  # type: Optional[str]
    if os.path.isfile(sigilFile):
      with open(sigilFile) as file:
        onDisk = file.read()
    if onDisk != generator.getSigilText():
      infoSpec = """The sigil file '%s' is not what the generator would
      write now. It is missing, was changed by hand, or was written from
      other records."""
      faults.append(' '.join((infoSpec % sigilFile).split()))
    else:
      #  What the file says has to be read back as the sigils themselves.
      try:
        held = json.loads(onDisk)['sigils']
      except (ValueError, KeyError) as exception:
        infoSpec = """The sigil file '%s' cannot be read back: %s"""
        faults.append(infoSpec % (sigilFile, exception))
      else:
        sigils = generator.getSigils()
        if held != {name: [*sigil] for name, sigil in sigils.items()}:
          infoSpec = """The sigil file '%s' reads back as other sigils
          than the generator decided."""
          faults.append(' '.join((infoSpec % sigilFile).split()))
    written = generator.getWritten()
    names = [ritual['ritualName'] for ritual in written]
    for name in sorted({n for n in names if names.count(n) > 1}):
      infoSpec = """The generator wrote two rituals named '%s'."""
      faults.append(infoSpec % name)
    faults.extend(self._findAccountingFaults())
    returnCode, _, complained = self._run(*self.getCommand())
    self.__compiler_said__ = complained.strip()
    if returnCode:
      infoSpec = """'clang++' does not compile the ritual file '%s'. It said:
      %s"""
      faults.append(infoSpec % (ritualFile, complained.strip()))
      self.__found_faults__ = (*faults,)
      return
    offered = self._listOffered()
    self.__offered_names__ = (*sorted(offered),)
    #  A ritual between '#if' lines is rightly missing where one of them
    #  does not hold for the installed Qt, and so is every ritual of a
    #  file whose class stands under one that does not hold.
    wholeFile = generator.getFileConditions()
    asked = {*wholeFile}
    for ritual in written:
      asked.update(ritual.get('conditions', ()))
    held = self._findHeld(asked)
    fileHolds = all(held[one] for one in wholeFile)
    for ritual in written:
      name = ritual['ritualName']
      if name in offered:
        continue
      if not fileHolds:
        continue
      if not all(held[one] for one in ritual.get('conditions', ())):
        continue
      infoSpec = """The ritual '%s' was written, and the target file does
      not offer it, though every '#if' line around it holds for the
      installed Qt."""
      faults.append(' '.join((infoSpec % name).split()))
    for name in sorted(offered - {*names}):
      infoSpec = """The target file offers '%s', which is no ritual the
      generator wrote."""
      faults.append(' '.join((infoSpec % name).split()))
    self.__found_faults__ = (*faults,)

  def getFaults(self, **kwargs) -> Faults:
    """
    Gives each fault the checks found, in words.

    Found for you: the checks are run at the first call, as 'test'
    does, and the answer kept. You pass nothing; the keyword is for the
    method's own use.

    Returns
    -------

    Faults
      A 'Tuple[str, ...]', one sentence per fault. It is empty when
      every check passed.

    Raises
    ------

    MissingVariable
      'setRitualGenerator' has not been called.

    FileNotFoundError
      The ritual file has not been written, or 'clang++' or 'nm' is not
      installed.
    """
    if self.__found_faults__ is None:
      if kwargs.get('_recursion', False):
        raise RecursionError
      self._createFaults()
      return self.getFaults(_recursion=True)
    return self.__found_faults__

  def getCompilerSaid(self) -> str:
    """
    Gives what 'clang++' printed while compiling: its warnings when it
    compiled, its refusal when it did not, and '' when it said nothing.
    """
    self.getFaults()
    return self.__compiler_said__

  def getOfferedNames(self) -> Tuple[str, ...]:
    """
    Gives the name of everything the target file offers, in
    alphabetical order, as the program 'nm' lists it. It is empty when
    the ritual file did not compile.
    """
    self.getFaults()
    return self.__offered_names__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setRitualGenerator(self, ritualGenerator: RitualGenerator) -> None:
    """
    Tells the tester which generator's ritual file to verify.

    Required. Calling it again forgets what was found before.

    Parameters
    ----------

    ritualGenerator : RitualGenerator
      A generator with its dependency tree, class name and work folder
      set. Its 'write' must be done before 'test'.

    Raises
    ------

    TypeException
      'ritualGenerator' is not a 'RitualGenerator'.
    """
    if not isinstance(ritualGenerator, RitualGenerator):
      raise TypeException(
          'ritualGenerator', ritualGenerator, RitualGenerator)
    self.__ritual_generator__ = ritualGenerator
    self.__found_faults__ = None
    self.__compiler_said__ = None
    self.__offered_names__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Says what is tested and, once tested, how many faults there are."""
    clsName = type(self).__name__
    if self.__ritual_generator__ is None:
      return '<%s still waiting for: setRitualGenerator>' % clsName
    className = self.__ritual_generator__.getClassName()
    if self.__found_faults__ is None:
      return "<%s of the class '%s', not tested yet>" % (clsName, className)
    count = len(self.__found_faults__)
    return "<%s of the class '%s': %d faults>" % (clsName, className, count)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findAccountingFaults(self) -> List[str]:
    """
    Gives the faults of checks 4 and 5, which look at the plans of the
    generator and the record of the class, and compile nothing: each
    ritual named after no function, or no data member, the class has,
    each reason given for a data member the class lacks, and a count of
    the functions accounted for that does not match the header.
    """
    generator = self.getRitualGenerator()
    className = generator.getClassName()
    written, notWritten = generator.getWritten(), generator.getNotWritten()
    faults = []  # type: List[str]
    counted, compilerNames = self._countFunctions(className)
    memberNames = self._findMemberNames(className)
    lengths = ''.join(self._findNamePieces(className))
    fieldNames = {
        'ritual_%s_%s%d%s' % (role, lengths, len(name), name)
        for name in memberNames if name for role in ('get', 'set')}
    listed = 'ritual_listed'
    #  Some kinds of ritual stand for no function of the header by
    #  themselves: the one giving where a part of an object is, the one
    #  handing a Python function over, those of a list or a map, the one
    #  removing a held value Python got, and the one running just the
    #  class's own function, which is named after that function. Nor
    #  does one reading or writing a data member, which is named after
    #  that member, or one of a function once more with a list, which
    #  is named after that function.
    apart = ('cast', 'take', 'own', 'list', 'map', 'drop', 'field',
             'method list', 'smart helper', 'meta type')
    for ritual in written:
      name, kind = ritual['ritualName'], ritual['kind']
      if kind in ('cast', 'take', 'list', 'map', 'drop', 'method list',
                  'smart helper', 'meta type'):
        continue
      if kind == 'field':
        if name not in fieldNames:
          infoSpec = """The ritual '%s' is named after no data member the
          class '%s' has."""
          faults.append(' '.join((infoSpec % (name, className)).split()))
        continue
      start = len('ritual')
      if kind == 'own':
        start = len('ritual_own')
      elif name.startswith(listed):
        start = len(listed)
      if name[start:] not in compilerNames:
        infoSpec = """The ritual '%s' is named after no function the
        class '%s' has."""
        faults.append(' '.join((infoSpec % (name, className)).split()))
    counting = [
        r for r in written
        if r['kind'] not in apart and not r['ritualName'].startswith(listed)]
    twinsWritten = len([
        r for r in written if r['ritualName'].startswith(listed)])
    functionsNot = []  # type: List[Tuple[str, str]]
    for entry in notWritten:
      shown = entry[0]
      matched = self.__member_reason__.match(' '.join(shown.split()))
      if matched is None:
        #  The very entry, which 'getNotWrittenListed' may give too.
        functionsNot.append(entry)
        continue
      if matched.group(1) not in memberNames:
        infoSpec = """The generator gives a reason for '%s', and the
        class '%s' has no data member of that name."""
        faults.append(' '.join((infoSpec % (shown, className)).split()))
    #  A function once more with a list, not written, is told apart from
    #  a function of the header by nothing but its words: the generator
    #  says which entries they are, and they count nothing.
    listedNot = generator.getNotWrittenListed()
    if not isinstance(listedNot, tuple):
      raise TypeException('listedNot', listedNot, tuple)
    entries = {id(entry) for entry in notWritten}
    for shown, _ in [e for e in listedNot if id(e) not in entries]:
      infoSpec = """The generator gives '%s' as a function once more
      with a list not written, and it is no entry of those not written
      of the class '%s'."""
      faults.append(' '.join((infoSpec % (shown, className)).split()))
    pairs = self._countPairs(className)
    if twinsWritten + len(listedNot) > pairs:
      infoSpec = """The header declares %d functions for the class '%s'
      that take an address and a count, and the generator gives %d
      rituals of a function once more with a list: %d written and %d
      not."""
      info = infoSpec % (
          pairs, className, twinsWritten + len(listedNot), twinsWritten,
          len(listedNot))
      faults.append(' '.join(info.split()))
    left = {id(entry) for entry in listedNot}
    functionsNot = [
        entry for entry in functionsNot if id(entry) not in left]
    accounted = len(counting) + len(functionsNot)
    if counted != accounted:
      infoSpec = """The header declares %d functions for the class '%s',
      and the generator accounts for %d: %d written and %d not."""
      info = infoSpec % (
          counted, className, accounted, len(counting), len(functionsNot),
      )
      answered = [' '.join(r['function'].split()) for r in counting]
      answered.extend(' '.join(n.split()) for n, _ in functionsNot)
      twice = sorted({n for n in answered if answered.count(n) > 1})
      if twice:
        info = '%s Answered more than once: %s.' % (info, '; '.join(twice))
      faults.append(' '.join(info.split()))
    return faults

  def _findNamePieces(self, className: str) -> List[str]:
    """
    Gives the words of the class name as the compiler writes them in its
    own name of a function of the class, each with its length in front,
    as ['9QTextEdit', '14ExtraSelection'], read from the tree and not
    from the generator: a class in an anonymous namespace has that
    namespace among them, as the compiler names it, '12_GLOBAL__N_1';
    see 'DependencyTree.getAnonymousPlace'.
    """
    generator = self.getRitualGenerator()
    tree = generator.getDependencyTree()
    pieces = ['%d%s' % (len(word), word) for word in className.split('::')]
    place = tree.getAnonymousPlace(className, generator.getPartName())
    if place is not None:
      pieces.insert(place, '12_GLOBAL__N_1')
    return pieces

  def _findMemberNames(self, className: str) -> Set[str]:
    """Gives the name of each data member the record of the class has,
    '' for one the compiler gives no name."""
    generator = self.getRitualGenerator()
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    record = tree.getClassRecord(className, partName)
    return {
        member.get('name', '') for member in record.get('inner', ())
        if isinstance(member, dict) and member.get('kind') == 'FieldDecl'}

  def _countPairs(self, className: str) -> int:
    """Gives how many functions the header declares for the class that
    take the address of objects of a class together with how many there
    are, as 'drawPoints(const QPointF *points, int pointCount)': each
    may have a ritual once more with a list; see
    'ListExpert.findCounted'."""
    generator = self.getRitualGenerator()
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    record = tree.getClassRecord(className, partName)
    kinds = ('CXXConstructorDecl', 'CXXDestructorDecl', 'CXXMethodDecl',
             'CXXConversionDecl')
    return len([
        member for member in record.get('inner', ())
        if isinstance(member, dict) and member.get('kind') in kinds
        and not member.get('isImplicit') and ListExpert.findCounted(member)])

  def _countFunctions(self, className: str) -> Tuple[int, Set[str]]:
    """
    Reads the record of a class without the help of the generator, and
    gives how many functions the header declares for it, and the
    compiler's own name of each one that has such a name.

    The functions the compiler writes itself count as well, under the
    name the compiler gives each: for a class C++ can copy that
    declares no destructor, that destructor, as '_ZN5QSizeD1Ev' for
    'QSize'; for a class that declares no constructor, the plain one
    where the compiler can write it, as '_ZN9QTextEdit14ExtraSelection'
    'C1Ev'; for a class C++ can copy that declares no constructor
    copying an object, that one where the compiler writes it taking a
    'const' object, as '_ZN6QColorC1ERKS_', whose 'S_' stands for the
    class, written once already, and 'S0_' for a class in another, as
    'QTextEdit::ExtraSelection'.
    """
    generator = self.getRitualGenerator()
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    record = tree.getClassRecord(className, partName)
    count, compilerNames = 0, set()  # type: int, Set[str]
    declaresDestructor = False
    pieces = self._findNamePieces(className)
    lengths = ''.join(pieces)
    data = record.get('definitionData') or dict()
    ownName = className.split('::')[-1]
    copying = re.compile(
        r'^void \(const (?:[\w:]+::)?%s &\)' % re.escape(ownName))
    constructors = []  # type: List[Record]
    for member in record.get('inner', ()):
      if member.get('kind') == 'FriendDecl':
        #  An operator Qt writes inside the class with 'friend' in front
        #  counts as a function declared for the class.
        for friend in member.get('inner', ()):
          if not isinstance(friend, dict) or friend.get('isImplicit'):
            continue
          if friend.get('kind') != 'FunctionDecl':
            continue
          if not friend.get('name', '').startswith('operator'):
            continue
          count += 1
          if 'mangledName' in friend:
            compilerNames.add(friend['mangledName'])
        continue
      if member.get('kind') not in self.__counted_kinds__:
        continue
      if member.get('isImplicit'):
        continue
      count += 1
      if member['kind'] == 'CXXDestructorDecl':
        declaresDestructor = True
      if member['kind'] == 'CXXConstructorDecl':
        constructors.append(member)
      if 'mangledName' in member:
        compilerNames.add(member['mangledName'])
    copyable = tree.getClassKey(className, partName) in (
        tree.getCopyableNames())
    if not declaresDestructor and copyable:
      count += 1
      compilerNames.add('_ZN%sD1Ev' % lengths)
    if not constructors and (data.get('defaultCtor') or dict()).get(
        'exists'):
      count += 1
      compilerNames.add('_ZN%sC1Ev' % lengths)
    copies = [
        member for member in constructors
        if copying.match(member.get('type', dict()).get('qualType', ''))]
    hasConst = (data.get('copyCtor') or dict()).get('implicitHasConstParam')
    if copyable and not copies and hasConst:
      itself = 'S_' if len(pieces) == 1 else 'S%d_' % (len(pieces) - 2)
      count += 1
      compilerNames.add('_ZN%sC1ERK%s' % (lengths, itself))
    return count, compilerNames

  def _listOffered(self) -> Set[str]:
    """
    Gives the name of every function the target file offers, as the
    program 'nm' lists them.

    Raises
    ------

    RuntimeError
      'nm' could not read the target file; its message is included.
    """
    return Machine.listOffered(self.getTargetFile())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test(self) -> Faults:
    """
    Runs every check afresh and gives the faults found.

    Returns
    -------

    Faults
      A 'Tuple[str, ...]', one sentence per fault. It is empty when
      every check passed.

    Raises
    ------

    MissingVariable
      'setRitualGenerator' has not been called.

    FileNotFoundError
      The ritual file has not been written, or 'clang++' or 'nm' is not
      installed.
    """
    self.__found_faults__ = None
    return self.getFaults()

  def passed(self) -> bool:
    """Says whether every check passed: 'getFaults' is empty."""
    return not self.getFaults()
