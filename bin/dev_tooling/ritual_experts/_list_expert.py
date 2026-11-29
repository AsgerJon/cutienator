"""ListExpert says how a list of Qt crosses, and writes the rituals of
each kind of list."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import threading
from typing import TYPE_CHECKING

from . import CppText, TypeExpert, ValueExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]


class ListExpert(TypeExpert):
  """
  Says how a list of Qt crosses: as a value does, by the address of the
  C++ list. Qt has one class of list for each thing a list can hold:
  'QList<QUrl>', 'QList<QAction *>', and 'QStringList', its second
  name for 'QList<QString>'.

  A list needs rituals of its own, which the class it holds writes:
  making an empty one, adding an element, how many it holds, the
  element at a place, and removing the list; see 'planLists'. So each
  class has to know whether some function somewhere hands a list of it
  around: 'getListKinds' goes through the whole tree once for that,
  for the maps and the data members as well, and keeps what it found
  on the tree.

  A list of a class Qt writes inside another, as
  'QList<QTextEdit::ExtraSelection>', is written by that class like any.
  A list of an enum, as 'QList<QLocale::Country>', by the class that
  declares the enum, an element crossing as its number; an enum of a
  namespace has no such class, and no list. A list of numbers, as
  'QList<int>', holds no class: its rituals are written by hand in
  QtCore, one kind for each number that is one type on every system;
  see 'getNumberKinds'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isUsedBy(plan: Record) -> bool:
    """Says whether a ritual takes or gives a list, or is one of the
    rituals of a list itself."""
    if plan['kind'] == 'list':
      return True
    giving = plan.get('giving') or dict()
    if giving.get('kind') == 'list':
      return True
    arguments = plan.get('arguments') or ()
    return any(a['passing'].get('kind') == 'list' for a in arguments)

  @staticmethod
  def findCounted(member: Record) -> List[Tuple[int, int, str]]:
    """
    Gives each place where a function takes the address of objects of
    a class together with how many there are, as 'drawPoints(const
    QPointF *points, int pointCount)': the place of the address and of
    the count among the arguments, and the class as the header writes
    it. The address is of objects to be read, 'const', and the count is
    a whole number right after it whose name says what it is: 'count',
    'n', one ending in 'Count', as 'pointCount', or one as 'nPoints'.
    An address of numbers is never taken so: OpenGL's functions count
    vectors of numbers there, not numbers.
    """
    parameters = [
        (child.get('name', ''), child['type']['qualType'])
        for child in member.get('inner', ())
        if isinstance(child, dict) and child.get('kind') == 'ParmVarDecl']
    found = []  # type: List[Tuple[int, int, str]]
    for place in range(len(parameters) - 1):
      cppType = parameters[place][1]
      countName, countType = parameters[place + 1]
      matched = ListExpert.__counted_address__.match(cppType)
      if matched is None or countType not in ListExpert.__count_types__:
        continue
      named = ListExpert.__count_name__.match(countName)
      element = matched.group(1)
      if named is None or element in ListExpert.__number_kinds__:
        continue
      if element in ('void', 'char', 'QChar'):
        continue
      found.append((place, place + 1, element))
    return found

  @staticmethod
  def getNumberKinds() -> Dict[str, str]:
    """
    Gives the kinds of list of numbers, under each name a header writes
    the number by: the name of the kind, as Qt writes the number. Two
    names stand for one kind where they are one type on every system,
    as 'uint', 'quint32' and 'QRgb'. A name that is another type on
    another system, as 'long' or 'int64_t', has no kind: 'long' is as
    wide as an address on Linux and macOS and is not on Windows. The
    rituals of these kinds are written by hand, in QtCore's
    'q_list_of_numbers.cpp': no class holds them.
    """
    return ListExpert.__number_kinds__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The kinds of list the functions of the tree hand around are kept
  #  in a dict the tree gives for them, 'DependencyTree.getKept'. The
  #  lock keeps two threads from both going through the tree for them.
  __list_kinds_lock__ = threading.Lock()
  #  What 'findCounted' takes for an address of objects to read, for a
  #  count of them, and for the name of the count.
  __counted_address__ = re.compile(r'^const ([A-Za-z_][\w:]*) \*$')
  __count_types__ = ('int', 'qsizetype', 'uint', 'quint32', 'qint64')
  __count_name__ = re.compile(r'^(?:count|n|\w+Count|n[A-Z]\w*)$')
  #  The kinds of list of numbers; see 'getNumberKinds'.
  __number_kinds__ = {
      'int': 'int', 'qint32': 'int', 'int32_t': 'int', 'GLint': 'int',
      'GLsizei': 'int',
      'qreal': 'qreal', 'double': 'qreal', 'GLdouble': 'qreal',
      'float': 'float', 'GLfloat': 'float',
      'uint': 'quint32', 'unsigned int': 'quint32', 'quint32': 'quint32',
      'uint32_t': 'quint32', 'QRgb': 'quint32', 'GLuint': 'quint32',
      'GLenum': 'quint32', 'glyph_t': 'quint32',
      'qint64': 'qint64', 'qlonglong': 'qint64', 'long long': 'qint64',
      'quint64': 'quint64', 'qulonglong': 'quint64',
      'unsigned long long': 'quint64',
      'qsizetype': 'qsizetype', 'qptrdiff': 'qsizetype',
      'short': 'qint16', 'qint16': 'qint16', 'int16_t': 'qint16',
      'GLshort': 'qint16',
      'ushort': 'quint16', 'unsigned short': 'quint16',
      'quint16': 'quint16', 'uint16_t': 'quint16', 'GLushort': 'quint16',
      'uchar': 'quint8', 'unsigned char': 'quint8', 'quint8': 'quint8',
      'uint8_t': 'quint8', 'GLubyte': 'quint8',
      'qint8': 'qint8', 'signed char': 'qint8', 'int8_t': 'qint8',
      'bool': 'bool',
  }

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('list',)

  def getListKinds(self) -> Dict[Tuple[str, str], Record]:
    """
    Gives every kind of list the functions of Qt take or give, as
    'findListKind' describes it, under the part of the class it holds
    and its tag, as ('QtCore', 'QUrl'); and every kind of map, as
    'MapExpert.findMapKind' describes it, the same way.

    Found for you by going through every class the tree knows, once
    for each tree. The class a kind holds writes the rituals of that
    kind, and its cute class collects the kind, so each has to know
    whether some function somewhere hands such a list around.
    """
    kept = self.getGenerator().getDependencyTree().getKept('list kinds')
    with self.__list_kinds_lock__:
      if 'found' not in kept:
        kept['found'] = self._findListKinds()
      return kept['found']

  def getOwnListKinds(self) -> List[Record]:
    """Gives the kinds of list that hold the class, as 'QList<QUrl>'
    for QUrl and 'QList<QAction *>' for QAction: most classes none."""
    generator = self.getGenerator()
    className, partName = generator.getClassName(), generator.getPartName()
    out = []  # type: List[Record]
    for (holder, _), listed in self.getListKinds().items():
      if 'listType' not in listed or holder != partName:
        continue
      crossing = listed['crossing']
      if crossing in ('text', 'number'):
        #  Written by hand, in QtCore.
        continue
      holds = listed['holds']
      if crossing == 'enum':
        #  The class that declares the enum writes its lists.
        holds = holds.rpartition('::')[0]
      if holds == className:
        out.append(listed)
    return out

  def getListNames(self, listed: Record) -> List[str]:
    """Gives the names Qt itself has for one kind of list, as
    'QModelIndexList' for 'QList<QModelIndex>': for most kinds none."""
    aliases = self.getGenerator()._getTypeTables()['aliases']
    return sorted(
        name for name, meant in aliases.items()
        if meant == listed['listType'] and name.isidentifier()
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findListKinds(self) -> Dict[Tuple[str, str], Record]:
    """Does the going through the tree for 'getListKinds', which keeps
    the answer."""
    generator = self.getGenerator()
    tree = generator.getDependencyTree()
    kinds = dict()  # type: Dict[Tuple[str, str], Record]
    wanted = ('CXXMethodDecl', 'CXXConstructorDecl', 'FieldDecl')
    cute = tree.getCuteNames()
    for classKey in tree.getClasses():
      if classKey not in cute:
        #  No function of Python hands its lists around.
        continue
      other = generator._getGenerator(classKey)
      aliases = other._getTypeTables()['aliases']
      for member in other._readRecord(classKey[1]).get('inner', ()):
        if member.get('kind') not in wanted:
          continue
        if member['kind'] == 'FieldDecl':
          #  A data member of a list is read and written as one.
          given = member.get('type', dict()).get('qualType', '')
        else:
          given = CppText.splitFunctionType(member['type']['qualType'])[0]
        types = [given, *(
            child['type']['qualType']
            for child in member.get('inner', ())
            if isinstance(child, dict) and child.get('kind') == 'ParmVarDecl'
        )]
        #  A list in the place of an address and a count; see
        #  'RitualGenerator._findListedMember'.
        types.extend(
            'QList<%s>' % element
            for _, _, element in self.findCounted(member))
        for cppType in types:
          bare = cppType.replace('const ', '').replace(' &', '').strip()
          templated = any(
              mark in cppType for mark in ('QList<', 'QMap<', 'QHash<'))
          if not templated and bare not in aliases:
            #  A list is written 'QList<...>', or by a second name Qt
            #  has for one, as 'QStringList'. Anything else is spared
            #  the spelling out.
            continue
          spelled = other._spellOutside(cppType)
          for found in (
              other._findListKind(spelled), other._findMapKind(spelled)):
            if found is None:
              continue
            #  The kind is under the part of the class it holds, as
            #  that class sees it: a list of QtGraphs' 'QBarSet *' is
            #  another kind than one of QtCharts' 'QBarSet *'.
            holds = found['holds']
            if found.get('crossing') == 'enum':
              #  An enum is held by the class that declares it, if any.
              holds = holds.rpartition('::')[0]
            try:
              holder = other._keyOf(holds)[0]
            except LookupError:
              holder = ''
            kinds.setdefault((holder, found['tag']), found)
    return kinds

  def findListKind(self, cppType: str) -> Optional[Record]:
    """
    Says which kind of list a type hands around as a value. Qt has one
    class of list for each thing a list can hold: 'QList<QUrl>',
    'QList<QAction *>', and 'QStringList', its second name for
    'QList<QString>'.

    Parameters
    ----------

    cppType : str
      A type with every name in full, as 'QList<QUrl>', 'const
      QList<QUrl> &' or 'QStringList'.

    Returns
    -------

    Optional[Record]
      None for a type that is no list handed around as a value, and for
      a list of something that cannot be an element yet, as a pair.
      Else 'listType': the list as C++ writes it;
      'element': what it holds, as C++ writes it; 'crossing': how one
      element crosses, 'value', 'address', 'text', 'enum' or 'number';
      'holds': the class of the element, the enum, or for a number the
      name of its kind of list, as 'quint32' for 'QList<uint>' (see
      'getNumberKinds'); 'tag': the kind as the names of its rituals
      have it, as 'QUrl', 'QAction_ptr' and
      'QTextEdit__ExtraSelection'.
    """
    if cppType.endswith(' &'):
      if not cppType.startswith('const '):
        return None
      cppType = cppType[:-2]
    if cppType.startswith('const '):
      cppType = cppType[6:]
    generator = self.getGenerator()
    cppType = cppType.strip()
    #  A number is known by the name the header gives it, as 'quint32':
    #  that name means one type on every system, where the type it ends
    #  as on this one, as 'unsigned int', may not.
    written = ''
    if cppType.startswith('QList<') and cppType.endswith('>'):
      written = cppType[len('QList<'):-1].strip()
    numberKind = self.getNumberKinds().get(written)
    if numberKind is not None:
      return dict(
          listType='QList<%s>' % written, element=written,
          crossing='number', holds=numberKind, tag=numberKind,
      )
    cppType = generator._followAliases(cppType)
    if not cppType.startswith('QList<') or not cppType.endswith('>'):
      return None
    element = cppType[len('QList<'):-1].strip()
    tables = generator._getTypeTables()
    if element == ValueExpert.getTextName():
      crossing, holds, tag = 'text', element, element
    elif element.endswith(' *') and element[:-2] in tables['classes']:
      crossing, holds = 'address', element[:-2]
      tag = '%s_ptr' % holds
    elif element in tables['copyable']:
      crossing, holds, tag = 'value', element, element
    elif element in tables['enums']:
      crossing, holds, tag = 'enum', element, element
    else:
      return None
    #  A class or enum Qt writes inside another class, as
    #  'QTextEdit::ExtraSelection', has its words joined as the file of
    #  its rituals joins them.
    return dict(
        listType='QList<%s>' % element, element=element,
        crossing=crossing, holds=holds, tag=tag.replace('::', '__'),
    )

  def claims(self, written: str, plain: str) -> bool:
    """Claims a list handed around as a value; see 'findListKind'."""
    return True if self.findListKind(plain) else False

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """Says that the list crosses as a value does: by the address of
    the C++ list. The kind is under 'listed'."""
    listed = self.findListKind(plain)
    return dict(
        kind='list', word='address', className=listed['listType'],
        listed=listed,
    )

  def writeTaken(self, name: str, written: str, passing: Record) -> Taken:
    """Qt reads the list at the address, and the header of what it
    holds has to be known for that."""
    taken = 'const %s *' % passing['className']
    return taken, '*%s' % name, self._findNeeds(passing['listed'])

  def writeGiven(self, given: str, giving: Record) -> Given:
    """A copy of the list is made here, and its address goes back."""
    className = giving['className']
    opening = 'return new %s(' % className
    return '%s *' % className, opening, '));', self._findNeeds(
        giving['listed'])

  @staticmethod
  def _findNeeds(listed: Record) -> Tuple[str, ...]:
    """Gives the class whose header has to be known for a list: the
    class it holds. A number needs none, and an enum is known wherever
    the function naming its list is."""
    if listed['crossing'] in ('number', 'enum'):
      return ()
    return (listed['holds'],)

  def planLists(self) -> List[Record]:
    """
    Works out the five rituals of each kind of list that holds the
    class: the one making an empty list, the one adding an element, the
    one giving how many it holds, the one giving the element at a
    place, and the one removing the list.
    """
    from . import RitualFileExpert
    fileExpert = self.getGenerator().getExpert(RitualFileExpert)
    plans = []  # type: List[Record]
    for listed in self.getOwnListKinds():
      listType, element = listed['listType'], listed['element']
      byValue = listed['crossing'] == 'value'
      handed = 'const %s *' % element if byValue else element
      back = '%s *' % element if byValue else element
      #  An element goes by the address of its C++ object, or, for an
      #  enum, by the number the enum is kept as.
      word = 'address'
      if listed['crossing'] == 'enum':
        word = self.getGenerator()._findPassing(element, element)['word']
      shapes = (
          ('make', '%s::QList()' % listType, '%s *' % listType, (),
           ('address',), 'return new %s();' % listType),
          ('add', 'void %s::append(const %s &value)' % (listType, element),
           'void', (('self', '%s *' % listType), ('element', handed)),
           ('nothing', 'address', word),
           'self->append(%selement);' % ('*' if byValue else '')),
          ('size', 'qsizetype %s::size() const' % listType, 'long long',
           (('self', 'const %s *' % listType),), ('long long', 'address'),
           'return self->size();'),
          ('at', 'const %s &%s::at(qsizetype i) const' % (element, listType),
           back, (('self', 'const %s *' % listType), ('index', 'long long')),
           (word, 'address', 'long long'),
           'return new %s(self->at(index));' % element if byValue
           else 'return self->at(index);'),
          ('drop', '%s::~QList()' % listType, 'void',
           (('self', '%s *' % listType),), ('nothing', 'address'),
           'delete self;'),
      )
      for role, shown, gives, takes, sigil, line in shapes:
        plan = dict(
            ritualName='ritual_list_%s_%s' % (role, listed['tag']),
            function=shown, kind='list', gives=gives, takes=takes,
            sigil=sigil, needs=(), unknownTypes=(), unsureNumbers=(),
            words=(), variadic=False, name='', arguments=(), giving=None,
            inPlace=False, listed=listed, listRole=role,
        )
        plan['text'] = fileExpert.writeRitual(plan, ['  %s' % line])
        plans.append(plan)
    return plans
