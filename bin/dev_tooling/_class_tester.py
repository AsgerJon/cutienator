"""ClassTester verifies the Python file of a cute class that
'ClassGenerator' wrote."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import ClassGenerator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Faults = Tuple[str, ...]


class ClassTester:
  """
  Verifies the file of a cute class that a 'ClassGenerator' wrote. This
  is the tester side of the tooling. It takes nothing the generator
  says on trust: it reads the file as Python reads it, compares what it
  calls with the sigils of the rituals, and has a Python of its own make
  the class.

    tester = ClassTester()
    tester.setClassGenerator(generator)    # after 'generator.write()'
    tester.test()
    tester.passed()      # True when no fault was found
    tester.getFaults()   # each fault, in words

  Terms
  -----

  - A fault is one thing found wrong, said in a sentence.
  - A ritual and a sigil are as 'RitualGenerator' explains them.

  You provide
  -----------

  - 'setClassGenerator': the generator whose file is to be verified,
    with its four setters called and 'write' done. Required.

  What it checks
  --------------

  1. The file on disk is what the generator would write now, with the
     hand work it keeps ('ClassGenerator.getWrittenText'), and so is the
     file of each enum Qt writes inside the class.
  2. The file is Python as Python 3.7 reads it, and no line of it is
     longer than 77 letters.
  3. Every ritual the file calls is one the ritual file of the class
     has, and is handed as many things as its sigil says it takes: on
     the object, and through 'Rituals.callFrom' from the part of the
     class, as every constructor, static method and friend operator
     calls one. Hand work may call a ritual of another ritual file, of
     the class's part or of another, as the copy of a value of another
     class: through 'Rituals.callFrom' as the part named sees it, or on
     the object as the class's part sees it. It is found as
     'Rituals.callFrom' finds it, in the sigil files of the package
     'ClassGenerator.setKeptFolder' names: in those of the part it is
     seen from, else in those of the one other part that lists it; and
     it is handed as many things as that sigil says. Where no part
     lists it, or several do and the part it is seen from is none of
     them, it is a fault: which of them runs it follows the order of
     the parts as the Qt of a machine sees them, which the files here
     do not tell. One of the class's own rituals seen from another
     part, or from a part named by no text, is a fault. A call that
     hands things over by an argument with a star, as '*given', is
     checked in all of this but the count: how many things the star
     stands for, the file does not tell.
  4. Every ritual of the class is accounted for: the file calls it, or
     the generator lists it as left out with a reason. None is both.
  5. No two functions of one name are given the same signature.
  6. A Python of its own brings in the file, in the package the file
     lies in, and finds the class there.
  7. At each name of the class, and of each class inside it, that has
     static functions beside functions of the object, every signature
     of a static one is given to a function of the object too, as its
     bound twin gives it, so that a call C++ takes through an object is
     taken; save at a name a hand keeps, and save a signature another
     of a function of the object takes every call of: as many classes,
     and at each place 'object', the same class, or a class of Qt the
     class of the static one is built on.
  8. A file with hand work in the class file of the folder of
     'ClassGenerator.setKeptFolder' lost none of it: each member the
     heading there keeps, and the class docstring with them, stands in
     the file as it stands there; every name brought in at the top
     there is brought in from the same place; each block below the
     class there that says "by hand" stands below it; nothing stands at
     a name the heading says a hand took out. A file a hand wrote whole
     is that file.

  What to expect
  --------------

  - A fault is never raised. It is listed, and 'passed' is then False.
    'test' raises only when it cannot test at all.
  - Check 6 needs every file the class file brings in to be there, so
    the classes it names are written before it is tested.
  - What is not checked: that calling a function does what calling the
    Qt function does.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __class_generator__ = None  # type: Optional[ClassGenerator]
  __found_faults__ = None  # type: Optional[Faults]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getClassGenerator(self) -> ClassGenerator:
    """
    Gives the generator whose file is verified.

    Provided by you, through 'setClassGenerator'.

    Raises
    ------

    MissingVariable
      'setClassGenerator' has not been called.
    """
    if self.__class_generator__ is None:
      raise MissingVariable(self, '__class_generator__', ClassGenerator)
    return self.__class_generator__

  def getFaults(self) -> Faults:
    """
    Gives the faults the last 'test' found, each as a sentence.

    Raises
    ------

    MissingVariable
      'test' has not been called.
    """
    if self.__found_faults__ is None:
      raise MissingVariable(self, '__found_faults__', tuple)
    return self.__found_faults__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setClassGenerator(self, classGenerator: ClassGenerator) -> None:
    """
    Tells the tester which generator's file to verify.

    Required. Calling it again forgets the faults found before.

    Raises
    ------

    TypeException
      'classGenerator' is not a 'ClassGenerator'.
    """
    if not isinstance(classGenerator, ClassGenerator):
      raise TypeException('classGenerator', classGenerator, ClassGenerator)
    self.__class_generator__ = classGenerator
    self.__found_faults__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Says which class this is for, or that the setter is still due."""
    clsName = type(self).__name__
    if self.__class_generator__ is None:
      return '<%s still waiting for: setClassGenerator>' % clsName
    className = self.__class_generator__.getClassName()
    return "<%s of the class '%s'>" % (clsName, className)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkFiles(self, faults: List[str]) -> Optional[str]:
    """
    Compares the file of the class, and of each enum inside it, with
    what the generators would write now.

    Returns
    -------

    Optional[str]
      The text of the class file as it is on disk, or None when it
      holds something else than the generator would write.
    """
    generator = self.getClassGenerator()
    classFile = generator.getClassFile()
    if not os.path.isfile(classFile):
      infoSpec = """There is no file at '%s'. Call 'write' on the
      generator first."""
      raise FileNotFoundError(' '.join((infoSpec % classFile).split()))
    with open(classFile) as file:
      onDisk = file.read()
    if onDisk != generator.getWrittenText():
      infoSpec = """The file '%s' is not what the generator would write
      now. It was changed by hand, or written from other records."""
      faults.append(' '.join((infoSpec % classFile).split()))
      return None
    return onDisk

  def _checkText(self, text: str, faults: List[str]) -> Optional[ast.AST]:
    """
    Reads the file as Python 3.7 reads it and measures its lines.

    Returns
    -------

    Optional[ast.AST]
      What Python made of the file, or None when it is no Python.
    """
    classFile = self.getClassGenerator().getClassFile()
    for number, line in enumerate(text.split('\n'), 1):
      if len(line) > 77:
        infoSpec = """Line %d of '%s' is %d letters long, and no line is
        to be longer than 77."""
        info = infoSpec % (number, classFile, len(line))
        faults.append(' '.join(info.split()))
    try:
      return ast.parse(text, classFile, feature_version=(3, 7))
    except SyntaxError as syntaxError:
      infoSpec = """'%s' is not Python as Python 3.7 reads it: %s"""
      faults.append(infoSpec % (classFile, syntaxError))
      return None

  @staticmethod
  def _readCall(node: ast.AST) -> Optional[Tuple[List[ast.expr], bool,
                                                  Optional[str]]]:
    """
    Reads one call as a call of a ritual, in the three ways a class file
    writes one:

      self.uglySide.call('ritual_...', ...)       # on the object
      self._callAs('QPaintDevice', 'ritual_...', ...)
      Rituals.callFrom('QtCore', 'ritual_...', ...)

    'self._callAs' is handed the class of Qt before the ritual, and the
    address of the object as 'self.uglySide.call' is. 'Rituals.callFrom'
    is handed the part the ritual is seen from before it, and no object:
    ClassText writes it for every constructor, static method and friend
    operator, with the part of the class.

    Returns
    -------

    Optional[Tuple[List[ast.expr], bool, Optional[str]]]
      None for any other call. Else what the call is handed from the
      ritual on; whether the address of an object is handed over as
      well; and the part named: '' for a call on the object, whose Ugly
      knows the part of the class, the text of the part for
      'Rituals.callFrom', or None where that part is no text.
    """
    if not isinstance(node, ast.Call) or not node.args:
      return None
    function = node.func
    if not isinstance(function, ast.Attribute):
      return None
    if function.attr == 'callFrom':
      first = node.args[0]
      part = None  # type: Optional[str]
      if isinstance(first, ast.Constant) and isinstance(first.value, str):
        part = first.value
      return node.args[1:], False, part
    if function.attr == '_callAs':
      return node.args[1:], True, ''
    if function.attr == 'call':
      holder = function.value
      onObject = isinstance(holder, ast.Attribute) and (
          holder.attr == 'uglySide')
      return node.args, onObject, ''
    return None

  @staticmethod
  def _countHanded(args: List[ast.expr]) -> Optional[int]:
    """
    Gives how many things the arguments of a call hand over, or None
    where one of them has a star, as '*given': how many things that one
    stands for is known only when the call is made.

    Raises
    ------

    TypeException
      'args' is not a 'list'.
    """
    if not isinstance(args, list):
      raise TypeException('args', args, list)
    if any(isinstance(arg, ast.Starred) for arg in args):
      return None
    return len(args)

  @classmethod
  def _findCalls(
      cls,
      tree: ast.AST,
  ) -> List[Tuple[str, Optional[int], bool, Optional[str]]]:
    """
    Gives every call of a ritual the file makes, as '_readCall' reads
    it: the name of the ritual, how many things it is handed, or None
    where that is not known, as '_countHanded' says, whether the address
    of an object is handed over as well, and the part it names.
    """
    found = []  # type: List[Tuple[str, Optional[int], bool, Optional[str]]]
    for node in ast.walk(tree):
      read = cls._readCall(node)
      if read is None:
        continue
      taken, onObject, part = read
      if not taken:
        continue
      first = taken[0]
      if not isinstance(first, ast.Constant):
        continue
      if not isinstance(first.value, str):
        continue
      handed = cls._countHanded(taken[1:])
      found.append((first.value, handed, onObject, part))
    #  A function may pick between two rituals first, binding the name
    #  'ritual' to one of them, and then call by that name. Such a call
    #  counts as a call of each ritual the function binds the name to.
    for definition in ast.walk(tree):
      if not isinstance(definition, ast.FunctionDef):
        continue
      picked = []  # type: List[str]
      for node in ast.walk(definition):
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
          continue
        target, value = node.targets[0], node.value
        if not isinstance(target, ast.Name) or target.id != 'ritual':
          continue
        if isinstance(value, ast.Constant) and isinstance(value.value, str):
          picked.append(value.value)
      for node in ast.walk(definition):
        read = cls._readCall(node)
        if read is None:
          continue
        taken, onObject, part = read
        if not taken or not isinstance(taken[0], ast.Name):
          continue
        if taken[0].id != 'ritual':
          continue
        handed = cls._countHanded(taken[1:])
        found.extend((name, handed, onObject, part) for name in picked)
    return found

  def _findPartFolder(self, partName: str) -> Optional[str]:
    """
    Gives the folder of the ritual files of a part, in the package
    'ClassGenerator.setKeptFolder' names, as
    '.../occult/rituals/QtCoreRituals'. None where no folder of the
    package is set: only a file with hand work in it calls a ritual of
    another ritual file, and hand work is kept only from there.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    kept = self.getClassGenerator().getKeptFolder()
    if kept is None:
      return None
    return os.path.join(kept, 'occult', 'rituals', '%sRituals' % partName)

  @staticmethod
  def _readPartSigils(folder: str) -> Optional[Dict[str, List[str]]]:
    """
    Gives every sigil of the sigil files in a folder of ritual files, by
    the name of its ritual. None where there is no such folder.

    Raises
    ------

    TypeException
      'folder' is not a 'str'.

    ValueError
      A sigil file is no JSON.

    KeyError
      A sigil file has no 'sigils'.
    """
    if not isinstance(folder, str):
      raise TypeException('folder', folder, str)
    if not os.path.isdir(folder):
      return None
    sigils = dict()  # type: Dict[str, List[str]]
    for name in sorted(os.listdir(folder)):
      if not name.endswith('.json'):
        continue
      with open(os.path.join(folder, name), encoding='utf-8') as file:
        sigils.update(json.load(file)['sigils'])
    return sigils

  def _findListing(
      self,
      ritualName: str,
      partSigils: Dict[str, Optional[Dict[str, List[str]]]],
  ) -> Dict[str, List[str]]:
    """
    Gives the sigil of a ritual by each part whose sigil files list it,
    as 'Rituals.getPartsOf' finds them: every folder of ritual files of
    the package 'ClassGenerator.setKeptFolder' names, as
    '.../occult/rituals/QtCoreRituals', is read, into 'partSigils' by
    its folder as '_checkCalls' keeps them. Empty where no folder of the
    package is set, or it has no folder of ritual files.

    Raises
    ------

    TypeException
      'ritualName' is not a 'str', or 'partSigils' not a 'dict'.
    """
    if not isinstance(ritualName, str):
      raise TypeException('ritualName', ritualName, str)
    if not isinstance(partSigils, dict):
      raise TypeException('partSigils', partSigils, dict)
    kept = self.getClassGenerator().getKeptFolder()
    if kept is None:
      return dict()
    folder = os.path.join(kept, 'occult', 'rituals')
    if not os.path.isdir(folder):
      return dict()
    found = dict()  # type: Dict[str, List[str]]
    for name in sorted(os.listdir(folder)):
      partFolder = os.path.join(folder, name)
      if not name.endswith('Rituals') or not os.path.isdir(partFolder):
        continue
      if partFolder not in partSigils:
        partSigils[partFolder] = self._readPartSigils(partFolder)
      sigils = partSigils[partFolder] or dict()
      if ritualName in sigils:
        found[name[:-len('Rituals')]] = sigils[ritualName]
    return found

  def _checkElsewhere(
      self,
      ritualName: str,
      seenFrom: str,
      handed: Optional[int],
      partSigils: Dict[str, Optional[Dict[str, List[str]]]],
  ) -> List[str]:
    """
    Gives the faults of a call of a ritual the class's own ritual file
    has no plan for, as hand work calls one of another ritual file. The
    ritual is found as 'Rituals.callFrom' finds it: in the sigil files
    of the part it is seen from; else, as '_findListing' reads them, in
    those of the one part that lists it. It is a fault where no folder
    of the package is set, where no part lists it, where several parts
    do and the part it is seen from is none of them, as the order of
    the parts 'Rituals.callFrom' then follows is that of the Qt of a
    machine, which the files here do not tell, and where it is handed
    a count of things its sigil does not say.

    Parameters
    ----------

    ritualName : str
      The ritual called.

    seenFrom : str
      The part it is seen from: the part named to 'Rituals.callFrom',
      or the class's part for a call on the object.

    handed : Optional[int]
      How many things it is handed, the address of the object counted.
      None where that is not known, as '_countHanded' says: the count is
      then not compared with the sigil.

    partSigils : Dict[str, Optional[Dict[str, List[str]]]]
      The sigils read so far, by folder, as '_checkCalls' keeps them.

    Raises
    ------

    TypeException
      An argument is not of its type.
    """
    if not isinstance(ritualName, str):
      raise TypeException('ritualName', ritualName, str)
    if not isinstance(seenFrom, str):
      raise TypeException('seenFrom', seenFrom, str)
    if handed is not None and (
        isinstance(handed, bool) or not isinstance(handed, int)):
      raise TypeException('handed', handed, int, type(None))
    if not isinstance(partSigils, dict):
      raise TypeException('partSigils', partSigils, dict)
    className = self.getClassGenerator().getClassName()
    folder = self._findPartFolder(seenFrom)
    if folder is None:
      infoSpec = """The file of '%s' calls the ritual '%s' as the part
      '%s' sees it, which is not of the class's ritual file, and there
      is no folder of the ritual files of that part to find it in: none,
      as no folder of the package is set by
      'ClassGenerator.setKeptFolder'."""
      return [' '.join((infoSpec % (
          className, ritualName, seenFrom)).split())]
    if folder not in partSigils:
      partSigils[folder] = self._readPartSigils(folder)
    sigils = partSigils[folder]
    sigil = None if sigils is None else sigils.get(ritualName, None)
    owner = seenFrom
    if sigil is None:
      listing = self._findListing(ritualName, partSigils)
      if not listing and sigils is None:
        infoSpec = """The file of '%s' calls the ritual '%s' as the part
        '%s' sees it, which is not of the class's ritual file, and there
        is no folder of the ritual files of that part to find it in:
        '%s'; nor does a sigil file of another part list it."""
        info = infoSpec % (className, ritualName, seenFrom, folder)
        return [' '.join(info.split())]
      if not listing:
        infoSpec = """The file of '%s' calls the ritual '%s' as the part
        '%s' sees it, and no ritual file of that part has it, nor one of
        another part."""
        info = infoSpec % (className, ritualName, seenFrom)
        return [' '.join(info.split())]
      if len(listing) > 1:
        infoSpec = """The file of '%s' calls the ritual '%s' as the part
        '%s' sees it, which does not list it, and %s each list it: which
        of them 'Rituals.callFrom' runs it in follows the order of the
        parts as the Qt of a machine sees them, which cannot be known
        here."""
        info = infoSpec % (
            className, ritualName, seenFrom, ' and '.join(sorted(listing)))
        return [' '.join(info.split())]
      owner, sigil = next(iter(listing.items()))
    if handed is not None and handed != len(sigil) - 1:
      infoSpec = """The file of '%s' hands the ritual '%s' of the part
      '%s' %d things, and its sigil says it takes %d."""
      info = infoSpec % (
          className, ritualName, owner, handed, len(sigil) - 1)
      return [' '.join(info.split())]
    return []

  def _checkCalls(self, tree: ast.AST, faults: List[str]) -> None:
    """Compares the rituals the file calls with the rituals of the
    class and their sigils, and with what the generator left out."""
    generator = self.getClassGenerator()
    className = generator.getClassName()
    plans = dict()  # type: Dict[str, Tuple[str, ...]]
    #  Each function of Qt with every ritual written for it: the one
    #  that calls it, and the one that runs just the class's own.
    shown = dict()  # type: Dict[str, List[str]]
    #  The file holds the class and every class Qt writes inside it.
    everyOne = generator.getAllGenerators()
    named = []  # type: List[str]
    for one in everyOne:
      for plan in one.getRitualGenerator().getWritten():
        if plan['kind'] == 'cast':
          #  No function of Qt: the class names it for the class it is
          #  built on after the first, when that one has a cute class.
          if plan['baseName'] in one.getFurtherBaseNames():
            named.append(plan['ritualName'])
          continue
        if plan['kind'] in ('drop', 'smart helper', 'meta type'):
          #  No function of Qt: it removes a value Python holds of a type
          #  no cute class stands for, as 'QBindable<bool>', or gives the
          #  QMetaType of the class, whose name the cute side makes from
          #  the class's. No file names it.
          continue
        if plan['kind'] in ('take', 'list', 'map', 'method list'):
          #  No function of Qt either: the class names it as the ritual
          #  that hands a Python function over, or as a ritual of a kind
          #  of list that holds the class.
          named.append(plan['ritualName'])
          continue
        plans[plan['ritualName']] = plan['sigil']
        shown.setdefault(plan['function'], []).append(plan['ritualName'])
    texts = {
        node.value for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }
    for ritualName in named:
      if ritualName not in texts:
        infoSpec = """The file of '%s' does not name the ritual '%s',
        which gives where a part of an object is."""
        faults.append(' '.join((infoSpec % (className, ritualName)).split()))
    called = set()
    partName = generator.getPartName()
    #  The sigils of the ritual files of each part read so far, by its
    #  folder, for the rituals of other ritual files: None where there
    #  is no such folder. See '_readPartSigils'.
    partSigils = dict()  # type: Dict[str, Optional[Dict[str, List[str]]]]
    for ritualName, handed, onObject, part in self._findCalls(tree):
      if handed is not None and onObject:
        #  The address of the object is handed over as well.
        handed += 1
      if part is None or (part not in ('', partName) and (
          ritualName in plans)):
        #  One of the class's own rituals is to be seen from the part of
        #  the class, and no part is known where it is named by no text.
        infoSpec = """The file of '%s' calls the ritual '%s' as the
        part %s sees it, and the class is of the part '%s'."""
        seen = 'it names by no text' if part is None else "'%s'" % part
        info = infoSpec % (className, ritualName, seen, partName)
        faults.append(' '.join(info.split()))
        called.add(ritualName)
        continue
      if ritualName not in plans:
        #  A ritual of another ritual file, as hand work may call one:
        #  the copy of a value of another class. Through
        #  'Rituals.callFrom' it is seen from the part named, and on the
        #  object from the class's part, which its 'Ugly' knows. It is
        #  checked against the sigil file that has it.
        faults.extend(self._checkElsewhere(
            ritualName, part or partName, handed, partSigils))
        continue
      called.add(ritualName)
      taken = len(plans[ritualName]) - 1
      if handed is not None and handed != taken:
        infoSpec = """The file of '%s' hands the ritual '%s' %d things,
        and its sigil says it takes %d."""
        info = infoSpec % (className, ritualName, handed, taken)
        faults.append(' '.join(info.split()))
    leftOut = set()
    listed = [pair for one in everyOne for pair in one.getLeftOut()]
    for function, _ in listed:
      if function not in shown:
        infoSpec = """The generator lists '%s' as left out, and the class
        '%s' has no ritual for it."""
        faults.append(' '.join((infoSpec % (function, className)).split()))
        continue
      leftOut.update(shown[function])
    for ritualName in sorted({*plans} - called - leftOut):
      infoSpec = """The ritual '%s' is neither called by the file of '%s'
      nor listed as left out."""
      info = infoSpec % (ritualName, className)
      faults.append(' '.join(info.split()))
    for ritualName in sorted(called & leftOut):
      infoSpec = """The ritual '%s' is called by the file of '%s' and
      listed as left out as well."""
      info = infoSpec % (ritualName, className)
      faults.append(' '.join(info.split()))

  def _checkSignatures(self, faults: List[str]) -> None:
    """Looks for two functions of one name given the same signature."""
    generator = self.getClassGenerator()
    taken = dict()  # type: Dict[Tuple, str]
    functions = [
        (one.getClassName(), function)
        for one in generator.getAllGenerators()
        for function in one.getFunctions()
    ]
    for holderName, function in functions:
      pairs = zip(function['signatures'], function['signatureKeys'])
      for signature, known in pairs:
        #  A signature goes by the classes it takes, whatever names the
        #  file writes them by.
        key = (holderName, function['pythonName'], known)
        if key in taken:
          infoSpec = """'%s' and '%s' are both given the signature (%s)
          at the name '%s'."""
          info = infoSpec % (
              taken[key], function['plan']['function'],
              ', '.join(signature), function['pythonName'],
          )
          faults.append(' '.join(info.split()))
        taken[key] = function['plan']['function']

  def _checkTwins(self, tree: ast.AST, faults: List[str]) -> None:
    """
    Looks, in the body of each class of the file, for a name with static
    functions beside functions of the object where a signature of a
    static one is given to no function of the object, as the bound twin
    of the name would give it, and no signature of a function of the
    object takes every call of; see '_takesEvery'. A signature goes by
    what its '@overload(...)' holds, as the file writes it.
    """
    generator = self.getClassGenerator()
    kept = set(generator.getKeptNames())
    top = generator.getPythonName()
    for holder in ast.walk(tree):
      if not isinstance(holder, ast.ClassDef):
        continue
      byKind = dict()  # type: Dict[str, Dict[str, List[Tuple]]]
      for node in holder.body:
        if not isinstance(node, ast.FunctionDef):
          continue
        names = [
            one.id for one in node.decorator_list
            if isinstance(one, ast.Name)]
        signatures = [
            (*(self._readEntry(arg) for arg in one.args),)
            for one in node.decorator_list
            if isinstance(one, ast.Call) and isinstance(one.func, ast.Name)
            and one.func.id == 'overload']
        if not signatures or 'classmethod' in names:
          continue
        kind = 'static' if 'staticmethod' in names else 'bound'
        held = byKind.setdefault(node.name, dict())
        held.setdefault(kind, []).extend(signatures)
      for name, held in byKind.items():
        if holder.name == top and name in kept:
          continue
        bound = held.get('bound', [])
        if not bound:
          continue
        lacking = [
            one for one in held.get('static', ()) if one not in bound
            and not any(self._takesEvery(other, one) for other in bound)]
        if lacking:
          infoSpec = """'%s.%s' has %d %s of a static function that no
          function of the object is given: a call through an object,
          which C++ takes, is refused."""
          word = 'signature' if len(lacking) == 1 else 'signatures'
          info = infoSpec % (holder.name, name, len(lacking), word)
          faults.append(' '.join(info.split()))

  @staticmethod
  def _readEntry(entry: ast.expr) -> str:
    """Gives one entry of an '@overload(...)' as the file writes it, as
    'QFont' or 'QMetaObject.Connection'; what is no name or dotted name
    is given as Python's 'ast' shows it."""
    dotted = []  # type: List[str]
    while isinstance(entry, ast.Attribute):
      dotted.insert(0, entry.attr)
      entry = entry.value
    if isinstance(entry, ast.Name):
      return '.'.join((entry.id, *dotted))
    return ast.dump(entry)

  def _takesEvery(self, bound: Tuple, static: Tuple) -> bool:
    """
    Says whether a signature of a function of the object takes every
    call a signature of a static function takes, both as the file writes
    them; see '_readEntry'. They take as many classes, and at each place
    the first takes 'object', the same class, or a class of Qt the class
    of the second is built on, as the dependency tree has it, a dotted
    name read as C++ writes it. 'THIS' is taken by 'THIS' and 'object'
    alone here.
    """
    if len(bound) != len(static):
      return False
    generator = self.getClassGenerator()
    tree, partName = generator.getDependencyTree(), generator.getPartName()
    for one, other in zip(bound, static):
      if one == other or one in ('object', 'builtins.object'):
        continue
      if 'THIS' in (one, other):
        return False
      try:
        base = tree.getClassKey(one.replace('.', '::'), partName)
        ancestors = tree.getAncestors(other.replace('.', '::'), partName)
      except LookupError:
        return False
      if base not in ancestors:
        return False
    return True

  @staticmethod
  def _findTexts(
      lines: List[str],
      body: List[ast.stmt],
      stop: int,
  ) -> List[Tuple[ast.stmt, int, int]]:
    """
    Gives each statement of a run of statements with where it stands in
    the lines of a file, as (statement, first, end), counted from 0, end
    not included: from its decorators to the line before the next, less
    the empty lines and the comments at its indent that end it. The last
    ends at 'stop' at the latest.
    """
    starts = [min([node.lineno, *(
        one.lineno for one in getattr(node, 'decorator_list', ()))]) - 1
              for node in body]
    found = []  # type: List[Tuple[ast.stmt, int, int]]
    for index, node in enumerate(body):
      end = starts[index + 1] if index + 1 < len(starts) else stop
      comment = '%s#' % (' ' * node.col_offset)
      while end > starts[index] + 1 and (
          not lines[end - 1].strip() or lines[end - 1].startswith(comment)):
        end -= 1
      found.append((node, starts[index], end))
    return found

  @staticmethod
  def _findBound(tree: ast.Module) -> Tuple[set, set]:
    """Gives what the top of a class file brings in, as (block, module,
    name), the block 'top' or 'checking' (under 'if TYPE_CHECKING:');
    and the names bound there while the file runs."""
    brought, running = set(), set()
    for node in tree.body:
      if isinstance(node, ast.ClassDef):
        break
      block, inside = 'top', [node]
      if isinstance(node, ast.If):
        block, inside = 'checking', node.body
        for one in node.orelse:
          if isinstance(one, ast.Assign):
            running.update(getattr(t, 'id', '') for t in one.targets)
      for one in inside:
        if isinstance(one, ast.Import):
          module = ''
        elif isinstance(one, ast.ImportFrom):
          module = '%s%s' % ('.' * one.level, one.module or '')
        else:
          if isinstance(one, ast.Assign) and block == 'top':
            running.update(getattr(t, 'id', '') for t in one.targets)
          continue
        for alias in one.names:
          name = alias.asname or alias.name
          brought.add((block, module or alias.name, name))
          if block == 'top':
            running.add(name.split('.')[0])
    return brought, running

  def _checkKept(self, text: str, faults: List[str]) -> None:
    """
    Compares the file with the class file of the folder of
    'ClassGenerator.setKeptFolder' whose hand work it keeps, as
    'ClassGenerator.getKeptFile' names it; see check 8.
    """
    generator = self.getClassGenerator()
    keptFile = generator.getKeptFile()
    if keptFile is None:
      return
    with open(keptFile) as file:
      kept = file.read()
    if kept == text:
      return
    classFile = generator.getClassFile()
    writer, names = generator.readHeading(kept)
    if writer == 'hand':
      infoSpec = """'%s' is written whole by hand, and '%s' is not that
      file."""
      faults.append(' '.join((infoSpec % (keptFile, classFile)).split()))
      return
    lines = kept.split('\n')
    tree = ast.parse(kept, keptFile)
    pythonName = generator.getPythonName()
    tops = self._findTexts(lines, tree.body, len(lines))
    found = [one for one in tops if isinstance(one[0], ast.ClassDef)
             and one[0].name == pythonName]
    if not found:
      infoSpec = """'%s' has no class '%s' at its top."""
      faults.append(' '.join((infoSpec % (keptFile, pythonName)).split()))
      return
    holder = found[0]
    wanted = [*names]
    if ast.get_docstring(holder[0]) is not None and '__doc__' not in wanted:
      wanted.append('__doc__')
    lost = []  # type: List[str]
    for name in wanted:
      place, path = holder, name.split('.')
      for inner in path[:-1]:
        members = self._findTexts(lines, place[0].body, place[2])
        inside = [one for one in members if isinstance(
            one[0], ast.ClassDef) and one[0].name == inner]
        if not inside:
          break
        place = inside[0]
      else:
        members = self._findTexts(lines, place[0].body, place[2])
        texts = []  # type: List[str]
        for index, (node, first, end) in enumerate(members):
          targets = [getattr(one, 'id', None)
                     for one in getattr(node, 'targets', ())]
          if getattr(node, 'name', None) == path[-1] or (
              path[-1] in targets) or (
              path[-1] == '__doc__' and not index and isinstance(
                  node, ast.Expr)):
            texts.append('\n'.join(lines[first:end]))
        if texts and all(one in text for one in texts):
          continue
      lost.append(name)
    ownTree = ast.parse(text, classFile)
    for name in generator.readTakenOut(kept):
      place = [one for one in ownTree.body if isinstance(
          one, ast.ClassDef) and one.name == pythonName]
      for inner in name.split('.')[:-1]:
        place = [one for one in (place[0].body if place else ())
                 if isinstance(one, ast.ClassDef) and one.name == inner]
      last = name.split('.')[-1]
      for node in place[0].body if place else ():
        targets = [getattr(one, 'id', None)
                   for one in getattr(node, 'targets', ())]
        if getattr(node, 'name', None) == last or last in targets:
          lost.append("the taking out of '%s'" % name)
          break
    keptBound, keptRunning = self._findBound(tree)
    ownBound, ownRunning = self._findBound(ownTree)
    for block, module, name in sorted(keptBound):
      if (block, module, name) not in ownBound and (
          'top', module, name) not in ownBound:
        lost.append('the import of %s from %s' % (name, module))
    for name in sorted(keptRunning - ownRunning):
      lost.append('the name %s' % name)
    #  Below the class, each block the hand's: what stands between two
    #  empty lines and the next two, a line of it saying "by hand".
    blocks = []  # type: List[List[int]]
    last = holder[2]
    for node, first, end in tops[tops.index(holder) + 1:]:
      gap = sum(1 for line in lines[last:first] if not line.strip())
      if blocks and gap < 2:
        blocks[-1][1] = end
      else:
        blocks.append([first, end])
      last = end
    for first, end in blocks:
      block = '\n'.join(lines[first:end])
      said = ' '.join(line.strip().lstrip('#') for line in lines[first:end])
      if 'by hand' in ' '.join(said.lower().split()) and block not in text:
        lost.append('the block of line %d below the class' % (first + 1))
    for one in lost:
      infoSpec = """'%s' does not keep %s as '%s' has it, by hand."""
      shown = one if ' ' in one else "'%s'" % one
      faults.append(
          ' '.join((infoSpec % (classFile, shown, keptFile)).split()))

  def _checkMaking(self, faults: List[str]) -> None:
    """Has a Python of its own bring in the file and find the class."""
    generator = self.getClassGenerator()
    workFolder = generator.getWorkFolder()
    packageName = os.path.basename(workFolder)
    moduleName = generator.getModuleName(packageName)
    pythonName = generator.getPythonName()
    codeSpec = """import importlib
module = importlib.import_module(%r)
for dotted, qtName in %r:
  cls = module
  for name in dotted.split('.'):
    cls = getattr(cls, name)
  assert cls.__qt_class__ == qtName, cls.__qt_class__
  assert cls.__qualname__ == dotted, cls.__qualname__
"""
    #  The class, and each class Qt writes inside it, where C++ has it,
    #  as its file names it: a class Qt writes inside a namespace stands
    #  in its file under its own name.
    expected = [
        (one.getLocalName(), one.getClassName())
        for one in generator.getAllGenerators()
    ]
    code = codeSpec % (moduleName, expected)
    environment = dict(os.environ)
    known = environment.get('PYTHONPATH', '')
    folders = [os.path.dirname(workFolder), *known.split(os.pathsep)]
    environment['PYTHONPATH'] = os.pathsep.join(f for f in folders if f)
    done = subprocess.run(
        (sys.executable, '-B', '-c', code), capture_output=True,
        text=True, env=environment,
    )
    if done.returncode:
      said = done.stderr.strip().splitlines()
      infoSpec = """A Python of its own does not make the class '%s' from
      '%s'. It said: %s"""
      info = infoSpec % (
          pythonName, generator.getClassFile(), said[-1] if said else '',
      )
      faults.append(' '.join(info.split()))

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
    Runs every check and gives the faults found.

    Returns
    -------

    Faults
      A 'Tuple[str, ...]', each fault as a sentence. It is empty when
      nothing was found wrong.

    Raises
    ------

    MissingVariable
      'setClassGenerator' has not been called.

    FileNotFoundError
      The generator has written no file yet.
    """
    faults = []  # type: List[str]
    text = self._checkFiles(faults)
    if text is not None:
      tree = self._checkText(text, faults)
      if tree is not None:
        self._checkCalls(tree, faults)
        self._checkSignatures(faults)
        self._checkTwins(tree, faults)
        self._checkKept(text, faults)
        self._checkMaking(faults)
    self.__found_faults__ = (*faults,)
    return self.__found_faults__

  def passed(self) -> bool:
    """Says whether the last 'test' found no fault."""
    return False if self.getFaults() else True
