"""ClassGenerator writes the Python file of one cute class."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import collections
import keyword
import os
import re
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from . import DependencyTree, RitualGenerator, EnumGenerator, HeaderReader
from ._cute_name import CuteName
from ._default_value import DefaultValue
from ._class_text import ClassText
from ._function_plan import FunctionPlan
from .class_tables import (
    APPLICATION_NAME, BINARY_OPERATORS, IN_PLACE_OPERATORS, LIST_ROLES,
    MAP_ROLES, NUMBER_LISTS, NUMBER_SIDES, TAKEN_AT_BIRTH, UNARY_OPERATORS,
    WATCHED_NAME)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional, Set, Tuple

  Record = Dict[str, Any]
  Records = Tuple[Record, ...]
  Reasons = Tuple[Tuple[str, str], ...]
  Names = Tuple[str, ...]


class ClassGenerator:
  """
  Writes the Python file of one cute class: the class standing for one
  class of Qt, with one function for each ritual of that class that
  Python can call. It writes what a person wrote for 'QSize' and
  'QObject' by hand, from the same plan the ritual file of the class is
  written from, so the two agree. This is the generator side of the
  tooling; 'ClassTester' is the side that verifies what it wrote.

    generator = ClassGenerator()
    generator.setDependencyTree(tree)
    generator.setPartName('QtCore')
    generator.setClassName('QSize')
    generator.setCuteNames(('QtCore', 'QSize'), ('QtCore', 'QPoint'))
    generator.setWorkFolder('/some/folder/cutienator')
    generator.write()        # writes '.../cutienator/QtCore/_q_size.py'
    generator.getFunctions()    # the functions of that class
    generator.getLeftOut()      # the rituals with no function, and why

  Terms
  -----

  - A cute class is a plain Python class standing for one class of Qt.
    An object of it stands in front of one C++ object.
  - A ritual, a ritual file and a sigil are as 'RitualGenerator' explains
    them.
  - A signature is what stands between the brackets of one
    '@overload(...)': the classes of the arguments one call may have.
  - A late class is any cute class the one being written is not built
    on. Its file is not brought in by the file being written: the body
    names it through 'WAIT', and its signatures wait until a program
    brings it in.

  You provide
  -----------

  - 'setDependencyTree': the tree of the parts of Qt. Required.
  - 'setPartName': the part of Qt the class is under, as 'QtCore'.
    Required. Every name the generator meets is seen from that part,
    as 'DependencyTree' has it.
  - 'setClassName': the class of Qt to write the cute class of.
    Required.
  - 'setCuteNames': every class of Qt that has, or is about to get, a
    cute class, each by its part and its name. A function naming any
    other class is left out. Required.
  - 'setWorkFolder': the folder of the package 'cutienator'. The file
    goes into the folder of its part of Qt there. Required before
    'write' only.
  - 'setKeptFolder', once for every generator: the folder of the
    package whose class files hold the hand work to keep, as
    'src/cutienator'. Optional; without it nothing is kept.

  How a type of Qt looks in Python
  --------------------------------

  - A number is an 'int', a 'float' or a 'bool'.
  - Text, Qt's 'QString' and C's 'const char *', is a 'str'.
  - An enum is a member of its class, as 'Qt.AspectRatioMode', and the
    combinations of a flags enum are values of the class of that enum,
    named as Qt names them, as 'Qt.WindowFlags'.
  - An object Qt takes or gives by its address is an object of its cute
    class. None is taken for no object, and for no text where Qt takes
    text as C has it, since C++ lets nothing be given there. Whether
    Qt can do with nothing in that place is as in C++.
  - An object Qt takes or gives as a value is an object of its cute
    class, which Python owns.

  What it writes for one function of Qt
  -------------------------------------

  - One function of the same name, calling the ritual. A name that is
    a word of Python gets an underscore after it, as 'raise_'.
  - A function taking nothing, alone at its name, is a plain function.
    Every other function is given its signature with '@overload'.
  - Where None is taken, and where Qt fills in an argument that is
    left out, the function gets one more signature for each such call,
    stacked on the one function. What Qt fills in is the default of
    the Python argument. An argument whose default cannot be said in
    Python has to be given, and so has every argument before it.
  - A signature naming a late class waits, and shares its function
    with the other signatures of the stack.
  - A function giving an object of a late class, or making one for an
    argument that was left out, brings that class in itself, at that
    call, as 'from ..QtGui import QFont'.

  What it writes at the top of the file
  -------------------------------------

  - The file brings in what its class is built on, and each namespace
    whose enums it names, as 'Qt' or 'QSsl', the cute way: it asks the
    package of their part, as 'from ..QtCore import Qt, QObject' or
    'from ..QtNetwork import QSsl'. The package brings in the one
    file each is in, the first time it is asked for. So bringing in
    one class brings in the files of the classes it is built on, and
    of the classes holding what it names, and no others.
  - The enums and the classes Qt writes inside the class are written
    inside it, where C++, PySide6 and PyQt have them: 'class
    RenderFlag(CuteFlags)' in the body of 'QWidget', so its only name
    is 'QWidget.RenderFlag'. Nothing of Qt has a name Qt does not give
    it.
  - An enum or a class Qt writes inside another class is reached
    through that class, as 'QPalette.ColorRole' and
    'QMetaObject.Connection', so the file of that class is brought in:
    'from ..QtGui import QPalette'. Such a class is no late class.
  - Each late class a signature takes is bound to a 'WAIT' there, as
    "QFont = WAIT['QFont']", under 'else:' of 'if TYPE_CHECKING:'.
    Under 'if TYPE_CHECKING:' stands the import of every late class
    an annotation names, the cute way, from the package of its part,
    as 'from ..QtGui import QFont'. A type checker reads those lines
    and Python does not run them, so they bring nothing in. Why a
    call never meets a signature that still waits is told in the
    docstring of 'cutienator.cute.MetaCute', whose 'WAIT' it is.
  - Each constructor of Qt is one '__init__', which notes what it was
    given. The C++ object is made at the first use. Qt's application,
    'QCoreApplication' and every class built on it, is made at once:
    nearly every other object of Qt can only be made after it. So is
    a QObject, which Qt watches, and an object Python removes that is
    handed a cute object, a list, a map or memory, which C++ reads as
    it is then; see 'ClassText._isMadeAtOnce'.

  What gets no function, though it has a ritual
  ---------------------------------------------

  The destructor; an operator; a function naming a class that has no
  cute class, or giving a value of a class Python cannot own; one
  taking a number to change in place or a single letter of C; one whose
  calls an earlier function of its name takes already; one that is
  another kind of method than most of its name; and Qt's own inner
  workings, named 'qt_...'. Each is listed by 'getLeftOut', and in the
  docstring of the class.

  What to expect
  --------------

  - The cute class is built on the cute class of the first class its
    Qt class is built on. A second one, as 'QPaintDevice' for
    'QWidget', is not reflected.
  - A class Qt writes inside another, as 'QMetaObject::Connection', is
    a cute class written inside the cute class of that class, in its
    file, with lines two letters shorter. It has no file of its own,
    and 'getClassText' and 'write' refuse it: the generator of the
    class around it writes it, through 'getNestedLines'.
  - The body of a class written inside another does not see the names
    of the body around it, as Python has it. What it waits for it
    binds itself, under 'if not TYPE_CHECKING:', the class around it
    included. A function of it naming an enum of the class around it,
    or a class beside it, is left out, and the docstring says so.
  - The getters decide and write nothing. Only 'write' touches a file,
    and it replaces the file whole, with the hand work of the file of
    the folder of 'setKeptFolder' kept in it as its heading says: each
    name it keeps, the class docstring, what it brings in, what the
    hand put below the class, and each member at a name nothing is
    written at.
    A file a hand wrote whole stays as it is. Where the hand's work and
    what is written now meet, the hand's stands; see 'getWrittenText'
    and 'getMeetings'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getStem(cppName: str) -> str:
    """
    Gives a name of Qt in small letters, with an underscore before each
    word: 'q_object' for 'QObject'.
    """
    stem = []  # type: List[str]
    for letter in cppName.replace('::', '__'):
      if letter.isupper() and stem and stem[-1] != '_':
        stem.append('_')
      stem.append(letter.lower())
    return ''.join(stem)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Fallback Variables

  #  Private Variables
  __dependency_tree__ = None  # type: Optional[DependencyTree]
  __class_name__ = None  # type: Optional[str]
  __part_name__ = None  # type: Optional[str]
  __work_folder__ = None  # type: Optional[str]
  __cute_names__ = None  # type: Optional[Tuple[Tuple[str, str], ...]]
  __ritual_generators__ = None  # type: Optional[Dict[str, Any]]
  __made_functions__ = None  # type: Optional[Records]
  #  The data members of the class that get a 'Field'; see 'getFields'.
  __made_fields__ = None  # type: Optional[Records]
  __left_out__ = None  # type: Optional[Reasons]
  __unsupported_names__ = None  # type: Optional[Tuple[Any, ...]]
  __iteration__ = None  # type: Optional[Record]
  __shadowed_names__ = frozenset()  # type: FrozenSet[str]
  #  The folder of 'setKeptFolder', or None.
  __kept_folder__ = None  # type: Optional[str]
  #  Where the hand work kept met what is written now; see 'getMeetings'.
  __kept_meetings__ = None  # type: Optional[Tuple[str, ...]]
  #  The classes of Python a signature may name; see 'getShadowedNames'.
  __python_names__ = (
      'object', 'int', 'float', 'bool', 'str', 'bytes', 'list', 'dict',
      'tuple', 'set')
  __needed_names__ = None  # type: Optional[Record]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDependencyTree(self) -> DependencyTree:
    """
    Gives the dependency tree the generator works from.

    Provided by you, through 'setDependencyTree'.

    Raises
    ------

    MissingVariable
      'setDependencyTree' has not been called.
    """
    if self.__dependency_tree__ is None:
      raise MissingVariable(self, '__dependency_tree__', DependencyTree)
    return self.__dependency_tree__

  def getClassName(self) -> str:
    """
    Gives the class of Qt the cute class stands for, as 'QSize'.

    Provided by you, through 'setClassName'.

    Raises
    ------

    MissingVariable
      'setClassName' has not been called.
    """
    if self.__class_name__ is None:
      raise MissingVariable(self, '__class_name__', str)
    return self.__class_name__

  def getWorkFolder(self) -> str:
    """
    Gives the folder of the package the file is written into.

    Provided by you, through 'setWorkFolder'.

    Raises
    ------

    MissingVariable
      'setWorkFolder' has not been called.
    """
    if self.__work_folder__ is None:
      raise MissingVariable(self, '__work_folder__', str)
    return self.__work_folder__

  def getCuteNames(self) -> Tuple[Tuple[str, str], ...]:
    """
    Gives every class of Qt that has, or is about to get, a cute class,
    each by its part and its name, as ('QtCore', 'QSize').

    Provided by you, through 'setCuteNames'.

    Raises
    ------

    MissingVariable
      'setCuteNames' has not been called.
    """
    if self.__cute_names__ is None:
      raise MissingVariable(self, '__cute_names__', tuple)
    return self.__cute_names__

  def _keyOf(self, className: str) -> Tuple[str, str]:
    """
    Gives the class a name stands for, seen from the part of the class
    being written, by its key, as ('QtCore', 'QObject').

    Raises
    ------

    LookupError
      The tree has no class of that name.
    """
    tree = self.getDependencyTree()
    return tree.getClassKey(className, self.getPartName())

  def _isCute(self, className: str) -> bool:
    """Says whether a name, seen from the part of the class being
    written, stands for a class that has, or is about to get, a cute
    class."""
    try:
      classKey = self._keyOf(className)
    except LookupError:
      return False
    return classKey in self.__cute_keys__

  #  The same classes as 'getCuteNames', to look them up.
  __cute_keys__ = frozenset()

  def getDefaultValue(
      self,
      argument: Record,
      parameter: Record,
  ) -> DefaultValue:
    """Gives the 'DefaultValue' of an argument: what Qt fills in for it
    when it is left out, the argument as the plan of the ritual has it
    and as this generator has it in Python."""
    defaultValue = DefaultValue()
    defaultValue.setArgument(argument)
    defaultValue.setParameter(parameter)
    defaultValue.setViewer(self)
    return defaultValue

  def getFunctionPlan(self, plan: Record) -> FunctionPlan:
    """Gives the 'FunctionPlan' of one ritual of the class, as
    'RitualGenerator.getWritten' gives its plan: how it becomes one
    function of the cute class."""
    functionPlan = FunctionPlan()
    functionPlan.setPlan(plan)
    functionPlan.setViewer(self)
    return functionPlan

  def getCuteName(self, name: Optional[str] = None) -> CuteName:
    """Gives the 'CuteName' of a name of Qt, seen from the class being
    written: of that class when none is named."""
    cuteName = CuteName()
    cuteName.setName(name or self.getClassName())
    cuteName.setViewer(self)
    return cuteName

  def getPythonName(self, className: Optional[str] = None) -> str:
    """Gives the name the cute class of a class of Qt has in Python, as
    'CuteName.getPythonName' does: of the class being written when none
    is named."""
    return self.getCuteName(className).getPythonName()

  def getDottedName(self, className: Optional[str] = None) -> str:
    """Gives the name by which Python reaches the cute class of a class
    of Qt from the top of its file, as 'CuteName.getDottedName' does: of
    the class being written when none is named."""
    return self.getCuteName(className).getDottedName()

  def isNested(self) -> bool:
    """Says whether Qt writes the class inside another class. Such a
    class is written inside the cute class of that class, in its file.
    A class Qt writes inside a namespace and no class, as
    'Qt3DCore::QEntity', is not: it has a file of its own."""
    return self.getCuteName().isNested()

  def _isClassName(self, name: str) -> bool:
    """Says whether a name, seen from the part of the class being
    written, stands for a class of the tree, and not for a namespace."""
    try:
      self._keyOf(name)
    except LookupError:
      return False
    return True

  def getLocalName(self, className: Optional[str] = None) -> str:
    """Gives the name by which the file of the class reaches its cute
    class, as 'CuteName.getLocalName' does: 'QEntity' for
    'Qt3DCore::QEntity'; of the class being written when none is
    named."""
    return self.getCuteName(className).getLocalName()

  def getImportName(self, className: str) -> Tuple[str, str]:
    """
    Gives what a file brings in to reach the cute class of a class of
    Qt, and from which part: the class itself, as ('QtGui', 'QFont');
    for a class Qt writes inside another, the outermost class around
    it, as ('QtCore', 'QMetaObject') for 'QMetaObject::Connection'; for
    a class Qt writes inside a namespace and no class, the outermost
    namespace, as ('Qt3DCore', 'Qt3DCore') for 'Qt3DCore::QEntity'.
    Bringing in a namespace brings in no file of a class.
    """
    cuteName = self.getCuteName(className)
    top, spaceName = cuteName.getTopClassName(), cuteName.getSpaceName()
    asked = spaceName.split('::')[0] if spaceName else top
    return self.getPartName(top), asked

  def getWaitKey(self, boundName: str) -> str:
    """
    Gives what a 'WAIT' bound at a name of the file stands for, as
    'getWaitKeyOf' gives it of its late class: for a class this one is
    written inside, bound at its local name, as 'QTransform' for
    'Qt3DCore::QTransform', that class, 'Qt3DCore.QTransform'; for any
    other, the class of the bound name.
    """
    pieces = self.getClassName().split('::')
    for depth in range(1, len(pieces)):
      around = '::'.join(pieces[:depth])
      if self._isClassName(around) and (
          self.getLocalName(around) == boundName):
        return self.getWaitKeyOf(around)
    return self.getWaitKeyOf(boundName)

  def getWaitKeyOf(self, className: str) -> str:
    """
    Gives the name a 'WAIT' waits for a class by: the name Qt has for
    it with dots for '::', as 'Qt3DCore.QEntity'; and for a class whose
    name another part has too, its part before a colon, the part it is
    seen of from this one: 'QtGraphs:QBarSeries'. That class says its
    part in its body; see 'isShared'.
    """
    dotted = className.replace('::', '.')
    if className not in self.getDependencyTree().getSharedNames():
      return dotted
    return '%s:%s' % (self._keyOf(className)[0], dotted)

  def isShared(self) -> bool:
    """Says whether another part of Qt has a class of the name of this
    one too, as QtCharts and QtGraphs both have 'QBarSeries': its body
    then says its part, in '__qt_part__'."""
    tree = self.getDependencyTree()
    return self.getClassName() in tree.getSharedNames()

  def getInnerGenerators(self) -> Tuple[Any, ...]:
    """
    Gives the generator of each class Qt writes right inside this one,
    in alphabetical order. Each writes its class into the body of this
    one. Made for you, once, and kept.
    """
    if self.__inner_generators__ is None:
      generators = []
      for innerName in self.getInnerNames():
        generator = type(self)()
        generator.setDependencyTree(self.getDependencyTree())
        generator.setPartName(self.getPartName())
        generator.setClassName(innerName)
        generator.setCuteNames(*self.getCuteNames())
        generators.append(generator)
      self.__inner_generators__ = (*generators,)
    return self.__inner_generators__

  def getAllGenerators(self) -> Tuple[Any, ...]:
    """Gives this generator and that of every class written inside
    its class, however deep, each once."""
    found = [self]
    for generator in self.getInnerGenerators():
      found.extend(generator.getAllGenerators())
    return (*found,)

  def getOwnerName(self, className: Optional[str] = None) -> str:
    """Gives the class Qt writes a class inside, as
    'CuteName.getOwnerName' does: of the class being written when none
    is named."""
    return self.getCuteName(className).getOwnerName()

  def getInnerNames(self) -> Names:
    """
    Gives the classes Qt writes right inside the class that have a
    cute class, in alphabetical order. The cute class holds each under
    its own name.
    """
    className, partName = self.getClassName(), self.getPartName()
    return (*sorted(
        name for part, name in self.getCuteNames()
        if part == partName and self.getOwnerName(name) == className),)

  def getPartName(self, className: Optional[str] = None) -> str:
    """
    Gives the part of Qt a class belongs to, as 'QtCore', the class
    seen from the part of the class being written: that part itself
    when none is named, provided by you through 'setPartName'.

    Raises
    ------

    MissingVariable
      'setPartName' has not been called.
    """
    if self.__part_name__ is None:
      raise MissingVariable(self, '__part_name__', str)
    if className is None:
      return self.__part_name__
    return self._keyOf(className)[0]

  def getFileStem(self, className: Optional[str] = None) -> str:
    """
    Gives the name of the file of a cute class without its ending, as
    '_q_size' for 'QSize': that of the class being written when none
    is named.
    """
    className = className or self.getClassName()
    #  A class written inside another has no file of its own: it stands
    #  in the file of the outermost class around it. A class Qt writes
    #  inside a namespace is named without it: its file lies in the
    #  package of that namespace, as '_q_entity' for
    #  'Qt3DCore::QEntity'; see 'getSpaceFolders'.
    topName = self.getCuteName(className).getTopClassName()
    return '_%s' % self.getStem(topName.rpartition('::')[2])

  def getSpaceFolders(self, className: Optional[str] = None) -> Tuple[
      str, ...]:
    """
    Gives the folders of the package the file of a cute class lies in,
    inside the folder of its part: those of the namespace Qt writes
    the class in, as ('QQmlSA',) for 'QQmlSA::Binding' of
    QtQmlCompiler, and none for a class of no namespace, or of the
    namespace that has the name of its part, as 'Qt3DCore::QEntity';
    see 'CuteName.getSpaceFolders'. Of the class being written when
    none is named.
    """
    className = className or self.getClassName()
    return CuteName.getSpaceFolders(
        self.getPartName(className),
        self.getCuteName(className).getSpaceName())

  def getClassFile(self) -> str:
    """
    Gives the full path of the file, as
    '/some/folder/cutienator/QtCore/_q_size.py', or
    '/some/folder/cutienator/QtQmlCompiler/QQmlSA/_binding.py' for a
    class of a namespace.

    Found for you. Having the path does not mean the file is there;
    'write' makes it.
    """
    name = '%s.py' % self.getFileStem()
    return os.path.join(
        self.getWorkFolder(), self.getPartName(), *self.getSpaceFolders(),
        name)

  def getModuleName(self, packageName: str = 'cutienator') -> str:
    """Gives the file of the cute class as Python names it, as
    'cutienator.QtCore._q_size' or
    'cutienator.QtQmlCompiler.QQmlSA._binding'."""
    return '.'.join((
        packageName, self.getPartName(), *self.getSpaceFolders(),
        self.getFileStem()))

  def getRitualGenerator(self, className: Optional[str] = None) -> Any:
    """
    Gives the generator of the ritual file of a class: that of the
    class being written when none is named. The functions of the cute
    class are written from its plan.

    Made for you, once for each class, and kept.

    Returns
    -------

    RitualGenerator
      With the tree and the class set, and no work folder.
    """
    classKey = self._keyOf(className or self.getClassName())
    if self.__ritual_generators__ is None:
      self.__ritual_generators__ = dict()
    if classKey not in self.__ritual_generators__:
      generator = RitualGenerator()
      generator.setDependencyTree(self.getDependencyTree())
      generator.setPartName(classKey[0])
      generator.setClassName(classKey[1])
      self.__ritual_generators__[classKey] = generator
    return self.__ritual_generators__[classKey]

  def getBaseName(self) -> Optional[str]:
    """
    Gives the class of Qt whose cute class this one is built on: the
    first class the Qt class is built on, when that has a cute class.
    Gives None for a class built on no such class.
    """
    parents = self.getDependencyTree().getParents(
        self.getClassName(), self.getPartName())
    if not parents or not self._isCute(parents[0]):
      return None
    #  A class Qt writes inside another class is made after the class
    #  around it, in its file, so nothing is built on it. A class Qt
    #  writes inside a namespace alone has a file of its own.
    if self.getCuteName(parents[0]).isNested():
      return None
    if not self._isMadeBefore(parents[0]):
      return None
    return parents[0]

  def getUnreflectedParents(self) -> Names:
    """Gives the classes the Qt class is built on that the cute class
    is not built on."""
    parents = self.getDependencyTree().getParents(
        self.getClassName(), self.getPartName())
    reflected = (self.getBaseName(), *self.getFurtherBaseNames())
    return (*(p for p in parents if p not in reflected),)

  def getEnumGenerators(self) -> Tuple[Any, ...]:
    """
    Gives the generator of each enum Qt writes inside the class that
    code outside the class may use, in alphabetical order.

    Made for you. 'write' has each of them write its file.
    """
    tree, className = self.getDependencyTree(), self.getClassName()
    generators = []
    for partName, enumName in tree.getEnumRecordNames():
      if partName != self.getPartName():
        continue
      if tree.getEnumRecord(enumName, partName)['ownerName'] != className:
        continue
      generator = self._getEnumGenerator(enumName)
      if generator.findRefusal() is None:
        generators.append(generator)
    return (*generators,)

  def getFunctions(self, **kwargs) -> Records:
    """
    Gives the functions of the cute class, in the order they are
    written.

    Decided for you, at the first call, and kept. Nothing is written to
    a file by this. You pass nothing; the keyword is for the method's
    own use.

    Returns
    -------

    Records
      A 'Tuple[Dict[str, Any], ...]'. Each function says:
      'pythonName': its name in Python, as 'scaled' or '__init__'.
      'plan': the ritual it calls, as 'RitualGenerator' has it.
      'kind': 'constructor', 'method' or 'static method'.
      'parameters': its arguments in Python, in order.
      'signatures': each signature it is given, as the texts between
      the brackets of one '@overload(...)'.
      'signatureKeys': the same signatures by the classes they take,
      whatever names the file writes those by.
      'section': the section of the class body it stands in.

    Raises
    ------

    MissingVariable
      One of the first three setters has not been called.

    LookupError
      The tree has no class of that name.
    """
    if self.__made_functions__ is None:
      if kwargs.get('_recursion', False):
        raise RecursionError
      #  Worked out twice: the first time tells which classes have an
      #  enum this one names, and those are no late classes the second
      #  time.
      self.__owner_classes__ = ()
      self._createFunctions()
      self.__owner_classes__ = (*self.__needed_names__['owners'],)
      self._createFunctions()
      return self.getFunctions(_recursion=True)
    return self.__made_functions__

  def getSignalNames(self) -> Tuple[str, ...]:
    """
    Gives the names, as Python has them, of the signals Qt declares in
    the class itself, in the order Qt declares them, each once however
    many forms it has, whether the cute class has a working function
    at the name or one raising 'NotImplementedError', as for a signal
    only Qt may emit: 'MetaCute' puts a 'Signal' at each. Which
    functions are signals is read from the header; see
    'HeaderReader.getSignalLines'.
    """
    record = self.getRitualGenerator()._readRecord(self.getClassName())
    names = []  # type: List[str]
    for member in record.get('inner', ()):
      if not isinstance(member, dict):
        continue
      if member.get('kind') != 'CXXMethodDecl':
        continue
      place = member.get('loc', dict())
      place = place.get('expansionLoc', place)
      headerPath, line = place.get('file'), place.get('line')
      if not headerPath or not line:
        continue
      if line not in HeaderReader.getSignalLines(headerPath):
        continue
      name = member.get('name', '')
      name = '%s_' % name if keyword.iskeyword(name) else name
      if name not in names:
        names.append(name)
    return (*names,)

  def hasCopying(self) -> bool:
    """Says whether the cute class can be made of another of its own
    class, by Qt's copy constructor: whether one of its '__init__'
    takes just an object of the class."""
    className = self.getClassName()
    for function in self.getFunctions():
      if function['kind'] != 'constructor':
        continue
      parameters = function['parameters']
      if len(parameters) == 1 and parameters[0]['kind'] == 'value' and (
          parameters[0].get('className') == className):
        return True
    return False

  def getFields(self) -> Records:
    """
    Gives the data members of the class that are a 'Field' of the cute
    class, in the order the class declares them. Each says: 'name', its
    name in Python; 'shown', the member as C++ writes it; 'getter', the
    function reading it, and 'setter', the one writing it or None, each
    as 'getFunctions' says a function, its 'pythonName' the name of the
    accessor, as '_getCursor'; 'inPlace', whether it is read in place;
    'checked', the classes the setter takes, as the file names them at
    run time, and 'made', what it makes of a list or tuple of Python,
    or ''.
    """
    self.getFunctions()
    return self.__made_fields__

  def _createFields(self, enumNames: Set[str]) -> Tuple[List, List]:
    """Works out the fields of the class, and the data members left
    out with the reason; see 'getFields'."""
    fields, leftOut = [], []  # type: List[Record], List[Tuple[str, str]]
    written = self.getRitualGenerator().getWritten()
    setters = {
        plan['field']['name']: plan for plan in written
        if plan['kind'] == 'field' and plan['fieldRole'] == 'set'}
    for plan in written:
      if plan['kind'] != 'field' or plan['fieldRole'] != 'get':
        continue
      name = plan['field']['name']
      pythonName = '%s_' % name if keyword.iskeyword(name) else name
      if pythonName in enumNames:
        leftOut.append((plan['function'], 'the class has an enum of that '
                        'name, which holds the name'))
        continue
      getter = self._planFieldGetter(plan, pythonName)
      if isinstance(getter, str):
        leftOut.append((plan['function'], getter))
        continue
      setter, checked, made = None, (), ''
      if name in setters:
        found = self._planFieldSetter(setters[name], pythonName)
        if isinstance(found, str):
          leftOut.append((setters[name]['function'], found))
        else:
          setter, checked, made = found
      fields.append(dict(
          name=pythonName, shown=plan['field']['written'], getter=getter,
          setter=setter, inPlace=plan['field']['inPlace'],
          checked=checked, made=made, cppName=name,
      ))
    return fields, leftOut

  @staticmethod
  def _getAccessorName(role: str, pythonName: str) -> str:
    """Gives the name of the function reading or writing a field, as
    '_getCursor' and '_setCursor'."""
    stripped = pythonName.lstrip('_') or pythonName
    return '_%s%s%s' % (role, stripped[0].upper(), stripped[1:])

  def _planFieldGetter(self, plan: Record, pythonName: str) -> Any:
    """Works out the function reading a field, as 'getFunctions' says
    a function, or the reason it has none."""
    field = plan['field']
    passing = field['passing']
    kind = passing['kind']
    if field['inPlace']:
      if kind == 'list':
        found = self._findList(passing['listed'])
      elif kind == 'map':
        found = self._findMap(passing['mapped'])
      else:
        found = self.getCuteName(passing['className']).findClassEntry()
        if found is None:
          found = "a data member of '%s', which has no cute class yet" % (
              passing['className'],)
      if isinstance(found, str):
        return found
      gives = dict(
          kind='inside', annotation=found['name'], name=found['name'],
          late=found['late'], bring=found['bring'], hint=found['hint'],
          holder=found['holder'], words='',
      )
    else:
      gives = self.getFunctionPlan(plan)._planGiving(False)
      if isinstance(gives, str):
        return gives
    return dict(
        pythonName=self._getAccessorName('get', pythonName), plan=plan,
        kind='method', parameters=[], gives=gives, signatures=[()],
        signatureKeys=[()], operator=None, selfPassed='', inPlace=False,
    )

  def _planFieldSetter(self, plan: Record, pythonName: str) -> Any:
    """Works out the function writing a field, with the classes it
    takes as the file names them at run time and what it makes of a
    list or tuple of Python, or the reason it has none."""
    argument = plan['arguments'][0]
    parameter = self.getFunctionPlan(plan)._planParameter(argument, False)
    if isinstance(parameter, str):
      return parameter
    parameter['argument'] = argument
    kind = parameter['kind']
    made = ''
    if kind == 'number':
      entry = parameter['entry']
      checked = ('int', 'float') if entry == 'float' else (entry,)
    elif kind in ('text', 'chars'):
      checked = ('str',)
    elif kind in ('enum', 'flags'):
      found = self.getCuteName(
          argument['plain'] if kind == 'enum'
          else argument['passing']['className'][len('QFlags<'):-1]
      ).findEnumEntry(kind == 'flags')
      entry = found['entry']
      if found.get('own'):
        entry = '%s.%s' % (self.getLocalName(), entry)
      checked = (entry,)
    elif kind in ('list', 'map'):
      checked = (parameter['holder'],)
      made = parameter['holder']
    elif kind in ('address', 'value'):
      checked = (parameter['holder'],)
      if kind == 'address':
        checked = (*checked, 'NoneType')
        self._note('top', 'NoneType')
    else:
      return 'a data member of a type Python has no way to hand over yet'
    function = dict(
        pythonName=self._getAccessorName('set', pythonName), plan=plan,
        kind='method', parameters=[parameter],
        gives=dict(kind='nothing', annotation='None', words=''),
        signatures=[(parameter['entry'],)],
        signatureKeys=[(parameter.get('key', parameter['entry']),)],
        operator=None, selfPassed='', inPlace=False,
    )
    self._note('top', 'TypeException')
    return function, checked, made

  def getLeftOut(self) -> Reasons:
    """
    Gives the rituals of the class that get no function, each with the
    reason, in the order the header declares them.

    Decided for you, together with 'getFunctions'.

    Returns
    -------

    Reasons
      A 'Tuple[Tuple[str, str], ...]': the Qt function as C++ writes
      it, and the reason in words.
    """
    self.getFunctions()
    return self.__left_out__

  def getUnsupported(self) -> Tuple[Tuple[str, Reasons], ...]:
    """
    Gives the names of Qt in the class that have no cute function, each
    with the functions of Qt at it and why each has none, by name in
    alphabetical order. The file has a function at each of these names
    that raises 'NotImplementedError', saying why.

    A name gets no such function where it would stand in the way: a name
    with a cute function, an enum or a class at it; one a cute class
    this one is built on declares, whose function then serves; and the
    name of a destructor, of an operator, of Qt's own inner workings,
    and of what Qt forbids or calls no gap.

    Decided for you, together with 'getFunctions'.

    Returns
    -------

    Tuple[Tuple[str, Reasons], ...]
      Each name as Python has it, as 'nativeEvent' or '__init__', and
      for each function of Qt at it: the function as C++ writes it, and
      the reason in words.
    """
    self.getFunctions()
    return self.__unsupported_names__

  def getKeptNames(self) -> Tuple[str, ...]:
    """
    Gives the names of the members of the class a hand wrote and keeps
    in the class file of the folder of 'setKeptFolder', as the heading
    of that file names them: "save '__bytes__', written by hand on ...
    and kept by hand"; see 'readHeading'. For a class Qt writes inside
    another, those the heading names after its name and a dot, as
    'Connection.__init__'. 'write' puts the hand's member at each of
    these names in the place of what is written here; see
    'getWrittenText'. No name where no folder is set, or its file keeps
    nothing or was written whole by hand.
    """
    found = self._readKept()
    if found is None or found[2] != 'ClassGenerator':
      return ()
    #  How the heading reaches the class from the class of the file.
    inside = self.getDottedName().partition('.')[2]
    names = []  # type: List[str]
    for name in found[3]:
      if inside:
        if not name.startswith('%s.' % inside):
          continue
        name = name[len(inside) + 1:]
      if '.' not in name:
        names.append(name)
    return (*names,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _forget(self) -> None:
    """Forgets what was decided, after a setter changed what it is
    decided from."""
    self.__made_functions__ = None
    self.__made_fields__ = None
    self.__left_out__ = None
    self.__unsupported_names__ = None
    self.__iteration__ = None
    self.__needed_names__ = None

  def setDependencyTree(self, dependencyTree: DependencyTree) -> None:
    """
    Tells the generator which dependency tree to work from.

    Required. Calling it again forgets what was decided before.

    Raises
    ------

    TypeException
      'dependencyTree' is not a 'DependencyTree'.
    """
    if not isinstance(dependencyTree, DependencyTree):
      raise TypeException('dependencyTree', dependencyTree, DependencyTree)
    self.__dependency_tree__ = dependencyTree
    self.__ritual_generators__ = None
    self._forget()

  def setClassName(self, className: str) -> None:
    """
    Tells the generator which class of Qt to write the cute class of.

    Required. Calling it again forgets what was decided before.

    Parameters
    ----------

    className : str
      The class by the name the dependency tree has it under, as
      'QSize'.

    Raises
    ------

    TypeException
      'className' is not text.
    """
    if not isinstance(className, str):
      raise TypeException('className', className, str)
    self.__class_name__ = className
    self._forget()

  def setPartName(self, partName: str) -> None:
    """
    Tells the generator which part of Qt the class is under, as
    'QtGraphs' for its 'QBarSeries'. Every name the generator meets is
    seen from that part, as 'DependencyTree' has it.

    Required. Calling it again forgets what was decided before.

    Raises
    ------

    TypeException
      'partName' is not text.
    """
    if not isinstance(partName, str):
      raise TypeException('partName', partName, str)
    self.__part_name__ = partName
    self.__ritual_generators__ = None
    self.__inner_generators__ = None
    self.__part_names__ = None
    self._forget()

  def setCuteNames(self, *cuteKeys: Tuple[str, str]) -> None:
    """
    Tells the generator which classes of Qt have, or are about to get,
    a cute class.

    Required. A function naming a class that is not among them is left
    out, with that reason. Calling it again forgets what was decided
    before.

    Parameters
    ----------

    *cuteKeys : Tuple[str, str]
      The classes, each by its part and the name the dependency tree
      has it under, as ('QtCore', 'QSize').

    Raises
    ------

    TypeException
      One of them is not a pair of texts.
    """
    for cuteKey in cuteKeys:
      if not isinstance(cuteKey, tuple) or len(cuteKey) != 2 or not all(
          isinstance(one, str) for one in cuteKey):
        raise TypeException('cuteKey', cuteKey, tuple)
    self.__cute_names__ = (*cuteKeys,)
    self.__cute_keys__ = frozenset(cuteKeys)
    self.__part_names__ = None
    self._forget()

  def setWorkFolder(self, workFolder: str) -> None:
    """
    Tells the generator where the package 'cutienator' is.

    Required before 'write' and 'getClassFile'.

    Parameters
    ----------

    workFolder : str
      The path of the folder of the package, which exists. The file is
      written into the folder of its part of Qt there, as 'QtCore'.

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
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Says which class this is for and which setters are still due."""
    clsName = type(self).__name__
    unset = [
        setter for setter, value in (
            ('setDependencyTree', self.__dependency_tree__),
            ('setPartName', self.__part_name__),
            ('setClassName', self.__class_name__),
            ('setCuteNames', self.__cute_names__),
        ) if value is None
    ]
    if unset:
      infoSpec = """<%s still waiting for: %s>"""
      return infoSpec % (clsName, ', '.join(unset))
    return "<%s of the class '%s'>" % (clsName, self.__class_name__)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getEnumGenerator(self, enumName: str) -> Any:
    """Gives the generator of one enum, with the tree and the folder
    it writes into set when that is known."""
    generator = EnumGenerator()
    generator.setDependencyTree(self.getDependencyTree())
    #  The enum as seen from the part of the class being written.
    try:
      enumPart = self.getDependencyTree().getEnumRecord(
          enumName, self.getPartName())['partName']
    except ValueError:
      enumPart = self.getPartName()
    generator.setPartName(enumPart)
    generator.setEnumName(enumName)
    if self.__work_folder__ is not None:
      generator.setWorkFolder(self.__work_folder__)
    return generator

  def getImportOrder(self, partNames: Any) -> Names:
    """
    Gives parts of Qt in the order the file brings names in from them:
    first the parts the part of the class needs, its own part among
    them, each after the parts it is built on, as 'QtCore', 'QtGui',
    'QtWidgets' for a class of QtWidgets; then any other of them, in
    the same order.

    A part needs more parts than any part it is built on, since it
    needs those too, so ordering by how many parts each needs puts
    every part after those it is built on. Parts that need as many are
    in alphabetical order.

    Parameters
    ----------

    partNames : Any
      The parts the file brings names in from, in any order.
    """
    tree, wanted = self.getDependencyTree(), {*partNames}
    needed = {*tree.getNeededParts(self.getPartName())}

    def depth(partName: str) -> Tuple[int, str]:
      """Gives how many parts a part needs, then its name."""
      return len(tree.getNeededParts(partName)), partName

    first = sorted(wanted & needed, key=depth)
    return (*first, *sorted(wanted - needed, key=depth))

  def _isMadeBefore(self, otherName: str) -> bool:
    """
    Says whether the cute class of another class of Qt is made before
    the one being written, so that this one can be built on it.

    A class of an earlier part of Qt is. A class of the same part is
    when the dependency tree makes it earlier.
    """
    tree, className = self.getDependencyTree(), self.getClassName()
    here, there = self.getPartName(), self.getPartName(otherName)
    if there != here:
      #  A part this one needs is made first.
      return there in tree.getNeededParts(here)
    #  A class written inside another is made right before the
    #  outermost class around it, whose file brings it in.
    mine = self.getCuteName().getTopClassName()
    theirs = self.getCuteName(otherName).getTopClassName()
    if mine == theirs:
      return len(otherName) > len(className)
    makeOrder = tree.getMakeOrder()
    return makeOrder.index(self._keyOf(theirs)) < makeOrder.index(
        self._keyOf(mine))

  def getFurtherBaseNames(self) -> Names:
    """
    Gives the classes of Qt after the first that the cute class is
    built on as well, as 'QPaintDevice' for 'QWidget', in the order C++
    names them. The cute class is built on the cute class of each, and
    names the ritual that gives where that part of an object is; see
    'RitualGenerator.getFurtherBases'.
    """
    parents = self.getDependencyTree().getParents(
        self.getClassName(), self.getPartName())
    return (*(
        parent for parent in parents[1:]
        if self._isCute(parent)
        and not self.getCuteName(parent).isNested()
        and self._isMadeBefore(parent)
    ),)

  def _getBuiltOn(self) -> Names:
    """
    Gives every class of Qt the cute class is built on, the nearest
    first: what it is built on, what those are built on, and so on.
    Their files are brought in with the file being written whatever it
    names, so naming them costs nothing.
    """
    tree, partName = self.getDependencyTree(), self.getPartName()
    builtOn = [*filter(None, (self.getBaseName(),))]
    builtOn.extend(self.getFurtherBaseNames())
    for name in builtOn:
      for parent in tree.getParents(name, partName):
        if self._isCute(parent) and (
            not self.getCuteName(parent).isNested()):
          if parent not in builtOn:
            builtOn.append(parent)
    return (*builtOn,)

  def _getPartNames(self) -> Tuple[Tuple[str, str], ...]:
    """
    Gives every class of Qt that some cute class is built on after its
    first, and every class those are built on: the classes whose part
    of an object may begin somewhere inside the object, as
    'QPaintDevice', which is such a part of a QWidget.

    A function of such a class hands its ritual the address of that
    part, through 'CuteMixin._callAs', and an object given where such a
    class is taken is handed over as the address of that part.
    """
    if self.__part_names__ is None:
      tree, cuteKeys = self.getDependencyTree(), self.__cute_keys__
      found = []  # type: List[Tuple[str, str]]

      def take(parents: Names, partName: str) -> None:
        """Takes those of the classes, as C++ writes them, that have a
        cute class, seen from the part."""
        for parent in parents:
          if not tree.hasClass(parent, partName):
            continue
          parentKey = tree.getClassKey(parent, partName)
          if parentKey in cuteKeys and parentKey not in found:
            found.append(parentKey)

      for partName, className in self.getCuteNames():
        take(tree.getParents(className, partName)[1:], partName)
      for partName, name in found:
        take(tree.getParents(name, partName), partName)
      self.__part_names__ = (*found,)
    return self.__part_names__

  #  The classes that hold an enum or a class this one names, known
  #  after the functions are worked out a first time. Their files are
  #  brought in.
  __owner_classes__ = None
  #  The generators of the classes written inside this one.
  __inner_generators__ = None
  #  The classes whose part of an object may begin inside the object.
  __part_names__ = None

  def _getNeeds(self) -> Dict[str, List[str]]:
    """
    Gives the names the file needs for this class and for every class
    written inside it: what the top of the file brings in, and what it
    shows a type checker. What a class written inside another waits for
    is not among 'late': such a class binds its own 'WAIT' lines.
    """
    self.getFunctions()
    needs = collections.defaultdict(list)  # type: Dict[str, List[str]]

    def note(kind: str, *names: str) -> None:
      needs[kind].extend(n for n in names if n and n not in needs[kind])

    for kind, names in self.__needed_names__.items():
      note(kind, *names)
    for generator in self.getEnumGenerators():
      if generator.isFlags():
        note('top', 'CuteFlags')
      else:
        note('top', 'CuteNum', 'Kee')
    for listed in self.getRitualGenerator().getOwnListSpecializations():
      #  The end of the file makes the list or set of the class.
      note('lists', listed.get('container', 'QList'))
    for mapped in self.getRitualGenerator().getOwnMapSpecializations():
      #  And the maps that have the class for their values.
      note('lists', mapped['pattern'])
    baseName, further = self.getBaseName(), self.getFurtherBaseNames()
    if baseName is None and not further:
      note('top', 'CuteMixin', 'MetaCute')
    note('classes', baseName, *further)
    if needs['late']:
      note('top', 'WAIT')
    note('classes', *needs['owners'])
    for generator in self.getInnerGenerators():
      inner = generator._getNeeds()
      for kind in ('top', 'typing', 'classes', 'namespace', 'lists'):
        note(kind, *inner[kind])
      #  What the class inside waits for is shown to a type checker by
      #  the file, beside what its annotations name.
      note('hinted', *inner['hinted'], *inner['late'])
    return needs

  def _note(self, kind: str, name: str) -> None:
    """Notes a name the file needs: a class to import ('classes'), a
    late class a signature takes ('late'), a class an annotation names
    ('hinted'), an enum of a late class ('enums'), or one of the names
    the top of the file brings in."""
    if self.__needed_names__ is None:
      self.__needed_names__ = collections.defaultdict(list)
    if name not in self.__needed_names__[kind]:
      self.__needed_names__[kind].append(name)

  def _findList(self, listed: Record) -> Any:
    """
    Says how the body names one specialization of a list of Qt.

    Parameters
    ----------

    listed : Record
      The kind, as 'RitualGenerator._findListSpecialization' describes it.

    Returns
    -------

    Any
      The reason, in words, when the list cannot be named from here.
      Else what '_findClass' gives for the class the list holds, with
      'entry', 'name' and 'holder' written as the list of it, as
      'QList[QUrl]', or as 'QStringList' for the list of text; and
      'lateName': the class to wait for, and 'className': the class
      the list holds.
    """
    #  A set of Qt is named as a list is, with 'QSet' for 'QList':
    #  'QSet[QUrl]'; see 'QSet' of QtCore.
    container = listed.get('container', 'QList')
    if listed['crossing'] == 'list':
      return self._findNested(listed)
    if listed['crossing'] == 'text':
      entry = 'QStringList' if container == 'QList' else 'QSet[str]'
      self._note('lists', entry.partition('[')[0])
      return dict(
          entry=entry, name=entry, holder=entry,
          late=False, lateName='', bring='', hint='', className='QString',
      )
    holds = listed['holds']
    if listed['crossing'] == 'number':
      #  Qt's 'int' and 'qreal' are Python's 'int' and 'float'; every
      #  other number is named as Qt writes it.
      self._note('lists', container)
      entry = NUMBER_LISTS.get(holds, "QList['%s']" % holds)
      entry = '%s%s' % (container, entry[len('QList'):])
      return dict(
          entry=entry, name=entry, holder=entry, late=False, lateName='',
          bring='', hint='', className=holds,
      )
    if listed['crossing'] == 'enum':
      owner = holds.rpartition('::')[0]
      if not owner or not self._isCute(owner):
        #  The rituals of a list of an enum are written by the class that
        #  declares the enum; an enum of a namespace has none.
        infoSpec = """a list of the enum '%s', which no class declares,
        so no class has the rituals of its list"""
        return ' '.join((infoSpec % holds).split())
      found = self.getCuteName(holds).findEnumEntry(False)
      if found is None:
        infoSpec = """a list of the enum '%s', whose class cannot be
        named here"""
        return ' '.join((infoSpec % holds).split())
      if found['owner']:
        self._note('classes', found['owner'])
      self._note('lists', container)
      maker = found['entry']
      if found.get('own'):
        #  An enum of this class is bound in the body of the class alone,
        #  so a function reaches it through the class.
        maker = '%s.%s' % (self.getLocalName(), maker)
      return dict(
          entry='%s[%s]' % (container, found['entry']),
          name='%s[%s]' % (container, found['shown']),
          holder='%s[%s]' % (container, maker),
          late=False, lateName='', bring='', hint='', className=holds,
      )
    found = self.getCuteName(holds).findClassEntry()
    if isinstance(found, str):
      return "a list of '%s': %s" % (holds, found)
    if found is None:
      return "a list of '%s', which has no cute class yet" % holds
    if not self._hasListRituals(holds, listed):
      infoSpec = """a list of '%s', whose class has no rituals of that
      list, so its cute class makes no kind of list of it"""
      return ' '.join((infoSpec % holds).split())
    self._note('lists', container)
    entry = found['entry']
    if entry == 'THIS':
      #  The list of the class being written is made after the class,
      #  further down this file, so a signature naming it waits.
      self._note('top', 'WAIT')
      entry = "WAIT['%s']" % self.getWaitKeyOf(holds)
    return dict(
        found, entry='%s[%s]' % (container, entry),
        name='%s[%s]' % (container, found['name']),
        holder='%s[%s]' % (container, found['holder']),
        lateName=found['entry'], className=holds,
    )

  def _findNested(self, listed: Record) -> Any:
    """
    Says how the body names one specialization of a list of lists, as
    '_findList' says it for any list: the list it holds, named as
    '_findList' names it, in 'QList[...]', as
    'QList[QList[QBarDataItem]]' and 'QList[QStringList]'. The class the
    inner list holds has to have the rituals of the outer one; a list of
    lists of text or numbers has them by hand in QtCore.
    """
    inner = self._findList(listed['inner'])
    if isinstance(inner, str):
      return 'a list of %s' % inner
    holds = listed['holds']
    if not listed['plain'] and not self._hasListRituals(holds, listed):
      infoSpec = """a list of '%s', whose class has no rituals of that
      list, so its cute class makes no kind of list of it"""
      return ' '.join((infoSpec % listed['element']).split())
    self._note('lists', 'QList')
    return dict(
        inner, entry='QList[%s]' % inner['entry'],
        name='QList[%s]' % inner['name'],
        holder='QList[%s]' % inner['holder'], className=holds,
    )

  def findHandedWhere(self, how: str, what: str) -> Optional[str]:
    """
    Says where Python finds the cute class of one thing Qt hands a
    function Python took over, or takes back from it, as the table
    '__virtual_functions__' writes it; see 'CuteName.findWhere'. A list
    or set is written as its container and what it holds, joined by
    '|': 'QList|QtCore:QUrl', 'QList|text' for 'QStringList',
    'QSet|number:quint32'; 'CuteMixin._findListSpecialization' reads it. None
    where Python has no class for it.
    """
    if how == 'map':
      return self._findMapWhere(what)
    if how != 'list':
      return self.getCuteName(what).findWhere(how)
    listed = self.getRitualGenerator()._findListSpecialization(what)
    if listed is None:
      return None
    return self._findListWhere(listed)

  def _findListWhere(self, listed: Record) -> Optional[str]:
    """Says where Python finds the cute class of one specialization of a
    list or set, as 'findHandedWhere' writes it. A list of lists is
    written 'QList|' and where the list it holds is, as
    'QList|QList|QtGraphs:QBarDataItem'."""
    crossing, holds = listed['crossing'], listed['holds']
    if crossing == 'list':
      held = self._findListWhere(listed['inner'])
      if held is None:
        return None
      if not listed['plain'] and not self._hasListRituals(holds, listed):
        return None
    elif crossing == 'text':
      held = 'text'
    elif crossing == 'number':
      held = 'number:%s' % holds
    else:
      held = self.getCuteName(holds).findWhere(
          'enum' if crossing == 'enum' else 'value')
      if held is None:
        return None
      if crossing != 'enum' and not self._hasListRituals(holds, listed):
        #  No ritual of the specialization, so its cute class makes no such
        #  specialization.
        return None
    return '%s|%s' % (listed['container'], held)

  def _findMapWhere(self, mapType: str) -> Optional[str]:
    """
    Says where Python finds the cute class of one specialization of a map Qt
    hands a function Python took over, as 'findHandedWhere' says it for a
    list: the pattern, and the keys and the values each as a list says
    what it holds ('text', 'number:quint32', or where its cute class or
    enum is found), joined by '|', as 'QMap|text|QtCore:QVariant';
    'CuteMixin._findMapSpecialization' reads it. None where Python has no
    class for it.
    """
    mapped = self.getRitualGenerator()._findMapSpecialization(mapType)
    if mapped is None or not self._hasMapRituals(mapped):
      return None
    found = []
    for side in (mapped['keySide'], mapped['valueSide']):
      crossing, holds = side['crossing'], side['holds']
      if crossing == 'text':
        found.append('text')
      elif crossing == 'number':
        found.append('number:%s' % holds)
      else:
        where = self.getCuteName(holds).findWhere(
            'enum' if crossing == 'enum' else 'value')
        if where is None:
          return None
        found.append(where)
    return '%s|%s|%s' % (mapped['pattern'], *found)

  def _hasMapRituals(self, mapped: Record) -> bool:
    """Says whether the class that writes the rituals of a specialization of
    a map has all of them: only then does its file make the specialization.
    A kind of text and numbers alone has them by hand in QtCore."""
    holds = mapped['holds']
    if not holds:
      return True
    generator = self.getRitualGenerator(
        None if holds == self.getClassName() else holds)
    roles = {
        plan['mapRole'] for plan in generator.getWritten()
        if plan['kind'] == 'map' and plan['mapped']['tag'] == mapped['tag']}
    return all(role in roles for role in MAP_ROLES)

  def _hasListRituals(self, className: str, listed: Record) -> bool:
    """Says whether the class a list holds writes the rituals of that
    specialization of a list: only then does its cute class make the
    specialization, as 'QList[QUrl]', which a signature names."""
    if className == self.getClassName():
      generator = self.getRitualGenerator()
    else:
      generator = self.getRitualGenerator(className)
    roles = {
        plan['listRole'] for plan in generator.getWritten()
        if plan['kind'] == 'list' and plan['listed']['tag'] == listed['tag']}
    return all(role in roles for role in LIST_ROLES)

  def _spellSide(self, side: Record) -> Any:
    """
    Says how the body names one side of a map, its keys or its values,
    as a list names what it holds: 'str' for text, 'int' and 'float' for
    Qt's 'int' and 'qreal', any other number by the name Qt writes it
    by, as "'quint32'", and a class or an enum by its cute class or
    enum. Gives the reason, in words, where it cannot be named; else
    'entry', 'name' and 'holder' as '_findClass' has them, and 'found',
    what '_findClass' gave for a class, or None.
    """
    crossing, holds = side['crossing'], side['holds']
    if crossing == 'text':
      return dict(entry='str', name='str', holder='str', found=None)
    if crossing == 'number':
      spelled = NUMBER_SIDES.get(holds, "'%s'" % holds)
      return dict(entry=spelled, name=spelled, holder=spelled, found=None)
    if crossing == 'enum':
      owner = holds.rpartition('::')[0]
      if not owner or not self._isCute(owner):
        infoSpec = """the enum '%s', which no class declares"""
        return ' '.join((infoSpec % holds).split())
      found = self.getCuteName(holds).findEnumEntry(False)
      if found is None:
        infoSpec = """the enum '%s', whose class cannot be named here"""
        return ' '.join((infoSpec % holds).split())
      if found['owner']:
        self._note('classes', found['owner'])
      maker = found['entry']
      if found.get('own'):
        maker = '%s.%s' % (self.getLocalName(), maker)
      return dict(entry=found['entry'], name=found['shown'], holder=maker,
                  found=None)
    found = self.getCuteName(holds).findClassEntry()
    if isinstance(found, str):
      return "'%s': %s" % (holds, found)
    if found is None:
      return "'%s', which has no cute class yet" % holds
    entry = found['entry']
    if entry == 'THIS':
      #  The map of the class being written is made after the class,
      #  further down this file, so a signature naming it waits.
      self._note('top', 'WAIT')
      entry = "WAIT['%s']" % self.getWaitKeyOf(holds)
    return dict(entry=entry, name=found['name'], holder=found['holder'],
                found=found)

  def _findMap(self, mapped: Record) -> Any:
    """
    Says how the body names one specialization of a map of Qt,
    as '_findList' says it for a list: 'QMap[int, QVariant]',
    "QHash[QByteArray, 'qsizetype']".

    Parameters
    ----------

    mapped : Record
      The kind, as 'RitualGenerator._findMapSpecialization' describes it.
    """
    pattern, holds = mapped['pattern'], mapped['holds']
    spelled = []
    for side in (mapped['keySide'], mapped['valueSide']):
      one = self._spellSide(side)
      if isinstance(one, str):
        return "a map of %s" % one
      spelled.append(one)
    if not self._hasMapRituals(mapped):
      infoSpec = """a map of '%s', whose class has no rituals of that
      map, so its cute class makes no kind of map of it"""
      return ' '.join((infoSpec % mapped['mapType']).split())
    self._note('lists', pattern)
    key, value = spelled
    base = value['found'] or key['found'] or dict(
        late=False, bring='', hint='')
    late = value['found'] or key['found']
    return dict(
        base, entry='%s[%s, %s]' % (pattern, key['entry'], value['entry']),
        name='%s[%s, %s]' % (pattern, key['name'], value['name']),
        holder='%s[%s, %s]' % (pattern, key['holder'], value['holder']),
        lateName=late['entry'] if late else '', className=holds,
    )

  def _canBeMadeOf(self, className: str, parts: List[Record]) -> bool:
    """Says whether the cute class of a class of Qt can be made of what
    '_findMadeOf' gave: whether it has a ritual for a constructor
    taking just that: number for number, enum for enum and value for
    value."""
    for plan in self.getRitualGenerator(className).getWritten():
      if plan['kind'] != 'constructor':
        continue
      arguments = plan['arguments']
      if len(arguments) != len(parts):
        continue
      for argument, part in zip(arguments, parts):
        kind, cppName = part['kind'], part['cppName']
        passing = argument['passing']
        if passing['kind'] != kind:
          break
        if kind == 'number' and passing['className'] == 'char':
          break
        if kind == 'enum' and argument['written'] != cppName:
          break
        if kind == 'value' and passing['className'] != cppName:
          break
      else:
        return True
    return False

  def _canBeMadeEmpty(self, className: str) -> bool:
    """Says whether the cute class of a class of Qt can be made with
    nothing given: whether it has a ritual for such a constructor."""
    for plan in self.getRitualGenerator(className).getWritten():
      if plan['kind'] == 'constructor' and not plan['arguments']:
        return True
    return False

  def _canBeOwned(self, className: str) -> bool:
    """
    Says whether Python can own a C++ object of a class: whether a
    ritual removes it, and it is Python's to remove. It is where C++
    can copy the class, as Python then holds a copy nothing else knows
    of; and where the class is left to Python, see 'isLeftToPython'.
    """
    tree = self.getDependencyTree()
    try:
      classKey = self._keyOf(className)
    except LookupError:
      return False
    if classKey not in tree.getCopyableNames() and (
        not self.isLeftToPython(className)):
      return False
    for plan in self.getRitualGenerator(className).getWritten():
      if plan['kind'] == 'destructor':
        return True
    return False

  def isLeftToPython(self, className: Optional[str] = None) -> bool:
    """
    Says whether a class C++ cannot copy is left to Python to remove
    (his word of 2026-12-13, the ledger's P65): the class being written
    when none is named. It is where the class is not built on QObject,
    which Qt removes, and Qt does not take every object of it over as it
    is made ('TAKEN_AT_BIRTH'). 'QPainter', 'QSignalBlocker',
    'QTemporaryDir': what the destructor of such a class undoes is the
    point of the class. Since 2026-12-20 also a class whose functions Qt
    calls, as an item of a scene, a node of Qt Quick's scene graph, a
    runnable or an undo command (his word of 00:23 for the
    recommendation): Python removes the object a program made, as P115
    has it for QObjects, and never one given to Qt.

    An object of it handed to Qt by its address is Python's no more, as
    for any class; see 'CuteMixin._addressOf'. So is one in a list Qt
    takes ('QList._handOver'), and one a function of the program gives
    Qt back ('CuteMixin._giveAddress'). One made with a parent, or given
    one, is left to Qt by its class file, written by hand, as the items
    of a scene are ('QGraphicsItem.setParentItem').
    """
    className = className or self.getClassName()
    tree = self.getDependencyTree()
    try:
      classKey = self._keyOf(className)
    except LookupError:
      return False
    if classKey in tree.getCopyableNames():
      return False
    if className == WATCHED_NAME:
      return False
    ancestors = tree.getAncestors(classKey[1], classKey[0])
    if WATCHED_NAME in [name for _, name in ancestors]:
      return False
    return className not in TAKEN_AT_BIRTH

  def isBuiltOnLeftToPython(self) -> bool:
    """
    Says whether the class, which Python does not remove itself, would
    inherit the '__delete_ritual__' of a class left to Python: whether
    the nearest class it is built on that Python removes is one, see
    'isLeftToPython'. Such a ritual removes an object as the class
    naming it alone, by a destructor C++ does not look up in the
    object, and says nothing of a class built on it: Qt's 'QTextCodec',
    built on 'QStringConverterBase', is Qt's to remove. The cute class
    then names None, and inherits nothing. A ritual inherited from a
    class C++ can copy, as that of 'QEvent', stays as it was.
    """
    tree, className = self.getDependencyTree(), self.getClassName()
    ancestors = tree.getAncestors(className, self.getPartName())
    cute = frozenset(self.getCuteNames())
    #  The nearest first, of those that have a cute class.
    built = [name for partName, name in reversed(ancestors)
             if (partName, name) in cute]
    if not any(self.isLeftToPython(name) for name in built):
      return False
    if self.getDeleteRitual() is not None:
      return False
    for name in built:
      if self._canBeOwned(name):
        return self.isLeftToPython(name)
    return False

  def isApplication(self) -> bool:
    """Says whether the class is Qt's application, or built on it."""
    tree, className = self.getDependencyTree(), self.getClassName()
    if className == APPLICATION_NAME:
      return True
    ancestors = tree.getAncestors(className, self.getPartName())
    return APPLICATION_NAME in [n for _, n in ancestors]

  def getDeleteRitual(self) -> Optional[str]:
    """
    Gives the ritual removing a C++ object of the class, for a class
    whose C++ objects are values, which Python owns. Gives None for
    any other class.
    """
    if not self._canBeOwned(self.getClassName()):
      return None
    for plan in self.getRitualGenerator().getWritten():
      if plan['kind'] == 'destructor':
        return plan['ritualName']
    return None

  def _isMoreSpecial(self, first: Tuple, other: Tuple) -> bool:
    """
    Says whether one signature takes only calls another takes as well,
    and not every one of them: whether a class in it is built on the
    class at the same place of the other. Memory, taken as 'object',
    takes every call, so anything else at its place is more special.
    """
    if len(first) != len(other) or first == other:
      return False
    tree, className = self.getDependencyTree(), self.getClassName()
    for one, another in zip(first, other):
      if one == another or another == 'object':
        continue
      if one == 'object':
        return False
      one = className if one == 'THIS' else one
      another = className if another == 'THIS' else another
      try:
        ancestors = tree.getAncestors(one, self.getPartName())
      except LookupError:
        return False
      if another not in [n for _, n in ancestors]:
        return False
    return True

  @staticmethod
  def _isTakingRaw(function: Record) -> bool:
    """Says whether a function takes or gives an address as a number,
    or takes memory, which gives way where another function takes the
    same in Python: 'const char *QByteArray::data() const', giving
    text, keeps the call, 'char *data()' is left out for it."""
    gives = function.get('gives') or dict()
    if gives.get('kind') == 'handle':
      return True
    return any(
        parameter['kind'] in ('handle', 'memory', 'path')
        for parameter in function['parameters'])

  def _createFunctions(self) -> None:
    """Decides the functions of the cute class and what is left out."""
    self.__needed_names__ = collections.defaultdict(list)
    planned, leftOut = [], []  # type: List[Record], List[Tuple[str, str]]
    enumNames = set()  # type: Set[str]
    for generator in self.getEnumGenerators():
      enumNames.add(generator.getOwnName())
      flagsName = generator.getFlagsName()
      if flagsName:
        enumNames.add(flagsName.rpartition('::')[2])
    #  Three kinds of ritual are no function of the class by
    #  themselves. The one of a class the class is built on after the
    #  first, which the class names in '__cast_rituals__'. The one that
    #  hands a Python function over, which it names in
    #  '__take_ritual__'. And the one that runs just the class's own
    #  function, where the ordinary ritual lets C++ look the function
    #  up in the object: it belongs to the function of that name.
    apart = ('cast', 'take', 'own', 'list', 'map', 'drop', 'field',
             'method list', 'smart helper', 'meta type')
    written = self.getRitualGenerator().getWritten()
    start = len('ritual_own')
    owned = {
        plan['ritualName'][start:]: plan for plan in written
        if plan['kind'] == 'own'
    }
    plans = [plan for plan in written if plan['kind'] not in apart]
    #  A function written once more with a list in the place of an
    #  address and a count is written with the list alone: Python cannot
    #  tell Qt a count its list does not have.
    listedFrom = {
        plan['listedFrom'] for plan in plans if plan.get('listedFrom')}
    plans = [plan for plan in plans if plan['ritualName'] not in listedFrom]
    ordinary = {plan['ritualName'][len('ritual'):] for plan in plans}
    for compilerName, plan in owned.items():
      if compilerName not in ordinary:
        #  A function only a class built on this one may call has no
        #  ordinary ritual. The one running the class's own is its one.
        plans.append(dict(plan, kind='method', ownOnly=True))
    #  The functions left out for what they take or give, by the name
    #  each would have in Python.
    refused = []  # type: List[Tuple[Optional[str], str, str]]
    for plan in plans:
      functionPlan = self.getFunctionPlan(plan)
      function = functionPlan.findFunction()
      if isinstance(function, str):
        leftOut.append((plan['function'], function))
        refused.append(
            (functionPlan.getPythonName(), plan['function'], function))
        continue
      if function['pythonName'] in enumNames:
        infoSpec = """the class has an enum of that name, which holds
        the name"""
        leftOut.append((plan['function'], ' '.join(infoSpec.split())))
        continue
      compilerName = plan['ritualName'][len('ritual'):]
      if not plan.get('ownOnly') and compilerName in owned:
        function['ownRitual'] = owned[compilerName]['ritualName']
      planned.append(function)
    byName = collections.OrderedDict()  # type: Dict[str, List[Record]]
    for function in planned:
      byName.setdefault(function['pythonName'], []).append(function)
    functions = []  # type: List[Record]
    for pythonName, group in byName.items():
      #  Where Qt has, under one name, a function called on an object
      #  and one called on the class, as 'file.exists()' beside
      #  'QFile.exists(fileName)', both are written under that name, the
      #  one called on the class with '@staticmethod', as Qt declares
      #  them. worktoy reaches the first through an object and the
      #  second through the class; for a call through an object that
      #  only the second takes, as C++ allows, 'ClassText' writes a
      #  bound twin of it; see 'ClassText._findTwins'.
      #  A call an earlier function of the name takes already is not
      #  taken again. A function called on an object and one called on
      #  the class never take the same call, so each kind is looked at
      #  apart.
      taken = dict()  # type: Dict[Tuple[Any, ...], str]
      kept = []
      #  Where two functions take the same in Python, the one taking an
      #  address as a number or memory gives way: 'QFile::open(int fd,
      #  ...)' keeps the call, 'open(FILE *f, ...)' is left out for it.
      #  Each keeps its place among the others.
      for function in sorted(group, key=self._isTakingRaw):
        shown, kind = function['plan']['function'], function['kind']
        if kind != 'static method':
          #  An operator Qt writes with 'friend' is called on an object
          #  in Python, as a function of the object is.
          kind = 'method'
        pairs = [*zip(function['signatures'], function['signatureKeys'])]
        fresh = [(s, k) for s, k in pairs if (kind, k) not in taken]
        if not fresh:
          full = function['signatureKeys'][-1]
          infoSpec = """takes in Python what '%s' takes"""
          leftOut.append((shown, infoSpec % taken[(kind, full)]))
          continue
        function['signatures'] = [s for s, _ in fresh]
        function['signatureKeys'] = [k for _, k in fresh]
        for _, key in fresh:
          taken[(kind, key)] = shown
        kept.append(function)
      #  worktoy asks the signatures of one class in the order written,
      #  so the more special one is written first.
      ordered = []  # type: List[Record]
      for function in kept:
        place = len(ordered)
        for index, earlier in enumerate(ordered):
          pairs = [
              (mine, theirs) for mine in function['signatures']
              for theirs in earlier['signatures']
          ]
          if any(self._isMoreSpecial(*pair) for pair in pairs):
            place = index
            break
        ordered.insert(place, function)
      #  A name Python asks one side of an operator for gets a function
      #  that says 'NotImplemented' to what no signature takes, so that
      #  Python goes on to ask the other side; see '_writeFallback'.
      pairs = BINARY_OPERATORS.values()
      asked = [name for pair in pairs for name in pair]
      asked.extend(IN_PLACE_OPERATORS.values())
      fallback = True if ordered and pythonName in asked else False
      for function in ordered:
        function['section'] = ordered[0]['section']
        function['overloaded'] = True if (
            len(ordered) > 1 or function['signatures'] != [()]
            or function['kind'] == 'constructor' or fallback) else False
      if fallback:
        ordered[-1]['fallbackAfter'] = True
      functions.extend(ordered)
    written = self.getRitualGenerator().getWritten()
    declared = [plan['function'] for plan in written]
    leftOut.sort(key=lambda pair: (
        declared.index(pair[0]) if pair[0] in declared else len(declared)))
    for function in functions:
      self._noteFunction(function)
    fields, fieldsLeft = self._createFields(enumNames)
    leftOut.extend(fieldsLeft)
    if fields:
      self._note('top', 'Field')
    for field in fields:
      #  A data member of text as C has it, as 'const char *name' of
      #  QMetaMethodReturnArgument, is read up to its end by 'ctypes',
      #  as a function giving one is; see '_noteFunction'.
      for accessor in (field['getter'], field['setter']):
        gives = accessor.get('gives') if isinstance(accessor, dict) else None
        if isinstance(gives, dict) and gives.get('kind') == 'chars':
          self._note('top', 'ctypes')
    self.__made_fields__ = (*fields,)
    unsupported = self._findUnsupported(functions, refused, enumNames)
    if unsupported:
      self._note('typing', 'Never')
    self.__unsupported_names__ = unsupported
    self.__made_functions__ = (*functions,)
    self.__left_out__ = (*leftOut,)
    self.__iteration__ = self._findIteration(functions)
    if self.__iteration__ is not None:
      self._note('typing', 'Iterator')
    #  A class body that binds a name of Python, as a function 'object'
    #  or a data member 'str', or has one from a class it is built on,
    #  reads that name where a signature means Python's class; and one
    #  that binds 'Field', as the enum 'QPixelFormat::Field', reads it
    #  where a data member means worktoy's.
    bound = {function['pythonName'] for function in functions}
    bound.update(name for name, _ in unsupported)
    bound.update(enumNames)
    bound.update(field['name'] for field in fields)
    bound.update(n.rpartition('::')[2] for n in self.getInnerNames())
    bound.update(self._getDeclaredAbove())
    self.__shadowed_names__ = frozenset(
        bound & {*self.__python_names__, 'Field'})
    if any(entry in self.__shadowed_names__ and entry != 'Field'
           for function in functions
           for signature in function['signatures'] for entry in signature):
      self._note('top', 'builtins')
    if fields and 'Field' in self.__shadowed_names__:
      self._note('top', 'desc')

  def getShadowedNames(self) -> FrozenSet[str]:
    """
    Gives the names of Python, and 'Field', that the class body binds
    itself or has from a class it is built on, so that the body reaches
    Python's own as 'builtins.object' and worktoy's as 'desc.Field'.

    Decided for you, with the functions.
    """
    self.getFunctions()
    return self.__shadowed_names__

  def _findIteration(self, functions: List[Record]) -> Optional[Record]:
    """
    Says how the cute class goes through its elements, for a class Qt
    goes through by 'begin()' and 'end()', as 'QJsonArray': by 'at',
    from 0 up to what 'size' gives, where the cute class has both, 'at'
    taking just a number and 'size' nothing. Qt's iterators have no
    cute class, and this stands in for them. None for a class Qt does
    not go through so, or where Python has no such 'at' and 'size', or
    has '__iter__' already.

    Returns
    -------

    Optional[Record]
      'annotation': what each element is in Python, as 'at' gives it.
    """
    names = {function['pythonName'] for function in functions}
    if '__iter__' in names:
      return None
    record = self.getRitualGenerator()._readRecord(self.getClassName())
    declared = {
        member.get('name') for member in record.get('inner', ())
        if isinstance(member, dict)
        and member.get('kind') == 'CXXMethodDecl'}
    if not {'begin', 'end'} <= declared:
      return None
    sized = [
        function for function in functions
        if function['pythonName'] == 'size' and function['kind'] == 'method'
        and () in function['signatures']]
    found = [
        function for function in functions
        if function['pythonName'] == 'at' and function['kind'] == 'method'
        and ('int',) in function['signatures']]
    if not sized or not found:
      return None
    return dict(annotation=found[0]['gives']['annotation'])

  def getIteration(self) -> Optional[Record]:
    """
    Gives how the cute class goes through its elements, as
    '_findIteration' says it, or None.

    Decided for you, with the functions.
    """
    self.getFunctions()
    return self.__iteration__

  def _findDeclaredName(self, shown: str) -> Optional[str]:
    """
    Gives the name in Python of a function of the class that has no
    ritual, read from the function as C++ writes it: '__init__' for a
    constructor, an underscore after a word of Python. None for a
    destructor, for an operator and for one of Qt's own inner workings,
    named 'qt_...'.

    Raises
    ------

    ValueError
      No name of a function of the class can be read from it.
    """
    if 'operator' in shown.partition('(')[0]:
      return None
    #  The name stands right before the bracket that opens what the
    #  function takes, the first one outside the brackets of a template.
    depth, head = 0, shown
    for index, letter in enumerate(shown):
      if letter == '<':
        depth += 1
      elif letter == '>':
        depth -= 1
      elif letter == '(' and not depth:
        head = shown[:index]
        break
    owner, _, tail = head.rstrip().rpartition('::')
    name = (tail.split() or [''])[-1].lstrip('*&')
    if not owner or not name.lstrip('~').isidentifier():
      #  What the function gives may itself hold brackets, as the type
      #  of a lambda, '(lambda at ...)', or a function type,
      #  'void (QSpan<float>) noexcept': the name is then read where the
      #  class names it, as 'QRtAudioEngine::audioCallback('.
      found = re.findall(r'%s::(~?[A-Za-z_]\w*|operator\W+)\s*\(' % (
          re.escape(self.getClassName()),), shown)
      if found:
        owner, name = self.getClassName(), found[-1].strip()
        if name.startswith('operator'):
          return None
    if name.startswith('~') and name[1:] == self.getPythonName():
      return None
    if not owner or not name.isidentifier():
      infoSpec = """No name of a function of '%s' can be read from '%s'."""
      info = infoSpec % (self.getClassName(), shown)
      raise ValueError(' '.join(info.split()))
    if name.startswith('qt_'):
      return None
    if name == self.getPythonName():
      return '__init__'
    return '%s_' % name if keyword.iskeyword(name) else name

  def _getDeclaredAbove(self) -> Set[str]:
    """
    Gives every name, as Python has it, that a cute class this one is
    built on declares, at any distance: what this class has at that
    name in Python comes from there.
    """
    tree = self.getDependencyTree()
    #  The records the ritual generators read, kept by the tree.
    kept = tree.getKept('class records')
    className, partName = self.getClassName(), self.getPartName()
    names = set()  # type: Set[str]
    for classKey in tree.getAncestors(className, partName):
      if classKey not in self.__cute_keys__:
        continue
      if classKey not in kept:
        kept[classKey] = tree.getClassRecord(classKey[1], classKey[0])
      for member in kept[classKey].get('inner', ()):
        name = member.get('name', '') if isinstance(member, dict) else ''
        if name:
          names.add('%s_' % name if keyword.iskeyword(name) else name)
    return names

  def _findUnsupported(
      self,
      functions: List[Record],
      refused: List[Tuple[Optional[str], str, str]],
      enumNames: Set[str],
  ) -> Tuple[Tuple[str, Reasons], ...]:
    """
    Decides the names of Qt in the class that get a class raising when
    called, as 'getUnsupported' gives them.

    Parameters
    ----------

    functions : List[Record]
      The functions of the class, as 'getFunctions' gives them.

    refused : List[Tuple[Optional[str], str, str]]
      The functions with a ritual left out for what they take or give:
      the name each would have in Python, or None; the function as C++
      writes it; and the reason.

    enumNames : Set[str]
      The names the enums of the class are bound to.
    """
    entries = [*refused]
    for shown, reason in self.getRitualGenerator().getNotWritten():
      #  What Qt forbids, and what is no gap, is nothing to stand in for.
      if reason.partition(':')[0] in ('forbidden', 'not a gap'):
        continue
      if ClassText._isDataMember(shown):
        #  A data member left out is no function to stand in for.
        continue
      entries.append((self._findDeclaredName(shown), shown, reason))
    taken = {function['pythonName'] for function in functions}
    taken.update(enumNames)
    taken.update(n.rpartition('::')[2] for n in self.getInnerNames())
    above = self._getDeclaredAbove()
    byName = dict()  # type: Dict[str, List[Tuple[str, str]]]
    for pythonName, shown, reason in entries:
      if pythonName is None or pythonName in taken:
        continue
      if reason.partition(':')[0] in ('forbidden', 'not a gap'):
        #  As for the rituals above: a function naming a class Qt keeps
        #  out of its public API is nothing to stand in for.
        continue
      if pythonName != '__init__' and pythonName in above:
        continue
      #  Qt names a template by its name alone, so two templates of one
      #  name read alike, and are said once.
      said = byName.setdefault(pythonName, [])
      if (shown, reason) not in said:
        said.append((shown, reason))
    return (*((name, (*byName[name],)) for name in sorted(byName)),)

  def _noteFunction(self, function: Record) -> None:
    """Notes the names the file needs for one function it writes."""
    if function['overloaded']:
      self._note('top', 'overload')
    static = function['kind'] == 'static method'
    if function['kind'] != 'method':
      self._note('top', 'Rituals')
    for signature in function['signatures']:
      if 'THIS' in signature:
        self._note('top', 'THIS')
      if 'NoneType' in signature:
        self._note('top', 'NoneType')
    changed = 0
    for parameter in function['parameters']:
      if parameter['kind'] == 'changed':
        self._note('top', 'ctypes')
        changed += 1
      elif parameter['kind'] == 'held':
        self._note('top', 'Rituals')
        changed += 1
      elif parameter['kind'] == 'filled':
        changed += 1
      if parameter['nullable']:
        self._note('typing', 'Optional')
      default = parameter['default']
      if default is not None and 'made' in default:
        self._note('typing', 'Optional')
      if static and parameter['kind'] in (
          'address', 'value', 'chars', 'memory', 'optional', 'filled',
          'smart'):
        self._note('top', 'CuteMixin')
      if parameter.get('late'):
        #  A list waits for the class it holds.
        self._note('late', parameter.get('lateName') or parameter['entry'])
        if parameter['hint']:
          self._note('hinted', parameter['hint'])
      elif parameter.get('bring'):
        self._note('classes', parameter['bring'])
    gives = function['gives']
    if gives and gives['kind'] == 'text reference':
      self._note('top', 'Rituals')
    if gives and gives['kind'] == 'chars':
      self._note('top', 'ctypes')
    given = gives is not None and gives['kind'] != 'nothing'
    if changed + given > 1 or (changed and function.get('inPlace')):
      self._note('typing', 'Tuple')
    if gives and gives.get('late'):
      if gives['hint']:
        self._note('hinted', gives['hint'])
    elif gives and gives.get('bring'):
      self._note('classes', gives['bring'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WRITING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createClassText(self) -> ClassText:
    """Gives a new 'ClassText' of the class: what writes the text of its
    file from what this generator decided."""
    classText = ClassText()
    classText.setViewer(self)
    return classText

  def getClassText(self) -> str:
    """
    Gives the whole text of the file, without writing it, as
    'ClassText.getText' writes it.

    Written for you from 'getFunctions' and 'getLeftOut': the heading,
    the names the file brings in, and the class with its docstring and
    its sections.
    """
    return self._createClassText().getText()

  def getStandInText(self, reason: str) -> str:
    """Gives the whole text of the file of the class when it has no
    cute class, a stand-in saying why, without writing it, as
    'ClassText.getStandInText' writes it."""
    return self._createClassText().getStandInText(reason)

  def getNamedLists(self) -> List[str]:
    """Gives the names Qt has for the specializations of lists that hold the
    class, as 'QModelIndexList' in the file of QModelIndex. The package
    of the part has to know that each is found in this file."""
    generator = self.getRitualGenerator()
    names = []  # type: List[str]
    for listed in generator.getOwnListSpecializations():
      names.extend(generator.getListNames(listed))
    for mapped in generator.getOwnMapSpecializations():
      names.extend(generator.getMapNames(mapped))
    return names

  def getNestedLines(self) -> List[str]:
    """
    Gives the class as the lines that stand in the body of the class Qt
    writes it inside, where C++, PySide6 and PyQt have it:
    'QMetaObject.Connection', as 'ClassText.getNestedLines' writes them.
    Its lines are two letters shorter, and stand two letters further in.
    """
    return self._createClassText().getNestedLines()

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

  def write(self) -> str:
    """
    Writes the file of the cute class into the folder of its part of
    Qt, replacing the one written before, and the file of each enum Qt
    writes inside the class beside it. What it writes is the text of
    'getWrittenText': where a folder is set by 'setKeptFolder', the hand
    work of the class file there is kept.

    Returns
    -------

    str
      The full path of the file of the class, which now exists.

    Raises
    ------

    MissingVariable
      One of the four setters has not been called.

    LookupError
      The tree has no class of that name.

    ValueError
      The class file of the folder of 'setKeptFolder' keeps by hand
      what it does not hold, or another generator wrote it.
    """
    classFile = self.getClassFile()
    text = self.getWrittenText()
    os.makedirs(os.path.dirname(classFile), exist_ok=True)
    with open(classFile, 'w') as file:
      file.write(text)
    return classFile

  def writeStandIn(self, reason: str) -> str:
    """
    Writes, for a class of Qt that has no cute class, the class standing
    in for it into the file the cute class would have, replacing the
    one written before; see 'getStandInText'. 'reason' says why the
    class has none, as what 'write' raised. Where the folder of
    'setKeptFolder' has a class file of the class that is no stand-in,
    that file is written as it is instead, a meeting; see
    'getMeetings': a file holding hand work, as 'getKeptFile' names
    it, and a cute class ClassGenerator wrote before alike. A class run
    never puts a stand-in over a cute class, as where the compiler
    refuses a ritual file as RitualGenerator writes it now, and the
    shipped ritual file is the one Summon builds from.

    Returns
    -------

    str
      The full path of the file, which now exists.
    """
    classFile = self.getClassFile()
    keptFile = self.getKeptFile()
    found = self._readKept()
    self.__kept_meetings__ = ()
    if keptFile is not None:
      with open(keptFile) as file:
        text = file.read()
      infoSpec = """- holds hand work, and is kept as it is in the place of
      a stand-in: %s"""
      info = ' '.join((infoSpec % reason).split())
      self.__kept_meetings__ = (info[:300],)
    elif found is not None and not self.isStandIn(found[1]):
      text = found[1]
      infoSpec = """- is a cute class, and is kept as it is in the place
      of a stand-in: %s"""
      info = ' '.join((infoSpec % reason).split())
      self.__kept_meetings__ = (info[:300],)
    else:
      text = self.getStandInText(reason)
    os.makedirs(os.path.dirname(classFile), exist_ok=True)
    with open(classFile, 'w') as file:
      file.write(text)
    return classFile

  @staticmethod
  def isStandIn(text: str) -> bool:
    """Says whether the text of a class file is a stand-in, as
    'getStandInText' writes one: 'UnsupportedMeta' makes its class."""
    found = re.search(r'^class \w+\(metaclass=UnsupportedMeta\):', text,
                      re.M)
    return found is not None

  @classmethod
  def setKeptFolder(cls, folder: Optional[str]) -> None:
    """
    Sets the folder of the package 'cutienator' whose class files hold
    the hand work to keep, as 'src/cutienator', or None. 'write' and
    'writeStandIn' keep it; see 'getWrittenText'. 'PackageGenerator'
    reads the package files there too.
    """
    if folder is not None and not os.path.isdir(folder):
      raise FileNotFoundError(folder)
    cls.__kept_folder__ = folder

  @classmethod
  def getKeptFolder(cls) -> Optional[str]:
    """Gives the folder 'setKeptFolder' set, or None."""
    return cls.__kept_folder__

  @staticmethod
  def readHeading(text: str) -> Tuple[str, Tuple[str, ...]]:
    """
    Reads the first comment of a class file, all of it before 'from
    __future__ import annotations', for who wrote the file and what a
    hand keeps in it. The lines of the comment are read as one
    sentence, wherever they are wrapped.

    Returns
    -------

    Tuple[str, Tuple[str, ...]]
      Who wrote the file: the generator the comment names, as
      'ClassGenerator' for "Written by dev_tooling.ClassGenerator", or
      'hand' where it names none; and every name in quotes after
      "Changes made here are lost, save", up to the first '; see ' or
      the end of the comment, each once, in the order named. Each is a
      member of the class, or one of a class written inside it, as
      'Code.__class_resolve__'; '__doc__' is the class docstring.

    Raises
    ------

    ValueError
      Something in quotes there is no name.
    """
    head = text.partition('from __future__ import annotations')[0]
    said = ' '.join(
        line.lstrip('#').strip() for line in head.split('\n')
        if line.startswith('#'))
    found = re.search(r'Written by dev_tooling\.(\w+)', said)
    writer = 'hand' if found is None else found.group(1)
    saved = re.search(r'Changes made here are lost, save (.*)', said)
    if saved is None:
      return writer, ()
    names = []  # type: List[str]
    for name in re.findall(r"'([^']*)'", saved.group(1).split('; see ')[0]):
      if not re.match(r'^[A-Za-z_]\w*(\.[A-Za-z_]\w*)*$', name):
        infoSpec = """The heading keeps '%s' by hand, which is no name of
        a member of the class: '%s'."""
        raise ValueError(' '.join((infoSpec % (name, said)).split()))
      if name not in names:
        names.append(name)
    return writer, (*names,)

  @staticmethod
  def readTakenOut(text: str) -> Tuple[str, ...]:
    """
    Reads the first comment of a class file for what a hand took out of
    it, which ClassGenerator writes: each name in quotes after "Taken out
    by hand", as "Taken out by hand on 2026-12-07: '__virtual_left_out__'.",
    a member of the class or, with a dot, of a class written inside it.
    'write' writes nothing at these names.
    """
    head = text.partition('from __future__ import annotations')[0]
    said = ' '.join(
        line.lstrip('#').strip() for line in head.split('\n')
        if line.startswith('#'))
    found = re.search(
        r"Taken out by hand[^:']*:((\s*(and\s*)?'[^']*',?)+)", said)
    if found is None:
      return ()
    return (*re.findall(r"'([^']*)'", found.group(1)),)

  def _readKept(self) -> Optional[Tuple[str, str, str, Tuple[str, ...]]]:
    """
    Reads the class file of the folder of 'setKeptFolder', for the hand
    work in it: None where no folder is set or the folder has no file
    of the class.

    Returns
    -------

    Optional[Tuple[str, str, str, Tuple[str, ...]]]
      The path of the file, its text, who wrote it and the names its
      heading keeps, as 'readHeading' gives them.

    Raises
    ------

    ValueError
      Another generator than ClassGenerator wrote the file.
    """
    folder = self.__kept_folder__
    if folder is None:
      return None
    #  The file of the class around a class Qt writes inside another.
    path = os.path.join(
        folder, self.getPartName(), *self.getSpaceFolders(),
        '%s.py' % self.getFileStem())
    if not os.path.isfile(path):
      return None
    with open(path) as file:
      kept = file.read()
    writer, names = self.readHeading(kept)
    if writer not in ('ClassGenerator', 'hand'):
      infoSpec = """'%s' is written by dev_tooling.%s, and ClassGenerator
      does not write over it."""
      raise ValueError(' '.join((infoSpec % (path, writer)).split()))
    return path, kept, writer, names

  def getKeptFile(self) -> Optional[str]:
    """
    Gives the path of the class file of the folder of 'setKeptFolder'
    when it holds hand work: a hand wrote it whole, or its heading keeps
    something by hand; None otherwise.
    """
    found = self._readKept()
    if found is None or (found[2] == 'ClassGenerator' and not found[3] and (
        not self.readTakenOut(found[1]))):
      return None
    return found[0]

  def getMeetings(self) -> Tuple[str, ...]:
    """
    Gives each place where the hand work of the kept class file met what
    ClassGenerator writes now, and the hand's was kept, as the last
    'getWrittenText' or 'writeStandIn' found them: one sentence each,
    starting with the name, or with '-' for the whole file.

    Raises
    ------

    MissingVariable
      Neither 'getWrittenText' nor 'writeStandIn' has run yet.
    """
    if self.__kept_meetings__ is None:
      raise MissingVariable(self, '__kept_meetings__', tuple)
    return self.__kept_meetings__

  def getWrittenText(self) -> str:
    """
    Gives the whole text 'write' writes into the class file, without
    writing it.

    Where no folder is set by 'setKeptFolder', or its class file holds
    no hand work, the text is that of 'getClassText'. Where a hand wrote
    that file whole (its heading names no generator), it is that file
    as it is. Otherwise it is the text of 'getClassText' with the hand
    work of that file put back, as its heading says:

    - Each name the heading keeps, as "save 'fromVersion', written by
      hand on ... and kept by hand": every function of that name, or
      the class variable or the class written inside of that name; for
      'Code.__class_resolve__', the member of the class 'Code' written
      inside. Each as the hand wrote it: where ClassGenerator writes
      that name now, or else after the member it followed, or under the
      banner it stood under. '__doc__' is the class docstring,
      'Code.__doc__' that of 'Code'.
    - Nothing at a name the heading says a hand took out, as "Taken
      out by hand on ...: '__virtual_left_out__'."; see 'readTakenOut'.
    - Each member at a name ClassGenerator writes nothing at, in the
      class or in a class written inside it that both have: it can only
      be the hand's, as a helper of a function kept, or a class variable
      the hand's work reads, and nothing stands in its way.
    - The class docstring, with whatever else the heading keeps: it
      tells of the hand's work.
    - Every name the file brings in at its top, as the file brings it
      in: what the hand's work uses. A name brought in for good there
      is bound to no 'WAIT'.
    - Each block of statements below the class that is the hand's, a
      line of it saying "by hand", as "#  ... completed here, by hand
      on ...", which ClassGenerator never writes there: after the block
      it followed, or, where ClassGenerator writes a statement doing the
      same, as making the same specialization of a list, in the place
      of that. A block stands between two empty lines and the next two.
    - The heading of the file, which says all this.

    What is kept stands line for line as the hand wrote it. Each place
    where ClassGenerator writes something now that the hand's work
    stands in the place of is a meeting; see 'getMeetings'.

    Raises
    ------

    ValueError
      The heading keeps a name the file does not hold, or another
      generator wrote the file.
    """
    self.__kept_meetings__ = ()
    found = self._readKept()
    if found is not None and found[2] == 'hand':
      self.__kept_meetings__ = (
          '- written whole by hand, and kept as it is in the place of what '
          'ClassGenerator writes',)
      return found[1]
    text = self.getClassText()
    taken = () if found is None else self.readTakenOut(found[1])
    if found is None or not (found[3] or taken):
      return text
    meetings = []  # type: List[str]
    names = (*found[3], *(
        '%s.-%s' % name.rpartition('.')[::2] if '.' in name else '-%s' % name
        for name in taken))
    text = self._keepByHand(text, found[1], names, found[0], meetings,
                            closed=self._findClosedNames(),
                            closedImports=self._findClosedImports())
    self.__kept_meetings__ = (*meetings,)
    return text

  def _findClosedNames(self) -> FrozenSet[str]:
    """
    Gives the names in Python of what the class has in Qt that is out of
    Qt's public API (his decision of 2026-12-08): each function
    RitualGenerator leaves out as Qt's private one, or as naming a class
    Qt keeps out of its public API; each data member FieldExpert leaves
    out for the same reasons, with the functions reading and writing it,
    as 'd', '_getD' and '_setD' of QFutureInterfaceBase; and each class
    written inside this one that is out of it. A kept file holding such
    a name holds it from before, not by hand, and it is not kept; see
    '_keepMembers'.
    """
    found = set()  # type: Set[str]
    marks = ('not a gap: Qt declares it private',
             'not a gap: it takes or gives')
    for shown, reason in self.getRitualGenerator().getNotWritten():
      if shown.startswith('the data member ') and (
          reason.startswith('not a gap:')):
        #  A data member out of Qt's public API, as FieldExpert says it:
        #  its 'Field' and the functions reading and writing it.
        memberName = shown.rpartition('::')[2].strip()
        if memberName.isidentifier():
          pythonName = '%s_' % memberName if keyword.iskeyword(
              memberName) else memberName
          found.update((
              pythonName, self._getAccessorName('get', pythonName),
              self._getAccessorName('set', pythonName)))
        continue
      if not reason.startswith(marks):
        continue
      symbol = re.search(r'\boperator\s*([^\w\s(]+)\s*\(', shown)
      if symbol is not None:
        #  An operator goes by the name of either side in Python, as a
        #  comparison turned round.
        found.update(BINARY_OPERATORS.get(symbol.group(1), ()))
        for table in (UNARY_OPERATORS, IN_PLACE_OPERATORS):
          if symbol.group(1) in table:
            found.add(table[symbol.group(1)])
        continue
      name = self._findDeclaredName(shown)
      if name:
        found.add(name)
    tree, className = self.getDependencyTree(), self.getClassName()
    depth = className.count('::') + 1
    for partName, name in tree.getClasses():
      if partName != self.getPartName() or not name.startswith(
          '%s::' % className) or name.count('::') != depth:
        continue
      if not tree.isPublicClass(name, partName):
        found.add(name.rpartition('::')[2])
    return frozenset(found)

  def _findClosedImports(self) -> FrozenSet[str]:
    """
    Gives the first names of every class and namespace out of Qt's
    public API that no public one shares, as 'QV4' and 'DomProperty': a
    kept file bringing one in brings in what no package has any more,
    and it is not brought in; see '_keepImports'.
    """
    tree = self.getDependencyTree()
    kept = tree.getKept('names out of the public API')
    if 'names' not in kept:
      public, other = set(), set()  # type: Set[str], Set[str]
      for partName, name in tree.getClasses():
        first = name.split('::')[0]
        if tree.isPublicClass(name, partName):
          public.add(first)
        else:
          other.add(first)
      for partName in {partName for partName, _ in tree.getClasses()}:
        for space in tree.getEnumSpaces(partName):
          public.add(space.split('::')[0])
      kept['names'] = frozenset(other - public)
    return kept['names']

  @classmethod
  def _keepByHand(
      cls,
      text: str,
      kept: str,
      names: Tuple[str, ...],
      path: str,
      meetings: List[str],
      closed: FrozenSet[str] = frozenset(),
      closedImports: FrozenSet[str] = frozenset(),
  ) -> str:
    """
    Gives the text ClassGenerator writes now with the hand work of the
    kept class file put back, as 'getWrittenText' tells, and notes each
    meeting in 'meetings'. 'closed' names what is out of Qt's public API
    (see '_findClosedNames'): nothing of those names is kept; nor is an
    import of a name of 'closedImports' (see '_findClosedImports').

    Raises
    ------

    ValueError
      The heading keeps a name the kept file does not hold.
    """
    className = re.search(r'^class (\w+)', text, re.M).group(1)
    own = cls._splitFile(text, className, '<ClassGenerator>')
    held = cls._splitFile(kept, className, path)
    held['closed'] = closed
    held['closedImports'] = closedImports | closed
    keptNames = [*names]
    if '__doc__' not in keptNames and ast.get_docstring(held['node']):
      keptNames.insert(0, '__doc__')
    met = []  # type: List[Tuple[str, Optional[List[str]]]]
    body = cls._keepMembers(
        own, held, own['node'], held['node'], own['end'], held['end'],
        keptNames, '', met)
    for name, anew in met:
      if anew == 'closed':
        meetings.append(
            "'%s': kept by hand, yet Qt keeps it out of its public API"
            % name)
      elif anew is None:
        meetings.append(
            "'%s': ClassGenerator writes it otherwise now" % name)
      elif not anew:
        meetings.append(
            "'%s': taken out by hand, and ClassGenerator writes it" % name)
      else:
        meetings.append(
            "'%s': kept as the hand wrote it, where ClassGenerator writes "
            "anew %s" % (name, ', '.join("'%s'" % one for one in anew[:4])))
    lines = held['lines'][:held['future']]
    lines.extend(cls._keepImports(own, held, meetings))
    lines.extend(own['lines'][own['topEnd']:own['start']])
    lines.extend(body)
    lines.extend(cls._keepBelow(own, held, meetings))
    return '\n'.join(lines)

  @classmethod
  def _splitFile(cls, text: str, className: str, path: str) -> Record:
    """
    Gives what a class file is made of, each line counted from 0:
    'lines', its lines; 'path', where it is; 'future', the line 'from
    __future__ import annotations'; 'topEnd', the line after the last
    one before the class that is not empty; 'start', the class statement
    of 'className'; 'node', what 'ast' made of the class; 'end', the
    line after the last of its body; 'below', each statement below it,
    as (node, first, end).
    """
    lines = text.split('\n')
    body = ast.parse(text, path).body
    found = [index for index, node in enumerate(body)
             if isinstance(node, ast.ClassDef) and node.name == className]
    if not found:
      infoSpec = """'%s' has no class '%s' at its top."""
      raise ValueError(' '.join((infoSpec % (path, className)).split()))
    node = body[found[0]]
    later = body[found[0] + 1:]
    spans = cls._findSpans(lines, later, '', len(lines))
    end = spans[0][0] if spans else len(lines)
    while end > node.lineno and (
        not lines[end - 1].strip() or lines[end - 1].startswith('#')):
      end -= 1
    start = min(
        [node.lineno, *(one.lineno for one in node.decorator_list)]) - 1
    future = lines.index('from __future__ import annotations')
    topEnd = start
    while topEnd > future and not lines[topEnd - 1].strip():
      topEnd -= 1
    below = [(one, first, last) for one, (first, last) in zip(later, spans)]
    return dict(
        lines=lines, path=path, future=future, topEnd=topEnd, start=start,
        node=node, end=end, below=below)

  @staticmethod
  def _isMarker(line: str, indent: str) -> bool:
    """Says whether a comment line at an indent heads what follows, as
    a banner or the label '#  Public Variables', and goes with no
    member."""
    said = line[len(indent):]
    return said.startswith('# #') or bool(re.match(
        r'#  (\S.*  # #|(Class|Fallback|Private|Public|Virtual) '
        r'Variables$)', said))

  @classmethod
  def _findSpans(
      cls,
      lines: List[str],
      nodes: List[Any],
      indent: str,
      stop: int,
  ) -> List[Tuple[int, int]]:
    """
    Gives where each of a run of statements at one indent stands in the
    lines of a file, as (first, end), counted from 0, end not included:
    from the comment lines right above it at its indent, save a banner
    or a label, and its decorators, to its last line before the next.
    The last ends at 'stop' at the latest.
    """
    starts = []  # type: List[int]
    for node in nodes:
      first = node.lineno
      for one in getattr(node, 'decorator_list', ()):
        first = min(first, one.lineno)
      starts.append(first - 1)
    spans = []  # type: List[Tuple[int, int]]
    comment = '%s#' % indent
    for index, start in enumerate(starts):
      end = starts[index + 1] if index + 1 < len(starts) else stop
      while end > start + 1 and (
          not lines[end - 1].strip() or lines[end - 1].startswith(comment)):
        end -= 1
      first = start
      while first > 0 and lines[first - 1].startswith(comment) and (
          not cls._isMarker(lines[first - 1], indent)):
        first -= 1
      if spans:
        first = max(first, spans[-1][1])
      spans.append((first, end))
    return spans

  @staticmethod
  def _nameOf(node: Any, index: int) -> Optional[str]:
    """Gives the name a statement of a class body stands at: that of a
    function, a class or a class variable, '__doc__' for the docstring;
    None for any other."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                         ast.ClassDef)):
      return node.name
    if isinstance(node, ast.Assign) and len(node.targets) == 1 and (
        isinstance(node.targets[0], ast.Name)):
      return node.targets[0].id
    if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
      return node.target.id
    said = getattr(node, 'value', None)
    if not index and isinstance(node, ast.Expr) and isinstance(
        getattr(said, 'value', getattr(said, 's', None)), str):
      return '__doc__'
    return None

  @classmethod
  def _findMembers(
      cls,
      lines: List[str],
      node: Any,
      end: int,
      indent: str,
  ) -> List[List[Any]]:
    """
    Gives a class, from its class statement to 'end', the line after its
    body, as segments in order: each member, ['member', name, lines,
    first], a statement of the body with the comment right above it, at
    the name '_nameOf' gives; and what stands between members, the class
    statement and the banners, ['between', None, lines, first]. 'indent'
    is that of the class statement; first counts from 0.
    """
    inner = '%s  ' % indent
    spans = cls._findSpans(lines, node.body, inner, end)
    at = min([node.lineno, *(one.lineno for one in node.decorator_list)]) - 1
    segments = []  # type: List[List[Any]]
    for index, (one, (first, last)) in enumerate(zip(node.body, spans)):
      if first > at:
        segments.append(['between', None, lines[at:first], at])
      segments.append(
          ['member', cls._nameOf(one, index), lines[first:last], first])
      at = last
    if end > at:
      segments.append(['between', None, lines[at:end], at])
    return segments

  @staticmethod
  def _isStub(lines: List[str]) -> bool:
    """Says whether the lines of a function are those ClassGenerator
    writes at a name that has no cute function: it raises
    'NotImplementedError', and does nothing else."""
    text = '\n'.join(lines)
    return 'raise NotImplementedError(' in text and bool(re.search(
        r'def \w+\(\*__, \*\*_\) -> Never:', text))

  @classmethod
  def _keepMembers(
      cls,
      own: Record,
      held: Record,
      ownNode: Any,
      keptNode: Any,
      ownEnd: int,
      keptEnd: int,
      names: List[str],
      where: str,
      meetings: List[Tuple[str, Optional[List[str]]]],
  ) -> List[str]:
    """
    Gives the lines of a class of the text ClassGenerator writes now,
    from its class statement to 'ownEnd', with the members of 'names'
    put back as the kept file has the class, to 'keptEnd', and each
    member there at a name it writes nothing at. A name with a dot, as
    'Code.__doc__', is that of a member of the class 'Code' written
    inside; one with a '-' before its last part, as '-__doc__', that of
    a member a hand took out. 'where' is how the class is named before
    a name: '' for the class of the file, 'Code.' for one inside it.
    Each meeting goes into 'meetings' with what ClassGenerator writes
    anew: None for a member it writes otherwise now, as ('Code.tag',
    None); nothing for one taken out that it writes, as ('x', []);
    for a docstring, the names it writes anew in its class, as
    ('__doc__', ['connect']), and only where there are any; 'closed'
    for a member kept by hand at a name Qt keeps out of its public API,
    as ('themeChildren', 'closed').
    """
    indent = ' ' * ownNode.col_offset
    result = cls._findMembers(own['lines'], ownNode, ownEnd, indent)
    kept = cls._findMembers(held['lines'], keptNode, keptEnd, indent)
    inner = collections.OrderedDict()  # type: Dict[str, List[str]]
    whole = []  # type: List[str]
    taken = []  # type: List[str]
    for name in names:
      first, _, rest = name.partition('.')
      if rest:
        inner.setdefault(first, []).append(rest)
      elif first.startswith('-'):
        taken.append(first[1:])
      elif first not in whole:
        whole.append(first)
    #  What a hand took out: nothing is written at its name.
    for name in taken:
      if any(one[1] == name for one in kept):
        infoSpec = """The heading of '%s' says a hand took '%s%s' out, and
        the file has it."""
        info = infoSpec % (held['path'], where, name)
        raise ValueError(' '.join(info.split()))
      at = [index for index, one in enumerate(result) if one[1] == name]
      for index in reversed(at):
        del result[index]
        if result[index - 1][0] == 'between' and not any(
            line.strip() for line in result[index - 1][2]):
          del result[index - 1]
      if at:
        meetings.append(('%s%s' % (where, name), []))
    #  A member at a name ClassGenerator writes nothing at can only be the
    #  hand's: it is kept too. A class written inside that both have may
    #  hold such members.
    written = {one[1] for one in result if one[0] == 'member'}
    classes = {one.name for one in keptNode.body
               if isinstance(one, ast.ClassDef)}
    #  In the order of the kept file, so that each finds the one it
    #  followed there in its place.
    order = []  # type: List[str]
    for kind, name, _, _ in kept:
      if kind == 'member' and name is not None and name not in order and (
          name in whole or name in inner or name not in written or (
              name in classes)):
        if name not in whole and name not in inner and (
            '%s%s' % (where, name) in held.get('closed', ())):
          #  Out of Qt's public API: the kept file holds it from before,
          #  not by hand.
          continue
        if name in whole and name != '__init__' and (
            '%s%s' % (where, name) in held.get('closed', ())):
          #  Kept by hand, yet out of Qt's public API: kept, and told, for
          #  a hand to decide. '__init__' is passed by, since one private
          #  constructor closes the name while the others stay public.
          meetings.append(('%s%s' % (where, name), 'closed'))
        order.append(name)
    for name in (*whole, *inner):
      if name not in order:
        infoSpec = """The heading of '%s' keeps '%s%s' by hand, and the
        file has nothing of that name there."""
        info = infoSpec % (held['path'], where, name)
        raise ValueError(' '.join(info.split()))
    #  What ClassGenerator writes anew in the class, a name more or a
    #  function more at a name, which a docstring kept may not tell of.
    counts = collections.Counter()  # type: Dict[str, int]
    for side, segments in ((1, result), (-1, kept)):
      for kind, name, _, _ in segments:
        if kind == 'member' and name not in (None, '__doc__') and (
            name not in whole and name not in inner):
          counts[name] += side
    anew = [name for name, count in counts.items() if count > 0]
    for name in order:
      if name not in whole and name in written and cls._keepInner(
          own, held, result, kept, name, inner.get(name, []), where,
          meetings):
        continue
      if name not in whole and name not in inner and name in written:
        #  A class written inside that ClassGenerator writes otherwise:
        #  its own.
        continue
      if not cls._keepMember(result, kept, name, where):
        continue
      #  A docstring meets what ClassGenerator writes where it writes
      #  anew what the hand's does not tell of.
      if name != '__doc__':
        meetings.append(('%s%s' % (where, name), None))
      elif anew:
        meetings.append(('%s%s' % (where, name), anew))
    return [line for segment in result for line in segment[2]]

  @classmethod
  def _keepInner(
      cls,
      own: Record,
      held: Record,
      result: List[List[Any]],
      kept: List[List[Any]],
      name: str,
      names: List[str],
      where: str,
      meetings: List[Tuple[str, Optional[List[str]]]],
  ) -> bool:
    """Puts the members of 'names' of a class written inside, of the
    name 'name', back in the one ClassGenerator writes now; see
    '_keepMembers'. Says False, and does nothing, where ClassGenerator
    writes no such class now, or the kept file has none: the kept one
    then stands whole."""
    ownAt = [at for at, one in enumerate(result) if one[1] == name]
    keptAt = [at for at, one in enumerate(kept) if one[1] == name]
    if len(ownAt) != 1 or len(keptAt) != 1:
      return False
    mine, theirs = result[ownAt[0]], kept[keptAt[0]]
    ownNode = cls._findNode(own['node'], name, mine[3], mine[3] + len(
        mine[2]))
    keptNode = cls._findNode(held['node'], name, theirs[3], theirs[3] + len(
        theirs[2]))
    if ownNode is None or keptNode is None:
      return False
    ownStart = min(
        [ownNode.lineno, *(one.lineno for one in ownNode.decorator_list)])
    lines = cls._keepMembers(
        own, held, ownNode, keptNode, mine[3] + len(mine[2]),
        theirs[3] + len(theirs[2]), names, '%s%s.' % (where, name),
        meetings)
    mine[2] = [*mine[2][:ownStart - 1 - mine[3]], *lines]
    return True

  @staticmethod
  def _findNode(node: Any, name: str, first: int, end: int) -> Any:
    """Gives the class of a name written right inside a class whose
    statement stands between two lines, counted from 0; None if
    there is none."""
    for one in ast.walk(node):
      if isinstance(one, ast.ClassDef) and one.name == name and (
          first < one.lineno <= end):
        return one
    return None

  @classmethod
  def _keepMember(
      cls,
      result: List[List[Any]],
      kept: List[List[Any]],
      name: str,
      where: str,
  ) -> bool:
    """
    Puts the kept member of a name, every statement at it, into 'result',
    the segments of the class ClassGenerator writes now: in the place of
    what it writes at that name, or after the member it followed in the
    kept file, or as the first under the banner it stood under there.

    Returns
    -------

    bool
      Whether this is a meeting: ClassGenerator writes something at the
      name that the kept member does not hold as it is, save the stub of
      a name that has no cute function.
    """
    keptAt = [at for at, one in enumerate(kept)
              if one[0] == 'member' and one[1] == name]
    lines = list(kept[keptAt[0]][2])
    for before, after in zip(keptAt, keptAt[1:]):
      gap = [line for one in kept[before + 1:after] for line in one[2]]
      if any(line.strip() for line in gap):
        gap = ['']
      lines.extend((*gap, *kept[after][2]))
    ownAt = [at for at, one in enumerate(result)
             if one[0] == 'member' and one[1] == name]
    if ownAt:
      written = [result[at][2] for at in ownAt]
      keptText = '\n'.join(lines)
      met = not all(cls._isStub(one) for one in written) and not all(
          '\n'.join(one) in keptText for one in written)
      for at in reversed(ownAt[1:]):
        del result[at]
        if result[at - 1][0] == 'between' and not any(
            line.strip() for line in result[at - 1][2]):
          del result[at - 1]
      result[ownAt[0]][2] = lines
      return met
    #  ClassGenerator writes nothing at the name: after the member that
    #  stood before it in the kept file, the nearest that stands here.
    for at in range(keptAt[0] - 1, -1, -1):
      before = kept[at][1]
      if kept[at][0] != 'member' or before is None:
        continue
      placed = [index for index, one in enumerate(result)
                if one[0] == 'member' and one[1] == before]
      if placed:
        result[placed[-1] + 1:placed[-1] + 1] = [
            ['between', None, [''], None], ['member', name, lines, None]]
        return False
    #  Else as the first under the banner it stood under.
    banners = [line for one in kept[:keptAt[0]] if one[0] == 'between'
               for line in one[2] if re.match(r'\s*#  \S.*  # #', line)]
    for one in result:
      if one[0] == 'between' and banners and banners[-1] in one[2]:
        at = one[2].index(banners[-1]) + 2
        one[2][at:at] = ['', *lines]
        return False
    infoSpec = """There is no place in the class for '%s%s', which a hand
    keeps."""
    raise ValueError(' '.join((infoSpec % (where, name)).split()))

  @staticmethod
  def _bindingsOf(node: Any) -> List[str]:
    """Gives the names a statement at the top of a file binds."""
    if isinstance(node, ast.Import):
      return [alias.asname or alias.name.split('.')[0]
              for alias in node.names]
    if isinstance(node, ast.ImportFrom):
      return [alias.asname or alias.name for alias in node.names]
    if isinstance(node, ast.Assign):
      return [one.id for one in node.targets if isinstance(one, ast.Name)]
    return []

  @classmethod
  def _readTop(cls, found: Record) -> Record:
    """
    Gives the statements at the top of a class file, between 'from
    __future__ import annotations' and the class, by block: 'top', the
    file's own, 'checking', those under 'if TYPE_CHECKING:', and 'else',
    those under its 'else:'; each as (node, first, end, names bound),
    counted from 0. Also the line of 'if TYPE_CHECKING:', 'checking',
    and of 'else:', 'else', None where there is none.
    """
    lines = found['lines']
    tree = ast.parse('\n'.join(lines[:found['topEnd']]))
    body = [node for node in tree.body if node.lineno - 1 > found['future']]
    top = dict(top=[], checking=[])  # type: Record
    top['else'] = []
    marks = dict(checkingAt=None, elseAt=None)  # type: Record
    for node, (first, end) in zip(body, cls._findSpans(
        lines, body, '', found['topEnd'])):
      if isinstance(node, ast.If) and getattr(
          node.test, 'id', None) == 'TYPE_CHECKING':
        marks['checkingAt'] = node.lineno - 1
        stop = end
        if node.orelse:
          stop = [at for at in range(node.body[-1].lineno, end)
                  if lines[at] == 'else:'][0]
          marks['elseAt'] = stop
          for one, (head, tail) in zip(node.orelse, cls._findSpans(
              lines, node.orelse, '  ', end)):
            top['else'].append((one, head, tail, cls._bindingsOf(one)))
        for one, (head, tail) in zip(node.body, cls._findSpans(
            lines, node.body, '  ', stop)):
          top['checking'].append((one, head, tail, cls._bindingsOf(one)))
        continue
      top['top'].append((node, first, end, cls._bindingsOf(node)))
    top.update(marks)
    return top

  @classmethod
  def _keepImports(
      cls,
      own: Record,
      held: Record,
      meetings: List[str],
  ) -> List[str]:
    """
    Gives the lines of the top of the text ClassGenerator writes now,
    from 'from __future__ import annotations' to the last before the
    class, with every name the kept file brings in there that it does
    not, brought in as the kept file brings it in: joined to the line
    bringing in from the same place where it fits, or on a line of its
    own after what stood before it in the kept file. A name the kept
    file binds for good is not bound to a 'WAIT' too: a meeting.
    """
    lines, keptLines = own['lines'], held['lines']
    mine, theirs = cls._readTop(own), cls._readTop(held)
    names = dict(top=set(), checking=set())  # type: Dict[str, Set[str]]
    names['else'] = set()
    for block in names:
      for one in mine[block]:
        names[block].update(one[3])
    running = names['top'] | names['else']
    #  The lines put after a line of the text, by its number, and those
    #  put in its place; None takes it out.
    after = collections.defaultdict(list)  # type: Dict[int, List[str]]
    instead = dict()  # type: Dict[int, Optional[str]]
    for block in ('top', 'checking', 'else'):
      at = None  # type: Optional[int]
      for node, first, end, bound in theirs[block]:
        text = keptLines[first:end]
        if block == 'top':
          missing = [name for name in bound if name not in names['top']]
        elif block == 'else':
          missing = [name for name in bound if name not in running]
        else:
          missing = [name for name in bound if name not in running and (
              name not in names['checking'])]
        #  A name out of Qt's public API, which the package no longer
        #  holds, is not brought in again.
        closed = held.get('closedImports', ())
        missing = [name for name in missing if name not in closed
                   and not name.endswith('Private')]
        if bound and not missing and all(
            name in closed or name.endswith('Private') for name in bound):
          continue
        if not bound and text not in [
            lines[one[1]:one[2]] for one in mine[block]]:
          missing = ['']
        for name in missing if block == 'top' else ():
          for one in mine['else']:
            if name in one[3]:
              instead.update(
                  (line, None) for line in range(one[0].lineno - 1, one[2]))
              meetings.append(
                  "'%s' (brought in by hand at the top, where "
                  "ClassGenerator has it wait)" % name)
        if not missing:
          found = [one[2] - 1 for one in mine[block]
                   if set(bound) & set(one[3]) or text == lines[
                       one[1]:one[2]]]
          at = found[-1] if found else at
          continue
        #  A comment above it that the text has already stays once.
        while len(text) > 1 and text[0].lstrip().startswith('#') and (
            text[0] in lines[own['future']:own['topEnd']]):
          text = text[1:]
        place = at
        if isinstance(node, ast.ImportFrom):
          text, beside = cls._joinImport(
              node, missing, mine[block], lines, instead)
          if not text:
            continue
          place = beside if beside is not None else place
        if place is None:
          place = cls._findBlockStart(mine, block, lines, after)
        after[place].extend(text)
    result = []  # type: List[str]
    for number in range(own['future'], own['topEnd']):
      if instead.get(number, lines[number]) is not None:
        result.append(instead.get(number, lines[number]))
      result.extend(after.get(number, ()))
    #  An 'else:' all of whose 'WAIT' went has nothing to do.
    if 'else:' in result:
      at = result.index('else:')
      under = at + 1
      while under < len(result) and (
          result[under].startswith('  ') or not result[under].strip()):
        under += 1
      while under > at + 1 and not result[under - 1].strip():
        under -= 1
      if not any(not line.strip().startswith('#')
                 for line in result[at + 1:under] if line.strip()):
        del result[at:under]
    return result

  @staticmethod
  def _joinImport(
      node: Any,
      missing: List[str],
      statements: List[Tuple[Any, int, int, List[str]]],
      lines: List[str],
      instead: Dict[int, Optional[str]],
  ) -> Tuple[List[str], Optional[int]]:
    """
    Gives the lines bringing in the names of 'missing' as the kept
    statement 'node' does, and the line of the text ClassGenerator
    writes they go after: the last bringing in from the same place, or
    None. No lines where they are joined to that line, which 'instead'
    then holds, as long as it fits in 77 letters; names that stood in
    order there are put in order.
    """
    aliases = [alias for alias in node.names
               if (alias.asname or alias.name) in missing]
    shown = [alias.name if alias.asname is None else '%s as %s' % (
        alias.name, alias.asname) for alias in aliases]
    module = '%s%s' % ('.' * node.level, node.module or '')
    indent = ' ' * node.col_offset
    same = [one for one in statements
            if isinstance(one[0], ast.ImportFrom) and one[2] - one[1] == 1
            and (one[0].module, one[0].level) == (node.module, node.level)]
    number = None  # type: Optional[int]
    if same:
      number = same[-1][2] - 1
      line = instead.get(number) or lines[number]
      if '(' not in line and '#' not in line:
        have = [one.strip() for one in line.split(' import ', 1)[1].split(
            ',')]
        joined = [*have, *shown]
        if have == sorted(have):
          joined = sorted(joined)
        line = '%sfrom %s import %s' % (indent, module, ', '.join(joined))
        if len(line) <= 77:
          instead[number] = line
          return [], number
    line = '%sfrom %s import %s' % (indent, module, ', '.join(shown))
    if len(line) <= 77:
      return [line], number
    wrapped = ['%sfrom %s import (' % (indent, module)]
    wrapped.extend('%s    %s,' % (indent, one) for one in shown)
    wrapped.append('%s)' % indent)
    return wrapped, number

  @staticmethod
  def _findBlockStart(
      mine: Record,
      block: str,
      lines: List[str],
      after: Dict[int, List[str]],
  ) -> int:
    """
    Gives the line after which the first statement of a block goes in
    the text ClassGenerator writes now: before the first statement of
    the file's own, under 'if TYPE_CHECKING:' or 'else:' for those
    there. A block the text lacks is begun, after the one before it.
    """
    if block == 'top':
      return mine['top'][0][1] - 1
    if block == 'checking' and mine['checkingAt'] is not None:
      return mine['checkingAt']
    if block == 'else' and mine['elseAt'] is not None:
      return mine['elseAt']
    if block == 'checking':
      at = mine['top'][-1][2] - 1
      after[at].extend(
          ('', 'if TYPE_CHECKING:  # pragma: no cover, no mutate'))
      mine['checkingAt'] = at
      return at
    if mine['checkingAt'] is None:
      at = mine['top'][-1][2] - 1
      after[at].extend(
          ('', 'if TYPE_CHECKING:  # pragma: no cover, no mutate',
           '  pass'))
    else:
      at = max([mine['checkingAt'], *(one[2] - 1 for one in mine[
          'checking'])])
    after[at].append('else:')
    mine['elseAt'] = at
    return at

  @classmethod
  def _keepBelow(
      cls,
      own: Record,
      held: Record,
      meetings: List[str],
  ) -> List[str]:
    """
    Gives the lines below the class of the text ClassGenerator writes
    now, with each block of statements of the kept file there that is
    the hand's put back: in the place of the statements ClassGenerator
    writes doing the same, as making the same specialization of a list,
    or after the block it followed in the kept file, two empty lines
    above. A block is what stands between two empty lines and the next
    two, as ClassGenerator writes each statement; it is the hand's where
    a line of it says "by hand", which ClassGenerator never writes there.
    See '_doesOf'.
    """
    mine, theirs = cls._findBlocks(own), cls._findBlocks(held)
    changed = False
    at = -1
    for does, text in theirs:
      same = [index for index, one in enumerate(mine)
              if set(one[0]) & set(does)]
      said = ' '.join(line.strip().lstrip('#') for line in text)
      if 'by hand' not in ' '.join(said.lower().split()):
        #  ClassGenerator's own, as it wrote it then: what it writes now
        #  stands.
        at = same[0] if same else at
        continue
      changed = True
      if not same:
        mine.insert(at + 1, [does, text])
        at += 1
        continue
      if [line for index in same for line in mine[index][1]] != text:
        shown = [line for line in text if not line.startswith('#')]
        meetings.append(
            "below the class, '%s': ClassGenerator writes it otherwise "
            "now" % shown[0].strip()[:50])
      mine[same[0]] = [does, text]
      for index in reversed(same[1:]):
        del mine[index]
      at = same[0]
    if not changed:
      return own['lines'][own['end']:]
    result = []  # type: List[str]
    for _, text in mine:
      result.extend(('', '', *text))
    return [*result, '']

  @classmethod
  def _findBlocks(cls, found: Record) -> List[List[Any]]:
    """Gives the statements below the class of a file as blocks, each
    what stands between two empty lines and the next two: [what each
    statement does, as '_doesOf' says, and the lines]."""
    lines = found['lines']
    blocks = []  # type: List[List[Any]]
    last = found['end']
    for node, first, end in found['below']:
      gap = sum(1 for line in lines[last:first] if not line.strip())
      if blocks and gap < 2:
        blocks[-1][0].append(cls._doesOf(node))
        blocks[-1][1].extend(lines[last:end])
      else:
        blocks.append([[cls._doesOf(node)], lines[first:end]])
      last = end
    return blocks

  @staticmethod
  def _doesOf(node: Any) -> str:
    """Gives what a statement below a class does, by which two are the
    same: a call by what it calls and the arguments it gives by place,
    as the classes of a specialization, an import by what it binds, any
    other by its text as 'ast' reads it."""
    value = getattr(node, 'value', None)
    if isinstance(node, (ast.Expr, ast.Assign)) and isinstance(
        value, ast.Call):
      return 'call %s %s' % (ast.dump(value.func), ' '.join(
          ast.dump(one) for one in value.args))
    if isinstance(node, (ast.Import, ast.ImportFrom)):
      return 'import %s' % ' '.join(
          alias.asname or alias.name for alias in node.names)
    return ast.dump(node)
