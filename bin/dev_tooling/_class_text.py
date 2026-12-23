"""ClassText is the text of the Python file of one cute class."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import collections
import os
import re
import textwrap
import threading
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from . import FunctionPlan, HeaderReader
from .class_tables import (
    LIST_ROLES, MAP_ROLES, NUMBER_SIDES, SECTION_NAMES, WATCHED_NAME)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  Record = Dict[str, Any]


#  How many letters a line may have right now, kept for each thread: 77,
#  and two less for each class the one being written stands inside.
_LOCAL = threading.local()


def _width() -> int:
  """Gives how many letters a line may have right now."""
  return getattr(_LOCAL, 'width', 77)


class ClassText:
  """
  The text of the Python file of one cute class: the heading, the names
  the file brings in, the class with its docstring, the names it binds
  and its sections, and the lists of the class at its end, each line
  at most 77 letters. What goes into it, the functions of the class and
  what is left out and why, is decided by the 'ClassGenerator' of the
  class, the viewer. How it is written down is decided here.

    classText = ClassText()
    classText.setViewer(classGenerator)
    classText.getParts()        # the lines of each part of the file
    classText.getText()         # the whole text of the file
    classText.getNestedLines()  # a class Qt writes inside another

  A class Qt writes inside another has no file of its own, and
  'getParts' and 'getText' refuse it: the text of the class around it
  holds it, through 'getNestedLines', with lines two letters shorter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _wrapWords(words: str, indent: str, width: int = 0) -> List[str]:
    """Gives words as lines of at most 'width' letters, each indented:
    as many as a line may have right now when none is given."""
    return textwrap.wrap(
        ' '.join(words.split()), width or _width(), initial_indent=indent,
        subsequent_indent=indent, break_long_words=False,
        break_on_hyphens=False,
    ) or [indent.rstrip()]

  @staticmethod
  def _wrapCpp(shown: str, first: str, later: str) -> List[str]:
    """
    Gives a function as C++ writes it as lines of at most 77 letters.

    C++ writes a name with what it takes right behind it, as
    'QWidget::setParent(QWidget', which can be longer than a line. Such
    a word is broken behind a '(' or a '::'.

    Parameters
    ----------

    shown : str
      The function as C++ writes it.

    first : str
      What the first line starts with.

    later : str
      What every other line starts with.
    """
    lines, line = [], first
    for word in shown.split():
      pieces = [word]
      while len(later) + len(pieces[-1]) > _width():
        long = pieces.pop()
        room = _width() - len(later)
        cut = max(long.rfind('(', 0, room), long.rfind('::', 0, room - 1))
        if cut <= 0:
          pieces.append(long)
          break
        cut += 1 if long[cut] == '(' else 2
        pieces.extend((long[:cut], long[cut:]))
      for index, piece in enumerate(pieces):
        glue = '' if index or line in (first, later) else ' '
        if len(line) + len(glue) + len(piece) > _width():
          if line.strip() and line not in (first, later):
            lines.append(line)
            line, glue = later, ''
        line = '%s%s%s' % (line, glue, piece)
    lines.append(line)
    return lines

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The words of '__virtual_functions__' for memory and for a number
  #  Qt takes back, as 'FunctionPlan.findHandedWords' gives them, each
  #  with what a type expert of RitualGenerator may say the thing Qt
  #  hands is, which it has to be; see '_findTakenShapes'.
  __memory_words__ = {
      'memory': ('address', 'memory'), 'chars': ('chars',),
      'bytes': ('chars', 'address'), 'buffer': ('address',),
      'length': ('number',), 'number given back': ('number given back',),
  }
  #  What the function a class of a program writes is handed for such a
  #  word, as its abstract declaration annotates it.
  __handed_annotations__ = {
      'memory': 'Optional[int]', 'chars': 'Optional[str]',
      'bytes': 'bytes', 'buffer': 'Optional[memoryview]',
  }
  #  How what a ritual is handed for a cute object, a list or a map
  #  begins, as 'FunctionPlan' plans it: such a thing Python may change
  #  after the call. See '_readsAtCreation'.
  __read_object_words__ = (
      '._valueOf(', '._addressOf(', '._lentAddressOf(', '._sharedOf(')

  #  Private Variables
  __class_generator__ = None  # type: Any
  #  What '_findTakenShapes' found, by the key of the function, and what
  #  '_findWrittenApart' found, by the name of the function.
  __taken_shapes__ = None  # type: Optional[Dict[str, Any]]
  __written_apart__ = None  # type: Optional[Dict[str, List[str]]]
  #  For each cute class built on the class that '_findWrittenApart' has
  #  looked at, the keys of the signatures at each name of its functions;
  #  None for one whose cute class cannot be written.
  __built_on__ = None  # type: Optional[Dict[Tuple[str, str], Any]]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getViewer(self) -> Any:
    """
    Gives the 'ClassGenerator' of the cute class the text is of.

    Provided by you, through 'setViewer'.

    Raises
    ------

    MissingVariable
      'setViewer' has not been called.
    """
    if self.__class_generator__ is None:
      raise MissingVariable(self, '__class_generator__', object)
    return self.__class_generator__

  def _getHeading(self) -> List[str]:
    """Says who wrote the file, from what, and that it is written
    anew."""
    viewer = self.getViewer()
    tree, className = viewer.getDependencyTree(), viewer.getClassName()
    headerPath = tree.getHeaderPath(className, viewer.getPartName())
    relative = os.path.relpath(headerPath, HeaderReader.getQtHeaderFolder())
    infoSpec = """Written by dev_tooling.ClassGenerator from the records
    of %s, Qt %s. Changes made here are lost."""
    info = infoSpec % (relative, HeaderReader.getQtVersion())
    lines = self._wrapWords(info, '#  ')
    headerReader = tree.getHeaderReader(className, viewer.getPartName())
    if headerReader.hasPrivate():
      if headerPath.startswith(headerReader.getPrivateFolder()):
        infoSpec = """Qt means %s to be private: it declares the
        class in a header it calls private. cutienator does not care.
        Qt hands objects of the class out all the same, and a class we
        are handed is a class we have."""
        lines.append('#')
        lines.extend(self._wrapWords(infoSpec % className, '#  '))
    return lines

  def _writeImports(self) -> List[str]:
    """Gives the lines at the top of the file that bring in names."""
    viewer = self.getViewer()
    needed = viewer._getNeeds()
    className = viewer.getClassName()
    top = needed['top']
    lines = ['from __future__ import annotations', '']
    if 'ctypes' in top:
      lines.append('import ctypes')
    if 'builtins' in top:
      lines.append('import builtins')
    if 'os' in top:
      lines.append('import os')
    lines.extend(('from typing import TYPE_CHECKING', ''))
    worktoy = []
    if 'THIS' in top:
      worktoy.append('from worktoy.core.sentinels import THIS')
    if 'overload' in top:
      worktoy.append('from worktoy.dispatch import overload')
    if 'desc' in top:
      worktoy.append('from worktoy import desc')
    if 'Field' in top:
      worktoy.append('from worktoy.desc import Field')
    if 'Kee' in top:
      worktoy.append('from worktoy.keenum import Kee')
    if 'TypeException' in top:
      worktoy.append('from worktoy.waitaminute import TypeException')
    if worktoy:
      lines.extend((*worktoy, ''))
    cute = [name for name in (
        'CuteMixin', 'CuteFlags', 'CuteNum', 'MetaCute', 'WAIT',
    ) if name in top]
    if self._hasAbstract():
      #  What an abstract method of the class is declared with; see
      #  '_writeFunction'.
      cute.insert(0, 'AbstractCute')
    ours = []
    #  The dots that lead from the file up to the package 'cutienator':
    #  two from the folder of a part, and one more for each folder of a
    #  namespace the file lies in; see 'ClassGenerator.getSpaceFolders'.
    up = self._getUp()
    #  As many names on a line as fit, and the import written again for
    #  the rest, as '_writeAsking' writes those of a part.
    opening, line = 'from %scute import ' % up, ''
    for name in cute:
      longer = '%s, %s' % (line, name) if line else '%s%s' % (opening, name)
      if line and len(longer) > _width():
        ours.append(line)
        longer = '%s%s' % (opening, name)
      line = longer
    if line:
      ours.append(line)
    if 'Rituals' in top:
      ours.append('from %soccult import Rituals' % up)
    classes = [n for n in needed['classes'] if n != className]
    #  The namespace 'Qt', the classes this one is built on, and each
    #  class that holds an enum or a class this file names, are asked of
    #  the package of their part, the cute way. The package brings in
    #  the one file each of them is in, and no other.
    #  Each by what its file is reached through: a class Qt writes inside
    #  a namespace by that namespace, one inside a class by that class.
    asking = {viewer.getImportName(n) for n in classes}
    asked = {partName for partName, _ in asking}
    asked.add('QtCore')
    #  The namespaces whose enums the file names, as 'QtCore:Qt' or
    #  'QtNetwork:QSsl': each is asked of the package of the part its
    #  enums lie in, before the classes of that part.
    spaces = {(*noted.split(':'),) for noted in needed['namespace']}
    asked.update(partName for partName, _ in spaces)
    for partName in viewer.getImportOrder(asked):
      names = sorted({n for p, n in asking if p == partName})
      if partName == 'QtCore':
        #  'QList' and 'QStringList' are classes of QtCore the tree
        #  knows nothing of: cutienator writes them by hand.
        names = sorted({*names, *needed['lists']})
      first = sorted({n for p, n in spaces if p == partName})
      names = [*first, *(n for n in names if n not in first)]
      ours.extend(self._writeAsking(partName, names, ''))
    lines.extend(ours)
    typing = sorted({*needed['typing'], *self._findHandedTyping()})
    #  What this class waits for. A class written inside it binds its
    #  own 'WAIT' lines, in its body.
    #  A class the file brings in, as one a class written inside this
    #  one is built on, is there already, and waits for nothing: bound
    #  to its 'WAIT' it would no longer be the class a class can be
    #  built on.
    late = sorted(
        n for n in viewer.__needed_names__['late'] if n not in classes)
    #  What the annotations name and the file does not bring in.
    hinted = {*late, *needed['hinted']}
    hinted = sorted(hinted - {className, *classes})
    if typing or hinted:
      lines.append('')
      lines.append('if TYPE_CHECKING:  # pragma: no cover, no mutate')
    if typing:
      lines.append('  from typing import %s' % ', '.join(typing))
    if typing and hinted:
      lines.append('')
    #  A type checker is shown each class the cute way, from the
    #  package of its part. Python never runs these lines, so they
    #  bring nothing in.
    #  A class written inside this one waits for the class around it by
    #  its name in this file, as 'ExecutableAllocator' in
    #  'QV4::ExecutableAllocator': that one is made right here.
    here = {one.getLocalName() for one in viewer.getAllGenerators()}
    here.update(one.getPythonName() for one in viewer.getAllGenerators())
    hinted = {n for n in hinted if n not in here or viewer._isCute(n)}
    showing = {viewer.getImportName(n) for n in hinted} - asking
    shown = {partName for partName, _ in showing}
    for partName in viewer.getImportOrder(shown):
      names = sorted({n for p, n in showing if p == partName})
      lines.extend(self._writeAsking(partName, names, '  '))
    if late:
      lines.append('else:')
      infoSpec = """The cute classes this file names and is not built on.
      Each is brought in by the program that uses it, and a signature
      naming it waits until then; see 'WAIT'."""
      lines.extend(self._wrapWords(infoSpec, '  #  '))
      for lateName in late:
        lines.append("  %s = WAIT['%s']" % (
            lateName, viewer.getWaitKey(lateName)))
    if 'NoneType' in top:
      lines.append('')
      infoSpec = """The class of None, for a signature that takes None in
      the place of an object or of text."""
      lines.extend(self._wrapWords(infoSpec, '#  '))
      lines.append('NoneType = type(None)')
    return lines

  def _writeAsking(
      self,
      partName: str,
      names: List[str],
      indent: str,
  ) -> List[str]:
    """
    Gives the lines that ask the package of one part of Qt for names of
    it, the cute way: 'from ..QtGui import QFont, QIcon', or
    'from . import QEvent' in a file of that same part. As many names
    stand on a line as fit, and the import is written again for the
    rest. No name gives no line.

    A file in the package of a namespace lies one folder deeper for
    each namespace, and writes one dot more for each: 'from ...QtGui
    import QFont' and 'from .. import QEvent' in
    'cutienator/QtQmlCompiler/QQmlSA/_binding.py'. The namespace that
    has the name of its part is the package of that part, and is asked
    of the package 'cutienator' itself, on a line of its own: 'from ..
    import Qt3DCore' (his rule of 2026-12-13; see
    'CuteName.getSpaceFolders').

    Asking the package is as cheap as asking the file: the package
    brings in the one file a class is in, the first time the class is
    asked for.
    """
    viewer, up = self.getViewer(), self._getUp()
    lines = []  # type: List[str]
    if partName in names:
      lines.append('%sfrom %s import %s' % (indent, up, partName))
      names = [name for name in names if name != partName]
    module = up[:-1] if partName == viewer.getPartName() else (
        '%s%s' % (up, partName))
    opening, line = '%sfrom %s import ' % (indent, module), ''
    for name in names:
      longer = '%s, %s' % (line, name) if line else name
      if line and len(opening) + len(longer) > _width():
        lines.append('%s%s' % (opening, line))
        longer = name
      line = longer
    if line:
      lines.append('%s%s' % (opening, line))
    return lines

  def _getUp(self) -> str:
    """Gives the dots that lead from the file of the class up to the
    package 'cutienator': two from the folder of a part, and one more
    for each folder of a namespace the file lies in."""
    return '.' * (len(self.getViewer().getSpaceFolders()) + 2)

  def _writeBringing(self, otherName: str, indent: str) -> str:
    """
    Gives the line by which a function brings in the cute class of
    another class of Qt, the cute way: 'from ..QtGui import QFont'. A
    class Qt writes inside another is brought in with that class, as
    'from ..QtCore import QMetaObject' for 'QMetaObject::Connection'.
    """
    partName, asked = self.getViewer().getImportName(otherName)
    return self._writeAsking(partName, [asked], indent)[0]

  def _countNotWritten(self) -> List[Tuple[int, str]]:
    """Gives how many functions of the class have no ritual, for each
    reason, the most frequent first."""
    viewer = self.getViewer()
    reasons = collections.Counter()  # type: Any
    for shown, reason in viewer.getRitualGenerator().getNotWritten():
      if self._isDataMember(shown):
        #  No function: a data member, said apart.
        continue
      reasons[reason.partition(':')[0]] += 1
    return [
        (count, reason) for reason, count in reasons.most_common() if count
    ]

  @staticmethod
  def _isDataMember(shown: str) -> bool:
    """Says whether what a ritual is of, as the generator shows it, is
    a data member of the class and no function; see 'FieldExpert'."""
    return shown.startswith((
        'the data member ', 'reads the data member ',
        'writes the data member '))

  def _writeClassDocstring(self) -> List[str]:
    """Gives the docstring of the cute class."""
    viewer = self.getViewer()
    className, baseName = viewer.getClassName(), viewer.getBaseName()
    functions, leftOut = viewer.getFunctions(), viewer.getLeftOut()
    written = viewer.getRitualGenerator().getWritten()
    notWritten = viewer.getRitualGenerator().getNotWritten()
    owned = viewer.getDeleteRitual() is not None
    paragraphs = []  # type: List[Any]
    infoSpec = """The cute side of Qt's %s: a plain Python object
    standing in front of one C++ %s."""
    paragraphs.append(infoSpec % (className, className))
    if baseName is not None:
      infoSpec = """It is built on the cute '%s', as Qt's %s is built on
      Qt's %s, and has everything that class has."""
      info = infoSpec % (baseName, className, baseName)
      for parent in viewer.getFurtherBaseNames():
        infoSpec = """ It is built on the cute '%s' as well, as Qt's %s
        is built on Qt's %s too, and has everything that class has."""
        info = '%s%s' % (info, ' '.join(
            (infoSpec % (parent, className, parent)).split()))
        info = info.replace('.It is', '. It is')
      for parent in viewer.getUnreflectedParents():
        infoSpec = """ Qt's %s is built on Qt's %s as well, which is not
        reflected."""
        info = '%s%s' % (info, infoSpec % (className, parent))
      paragraphs.append(info)
    if owned and viewer.isLeftToPython() and (
        viewer.getRitualGenerator().hasVirtuals()):
      infoSpec = """Qt takes a %s over only where the program gives it
      one, so the C++ %s behind a cute one a program made is Python's
      own until then: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes. One given to Qt,
      by its address, in a list, with a parent or as what a function of
      the program gives back, is Qt's, and is never removed by Python
      (the ledger's P65)."""
      paragraphs.append(infoSpec % (className, className))
    elif owned and viewer.isLeftToPython():
      infoSpec = """Nothing of Qt takes a %s over once a program made
      it, so the C++ %s behind a cute one a program made is Python's
      own: it is removed, by the ritual named in '__delete_ritual__',
      when the cute object goes, and its destructor runs then, as it
      does in C++ at the end of a block. One handed to Qt by its address
      is Python's no more, and is never removed by Python."""
      paragraphs.append(infoSpec % (className, className))
    elif owned:
      infoSpec = """C++ hands a %s around as a copy, so every C++ %s
      behind a cute one is Python's own: it is removed, by the ritual
      named in '__delete_ritual__', when the cute object goes."""
      paragraphs.append(infoSpec % (className, className))
    names = [*dict.fromkeys(
        f['pythonName'] for f in functions if f['kind'] != 'constructor')]
    makers = [f for f in functions if f['kind'] == 'constructor']
    paragraphs.append(('What exists', None))
    if names:
      infoSpec = """Every function of Qt's %s that has a ritual and that
      Python can call so far, %d %s in all: %s."""
      shown = ', '.join("'%s'" % name for name in names)
      word = 'name' if len(names) == 1 else 'names'
      info = infoSpec % (className, len(names), word, shown)
    else:
      info = """No function of Qt's %s yet.""" % className
    if makers:
      infoSpec = """ It can be made from Python, in %d %s; see
      '__init__'."""
      word = 'way' if len(makers) == 1 else 'ways'
      info = '%s%s' % (info, infoSpec % (len(makers), word))
    else:
      infoSpec = """ None can be made from Python: one comes out of a
      function of another class that gives one back."""
      info = '%s%s' % (info, infoSpec)
    fields = viewer.getFields()
    if fields:
      infoSpec = """ The data members of Qt's %s that Python can read
      are attributes, %d in all: %s; see the section 'NAMESPACE'."""
      shown = ', '.join("'%s'" % field['name'] for field in fields)
      info = '%s%s' % (info, infoSpec % (className, len(fields), shown))
    paragraphs.append(info)
    if leftOut:
      paragraphs.append(('What has a ritual and is left out, and why', None))
      for shown, reason in leftOut:
        paragraphs.append(('- ', "Qt's '%s': %s." % (shown, reason)))
    notWritten = [
        pair for pair in notWritten if not self._isDataMember(pair[0])]
    without = len(notWritten)
    if without:
      paragraphs.append(('What has no ritual', None))
      infoSpec = """%d of the %d functions Qt declares:"""
      #  A ritual of our own making stands for no function Qt declares,
      #  and one that runs just the class's own function for one that
      #  has a ritual already.
      ours = ('cast', 'take', 'own', 'list', 'map', 'drop', 'field',
              'method list', 'smart helper', 'meta type')
      declared = [
          plan for plan in written
          if plan['kind'] not in ours and not plan.get('listedFrom')]
      total = len(declared) + len(notWritten)
      counted = '; '.join(
          '%d %s' % pair for pair in self._countNotWritten())
      paragraphs.append(
          '%s %s.' % (infoSpec % (without, total), counted))
    paragraphs.append(('What to expect', None))
    infoSpec = """The C++ %s is created at the first use, not by
    '%s(...)'."""
    atOnce = [f for f in makers if self._isMadeAtOnce(f)]
    if viewer.isApplication():
      infoSpec = """The C++ %s is created by '%s(...)' at once, since
      nearly every other object of Qt can only be made after it."""
    elif self._isWatched():
      infoSpec = """The C++ %s is created by '%s(...)' at once, as Qt
      watches it from then on."""
    elif atOnce and len(atOnce) == len(makers):
      infoSpec = """The C++ %s is created by '%s(...)' at once, as C++
      creates it: Qt reads what it is handed as it is then."""
    elif atOnce:
      infoSpec = """The C++ %s is created by '%s(...)' at once where it
      is handed a cute object, a list, a map or memory, which Qt reads
      as it is then, as C++ does; else at the first use."""
    elif any(self._readsAtCreation(f) for f in makers):
      #  Python never removes it; see '_isMadeAtOnce'.
      infoSpec = """The C++ %s is created at the first use, not by
      '%s(...)': Python never removes it, and what its destructor
      undoes would last for good. Qt reads what it was handed as that
      is at the first use."""
    expected = [infoSpec % (className, className)]
    infoSpec = """A wrong argument is refused in Python, with
    'DispatchException', and never reaches C++."""
    expected.append(infoSpec)
    infoSpec = """None is taken wherever Qt takes an object by its
    address, or text as C has it, and is passed on as nothing. Whether
    Qt can do with nothing there is as in C++."""
    if any(parameter.get('neverNone') for function in functions
           for parameter in function['parameters']):
      infoSpec = """None is taken where Qt takes an object by its address,
      or text as C has it, and is passed on as nothing. Whether Qt can do
      with nothing there is as in C++; where it is known to end the program,
      as for an event, None is refused."""
    expected.append(infoSpec)
    if owned and viewer.isLeftToPython() and (
        viewer.getRitualGenerator().hasVirtuals()):
      infoSpec = """Python removes the C++ %s a program made when its
      cute object goes, unless it was given to Qt first: its address
      handed to Qt, a parent given to it, or a function of the program
      Qt called giving it back (the ledger's P65). One Qt made and
      handed out is Qt's, and stays."""
      expected.append(infoSpec % className)
    elif owned and viewer.isLeftToPython():
      infoSpec = """Python removes the C++ %s a program made when its
      cute object goes, unless Qt was handed its address. One Qt made
      and handed out is Qt's, and stays."""
      expected.append(infoSpec % className)
    elif owned:
      infoSpec = """A function giving a %s back gives a copy the ritual
      made for Python, in a new cute %s."""
      expected.append(infoSpec % (className, className))
    else:
      infoSpec = """Python never removes the C++ %s."""
      expected.append(infoSpec % className)
    tree = viewer.getDependencyTree()
    watched = WATCHED_NAME
    ancestors = tree.getAncestors(className, viewer.getPartName())
    if className == watched or watched in [n for _, n in ancestors]:
      infoSpec = """Qt tells when it has removed the C++ %s. Every call
      on the cute object, and every use of it as an argument, then
      raises 'RuntimeError', and nothing reaches C++."""
      expected.append(infoSpec % className)
    unsupported = [name for name, _ in viewer.getUnsupported()]
    if unsupported:
      infoSpec = """Each name of Qt's %s that has no cute function yet,
      %s, holds a function that raises 'NotImplementedError', and its
      docstring says why."""
      shown = ', '.join("'%s'" % name for name in unsupported)
      expected.append(infoSpec % (className, shown))
    taken = {
        how for variants in self._findTakingTable().values()
        for _, gives, takes in variants for _, how, _ in (gives, *takes)}
    if taken & set(self.__memory_words__):
      infoSpec = """A class of a program built on %s writes a function
      of '__virtual_functions__' in the shape of the cute function of
      its name. Where Qt hands text as C has it, it is handed a 'str';
      where Qt hands memory, an address as a whole number, bytes as
      'bytes', or memory to fill as a memoryview for the call alone; a
      number Qt takes back through its address it gives back after its
      result. See 'CuteMixin._turnHanded'."""
      expected.append(infoSpec % className)
    twins = [twin['pythonName'] for twin in self._findTwins()]
    if twins:
      infoSpec = """Qt's %s has static functions beside functions of the
      object at %s. Through an object, as in C++, a call only a static
      function takes is handed to it, through the class."""
      shown = ', '.join("'%s'" % name for name in twins)
      expected.append(infoSpec % (className, shown))
    for info in expected:
      paragraphs.append(('- ', info))
    lines = ['  """']
    previous = None  # type: Any
    for paragraph in paragraphs:
      if isinstance(paragraph, tuple) and paragraph[1] is None:
        lines.extend(('', '  %s' % paragraph[0]))
        lines.extend(('  %s' % ('-' * len(paragraph[0])), ''))
      elif isinstance(paragraph, tuple):
        lines.extend(self._wrapCpp(paragraph[1], '  - ', '    '))
      else:
        if previous is not None and not isinstance(previous, tuple):
          lines.append('')
        lines.extend(self._wrapWords(paragraph, '  '))
      previous = paragraph
    lines.append('  """')
    return lines

  @staticmethod
  def _writeBanner(sectionName: str) -> List[str]:
    """Gives the three lines that head one section of a class body."""
    full = '  %s#' % ('# ' * ((_width() - 3) // 2))
    head = '  #  %s  ' % sectionName
    if len(head) % 2:
      head = '%s ' % head
    while len(head) < len(full):
      head = '%s# ' % head
    return [full, head.rstrip(), full]

  def _writeNames(self) -> List[str]:
    """
    Gives the lines right under the docstring of the class, which bind
    what the signatures below them name: the classes and the enums Qt
    writes inside the class.

    They stand above every section, since a signature can only name
    what the body has bound on a line above it.
    """
    viewer = self.getViewer()
    className, lines = viewer.getClassName(), []  # type: str, List[str]
    late = sorted(viewer.__needed_names__['late'])
    if viewer.isNested() and late:
      infoSpec = """The cute classes this class names and is not built on.
      Each waits until it is made; see 'WAIT'. A type checker reads the
      imports at the top of the file instead."""
      lines.append('')
      lines.extend(self._wrapWords(infoSpec, '  #  '))
      lines.append('  if not TYPE_CHECKING:')
      for lateName in late:
        lines.append("    %s = WAIT['%s']" % (
            lateName, viewer.getWaitKey(lateName)))
    generators = viewer.getEnumGenerators()
    if generators:
      infoSpec = """The enums Qt writes inside %s, each a class in here
      as in C++, and the names Qt has for the combinations of its flags
      enums."""
      lines.append('')
      lines.extend(self._wrapWords(infoSpec % className, '  #  '))
      for generator in generators:
        ownName = generator.getOwnName()
        lines.append('')
        lines.extend(generator.getNestedLines(_width()))
        flagsName = generator.getFlagsName()
        if flagsName:
          shortName = flagsName.rpartition('::')[2]
          lines.append('')
          lines.extend(self._writeBinding(shortName, ownName))
      #  A list of an enum of the class is made right under the enums,
      #  so that a signature further down can name it.
      rituals = viewer.getRitualGenerator()
      for listed in rituals.getOwnListSpecializations():
        if listed['crossing'] != 'enum':
          continue
        lines.append('')
        lines.extend(self._writeSpecialization(
            rituals, listed, listed['holds'],
            listed['holds'].rpartition('::')[2], '  '))
    inner = viewer.getInnerGenerators()
    if inner:
      infoSpec = """The classes Qt writes inside %s, each a class in here
      as in C++."""
      lines.append('')
      lines.extend(self._wrapWords(infoSpec % className, '  #  '))
      for generator in inner:
        lines.append('')
        lines.extend(generator.getNestedLines())
        #  A list of a class Qt writes inside this one is made right
        #  under that class, so that a signature further down can name
        #  it.
        rituals = generator.getRitualGenerator()
        for listed in rituals.getOwnListSpecializations():
          if listed['crossing'] == 'enum':
            continue
          lines.append('')
          lines.extend(self._writeSpecialization(
              rituals, listed, generator.getClassName(),
              generator.getPythonName(), '  '))
    return lines

  @staticmethod
  def _writeBinding(name: str, joinedName: str) -> List[str]:
    """Gives the line of the class body that binds a name to what the
    package gave, on two lines when one would be too long."""
    line = '  %s = %s' % (name, joinedName)
    if len(line) <= _width():
      return [line]
    return ['  %s = (' % name, '      %s)' % joinedName]

  def _writeNamespace(self) -> List[str]:
    """Gives the lines of the section that holds the variables of the
    class: the class of Qt it stands for, and its delete ritual."""
    viewer = self.getViewer()
    className = viewer.getClassName()
    lines = ['  #  Class Variables']
    lines.append('  #  The class of Qt this class stands for.')
    lines.append("  __qt_class__ = '%s'" % className)
    if viewer.isShared():
      lines.append('  #  The part of Qt it is of, as another part has a '
                   'class of its name too.')
      lines.append("  __qt_part__ = '%s'" % viewer.getPartName())
    signals = viewer.getSignalNames()
    if signals:
      infoSpec = """The signals Qt declares in %s, by name; 'MetaCute'
      makes each a 'Signal'."""
      lines.extend(self._wrapWords(infoSpec % className, '  #  '))
      quoted = ', '.join("'%s'" % name for name in signals)
      if len(signals) == 1:
        quoted = '%s,' % quoted
      whole = '  __qt_signals__ = (%s)' % quoted
      if len(whole) <= _width():
        lines.append(whole)
      else:
        lines.append('  __qt_signals__ = (')
        lines.extend(textwrap.wrap(
            '%s,' % quoted, _width(), initial_indent='      ',
            subsequent_indent='      ', break_long_words=False))
        lines.append('  )')
    if className == WATCHED_NAME:
      infoSpec = """Qt can watch a %s and tell when it has removed it.
      Every class built on this one is a %s too, and inherits this."""
      lines.append('')
      lines.extend(self._wrapWords(
          infoSpec % (className, className), '  #  '))
      lines.append('  __watched_by_qt__ = True')
    casts = [
        plan for plan in viewer.getRitualGenerator().getWritten()
        if plan['kind'] == 'cast'
        and plan['baseName'] in viewer.getFurtherBaseNames()
    ]
    if casts:
      lines.append('')
      infoSpec = """Qt's %s is built on more than one class. The part of
      a C++ %s that belongs to a class after the first begins somewhere
      inside the object, and the ritual named for that class gives
      where; see 'CuteMixin._addressAs'."""
      lines.extend(self._wrapWords(
          infoSpec % (className, className), '  #  '))
      lines.append('  __cast_rituals__ = {')
      for plan in casts:
        line = "      '%s': '%s'," % (plan['baseName'], plan['ritualName'])
        if len(line) > _width():
          line = "      '%s':\n          '%s'," % (
              plan['baseName'], plan['ritualName'])
        lines.append(line)
      lines.append('  }')
    lines.extend(self._writeImplicit())
    lines.extend(self._writeTakingOver())
    deleteRitual = viewer.getDeleteRitual()
    if deleteRitual is not None:
      lines.append('')
      infoSpec = """Qt's '~%s()'. Naming it makes this a value class:
      Python owns every C++ %s behind a cute one, and removes it by
      this ritual."""
      if viewer.isLeftToPython() and (
          viewer.getRitualGenerator().hasVirtuals()):
        infoSpec = """Qt's '~%s()'. C++ cannot copy the class, so Python
        owns the C++ %s behind a cute one a program made, and removes it
        by this ritual when the cute object goes, unless the program
        gave it to Qt first (the ledger's P65)."""
      elif viewer.isLeftToPython():
        infoSpec = """Qt's '~%s()'. C++ cannot copy the class, and
        nothing of Qt takes one over, so Python owns the C++ %s behind
        a cute one a program made, and removes it by this ritual when
        the cute object goes."""
      info = infoSpec % (className, className)
      lines.extend(self._wrapWords(info, '  #  '))
      line = "  __delete_ritual__ = '%s'" % deleteRitual
      if len(line) > _width():
        line = "  __delete_ritual__ = (\n      '%s')" % deleteRitual
      lines.append(line)
    elif viewer.isBuiltOnLeftToPython():
      lines.append('')
      infoSpec = """Python never removes a C++ %s. The ritual of the
      class it is built on removes an object of that class alone, and
      is not inherited."""
      lines.extend(self._wrapWords(infoSpec % className, '  #  '))
      lines.append('  __delete_ritual__ = None')
    lines.extend((
        '', '  #  Fallback Variables', '', '  #  Private Variables',
        '', '  #  Public Variables', '', '  #  Virtual Variables',
    ))
    return lines

  def _writeImplicit(self) -> List[str]:
    """
    Gives the lines naming what C++ makes an object of the class of,
    unasked, where the class is taken and that is given: the first
    argument of each constructor that can be called with one argument
    and that Qt does not declare 'explicit'. Each is named as Python
    knows it at run time: a class by the name Qt has for it, an enum by
    its name with dots, a number or text by its Python type. The copy
    constructor is left out: an object of the class is taken already.
    """
    viewer = self.getViewer()
    className = viewer.getClassName()
    sources = []  # type: List[str]
    for function in viewer.getFunctions():
      if function['kind'] != 'constructor':
        continue
      if function['plan'].get('explicit', True) is not False:
        continue
      taken = [p for p in function['parameters'] if not p.get('hidden')]
      if not taken or any(p['default'] is None for p in taken[1:]):
        continue
      first = taken[0]
      kind = first['kind']
      if kind in ('number', 'text'):
        source = first['annotation']
      elif kind in ('enum', 'flags'):
        argument = first['argument']
        if kind == 'flags':
          source = argument['passing']['className'][len('QFlags<'):-1]
        else:
          source = argument['plain']
        source = source.replace('const ', '').strip(' &').replace('::', '.')
      elif kind in ('value', 'address'):
        source = first.get('className', '').replace('::', '.')
      else:
        continue
      if not re.fullmatch(r'[A-Za-z_][\w.]*', source or ''):
        continue
      if source == className.replace('::', '.'):
        continue
      if source not in sources:
        sources.append(source)
    if not sources:
      return []
    infoSpec = """What C++ makes a %s of, unasked, where a %s is taken:
    the one argument of each constructor Qt does not declare 'explicit'.
    A call given one of these where a %s is taken makes one of it; see
    'CuteSpace'."""
    lines = ['']
    lines.extend(self._wrapWords(
        infoSpec % (className, className, className), '  #  '))
    whole = '  __implicit_from__ = (%s,)' % ', '.join(
        "'%s'" % source for source in sources)
    if len(whole) <= _width():
      return [*lines, whole]
    lines.append('  __implicit_from__ = (')
    lines.extend(textwrap.wrap(
        ', '.join("'%s'" % source for source in sources) + ',',
        _width(), initial_indent='      ', subsequent_indent='      ',
        break_long_words=False))
    lines.append('  )')
    return lines

  def _writeCall(
      self,
      opening: str,
      called: str,
      ritualName: str,
      passed: List[str],
      closing: str = ')',
      leading: str = '',
      named: str = '',
  ) -> List[str]:
    """
    Gives the lines of one call of a ritual, kept to 77 letters where
    the names allow it.

    Parameters
    ----------

    opening : str
      What stands before the call, indent included, as
      '    address = '.

    called : str
      What is called, as 'self.uglySide.call'.

    ritualName : str
      The ritual.

    passed : List[str]
      What the ritual is handed, in order.

    closing : str
      What ends the call, as ')' or '))'.

    leading : str
      What the call is handed before the ritual, as "'QPaintDevice'"
      for 'self._callAs', or nothing.

    named : str
      The name the lines above bound the ritual to, where the function
      picks between two, or nothing.
    """
    quoted = named or "'%s'" % ritualName
    head = [leading] if leading else []
    whole = '%s%s(%s%s' % (
        opening, called, ', '.join([*head, quoted, *passed]), closing)
    if len(whole) <= _width():
      return [whole]
    indent = ' ' * (len(opening) - len(opening.lstrip()))
    if opening.endswith('(') and len('%s%s(' % (opening, called)) > _width():
      #  What stands before the call fills the line, as the name of a
      #  class and of an enum of it. The call goes on lines of its own
      #  below it.
      lines = [opening]
      lines.extend(self._writeCall(
          '%s    ' % indent, called, ritualName, passed, closing[:1],
          leading))
      lines[-1] = '%s%s' % (lines[-1], closing[1:])
      return lines
    inner = '%s    ' % indent
    lines = ['%s%s(' % (opening, called)]
    rest = ', '.join(passed)
    whole = '%s%s,' % (inner, ', '.join([*head, quoted, *passed]))
    if len(whole) <= _width():
      lines.append(whole)
    else:
      first = '%s%s,' % (inner, ', '.join([*head, quoted]))
      if len(first) > _width():
        if head:
          lines.append('%s%s,' % (inner, leading))
        first = '%s%s,' % (inner, quoted)
      if len(first) > _width():
        #  A name longer than a line is written as two texts side by
        #  side, which Python reads as one.
        room = _width() - len(inner) - 3
        pieces = [
            ritualName[i:i + room] for i in range(0, len(ritualName), room)
        ]
        for piece in pieces[:-1]:
          lines.append("%s'%s'" % (inner, piece))
        first = "%s'%s'," % (inner, pieces[-1])
      lines.append(first)
      if rest:
        packed = textwrap.wrap(
            '%s,' % rest, _width(), initial_indent=inner,
            subsequent_indent=inner, break_long_words=False,
            break_on_hyphens=False,
        )
        lines.extend(packed)
    lines.append('%s%s' % (indent, closing))
    return lines

  def _writeOverloads(self, signatures: List[List[str]]) -> List[str]:
    """Gives the '@overload(...)' lines of the signatures, in order, each
    on several lines where one would be too long."""
    shadowed = self.getViewer().getShadowedNames()
    lines = []  # type: List[str]
    for signature in signatures:
      #  Python's own class, where the body binds its name.
      signature = [
          'builtins.%s' % entry if entry in shadowed and (
              entry != 'Field') else entry
          for entry in signature]
      line = '  @overload(%s)' % ', '.join(signature)
      if len(line) <= _width():
        lines.append(line)
        continue
      lines.append('  @overload(')
      lines.extend(textwrap.wrap(
          '%s,' % ', '.join(signature), _width(), initial_indent='      ',
          subsequent_indent='      ', break_long_words=False,
      ))
      lines.append('  )')
    return lines

  def _writeDef(self, function: Record) -> List[str]:
    """Gives the decorators and the 'def' line of one function."""
    lines = []  # type: List[str]
    static = function['kind'] == 'static method'
    if static:
      lines.append('  @staticmethod')
    if function['overloaded']:
      lines.extend(self._writeOverloads(self._getSignatures(function)))
    shown = [] if static else ['self']
    stacked = self._leavesOut(function)
    handed = self._findHandedAnnotations(function)
    for place, parameter in enumerate(function['parameters']):
      if parameter.get('hidden'):
        continue
      annotation = parameter['annotation']
      default = parameter['default'] if stacked else None
      if place in handed:
        annotation = handed[place]
      elif self._takesNone(parameter, default):
        annotation = 'Optional[%s]' % annotation
      text = '%s: %s' % (parameter['name'], annotation)
      if default is not None:
        text = '%s = %s' % (text, default['text'])
      shown.append(text)
    annotation = self._findGivenAnnotation(function)
    whole = '  def %s(%s) -> %s:' % (
        function['pythonName'], ', '.join(shown), annotation)
    if len(whole) <= _width():
      lines.append(whole)
    else:
      lines.append('  def %s(' % function['pythonName'])
      for text in shown:
        line = '      %s,' % text
        if len(line) > _width() and ' = ' in text:
          #  A default too long for the line goes on a line of its own.
          named, _, default = text.partition(' = ')
          lines.append('      %s = (' % named)
          line = '          %s),' % default
          if len(line) > _width() and ' | ' in default:
            #  Flags joined with '|' go one to a line.
            *first, last = default.split(' | ')
            lines.extend('          %s |' % one for one in first)
            line = '          %s),' % last
        lines.append(line)
      lines.append('  ) -> %s:' % annotation)
    return lines

  def _writeDocstring(self, function: Record) -> List[str]:
    """Gives the docstring of one function."""
    viewer = self.getViewer()
    plan, className = function['plan'], viewer.getClassName()
    stem = className.lower().replace('::', '-')
    if function['kind'] == 'constructor':
      infoSpec = """Notes what was given, for Qt's '%s', which is called
      at the first use."""
      if viewer.isApplication():
        infoSpec = """Calls Qt's '%s' at once: nearly every other
        object of Qt can only be made after the application."""
      elif self._isWatched():
        infoSpec = """Calls Qt's '%s' at once: Qt watches the object
        from then on."""
      elif self._isMadeAtOnce(function):
        infoSpec = """Calls Qt's '%s' at once, as C++ does: Qt reads
        what it is handed as it is now."""
      anchor = viewer.getPythonName()
    elif self._isAbstract(function):
      infoSpec = """Qt's '%%s', an abstract method: a class built on
      %s writes it, and Qt calls what it wrote. No object is made of a
      class that leaves it unwritten; see 'AbstractCute'. Called on an
      eldritch object, one Qt made of a class of its own that writes
      the method in C++, it calls Qt.""" % (
          viewer.getLocalName())
      anchor = plan['name']
    else:
      infoSpec = """Calls Qt's '%s'."""
      anchor = plan['name']
    lines = ['    """']
    lines.extend(self._wrapCpp(
        infoSpec % plan['function'], '    ', '    '))
    link = 'https://doc.qt.io/qt-6/%s.html#%s' % (stem, anchor)
    whole = "    Qt's own words: %s" % link
    lines.append('')
    if len(whole) <= _width():
      lines.append(whole)
    else:
      if len(link) > _width() - 4:
        #  A link cannot be broken, so one too long for a line is given
        #  as the page alone, without the place on it.
        link = link.partition('#')[0]
      lines.extend(("    Qt's own words:", '    %s' % link))
    apart = []  # type: List[str]
    if self._findOwnPure(function) is not None and not self._isAbstract(
        function):
      apart = self._findWrittenApart(function)
      lines.append('')
      lines.extend(self._wrapWords(self._writeOpenWords(apart), '    '))
    stacked = self._leavesOut(function)
    parameters = [p for p in function['parameters'] if not p.get('hidden')]
    handedWords = self._findHandedWords(function)
    handedAnnotations = self._findHandedAnnotations(function)
    if parameters:
      lines.extend(('', '    Parameters', '    ----------'))
      abstract = self._isAbstract(function)
      for place, parameter in enumerate(function['parameters']):
        if parameter.get('hidden'):
          continue
        annotation = parameter['annotation']
        words = parameter['words']
        if place in handedWords:
          #  What Qt hands the function a class built on this one
          #  writes: memory, or the length of it; see
          #  'FunctionPlan.findHandedWords'.
          lines.append('')
          lines.append('    %s : %s' % (parameter['name'], (
              handedAnnotations.get(place, annotation))))
          lines.extend(self._wrapWords(handedWords[place], '      '))
          continue
        if abstract and parameter['kind'] in ('changed', 'held'):
          #  Written by a class built on this one, which Qt calls: Qt
          #  hands what it holds, and takes back what it is to hold.
          words = """What Qt holds when it calls the method. The method
          gives back what it is to hold, after its result."""
          words = ' '.join(words.split())
        default = parameter['default'] if stacked else None
        if self._takesNone(parameter, default):
          annotation = 'Optional[%s]' % annotation
        if parameter['nullable'] and not parameter.get('leftNull'):
          if parameter['kind'] == 'chars':
            words = '%s None is passed on as no text.' % words
          elif parameter['kind'] == 'handle':
            words = '%s None is passed on as no address.' % words
          elif parameter['kind'] == 'optional':
            words = '%s None is passed on as no value.' % words
          else:
            words = '%s None is passed on as no object.' % words
        if default is not None:
          if default.get('null') and parameter['kind'] == 'text':
            #  Qt's null QString, which None stands for; see
            #  'DefaultValue.findPython'. Text as C has it, 'chars', made
            #  of nothing is no text at all, as the sentence below says.
            infoSpec = """%s May be left out, as in Qt: it is then None,
            passed on as a null QString, as Qt's 'QString()' is, which
            Qt may tell from an empty one."""
            words = infoSpec % words
          elif 'left' in default:
            infoSpec = """%s May be left out, as in Qt: what '%s'
            gives is then passed on."""
            words = infoSpec % (words, default['made'])
          elif 'made' in default:
            infoSpec = """%s May be left out, as in Qt: a new '%s' is
            then passed on."""
            words = infoSpec % (words, default['made'])
          else:
            infoSpec = """%s May be left out, as in Qt: it is then %s."""
            words = infoSpec % (words, default['text'])
        lines.append('')
        lines.append('    %s : %s' % (parameter['name'], annotation))
        lines.extend(self._wrapWords(words, '      '))
    gives = function['gives']
    changed = self._findChanged(function)
    if changed:
      names = ["'%s'" % p['name'] for p in changed]
      named = names[0] if len(names) == 1 else '%s and %s' % (
          ', '.join(names[:-1]), names[-1])
      words = 'What Qt left in %s, in that order.' % named
      if gives is not None and gives['kind'] != 'nothing':
        first = gives['words'] or 'What Qt gave back.'
        words = '%s Then what Qt left in %s.' % (first, named)
      if self._isAbstract(function):
        words = 'What %s are to hold, in that order.' % named
        if gives is not None and gives['kind'] != 'nothing':
          words = 'The result Qt takes, then what %s are to hold.' % named
        if all(p.get('hidden') for p in changed):
          #  Numbers Qt takes back through their address, which the
          #  method is handed no argument for.
          infoSpec = """%s %s Qt takes back for %s, written nowhere
          where Qt hands no place for %s."""
          words = infoSpec % (
              'The' if gives is None or gives['kind'] == 'nothing' else (
                  'The result Qt takes, then the'),
              'number' if len(changed) == 1 else 'numbers', named,
              'it' if len(changed) == 1 else 'one')
      lines.extend(('', '    Returns', '    -------', ''))
      lines.append('    %s' % self._findGivenAnnotation(function))
      lines.extend(self._wrapWords(words, '      '))
    elif gives is not None and gives['words']:
      words = gives['words']
      if self._isAbstract(function) and gives['kind'] == 'handle':
        #  What the method a class built on this one writes gives Qt.
        words = """The address to give Qt, a whole number, or None for
        no address."""
      lines.extend(('', '    Returns', '    -------', ''))
      lines.append('    %s' % gives['annotation'])
      lines.extend(self._wrapWords(words, '      '))
    if apart or self._isAbstract(function):
      names = [p['name'] for p in function['parameters']
               if not p.get('hidden')]
      infoSpec = """Called on an object of a class of a program built on
      %s, as 'super().%s(%s)': Qt has no '%s' of its own to run."""
      words = infoSpec % (viewer.getLocalName(), function['pythonName'],
                          ', '.join(names), function['pythonName'])
      lines.extend(('', '    Raises', '    ------', ''))
      lines.append('    NotImplementedError')
      lines.extend(self._wrapWords(words, '      '))
    lines.append('    """')
    if len(lines) == 3 and len(lines[1]) <= 70:
      return ['    """%s"""' % lines[1].strip()]
    return lines

  def _writeBody(self, function: Record) -> List[str]:
    """Gives the lines of one function below its docstring."""
    viewer = self.getViewer()
    plan, className = function['plan'], viewer.getLocalName()
    kind, gives = function['kind'], function['gives']
    lines = self._wrapCpp(plan['function'], '    #  ', '    #      ')
    for parameter in function['parameters']:
      if parameter.get('needed'):
        #  Qt reads through it: see 'FunctionPlan.isNeverNone'.
        lines.append('    self._needEvent(%s)' % parameter['name'])
    if self._findOwnPure(function) is not None:
      #  Qt has no function of its own here: for an object of a Cute++
      #  class the call would come back to Python; see '_isAbstract'.
      lines.append('    if self.uglySide.isOurs():')
      infoSpec = """Qt's %s has no '%s' of its own: it is an abstract
      method, which '%%s' writes itself."""
      info = ' '.join((infoSpec % (
          viewer.getClassName(), function['pythonName'])).split())
      wrapped = textwrap.wrap(
          info, _width() - 3, initial_indent='      infoSpec = """',
          subsequent_indent='      ', break_long_words=False,
          break_on_hyphens=False)
      lines.extend(wrapped)
      lines[-1] = '%s"""' % lines[-1]
      lines.append('      info = infoSpec % type(self).__name__')
      lines.append("      raise NotImplementedError(' '.join(info.split()))")
    for parameter in function['parameters']:
      if parameter['kind'] != 'letter':
        continue
      #  C's 'char' is one byte, and a signature takes any 'str' for it:
      #  other text is refused here, before it reaches the ritual, whose
      #  'ctypes' would refuse it less plainly. A constructor refuses it
      #  in '__init__', not at the first use.
      name = parameter['name']
      lines.append('    if len(%s) != 1:' % name)
      said = "\"'%s' takes a 'str' of one letter.\"" % name
      line = '      raise ValueError(%s)' % said
      if len(line) > _width():
        lines.append('      raise ValueError(')
        line = '          %s)' % said
      lines.append(line)
    stacked = self._leavesOut(function)
    passed = []
    for parameter in function['parameters']:
      default = parameter['default'] if stacked else None
      if default is not None and 'made' in default:
        name = parameter['name']
        left = default.get('left', 'None')
        lines.append('    if %s is %s:' % (name, left))
        brought = []  # type: List[str]
        if parameter['late'] and parameter['bring']:
          brought.append(parameter['bring'])
        for otherName in default.get('brings', ()):
          if otherName not in brought:
            brought.append(otherName)
        for otherName in brought:
          lines.append(self._writeBringing(otherName, '      '))
        lines.append('      %s = %s' % (name, default['made']))
      passed.append(parameter['passed'])
    for parameter in function['parameters']:
      if parameter.get('memory'):
        #  Where the memory begins, and what was made for the call,
        #  kept by the name until the call is done; see
        #  'CuteMixin._memoryOf'.
        line = '    %s = %s' % (parameter['name'], parameter['memory'])
        if len(line) > _width():
          called, _, handed = parameter['memory'].partition('(')
          lines.append('    %s = %s(' % (parameter['name'], called))
          line = '        %s' % handed
        lines.append(line)
    changed = self._findChanged(function)
    for parameter in changed:
      name = parameter['name']
      if parameter['kind'] == 'held':
        lines.append('    %s = Rituals.holdText(%s)' % (name, name))
      elif parameter['kind'] == 'filled':
        #  A list of Python was made a cute list by the signature.
        continue
      elif parameter.get('hidden'):
        lines.append('    %s = %s()' % (name, parameter['maker']))
      else:
        lines.append('    %s = %s(%s)' % (name, parameter['maker'], name))
    ritualName = plan['ritualName']
    #  Every ritual is called from the part of the class, as the object's
    #  'uglySide' calls its methods: two parts may have a class of one
    #  name, as 'QBarDataProxy' of QtGraphs and of QtDataVisualization,
    #  and so rituals of one name.
    called, leading = 'Rituals.callFrom', "'%s'" % viewer.getPartName()
    if kind == 'constructor':
      opening = '    self._noteCreation(%s, lambda: ' % className
      if len('%s%s(' % (opening, called)) > _width():
        #  The name of the class fills the line, so it goes on a line of
        #  its own below.
        lines.append('    self._noteCreation(')
        opening = '        %s, lambda: ' % className
      if len('%s%s(' % (opening, called)) > _width():
        #  Still too long: the class alone, the call on the next line.
        lines.append('        %s,' % className)
        opening = '        lambda: '
      lines.extend(self._writeCall(
          opening, called, ritualName, passed, '))', leading))
      if viewer.isApplication():
        #  Reading the ugly side is the first use.
        lines.append('    self._getUglySide()')
      elif not self._isWatched() and self._isMadeAtOnce(function):
        #  Made now, as C++ makes it, with what it was handed as that is
        #  now; see '_isMadeAtOnce'. A class Qt watches is made at once
        #  by '_noteCreation' itself.
        lines.append('    self._getUglySide()')
      return lines
    if kind not in ('static method', 'friend'):
      called, leading = 'self.uglySide.call', ''
    if kind == 'friend':
      #  The ritual takes the object where Qt's operator takes it.
      place = function['operator']['selfIndex']
      passed = [*passed[:place], function['selfPassed'], *passed[place:]]
    ownKey = (viewer.getPartName(), viewer.getClassName())
    if kind == 'method' and ownKey in viewer._getPartNames():
      #  The object may be of a class built on this one beside another,
      #  whose part of this class begins inside the object. The ritual
      #  is handed the address of that part.
      called, leading = 'self._callAs', "'%s'" % viewer.getClassName()
    named = ''
    if function.get('ownRitual'):
      #  C++ looks this function up in the object. In an object of a
      #  Cute++ class that leads to the Python function a class of the
      #  program wrote in its place, which may be the very one calling
      #  this. So for such an object just the class's own function is
      #  run.
      named = 'ritual'
      for indent, ritual in (('    ', ritualName), (
          '      ', function['ownRitual'])):
        line = "%sritual = '%s'" % (indent, ritual)
        if len(line) <= _width():
          lines.append(line)
        else:
          #  A name too long for the line is written in pieces, which
          #  Python reads as one text.
          room = _width() - len(indent) - 7
          pieces = [
              ritual[at:at + room] for at in range(0, len(ritual), room)]
          lines.append('%sritual = (' % indent)
          lines.extend("%s    '%s'" % (indent, piece) for piece in pieces)
          lines[-1] = '%s)' % lines[-1]
        if indent == '    ':
          lines.append('    if self.uglySide.isOurs():')
    givenKind = gives['kind']
    #  What the function gives back is bound to 'given' first when Qt
    #  also left numbers or texts to give back after it.
    giving = '    given = ' if changed else '    return '
    if givenKind == 'nothing':
      lines.extend(self._writeCall(
          '    ', called, ritualName, passed, ')', leading, named))
    elif givenKind in ('number', 'text', 'handle'):
      lines.extend(self._writeCall(
          giving, called, ritualName, passed, ')', leading, named))
    elif givenKind == 'letter':
      #  The ritual gives the one byte C has for a letter.
      lines.extend(self._writeCall(
          '    letter = ', called, ritualName, passed, ')', leading, named))
      lines.append("%sletter.decode('latin-1')" % giving)
    elif givenKind == 'chars':
      #  The ritual gives the address of the letters, which are read up
      #  to their end here; see 'Rituals.__sigil_words__'.
      lines.extend(self._writeCall(
          '    chars = ', called, ritualName, passed, ')', leading, named))
      lines.append(
          '%sNone if not chars else ctypes.string_at(chars).decode()' % (
              giving,))
    elif givenKind in ('enum', 'flags'):
      lines.extend(self._writeCall(
          '%s%s(' % (giving, gives['maker']), called, ritualName, passed,
          '))', leading, named,
      ))
    elif givenKind in ('optional number', 'optional value'):
      #  No address is no value.
      lines.extend(self._writeCall(
          '    address = ', called, ritualName, passed, ')', leading, named))
      lines.append('    if address is None:')
      lines.append('  %sNone' % giving)
      if changed:
        lines.append('    else:')
      indent = '      ' if changed else '    '
      if givenKind == 'optional number':
        lines.append('%sfound = %s' % (indent, gives['reader']))
        made = 'found' if not gives.get('made') else '%s(found)' % (
            gives['made'],)
        lines.append('%s%s %s' % (indent, giving.strip(), made))
      else:
        if gives['late'] and gives['bring']:
          lines.append(self._writeBringing(gives['bring'], indent))
        lines.append('%s%s %s._cuteOwning(address)' % (
            indent, giving.strip(), gives['holder']))
    elif givenKind == 'text reference':
      lines.extend(self._writeCall(
          '    address = ', called, ritualName, passed, ')', leading, named))
      lines.append('%sRituals.takeText(address)' % giving)
    else:
      lines.extend(self._writeCall(
          '    address = ', called, ritualName, passed, ')', leading, named))
      holder = gives['holder']
      if gives['late'] and gives['bring']:
        #  The file of the class may not be brought in yet. It is
        #  brought in here, at the first call.
        lines.append(self._writeBringing(gives['bring'], '    '))
      if givenKind == 'inside':
        #  A data member read in place: the cute object stands for the
        #  member itself, and keeps this object alive while it is held.
        lines.append('%s%s._cuteInside(address, self)' % (giving, holder))
      elif givenKind == 'smart':
        #  A smart pointer: the object it points at, see
        #  'SmartPointerExpert'; the texts are the part and the tag of
        #  the rituals of the copy of the pointer Python holds.
        made = '%s%s.%s(' % (giving, holder, gives['maker'])
        texts = ', '.join("'%s'" % text for text in gives['making'])
        whole = '%saddress%s)' % (made, ', %s' % texts if texts else '')
        if len(whole) <= _width():
          lines.append(whole)
        else:
          lines.append(made)
          lines.append('        address,')
          for text in gives['making']:
            lines.extend(self._writeQuoted(text, '        ', ','))
          lines[-1] = '%s)' % lines[-1][:-1]
      else:
        maker = '_cuteAt' if givenKind == 'address' else '_cuteOwning'
        lines.append('%s%s.%s(address)' % (giving, holder, maker))
    if changed:
      left = []
      if function.get('inPlace'):
        left.append('self')
      elif givenKind != 'nothing':
        left.append('given')
      for parameter in changed:
        if parameter['kind'] == 'held':
          left.append('Rituals.releaseText(%s)' % parameter['name'])
        elif parameter['kind'] == 'filled':
          left.append(parameter['name'])
        else:
          left.append('%s.value' % parameter['name'])
      lines.extend(self._writeReturn(left))
    elif function.get('inPlace'):
      lines.append('    return self')
    return lines

  @staticmethod
  def _writeReturn(left: List[str]) -> List[str]:
    """Gives the lines that give back what is listed, one thing, or
    several in a tuple, kept to 77 letters."""
    whole = '    return %s' % ', '.join(left)
    if len(whole) <= _width():
      return [whole]
    lines = ['    return (']
    lines.extend(textwrap.wrap(
        ', '.join(left), _width(), initial_indent='        ',
        subsequent_indent='        ', break_long_words=False,
    ))
    lines.append('    )')
    return lines

  @staticmethod
  def _findChanged(function: Record) -> List[Record]:
    """Gives the parameters whose number, text or list Qt may change,
    which the function gives back after its result, in order."""
    return [p for p in function['parameters']
            if p['kind'] in ('changed', 'held', 'filled')]

  @staticmethod
  def _takesNone(parameter: Record, default: Optional[Record]) -> bool:
    """
    Says whether a parameter is annotated 'Optional[...]': where None
    is taken for it, as for an object Qt takes by its address, or where
    it may be left out and is then None, as for a value made anew for
    the call, or text Qt fills in as a null QString, 'leftNull', which
    takes no None of the caller; see 'FunctionPlan._planFunction'.

    Parameters
    ----------

    parameter : Record
      The parameter, as 'FunctionPlan' plans it.

    default : Optional[Record]
      Its default, where the function may leave it out; else None.
    """
    if parameter['nullable'] and not parameter.get('leftNull'):
      return True
    if default is None:
      return False
    return True if 'made' in default or default.get('null') else False

  @classmethod
  def _readsAtCreation(cls, function: Record) -> bool:
    """
    Says whether a constructor is handed what Python may change after
    the call: a cute object, by value or by its address, a list, a map,
    or memory. C++ reads or copies such a thing when the object is
    made, as 'QRect(p, size)' copies 'p', and may do more with it, as a
    'QTreeWidgetItem' joins its tree. One handed numbers, text and
    enums alone, which do not change, reads nothing Python may change.
    Whether the object is then made at once is for '_isMadeAtOnce' to
    say.
    """
    for parameter in function['parameters']:
      if parameter.get('memory'):
        return True
      passed = parameter['passed']
      if any(word in passed for word in cls.__read_object_words__):
        return True
    return False

  def _isMadeAtOnce(self, function: Record) -> bool:
    """
    Says whether a constructor makes the C++ object in '__init__': in
    Qt's application, or a class built on it, and in a class Qt
    watches, as 'CuteMixin._noteCreation' makes the object of each at
    once; else where '_readsAtCreation' says so, in a class whose C++
    objects Python removes, by the ritual 'getDeleteRitual' names.

    Python never removes a C++ object of any other class. What its
    destructor undoes would then last for good: the block of a
    'QSignalBlocker', the lock of a 'QReadLocker', the saved state of
    a 'QPainterStateGuard'. So such an object waits for the first use,
    and is not made at all where it is never used.
    """
    viewer = self.getViewer()
    if viewer.isApplication() or self._isWatched():
      return True
    if viewer.getDeleteRitual() is None:
      return False
    return self._readsAtCreation(function)

  def _isWatched(self) -> bool:
    """Says whether the class is Qt's QObject or built on it, so that Qt
    watches its C++ objects."""
    viewer = self.getViewer()
    className = viewer.getClassName()
    if className == WATCHED_NAME:
      return True
    ancestors = viewer.getDependencyTree().getAncestors(
        className, viewer.getPartName())
    return WATCHED_NAME in [name for _, name in ancestors]

  def _findGivenAnnotation(self, function: Record) -> str:
    """Gives the annotation of what a function gives back: its result,
    then each number or text Qt left, in a tuple when more than one."""
    gives = function['gives']
    annotation = 'None' if gives is None else gives['annotation']
    if function.get('inPlace'):
      #  'a += b' gives 'a' itself back, in C++ and in Python.
      annotation = self.getViewer().getLocalName()
    changed = self._findChanged(function)
    if not changed:
      return annotation
    shown = [p['annotation'] for p in changed]
    if annotation != 'None':
      shown.insert(0, annotation)
    if len(shown) == 1:
      return shown[0]
    return 'Tuple[%s]' % ', '.join(shown)

  @staticmethod
  def _writeFallback(pythonName: str) -> List[str]:
    """
    Gives the lines of the function that answers, at a name Python asks
    one side of an operator for, a call no signature takes.

    Python has a word for that answer: 'NotImplemented'. Python then
    asks the other side, and when that cannot either, 'a + b' raises
    'TypeError' and 'a == b' is False. It stands where the door stands
    at every other overloaded name.
    """
    return [
        '',
        '  @overload.fallback',
        '  def %s(self, *args: object) -> object:' % pythonName,
        '    """',
        '    Tells Python that no function of this name takes what it was',
        "    handed, with Python's own word for it. Python then asks the",
        '    other side of the operator.',
        '    """',
        '    return NotImplemented',
    ]

  @staticmethod
  def _writeShape(indent: str, shape: Any) -> List[str]:
    """Gives the lines of one thing a function gives or takes, as the
    table of functions to take over holds it, on two lines when one
    would be too long."""
    line = '%s%r,' % (indent, (*shape,))
    if len(line) <= _width():
      return [line]
    word, how, where = shape
    return [
        '%s(%r, %r,' % (indent, word, how),
        '%s %r),' % (indent, where),
    ]

  def _findCuteFunction(self, overridable: Record) -> Any:
    """
    Gives the cute function of the class that calls a function Qt calls
    itself, as 'ClassGenerator.getFunctions' has it: the one of the same
    ritual, or of the ritual running just the class's own. None where
    the class has none: the function of Qt is left out, or another of
    its name takes in Python what it would take.
    """
    rituals = ('ritual%s' % overridable['key'],
               'ritual_own%s' % overridable['key'])
    for function in self.getViewer().getFunctions():
      if function['kind'] != 'method':
        continue
      if function['plan']['ritualName'] in rituals:
        return function
    return None

  def _findTakenShapes(self, overridable: Record) -> Any:
    """
    Says how a function Qt calls itself is handed to the function a
    class of a program writes in its place, and taken back from it, as
    the table '__virtual_functions__' writes it: what it gives and each
    thing it takes, as (its word in a sigil, what it is, where it is
    found).

    Where Qt hands memory or a number it takes back, the cute function
    of the same ritual says how, so that the function a program writes
    has its very shape; see 'FunctionPlan.findHandedWords'. Anything
    else is said by its type alone, as a type expert of RitualGenerator
    hands it over; see 'ClassGenerator.findHandedWhere'.

    Returns
    -------

    Any
      None where something of it cannot be handed to Python: a type
      Python has no class for, or memory or a number Qt takes back of a
      function the class has no cute function for. Else what it gives,
      and a tuple of what it takes.

    Raises
    ------

    ValueError
      The cute function and the type experts disagree on how many things
      Qt hands, or on what one of them is.
    """
    key = overridable['key']
    if self.__taken_shapes__ is None:
      self.__taken_shapes__ = dict()
    if key in self.__taken_shapes__:
      return self.__taken_shapes__[key]
    viewer = self.getViewer()
    shapes = [overridable['gives'], *overridable['takes']]
    words = [('', '', -1)] * len(shapes)
    function = self._findCuteFunction(overridable)
    if function is not None:
      gives, takes = FunctionPlan.findHandedWords(function)
      if len(takes) != len(shapes) - 1:
        infoSpec = """The cute function '%s' takes %d things of Qt's
        '%s', and the Cute++ class hands %d."""
        info = infoSpec % (function['pythonName'], len(takes),
                           overridable['function'], len(shapes) - 1)
        raise ValueError(' '.join(info.split()))
      words = [(gives, '', -1), *takes]
    turned = []  # type: List[Tuple[str, str, str]]
    for (word, how, what), (handed, third, _) in zip(shapes, words):
      if handed:
        if how not in self.__memory_words__[handed]:
          infoSpec = """The cute function of Qt's '%s' hands '%s' where
          the Cute++ class hands '%s' of '%s'."""
          info = infoSpec % (overridable['function'], handed, how, what)
          raise ValueError(' '.join(info.split()))
        if handed == 'number given back':
          #  The type of C of the number, as the type expert has it.
          third = what
        turned.append((word, handed, third))
        continue
      where = None
      if how not in self.__memory_words__:
        where = viewer.findHandedWhere(how, what)
      if where is None:
        self.__taken_shapes__[key] = None
        return None
      turned.append((word, how, where))
    found = (turned[0], (*turned[1:],))
    self.__taken_shapes__[key] = found
    return found

  def _findTakingTable(self) -> Any:
    """Gives the functions Qt calls itself that the class is the first
    to declare and that can be handed to Python, by name, each as the
    table '__virtual_functions__' writes it: its key, what it gives, and
    what it takes; see '_findTakenShapes'."""
    viewer = self.getViewer()
    className = viewer.getClassName()
    table = collections.OrderedDict()  # type: Dict[str, List[Any]]
    for function in viewer.getRitualGenerator().getOverridable():
      if function['rootOwner'] != className:
        continue
      shapes = self._findTakenShapes(function)
      if shapes is None:
        continue
      table.setdefault(function['name'], []).append(
          (function['key'], shapes[0], shapes[1]))
    return table

  def _writeTakingOver(self) -> List[str]:
    """
    Gives the lines of the class body that say which ritual hands a
    Python function over to an object of the class, and which
    functions Qt calls itself that the class is the first to declare,
    so that a class of a program built on it can write them anew.
    """
    viewer = self.getViewer()
    generator = viewer.getRitualGenerator()
    className, lines = viewer.getClassName(), []  # type: str, List[str]
    for plan in generator.getWritten():
      if plan['kind'] != 'take':
        continue
      infoSpec = """A C++ %s Python makes is of a Cute++ class, in
      which Python can take functions over. This ritual hands one over;
      see 'CuteMixin._takeOver'."""
      lines.append('')
      lines.extend(self._wrapWords(infoSpec % className, '  #  '))
      lines.append("  __take_ritual__ = '%s'" % plan['ritualName'])
    table = self._findTakingTable()
    lines.extend(self._writeLeftOutVirtuals(table))
    if not table:
      return lines
    infoSpec = """The functions Qt calls itself that %s is the first to
    declare. A class of a program built on it can write one anew, and
    Qt then calls that. For each name: the key C++ knows the function
    by, what it gives, and what it takes."""
    lines.append('')
    lines.extend(self._wrapWords(infoSpec % className, '  #  '))
    lines.append('  __virtual_functions__ = {')
    for name, variants in table.items():
      lines.append("      '%s': (" % name)
      for key, gives, takes in variants:
        room = _width() - 14
        pieces = [key[at:at + room] for at in range(0, len(key), room)]
        #  A key too long for the line is written in pieces, which
        #  Python reads as one text.
        lines.append("          ('%s'" % pieces[0])
        lines.extend("           '%s'" % piece for piece in pieces[1:])
        lines[-1] = '%s,' % lines[-1]
        lines.extend(self._writeShape('           ', gives))
        if not takes:
          lines.append('           ()),')
          continue
        lines.append('           (')
        for take in takes:
          lines.extend(self._writeShape('               ', take))
        lines.append('           )),')
      lines.append('      ),')
    lines.append('  }')
    return lines

  def _writeLeftOutVirtuals(self, table: Any) -> List[str]:
    """
    Gives the lines of the class body that name the functions Qt calls
    itself which the class is the first to declare and of which none
    of that name can be handed to Python yet, each as Qt declares it.
    'CuteMixin._refuseLeftOut' refuses a class of a program that writes
    one of them anew: Qt would never call what it wrote.

    Parameters
    ----------

    table : Any
      The functions of the class that can be handed to Python, by
      name, as '_writeTakingOver' gathered them.
    """
    viewer = self.getViewer()
    generator = viewer.getRitualGenerator()
    leftOut = collections.OrderedDict()  # type: Dict[str, List[str]]
    for virtual in generator.getDeclaredVirtuals():
      if virtual['name'] not in table:
        leftOut.setdefault(virtual['name'], []).append(virtual['written'])
    if not leftOut:
      return []
    infoSpec = """The functions Qt calls itself that %s is the first to
    declare and that cannot be handed to Python yet, each as Qt
    declares it. A class of a program that writes one of them anew is
    refused, since Qt would never call what it wrote; see
    'CuteMixin._refuseLeftOut'."""
    lines = ['']
    lines.extend(self._wrapWords(infoSpec % viewer.getClassName(), '  #  '))
    lines.append('  __virtual_left_out__ = {')
    for name, declarations in leftOut.items():
      lines.append("      '%s': (" % name)
      for written in declarations:
        #  A declaration too long for the line is written in pieces,
        #  which Python reads as one text.
        pieces, room = [], _width() - 13  # type: List[str], int
        while len(written) > room:
          cut = written.rfind(' ', 0, room) + 1 or room
          pieces.append(written[:cut])
          written = written[cut:]
        pieces.append(written)
        lines.extend("          '%s'" % piece for piece in pieces)
        lines[-1] = '%s,' % lines[-1]
      lines.append('      ),')
    lines.append('  }')
    return lines

  @staticmethod
  def _findUnsupportedSection(name: str) -> str:
    """Gives the section of the class body the function standing at a
    name with no cute function yet is written in."""
    return 'CONSTRUCTORS' if name == '__init__' else 'PUBLIC METHODS'

  @staticmethod
  def _writeText(text: str, indent: str) -> List[str]:
    """
    Gives a text as Python writes it, as pieces in double quotes on
    lines of their own, each line at most as long as a line may be
    right now. Python reads pieces side by side as one text. A piece
    ends after a space where it can, and a word longer than a line is
    cut.
    """
    room = _width() - len(indent) - 2
    pieces, piece = [], ''  # type: List[str], str
    for word in re.findall(r'\S+\s*', text):
      #  Each word as it stands between the quotes, so that what is
      #  measured is what is written.
      word = word.replace('\\', '\\\\').replace('"', '\\"')
      while len(piece) + len(word) > room:
        if piece:
          pieces.append(piece)
          piece = ''
          continue
        cut = room
        #  A cut never parts a backslash from what it stands before.
        while (len(word[:cut]) - len(word[:cut].rstrip('\\'))) % 2:
          cut -= 1
        pieces.append(word[:cut])
        word = word[cut:]
      piece = '%s%s' % (piece, word)
    if piece or not pieces:
      pieces.append(piece)
    return ['%s"%s"' % (indent, piece) for piece in pieces]

  def _writeUnsupported(self, name: str, reasons: Any) -> List[str]:
    """
    Gives the lines of the function standing at a name of Qt that has
    no cute function yet, which raises 'NotImplementedError'. It is a
    staticmethod, so that it is the same through the class and through
    an object. Its docstring names each function of Qt at the name, as
    Qt declares it, and why it has none, and so does what it raises.

    Parameters
    ----------

    name : str
      The name, as Python has it, as 'nativeEvent'.

    reasons : Any
      For each function of Qt at the name: the function as C++ writes
      it, and the reason in words.
    """
    viewer = self.getViewer()
    lines = ['  @staticmethod', '  def %s(*__, **_) -> Never:' % name]
    docstring = ['    """']
    first, later = ('    ', '    ') if len(reasons) == 1 else (
        '    - ', '      ')
    said = []  # type: List[str]
    for shown, reason in reasons:
      info = "Qt's '%s': %s." % (shown, reason)
      said.append(info)
      docstring.extend(self._wrapCpp(info, first, later))
    docstring.append('    """')
    if len(docstring) == 3 and len(docstring[1]) <= 70:
      docstring = ['    """%s"""' % docstring[1].strip()]
    lines.extend(docstring)
    info = "'%s.%s' has no cute function yet. %s" % (
        viewer.getDottedName(), name, ' '.join(said))
    alone = self._writeText(info, '')
    whole = '    raise NotImplementedError(%s)' % alone[0]
    if len(alone) == 1 and len(whole) <= _width():
      lines.append(whole)
      return lines
    lines.append('    raise NotImplementedError(')
    lines.extend(self._writeText(info, '        '))
    if len(lines[-1]) < _width():
      lines[-1] = '%s)' % lines[-1]
    else:
      lines.append('    )')
    return lines

  def _findOwnPure(self, function: Record) -> Any:
    """
    Gives the function Qt leaves open that a function of the class
    calls, as 'CuteClassExpert.getOverridable' has it: one the class is
    the first to declare '= 0', which Python can take over. None for
    any other function.
    """
    if function['kind'] != 'method':
      return None
    generator = self.getViewer().getRitualGenerator()
    className = self.getViewer().getClassName()
    ritualName = function['plan']['ritualName']
    for overridable in generator.getOverridable():
      if not overridable['pure'] or overridable['owner'] != className:
        continue
      if ritualName == 'ritual%s' % overridable['key']:
        return overridable
    return None

  def _isAbstract(self, function: Record) -> bool:
    """
    Says whether a function is an abstract method of the class: one Qt
    leaves for every class built on this one to write, and which Python
    can write, Qt calling what Python wrote; see '_findOwnPure'. It is
    declared with cutienator's '@AbstractCute', which is worktoy's
    '@abstract' with a body, so no object is made of the cute class, nor
    of a class of a program built on it that leaves it unwritten, as Qt
    makes none of its class: 'QValidator.validate'. Its body is the
    call to Qt, which runs on an eldritch object, one Qt made of a class
    of its own that writes the method in C++: 'rowCount' of the model
    'QListWidget.model' gives; see '_writeFunction'.

    One whose shape has a word of memory or of a number Qt takes back,
    see '_hasMemoryWords', is one only where no cute class built on the
    class writes it anew taking other signatures than it declares, see
    '_findWrittenApart': worktoy would leave such a class abstract, and
    make none of it. It is then an ordinary cute function, which raises
    'NotImplementedError' on an object of a Cute++ class, where Qt has
    no function of its own to run: 'QIODevice.writeData', which
    'QLocalSocket' writes taking text and a number.
    """
    overridable = self._findOwnPure(function)
    if overridable is None:
      return False
    if not self._hasMemoryWords(overridable):
      return True
    return False if self._findWrittenApart(function) else True

  def _hasMemoryWords(self, overridable: Record) -> bool:
    """Says whether the shape of a function Qt calls itself, as
    '_findTakenShapes' gives it, has a word of memory or of a number Qt
    takes back."""
    shapes = self._findTakenShapes(overridable)
    if shapes is None:
      return False
    return any(how in self.__memory_words__
               for _, how, _ in (shapes[0], *shapes[1]))

  def _findDeclaredSignatures(self, function: Record) -> List[Any]:
    """
    Gives the signatures an abstract method with a word of memory or of
    a number Qt takes back is declared with, each with its key, as
    'ClassGenerator.getFunctions' keys one: those taking every argument
    the method a class of a program writes is handed, see
    '_getSignatures'. A waiting class is written 'object' in them: a
    signature naming one would hide the declaration from worktoy's
    'ABCMeta' as the class is made, and no object would be refused; see
    'WAIT'. A signature taking None where another takes 'object' is not
    written again.

    Raises
    ------

    ValueError
      The method has no signature taking every argument.
    """
    parameters = [p for p in function['parameters'] if not p.get('hidden')]
    pairs = []  # type: List[Tuple[Tuple[str, ...], Tuple[str, ...]]]
    for shown, key in zip(function['signatures'], function['signatureKeys']):
      if len(shown) != len(parameters):
        continue
      shown, key = [*shown], [*key]
      for place, parameter in enumerate(parameters):
        if parameter['late'] and shown[place] != 'NoneType':
          shown[place], key[place] = 'object', 'object'
      pair = ((*shown,), (*key,))
      if pair not in pairs:
        pairs.append(pair)
    declared = []  # type: List[Tuple[Tuple[str, ...], Tuple[str, ...]]]
    for shown, key in pairs:
      wider = [
          (*shown[:place], 'object', *shown[place + 1:])
          for place, entry in enumerate(shown) if entry == 'NoneType']
      if not any(other in wider for other, _ in pairs):
        declared.append((shown, key))
    if not declared:
      infoSpec = """The abstract method '%s' has no signature taking all
      of its %d arguments: %s."""
      info = infoSpec % (
          function['pythonName'], len(parameters), function['signatures'])
      raise ValueError(' '.join(info.split()))
    return declared

  def _findWrittenApart(self, function: Record) -> List[str]:
    """
    Gives the cute classes built on the class that write a function Qt
    leaves open anew taking other signatures than its abstract
    declaration with a word of memory or of a number Qt takes back, see
    '_findDeclaredSignatures', or none at all: each class Qt has that
    declares a function of the name itself, and whose cute class does
    not take each of those signatures at the name. worktoy would leave
    such a class abstract, though Qt makes objects of it. A class whose
    cute class cannot be written is stood in for, and is built on
    nothing: it is no such class.
    """
    name = function['pythonName']
    if self.__written_apart__ is None:
      self.__written_apart__ = dict()
    if name in self.__written_apart__:
      return self.__written_apart__[name]
    viewer = self.getViewer()
    tree = viewer.getDependencyTree()
    declared = {key for _, key in self._findDeclaredSignatures(function)}
    cuteNames = frozenset(viewer.getCuteNames())
    cppName = function['plan']['name']
    apart = []  # type: List[str]
    for partName, className in tree.getDescendants(
        viewer.getClassName(), viewer.getPartName()):
      if (partName, className) not in cuteNames:
        continue
      record = tree.getClassRecord(className, partName)
      if not any(
          isinstance(member, dict) and member.get('name') == cppName
          and member.get('kind') == 'CXXMethodDecl'
          for member in record.get('inner', ())):
        continue
      signatures = self._findSignaturesOf(partName, className)
      if signatures is None:
        continue
      if not declared <= signatures.get(name, set()):
        apart.append(className)
    self.__written_apart__[name] = apart
    return apart

  def _findSignaturesOf(self, partName: str, className: str) -> Any:
    """
    Gives, for a cute class built on the class, the keys of the
    signatures its functions called on an object take, by the name of
    the function, as its 'ClassGenerator' decides them; None where its
    cute class cannot be written: the class run stands in for such a
    class, and the stand-in is built on nothing. Each class is looked at
    once.
    """
    if self.__built_on__ is None:
      self.__built_on__ = dict()
    key = (partName, className)
    if key in self.__built_on__:
      return self.__built_on__[key]
    viewer = self.getViewer()
    other = type(viewer)()
    other.setDependencyTree(viewer.getDependencyTree())
    other.setPartName(partName)
    other.setClassName(className)
    other.setCuteNames(*viewer.getCuteNames())
    signatures = dict()  # type: Dict[str, Set[Tuple[str, ...]]]
    try:
      functions = other.getFunctions()
    except Exception:  # NOQA, what the class run stands in for
      self.__built_on__[key] = None
      return None
    for function in functions:
      if function['kind'] == 'method':
        signatures.setdefault(function['pythonName'], set()).update(
            function['signatureKeys'])
    self.__built_on__[key] = signatures
    return signatures

  def _getSignatures(self, function: Record) -> List[List[str]]:
    """
    Gives the signatures written over a function as '@overload'. An
    abstract method has only those taking every argument: Qt calls it
    with all of them, and worktoy holds each signature to a function
    taking exactly as many, a default playing no part, so
    'QGraphicsItem.paint' declares no form leaving out 'widget'. One
    with a word of memory or of a number Qt takes back is declared as
    '_findDeclaredSignatures' says.

    Raises
    ------

    ValueError
      An abstract method has no signature taking every argument.
    """
    signatures = function['signatures']
    if not self._isAbstract(function):
      return signatures
    if self._hasMemoryWords(self._findOwnPure(function)):
      return [shown for shown, _ in self._findDeclaredSignatures(function)]
    count = len([p for p in function['parameters'] if not p.get('hidden')])
    whole = [s for s in signatures if len(s) == count]
    if not whole:
      infoSpec = """The abstract method '%s' has no signature taking all
      of its %d arguments: %s."""
      info = infoSpec % (function['pythonName'], count, signatures)
      raise ValueError(' '.join(info.split()))
    return whole

  def _findHandedAnnotations(self, function: Record) -> Dict[int, str]:
    """Gives, for an abstract method with a word of memory, the
    annotation of each parameter handed memory, by its place among the
    parameters: what the method a class of a program writes is handed
    there, as 'Optional[int]' for an address; see
    '__handed_annotations__'. Empty for any other function."""
    if not self._isAbstract(function):
      return dict()
    if not self._hasMemoryWords(self._findOwnPure(function)):
      return dict()
    _, takes = FunctionPlan.findHandedWords(function)
    return {
        place: self.__handed_annotations__[word]
        for word, _, place in takes if word in self.__handed_annotations__}

  def _findHandedWords(self, function: Record) -> Dict[int, str]:
    """
    Gives, for an abstract method with a word of memory, what its
    docstring says of each parameter handed memory, or the length of
    memory, by its place among the parameters: what the method a class
    of a program writes is handed there; see 'CuteMixin._turnMemory'.
    Empty for any other function.
    """
    if not self._findHandedAnnotations(function):
      return dict()
    parameters = function['parameters']
    _, takes = FunctionPlan.findHandedWords(function)
    found = dict()  # type: Dict[int, str]
    for word, third, place in takes:
      name = parameters[place]['name']
      length = '' if not third else parameters[takes[int(third)][2]]['name']
      if third and takes[int(third)][0] != 'length':
        #  The length, an argument of its own.
        found[takes[int(third)][2]] = "How many bytes '%s' holds." % name
      if word == 'memory':
        found[place] = """The address Qt hands, a whole number, as a
        'c_void_p' of ctypes holds it. None where Qt hands no address."""
      elif word == 'chars':
        found[place] = """The text Qt hands as C has it, up to its zero
        byte, read as UTF-8. None where Qt hands no text."""
      elif word == 'bytes' and takes[int(third)][0] == 'length':
        found[place] = """The bytes Qt hands, a copy of all of them."""
      elif word == 'bytes':
        found[place] = """The bytes Qt hands, a copy of as many as '%s'
        says.""" % length
      elif word == 'buffer':
        infoSpec = """The memory Qt lends to be filled: a writable
        memoryview of as many bytes as '%s' says, as '%s[:3] = b"abc"'
        fills it. What it holds is written into Qt's memory as the method
        returns, and the view is released: kept after the call it raises
        'ValueError', and a view made of it and kept, as '%s[2:]', has the
        call refused with 'BufferError'. None where Qt hands no memory."""
        found[place] = infoSpec % (length, name, name)
    return {place: ' '.join(words.split()) for place, words in found.items()}

  def _findHandedTyping(self) -> Set[str]:
    """Gives the names of 'typing' the annotations of '_writeDef' name
    beyond those 'ClassGenerator' noted: 'Optional' where an abstract
    method of the class, or of a class written inside it, is handed an
    address, text or memory to fill, which may be none."""
    viewer = self.getViewer()
    for function in viewer.getFunctions():
      handed = self._findHandedAnnotations(function).values()
      if any(one.startswith('Optional[') for one in handed):
        return {'Optional'}
    for generator in viewer.getInnerGenerators():
      if generator._createClassText()._findHandedTyping():
        return {'Optional'}
    return set()

  def _writeOpenWords(self, apart: List[str]) -> str:
    """Gives what the docstring of a function Qt leaves open that is no
    abstract method says of it; see '_isAbstract'."""
    viewer = self.getViewer()
    names = ["'%s'" % name for name in apart]
    named = names[0] if len(names) == 1 else '%s and %s' % (
        ', '.join(names[:-1]), names[-1])
    infoSpec = """In Qt it is an abstract method: a class built on %s
    writes it, and Qt calls what it wrote, in the shape of this
    function. It is no worktoy '@abstract': %s, built on %s, %s it
    anew taking other signatures, or none, which that would leave
    abstract. So a class
    of a program leaving it unwritten is made, and its C++ object
    answers Qt with what the type of the answer is made of from
    nothing."""
    className = viewer.getLocalName()
    return ' '.join((infoSpec % (
        className, named, className,
        'writes' if len(names) == 1 else 'write')).split())

  def _leavesOut(self, function: Record) -> bool:
    """Says whether an argument of a function may be left out, as Qt
    fills it in: never for an abstract method, see '_getSignatures'."""
    if self._isAbstract(function):
      return False
    return True if len(function['signatures']) > 1 else False

  def _hasAbstract(self) -> bool:
    """Says whether the class, or a class Qt writes inside it, declares
    an abstract method, which brings in 'AbstractCute': the file of
    'QAccessible' brings it in for 'QAccessible.ActivationObserver'."""
    viewer = self.getViewer()
    if any(self._isAbstract(function)
           for function in viewer.getFunctions()):
      return True
    for generator in viewer.getInnerGenerators():
      if generator._createClassText()._hasAbstract():
        return True
    return False

  def _writeFunction(self, function: Record) -> List[str]:
    """
    Gives every line of one function of the class body. An abstract
    method, see '_isAbstract', is declared with '@AbstractCute' over the
    body of any other function, the call to Qt: it runs on an eldritch
    object, whose class of Qt writes the method in C++, and refuses an
    object of a Cute++ class, where Qt has no function of its own to
    run; see '_writeBody'.
    """
    if self._isAbstract(function):
      written = self._writeDef(function)
      at = max(index for index, line in enumerate(written)
               if line.startswith('  def '))
      written.insert(at, '  @AbstractCute')
      return [
          *written, *self._writeDocstring(function),
          *self._writeBody(function),
      ]
    lines = [
        *self._writeDef(function), *self._writeDocstring(function),
        *self._writeBody(function),
    ]
    if function.get('fallbackAfter'):
      lines.extend(self._writeFallback(function['pythonName']))
    return lines

  def _findTwins(self) -> List[Record]:
    """
    Gives the bound twin of each name that has static functions beside
    functions of the object, in the order of the names.

    C++ lets a static function be called through an object, as
    'info.exists(path)', and through the class. worktoy reaches the
    static functions of a name through the class alone where the name
    has functions of the object too. So the cute class declares, beside
    them, one function of the object at the name, the twin, taking each
    signature of the static functions and handing the call on to them
    through the cute class, as the class calls them.

    A signature a function of the object at the name takes every call
    of gets no twin: that one takes the call through an object, as two
    declarations of C++ that Python cannot tell apart; see
    '_takesEvery'. worktoy asks the class of an argument exactly before
    it asks 'isinstance', so a twin given '(int)' beside a function of
    the object given '(object)' would take the call 'meta.create(5)'
    meant for the address the function of the object takes. Nor does a
    name a hand keeps get a twin; see 'ClassGenerator.getKeptNames'.

    Returns
    -------

    List[Record]
      For each twin: 'pythonName', the name; 'statics', the static
      functions it hands calls to, in order; 'signatures', the
      signatures it is given, in the order they are written over those;
      'last', the function of the name written last, which the twin
      stands right after.
    """
    viewer = self.getViewer()
    kept = viewer.getKeptNames()
    byName = collections.OrderedDict()  # type: Dict[str, List[Record]]
    for function in viewer.getFunctions():
      if function['kind'] == 'constructor':
        continue
      byName.setdefault(function['pythonName'], []).append(function)
    twins = []  # type: List[Record]
    for pythonName, group in byName.items():
      statics = [f for f in group if f['kind'] == 'static method']
      bound = [f for f in group if f['kind'] != 'static method']
      if not statics or not bound or pythonName in kept:
        continue
      #  A signature goes by the classes it takes, whatever names the
      #  file writes them by.
      taken = set()  # type: Set[Tuple[Any, ...]]
      for function in bound:
        written = self._getSignatures(function)
        taken.update(
            key for signature, key in zip(
                function['signatures'], function['signatureKeys'])
            if signature in written)
      boundKeys = [*taken]
      handed, signatures = [], []  # type: List[Record], List[List[str]]
      for function in statics:
        pairs = zip(function['signatures'], function['signatureKeys'])
        fresh = [
            (s, k) for s, k in pairs if k not in taken and not any(
                self._takesEvery(one, k) for one in boundKeys)]
        if not fresh:
          continue
        taken.update(key for _, key in fresh)
        handed.append(function)
        signatures.extend(signature for signature, _ in fresh)
      if handed:
        twins.append(dict(
            pythonName=pythonName, statics=handed, signatures=signatures,
            last=group[-1]))
    return twins

  def _takesEvery(
      self,
      bound: Tuple[str, ...],
      static: Tuple[str, ...],
  ) -> bool:
    """
    Says whether a signature of a function of the object takes every
    call a signature of a static function of its name takes, both by the
    classes they take, as 'ClassGenerator.getFunctions' keys them: they
    take as many arguments, and at each place the first takes 'object',
    the same class, or a class of Qt the class of the second is built
    on, as the dependency tree has it. None is a class as any other
    there: 'object' takes it, and so does 'NoneType'.
    """
    if len(bound) != len(static):
      return False
    viewer = self.getViewer()
    tree, partName = viewer.getDependencyTree(), viewer.getPartName()
    for one, other in zip(bound, static):
      if one == other or one == 'object':
        continue
      if not (one.startswith('class ') and other.startswith('class ')):
        return False
      try:
        base = tree.getClassKey(one[len('class '):], partName)
        ancestors = tree.getAncestors(other[len('class '):], partName)
      except LookupError:
        return False
      if base not in ancestors:
        return False
    return True

  def _writeTwin(self, twin: Record) -> List[str]:
    """
    Gives every line of the bound twin of a name, as '_findTwins'
    gives it: one function of the object given each signature of the
    static functions, which hands the call, as it came, to the cute
    class, and gives what the static function gives.

    The call goes to the cute class by the name the file reaches it by,
    and not to the class of the object: a class of a program built on
    the cute class may write the name anew as a plain method that hands
    its calls on with 'super()', which leads to the twin, and the class
    of the object would hand the call back to that method, with the
    first argument in the place of the object.
    """
    viewer = self.getViewer()
    pythonName, statics = twin['pythonName'], twin['statics']
    lines = self._writeOverloads(twin['signatures'])
    annotations = []  # type: List[str]
    for function in statics:
      annotation = self._findGivenAnnotation(function)
      if annotation not in annotations:
        annotations.append(annotation)
    given = annotations[0] if len(annotations) == 1 else 'object'
    whole = '  def %s(self, *args: object, **kwargs: object) -> %s:' % (
        pythonName, given)
    if len(whole) <= _width():
      lines.append(whole)
    else:
      lines.extend((
          '  def %s(' % pythonName, '      self,', '      *args: object,',
          '      **kwargs: object,', '  ) -> %s:' % given))
    shown = [
        "Qt's '%s'" % (plan if plan.startswith('static ') else (
            'static %s' % plan))
        for plan in (function['plan']['function'] for function in statics)]
    infoSpec = """Qt lets a static function be called through an object as
    well as through the class. This is the same call as '%s.%s(...)',
    which calls %s"""
    called = '%s.' % shown[0] if len(shown) == 1 else 'one of:'
    info = infoSpec % (viewer.getDottedName(), pythonName, called)
    lines.append('    """')
    lines.extend(self._wrapCpp(' '.join(info.split()), '    ', '    '))
    if len(shown) > 1:
      for one in shown:
        lines.extend(self._wrapCpp(one, '    - ', '      '))
    lines.append('    """')
    called = '%s.%s' % (viewer.getDottedName(), pythonName)
    call = '    return %s(*args, **kwargs)' % called
    if len(call) <= _width():
      lines.append(call)
    else:
      lines.append('    return %s(' % called)
      lines.append('        *args, **kwargs)')
    return lines

  def _writeListSpecializations(self) -> List[str]:
    """
    Gives the lines at the end of the file that make the class of each
    specialization of a list holding the class, and collect it in 'QList'.
    The list of a class is made in the file of that class, so that there is
    one as soon as there can be an object of the class.
    """
    viewer = self.getViewer()
    generator = viewer.getRitualGenerator()
    className, lines = viewer.getClassName(), []  # type: str, List[str]
    for listed in generator.getOwnListSpecializations():
      if listed['crossing'] == 'enum':
        #  Made in the class body, right under the enum; see
        #  '_writeNames'.
        continue
      shownName, element = className, viewer.getPythonName()
      inner = listed
      while inner['crossing'] == 'list':
        #  A list of lists holds a list the lines above made, as
        #  'QList[QBarDataItem]' for 'QList<QList<QBarDataItem>>'.
        inner = inner['inner']
        element = '%s[%s]' % (inner['container'], element)
        shownName = listed['element']
      lines.extend(('', ''))
      lines.extend(self._writeSpecialization(
          generator, listed, shownName, element, ''))
    for mapped in generator.getOwnMapSpecializations():
      names = generator.getMapNames(mapped)
      rituals = {
          plan['mapRole']: plan['ritualName']
          for plan in generator.getWritten()
          if plan['kind'] == 'map' and plan['mapped'] is mapped
      }
      if any(role not in rituals for role in MAP_ROLES):
        #  The compiler refused a ritual of the kind: no kind is made.
        continue
      pattern = mapped['pattern']
      brought, spelled = [], []
      for side in (mapped['keySide'], mapped['valueSide']):
        crossing, holds = side['crossing'], side['holds']
        if crossing == 'text':
          spelled.append('str')
        elif crossing == 'number':
          spelled.append(NUMBER_SIDES.get(holds, "'%s'" % holds))
        elif holds == className:
          spelled.append(viewer.getPythonName())
        else:
          #  The other side of a specialization this file completes is a
          #  class of another file, or an enum of one: brought in here.
          top = holds if crossing != 'enum' else holds.rpartition('::')[0]
          if top != className:
            #  'getImportName' finds what to bring in for the whole name:
            #  the outer class of a nested one, the package of the
            #  namespace of one inside a namespace, as 'QtPrivate' for
            #  'QtPrivate::QSlotObjectBase'. Its first word alone may be
            #  a namespace, which the tree has no class of.
            line = self._writeBringing(top, '')
            if line not in brought:
              brought.append(line)
          spelled.append(holds.replace('::', '.'))
      infoSpec = """Qt's '%s', which '%s[%s, %s]' gives. It is completed
      here, in the file of the class whose rituals it has.""" % (
          mapped['mapType'], pattern, *spelled)
      if names:
        infoSpec = """%s Qt has a name of its own for it.""" % infoSpec
      lines.extend(('', ''))
      lines.extend(self._wrapWords(infoSpec, '#  '))
      lines.extend(brought)
      lines.append('%s%s.createSpecialization(' % (
          ''.join('%s = ' % name for name in names), pattern))
      lines.append("    %s, %s, '%s'," % (
          spelled[0], spelled[1], mapped['valueSide']['crossing']))
      if mapped['keySide']['crossing'] not in ('text', 'number'):
        lines.append("    keyCrossing='%s'," % mapped['keySide']['crossing'])
      if names:
        lines.append("    name='%s'," % names[0])
      for role in MAP_ROLES:
        lines.append("    %s='%s'," % (role, rituals[role]))
      lines.append(')')
    return lines

  def _writeSpecialization(
      self,
      generator: Any,
      listed: Record,
      shownName: str,
      element: str,
      indent: str,
  ) -> List[str]:
    """
    Gives the lines that make one specialization of a list and collect
    it in 'QList': at the end of the file for the class of the file, in
    the class body under the class or enum Qt writes inside the class
    for one of those, so that a signature further down names it.

    Parameters
    ----------

    generator : Any
      The 'RitualGenerator' that wrote the rituals of the kind.

    listed : Record
      The kind, as 'ListExpert.findListSpecialization' describes it.

    shownName : str
      The class or enum the list holds as Qt writes it.

    element : str
      The class or enum the list holds as the line names it.

    indent : str
      What each line begins with.
    """
    names = generator.getListNames(listed)
    rituals = {
        plan['listRole']: plan['ritualName']
        for plan in generator.getWritten()
        if plan['kind'] == 'list' and plan['listed'] is listed
    }
    if any(role not in rituals for role in LIST_ROLES):
      #  The compiler refused a ritual of the kind: no kind is made, and
      #  no function names it; see 'ClassGenerator._hasListRituals'.
      return []
    container = listed.get('container', 'QList')
    infoSpec = """Qt's '%s': the %s of %s, which '%s[%s]' gives. It is
    made here, so that there is one as soon as there can be a %s.""" % (
        listed['listType'], 'set' if container == 'QSet' else 'list',
        shownName, container, element, shownName)
    if names:
      infoSpec = """%s Qt has a name of its own for it.""" % infoSpec
    lines = self._wrapWords(infoSpec, '%s#  ' % indent)
    lines.append('%s%s%s.createSpecialization(' % (indent, ''.join(
        '%s = ' % name for name in names), container))
    lines.append("%s    %s, '%s'," % (indent, element, listed['crossing']))
    if names:
      lines.append("%s    name='%s'," % (indent, names[0]))
    for role in LIST_ROLES:
      lines.append("%s    %s='%s'," % (indent, role, rituals[role]))
    lines.append('%s)' % indent)
    return lines

  def _writeCopying(self) -> List[str]:
    """
    Gives '__copy__' and '__deepcopy__' for a class Python owns the C++
    objects of and can make one of by copying another: 'copy.copy' then
    makes a C++ object of its own by Qt's copy constructor, as C++ copies
    one. Without them it would copy the Python object alone, and two
    Python objects would stand for one C++ object.
    """
    viewer = self.getViewer()
    if viewer.getDeleteRitual() is None or not viewer.hasCopying():
      return []
    className, localName = viewer.getClassName(), viewer.getLocalName()
    pythonName = viewer.getPythonName()
    infoSpec = """Gives a new %s made by Qt's copy constructor: a C++
    %s of its own, which Python owns, holding what this one holds."""
    lines = ['', '  def __copy__(self) -> %s:' % pythonName, '    """']
    lines.extend(self._wrapWords(
        ' '.join((infoSpec % (className, className)).split()), '    '))
    lines.extend(('    """', '    return %s(self)' % localName, ''))
    lines.append(
        '  def __deepcopy__(self, memo: dict) -> %s:' % pythonName)
    infoSpec = """As '__copy__': C++ copies a %s whole."""
    lines.append('    """%s"""' % (infoSpec % className))
    lines.append('    return %s(self)' % localName)
    return lines

  @staticmethod
  def _writeQuoted(text: str, indent: str, end: str) -> List[str]:
    """Gives the lines of a text of Python as one argument, ended by
    'end': on one line where it fits, else in pieces Python reads as
    one text."""
    line = "%s'%s'%s" % (indent, text, end)
    if len(line) <= _width():
      return [line]
    room = _width() - len(indent) - 8
    pieces = [text[at:at + room] for at in range(0, len(text), room)]
    lines = ['%s(' % indent]
    lines.extend("%s    '%s'" % (indent, piece) for piece in pieces)
    lines[-1] = '%s)%s' % (lines[-1], end)
    return lines

  def _writeIteration(self) -> List[str]:
    """
    Gives '__iter__' for a class Qt goes through by 'begin()' and
    'end()', where the cute class has 'at' and 'size' to do the same;
    see 'ClassGenerator.getIteration'.
    """
    iteration = self.getViewer().getIteration()
    if iteration is None:
      return []
    infoSpec = """Gives each element in turn, as 'at' gives it, from
    the first up to the count 'size' gives. Qt goes through them by
    'begin()' and 'end()', whose iterators have no cute class: this
    stands in for them."""
    head = '  def __iter__(self) -> Iterator[%s]:' % iteration['annotation']
    if len(head) > _width():
      head = '  def __iter__(\n      self,\n  ) -> Iterator[%s]:' % (
          iteration['annotation'],)
    lines = ['', *head.split('\n'), '    """']
    lines.extend(self._wrapWords(' '.join(infoSpec.split()), '    '))
    lines.extend((
        '    """', '    for index in range(self.size()):',
        '      yield self.at(index)'))
    return lines

  def _writeFields(self) -> List[str]:
    """Gives the lines of the section 'NAMESPACE' that make each data
    member of Qt's class an attribute: a 'Field' of worktoy, read and
    written by the functions of the sections 'GETTERS' and 'SETTERS'."""
    viewer = self.getViewer()
    fields = viewer.getFields()
    if not fields:
      return []
    className = viewer.getClassName()
    lines = []  # type: List[str]
    infoSpec = """The data members of Qt's %s, each read and written
    by rituals of its own. A member that is a value of a class is read
    in place: what reading it gives stands for the member itself, so a
    change made through it changes this object, as in C++. One that
    cannot be changed has no function writing it, and writing it is
    refused."""
    lines.extend(self._wrapWords(infoSpec % className, '  #  '))
    for field in fields:
      maker = 'desc.Field' if 'Field' in viewer.getShadowedNames() else (
          'Field')
      lines.append('  %s = %s()' % (field['name'], maker))
    return lines

  def _writeAccessor(self, field: Record, role: str) -> List[str]:
    """Gives the function reading or writing one field, under the
    decorator of the field that names it."""
    viewer = self.getViewer()
    className = viewer.getClassName()
    function = dict(field[role], overloaded=False)
    lines = ['  @%s.%s' % (field['name'], 'GET' if role == 'getter' else (
        'SET'))]
    lines.extend(self._writeDef(function))
    shown = "%s %s::%s" % (field['shown'], className, field['cppName'])
    if role == 'getter' and field['inPlace']:
      infoSpec = """Reads Qt's data member '%s' in place: what it gives
      stands for the member itself, and a change made through it changes
      this %s. It keeps this object alive while it is held."""
      words = infoSpec % (shown, className)
    elif role == 'getter':
      words = """Reads Qt's data member '%s'.""" % shown
    else:
      infoSpec = """Writes Qt's data member '%s'. Anything but what the
      member holds is refused with 'TypeException'."""
      words = infoSpec % shown
    lines.append('    """')
    lines.extend(self._wrapWords(' '.join(words.split()), '    '))
    lines.append('    """')
    if role == 'setter':
      parameter = function['parameters'][0]
      name = parameter['name']
      if parameter['late'] and parameter['bring']:
        #  The file of the class may not be brought in yet. It is
        #  brought in here, for the test below.
        lines.append(self._writeBringing(parameter['bring'], '    '))
      if field['made']:
        #  A list or tuple of Python is made into the list of Qt.
        lines.append('    if isinstance(%s, (list, tuple)):' % name)
        lines.append('      %s = %s(%s)' % (name, field['made'], name))
      checked = field['checked']
      wanted = checked[0] if len(checked) == 1 else '(%s)' % ', '.join(
          checked)
      lines.append('    if not isinstance(%s, %s):' % (name, wanted))
      raised = "      raise TypeException('%s', %s, %s)" % (
          field['name'], name, ', '.join(checked))
      if len(raised) > _width():
        raised = "      raise TypeException(\n          '%s', %s, %s)" % (
            field['name'], name, ', '.join(checked))
      lines.append(raised)
    lines.extend(self._writeBody(function))
    return lines

  def _getClassLines(self) -> List[str]:
    """Gives the class statement and everything below it."""
    viewer = self.getViewer()
    baseName, pythonName = viewer.getBaseName(), viewer.getPythonName()
    bases = [
        viewer.getDottedName(name) for name in (
            *filter(None, (baseName,)), *viewer.getFurtherBaseNames())]
    functions = viewer.getFunctions()
    #  The bound twin of a name stands right after the last function of
    #  the name; see '_findTwins'.
    twins = {id(twin['last']): twin for twin in self._findTwins()}
    lines = []  # type: List[str]
    if not bases:
      lines.append('class %s(CuteMixin, metaclass=MetaCute):' % pythonName)
    else:
      lines.append('class %s(%s):' % (pythonName, ', '.join(bases)))
    lines.extend(self._writeClassDocstring())
    lines.extend(self._writeNames())
    for sectionName in SECTION_NAMES:
      lines.append('')
      lines.extend(self._writeBanner(sectionName))
      if sectionName == 'NAMESPACE':
        lines.append('')
        namespace = self._writeNamespace()
        fields = self._writeFields()
        if fields:
          #  The fields stand under the heading of the public variables.
          place = namespace.index('  #  Public Variables') + 1
          namespace[place:place] = fields
        lines.extend(namespace)
      if sectionName == 'Python API':
        lines.extend(self._writeCopying())
        lines.extend(self._writeIteration())
      if sectionName in ('GETTERS', 'SETTERS'):
        role = 'getter' if sectionName == 'GETTERS' else 'setter'
        for field in viewer.getFields():
          if field[role] is not None:
            lines.append('')
            lines.extend(self._writeAccessor(field, role))
      for function in functions:
        if function['section'] != sectionName:
          continue
        lines.append('')
        lines.extend(self._writeFunction(function))
        if id(function) in twins:
          lines.append('')
          lines.extend(self._writeTwin(twins[id(function)]))
      for name, reasons in viewer.getUnsupported():
        if self._findUnsupportedSection(name) != sectionName:
          continue
        lines.append('')
        lines.extend(self._writeUnsupported(name, reasons))
    return '\n'.join(lines).split('\n')

  def getParts(self) -> Record:
    """
    Gives what the file is made of, each part as its lines: 'opening',
    the docstring of the file and its license; 'heading', who wrote the
    file and from what; 'imports', the names the file brings in;
    'body', the class statement and everything below it; 'lists', the
    lists of the class made at the end of the file.

    Raises
    ------

    ValueError
      Qt writes the class inside another, so it has no file of its own.
    """
    viewer = self.getViewer()
    if viewer.isNested():
      infoSpec = """Qt writes '%s' inside another class, so it has no
      file of its own: the generator of '%s' writes it."""
      className = viewer.getClassName()
      info = infoSpec % (
          className, viewer.getCuteName().getTopClassName())
      raise ValueError(' '.join(info.split()))
    className = viewer.getClassName()
    opening = ['"""', '%s binding of the Qt C++' % className, '"""']
    opening.extend(('#  Apache-2.0 license',
                    '#  Copyright (c) 2026 Asger Jon Vistisen'))
    heading = self._getHeading()
    imports = self._writeImports()
    body = self._getClassLines()
    lists = self._writeListSpecializations()
    #  What a plan noted it would need, as 'ctypes' for a number Qt
    #  changes, may be needed nowhere: such a module is not brought in.
    if 'import ctypes' in imports and not any(
        'ctypes.' in line for line in (*body, *lists)):
      imports = [line for line in imports if line != 'import ctypes']
    return dict(
        opening=opening, heading=heading, imports=imports, body=body,
        lists=lists)

  def getStandInText(self, reason: str) -> str:
    """
    Gives the whole text of the file of a class of Qt that has no cute
    class yet: a class 'UnsupportedMeta' makes, at the name and in the
    file the cute class would have, whose docstring names the class of
    Qt and says why. Making one, or reading an attribute it lacks,
    raises NotImplementedError saying that. It is no cute class, so a
    'WAIT' for the class waits on, and 'MetaCute.getWaiting' names it;
    see the docstring of 'cutienator.cute.UnsupportedMeta'.

    Raises
    ------

    ValueError
      Qt writes the class inside another, so it has no file of its own.
    """
    viewer = self.getViewer()
    className, partName = viewer.getClassName(), viewer.getPartName()
    if viewer.isNested():
      infoSpec = """Qt writes '%s' inside another class, so it has no
      file of its own: the generator of '%s' writes it."""
      info = infoSpec % (
          className, viewer.getCuteName().getTopClassName())
      raise ValueError(' '.join(info.split()))
    pythonName = viewer.getPythonName()
    infoSpec = """%s stands in for the class '%s' of Qt, which has no
    cute class yet."""
    about = ' '.join((infoSpec % (pythonName, className)).split())
    infoSpec = """Qt's class '%s' of %s: %s"""
    said = ' '.join((infoSpec % (className, partName, reason)).split())
    lines = [
        '"""', *textwrap.wrap(about, _width()), '"""',
        '#  Apache-2.0 license',
        '#  Copyright (c) 2026 Asger Jon Vistisen',
        *self._getHeading(),
        'from __future__ import annotations',
        '',
        'from %scute import UnsupportedMeta' % self._getUp(),
        '',
        '',
        'class %s(metaclass=UnsupportedMeta):' % pythonName,
        '  """',
        *('  %s' % line for line in textwrap.wrap(said, _width() - 2)),
        '  """',
        '',
        '  #  The class of Qt this class stands in for.',
        "  __qt_class__ = '%s'" % className,
    ]
    if viewer.isShared():
      lines.append('  #  The part of Qt it is of, as another part has a '
                   'class of its name too.')
      lines.append("  __qt_part__ = '%s'" % partName)
    return '%s\n' % '\n'.join(lines)

  def getText(self) -> str:
    """
    Gives the whole text of the file, without writing it: the parts
    'getParts' gives, in order, two empty lines before the class.

    Raises
    ------

    ValueError
      Qt writes the class inside another, so it has no file of its own.
    """
    parts = self.getParts()
    lines = [*parts['opening'], *parts['heading'], *parts['imports']]
    lines.extend(('', ''))
    lines.extend((*parts['body'], *parts['lists']))
    return '%s\n' % '\n'.join(lines)

  def getNestedLines(self) -> List[str]:
    """
    Gives the class as the lines that stand in the body of the class Qt
    writes it inside, where C++, PySide6 and PyQt have it:
    'QMetaObject.Connection'. Its lines are two letters shorter, and
    stand two letters further in.
    """
    held = _width()
    _LOCAL.width = held - 2
    try:
      lines = self._getClassLines()
    finally:
      _LOCAL.width = held
    return ['  %s' % line if line.strip() else '' for line in lines]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setViewer(self, viewer: Any) -> None:
    """Sets the 'ClassGenerator' of the cute class the text is of."""
    self.__class_generator__ = viewer
