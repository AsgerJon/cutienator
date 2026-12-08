"""ListExpert says how a list of Qt crosses, and writes the rituals of
each specialization of a list."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import threading
from typing import TYPE_CHECKING

from . import CppText, TypeExpert, ValueExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]
  Handed = Tuple[str, str, Tuple[str, str, str]]
  HandedBack = Tuple[str, Tuple[str, str, str], str]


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
  around: 'getListSpecializations' goes through the whole tree once for that,
  for the maps and the data members as well, and keeps what it found
  on the tree.

  A set of Qt, as 'QSet<QUrl>', is a specialization of a list here as well:
  it crosses the same way and has rituals of the same five roles, under
  'ritual_qset_' where a list's are under 'ritual_list_'; its 'at'
  steps through the set to the place asked for.

  A list of a class Qt writes inside another, as
  'QList<QTextEdit::ExtraSelection>', is written by that class like any.
  A list of an enum, as 'QList<QLocale::Country>', by the class that
  declares the enum, an element crossing as its number; an enum of a
  namespace has no such class, and no list. A list of numbers, as
  'QList<int>', holds no class: its rituals are written by hand in
  QtCore, one specialization for each number that is one type on every
  system; see 'getNumberSpecializations'.

  A list of lists, as 'QList<QList<QBarDataItem>>', holds lists that
  cross as values do, and is written by the class the inner lists hold,
  as the inner list is; see '_findNestedSpecialization'.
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
  def usesSet(plan: Record) -> bool:
    """Says whether a ritual takes or gives a set, or is one of the
    rituals of a set itself: its file needs Qt's header of sets."""
    found = [plan.get('listed')]
    giving = plan.get('giving') or dict()
    found.append(giving.get('listed'))
    found.extend(
        a['passing'].get('listed') for a in plan.get('arguments') or ())
    return any(
        listed and listed.get('container') == 'QSet' for listed in found)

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
      if named is None or element in ListExpert.__number_specializations__:
        continue
      if element in ('void', 'char', 'QChar'):
        continue
      found.append((place, place + 1, element))
    return found

  @staticmethod
  def getNumberSpecializations() -> Dict[str, str]:
    """
    Gives the specializations of lists of numbers, under each name a header
    writes the number by: the name of the specialization, as Qt writes the
    number. Two names stand for one specialization where they are one type
    on every system, as 'uint', 'quint32' and 'QRgb'. A name that is another
    type on another system, as 'long' or 'int64_t', has no specialization:
    'long' is as wide as an address on Linux and macOS and is not on
    Windows. The rituals of these specializations are written by hand, in
    QtCore's 'q_list_of_numbers.cpp': no class holds them.
    """
    return ListExpert.__number_specializations__

  @staticmethod
  def getPlainNested() -> Tuple[str, ...]:
    """Gives the tags of the specializations of lists of lists that hold
    no class, which Qt hands around: 'QList_QString' for
    'QList<QStringList>'. Their rituals are written by hand, in QtCore's
    'q_list_of_lists.cpp'; any other such list is none."""
    return ListExpert.__plain_nested__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The specializations of lists the functions of the tree hand around are
  #  kept in a dict the tree gives for them, 'DependencyTree.getKept'. The
  #  lock keeps two threads from both going through the tree for them.
  __list_specializations_lock__ = threading.Lock()
  #  What 'findCounted' takes for an address of objects to read, for a
  #  count of them, and for the name of the count.
  __counted_address__ = re.compile(r'^const ([A-Za-z_][\w:]*) \*$')
  __count_types__ = ('int', 'qsizetype', 'uint', 'quint32', 'qint64')
  __count_name__ = re.compile(r'^(?:count|n|\w+Count|n[A-Z]\w*)$')
  #  The specializations of lists of numbers; see 'getNumberSpecializations'.
  __number_specializations__ = {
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
  #  The specializations of lists of lists written by hand; see
  #  'getPlainNested'.
  __plain_nested__ = ('QList_QString',)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('list',)

  def getListSpecializations(self) -> Dict[Tuple[str, str], Record]:
    """
    Gives every specialization of a list the functions of Qt take or give, as
    'findListSpecialization' describes it, under the part of the class it
    holds and its tag, as ('QtCore', 'QUrl'); and every specialization of a
    map, as 'MapExpert.findMapSpecialization' describes it, the same way.

    Found for you by going through every class the tree knows, once
    for each tree. The class a specialization holds writes the rituals of
    that specialization, and its cute class collects it, so each has to know
    whether some function somewhere hands such a list around.
    """
    tree = self.getGenerator().getDependencyTree()
    kept = tree.getKept('list specializations')
    with self.__list_specializations_lock__:
      if 'found' not in kept:
        kept['found'] = self._findListSpecializations()
      return kept['found']

  def getOwnListSpecializations(self) -> List[Record]:
    """Gives the specializations of lists that hold the class, as
    'QList<QUrl>' for QUrl and 'QList<QAction *>' for QAction: most classes
    none."""
    generator = self.getGenerator()
    className, partName = generator.getClassName(), generator.getPartName()
    out = []  # type: List[Record]
    for (holder, _), listed in self.getListSpecializations().items():
      if 'listType' not in listed or holder != partName:
        continue
      crossing = listed['crossing']
      if crossing in ('text', 'number') or listed.get('plain'):
        #  Written by hand, in QtCore.
        continue
      holds = listed['holds']
      if crossing == 'enum':
        #  The class that declares the enum writes its lists.
        holds = holds.rpartition('::')[0]
      if holds == className:
        out.append(listed)
    #  A list of lists is made of the list it holds, so that one comes
    #  first.
    return sorted(out, key=lambda listed: listed['listType'].count('<'))

  def getListNames(self, listed: Record) -> List[str]:
    """Gives the names Qt itself has for one specialization of a list, as
    'QModelIndexList' for 'QList<QModelIndex>': for most specializations
    none."""
    aliases = self.getGenerator()._getTypeTables()['aliases']
    out = []  # type: List[str]
    for name, meant in aliases.items():
      if not name.isidentifier():
        continue
      if meant != listed['listType']:
        #  A second name may name the list by second names of what it
        #  holds, as 'QBarDataArray' for 'QList<QBarDataRow>'.
        if listed['crossing'] != 'list' or not meant.startswith('QList<'):
          continue
        found = self.findListSpecialization(meant)
        if found is None or found['listType'] != listed['listType']:
          continue
      out.append(name)
    return sorted(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findListSpecializations(self) -> Dict[Tuple[str, str], Record]:
    """Does the going through the tree for 'getListSpecializations', which
    keeps the answer."""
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
              mark in cppType
              for mark in ('QList<', 'QVector<', 'QSet<', 'QMap<',
                           'QHash<', 'QMultiMap<', 'QMultiHash<'))
          #  A second name is looked up as C++ looks it up inside the
          #  class: in the class itself, then in each class or namespace
          #  around it, as 'Qt3DCore::QComponentVector' for the
          #  'QComponentVector' of 'Qt3DCore::QEntity::components'.
          scopes = classKey[1].split('::')
          named = bare in aliases or any(
              '::'.join((*scopes[:depth], bare)) in aliases
              for depth in range(len(scopes), 0, -1))
          if not templated and not named:
            #  A list is written 'QList<...>', or by a second name Qt
            #  has for one, as 'QStringList'. Anything else is spared
            #  the spelling out.
            continue
          spelled = other._spellOutside(cppType)
          for found in (
              other._findListSpecialization(spelled),
              other._findMapSpecialization(spelled)):
            if found is None:
              continue
            #  The specialization is under the part of the class it holds, as
            #  that class sees it: a list of QtGraphs' 'QBarSet *' is
            #  another specialization than one of QtCharts' 'QBarSet *'.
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

  def findListSpecialization(self, cppType: str) -> Optional[Record]:
    """
    Says which specialization of a list a type hands around as a value. Qt
    has one class of list for each thing a list can hold: 'QList<QUrl>',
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
      element crosses, 'value', 'address', 'text', 'enum', 'number', or
      'list' for a list of lists (see '_findNestedSpecialization');
      'holds': the class of the element, the enum, or for a number the
      name of its specialization of a list, as 'quint32' for 'QList<uint>'
      (see 'getNumberSpecializations'); 'tag': the specialization as the
      names of its rituals have it, as 'QUrl', 'QAction_ptr' and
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
    container, written = self._splitContainer(cppType)
    numberKind = self.getNumberSpecializations().get(written)
    if numberKind is not None:
      return self._withContainer(container, dict(
          listType='%s<%s>' % (container, written), element=written,
          crossing='number', holds=numberKind, tag=numberKind,
      ))
    cppType = generator._followAliases(cppType)
    container, element = self._splitContainer(cppType)
    if not container:
      return None
    #  An element written by a second name, as 'QScxmlExecutableContent::
    #  StringId' for 'qint32', is the type that name stands for. A number
    #  is known by the first name it reaches that means one type on every
    #  system; one that reaches none, as 'qptrdiff' through 'long', has
    #  no specialization.
    numberKind = self._findNumberSpecialization(element)
    if numberKind is not None:
      return self._withContainer(container, dict(
          listType='%s<%s>' % (container, element), element=element,
          crossing='number', holds=numberKind, tag=numberKind,
      ))
    element = generator._followAliases(element)
    if container == 'QList' and self._splitContainer(element)[0]:
      return self._findNestedSpecialization(element)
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
    return self._withContainer(container, dict(
        listType='%s<%s>' % (container, element), element=element,
        crossing=crossing, holds=holds, tag=tag.replace('::', '__'),
    ))

  def _findNestedSpecialization(self, element: str) -> Optional[Record]:
    """
    Says which specialization a list of lists is, as 'QList<QList<
    QBarDataItem>>', which QtGraphs names 'QBarDataArray': 'element' is
    the list it holds, as C++ writes it. An element crosses as a value
    does, by the address of its C++ list, and the class the inner list
    holds writes the rituals of the outer one too, as it writes those of
    the inner one. 'crossing' is 'list', 'holds' the class the inner list
    holds, 'inner' the inner specialization as 'findListSpecialization'
    describes it, and 'tag' the inner tag with 'QList_' first, as
    'QList_QBarDataItem'.

    A list of lists of text or numbers holds no class: the ones Qt has
    are written by hand in QtCore, see 'getPlainNested', and the others
    are none. A list of sets, or of lists of enums, is none yet.
    """
    inner = self.findListSpecialization(element)
    if inner is None or inner['container'] != 'QList':
      return None
    if inner['crossing'] == 'enum':
      return None
    tag = 'QList_%s' % inner['tag']
    plain = inner['crossing'] in ('text', 'number')
    if inner['crossing'] == 'list':
      plain = inner['plain']
    if plain and tag not in self.getPlainNested():
      return None
    return self._withContainer('QList', dict(
        listType='QList<%s>' % inner['listType'],
        element=inner['listType'], crossing='list', holds=inner['holds'],
        tag=tag, inner=inner, plain=plain,
    ))

  def _findNumberSpecialization(self, element: str) -> Optional[str]:
    """
    Gives the specialization of a list of numbers an element written by a
    second name holds: the specialization of the first name on the way
    through its second names that has one, as 'qint32' for
    'QScxmlExecutableContent::StringId'. None where no name on the way
    has a specialization.
    """
    aliases = self.getGenerator()._getTypeTables()['aliases']
    kinds = self.getNumberSpecializations()
    seen = set()  # type: Set[str]
    while element not in seen:
      seen.add(element)
      if element in kinds:
        return kinds[element]
      if element not in aliases:
        break
      element = aliases[element]
    return None

  @staticmethod
  def _splitContainer(cppType: str) -> Tuple[str, str]:
    """
    Gives the container of a type that is a list or a set of Qt,
    'QList' or 'QSet', and what it holds, as C++ writes it; two empty
    strings for any other type. 'QVector<T>' is Qt's second name for
    'QList<T>', from Qt 5, and is 'QList' here.
    """
    if cppType.startswith('QVector<'):
      cppType = 'QList<%s' % cppType[len('QVector<'):]
    for container in ('QList', 'QSet'):
      opening = '%s<' % container
      if cppType.startswith(opening) and cppType.endswith('>'):
        return container, cppType[len(opening):-1].strip()
    return '', ''

  @staticmethod
  def _withContainer(container: str, listed: Record) -> Record:
    """
    Gives a specialization its container, 'QList' or 'QSet', and the stem its
    rituals are named by: 'ritual_list_' or 'ritual_qset_' and the tag
    of what it holds. The tag of a set is the tag of what it holds with
    'QSet_' first, so a set and a list of one class are two specializations.
    """
    listed['container'] = container
    listed['stem'] = '%s_%%s_%s' % (
        'ritual_qset' if container == 'QSet' else 'ritual_list',
        listed['tag'])
    if container == 'QSet':
      listed['tag'] = 'QSet_%s' % listed['tag']
    return listed

  def claims(self, written: str, plain: str) -> bool:
    """Claims a list handed around as a value; see
    'findListSpecialization'."""
    return True if self.findListSpecialization(plain) else False

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """Says that the list crosses as a value does: by the address of
    the C++ list. The specialization is under 'listed'."""
    listed = self.findListSpecialization(plain)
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

  def handOver(
      self,
      name: str,
      written: str,
      passing: Record,
  ) -> Optional[Handed]:
    """
    A list Qt hands a function Python took over goes by the address of
    the C++ list, as a value does: the Python function gets a cute list
    standing for Qt's, for as long as the call lasts. For Python, its
    word is 'list', with the specialization of a list as C++ writes it, as
    'QList<QUrl>'; the class generator says where Python finds the
    class of that specialization.
    """
    listType = passing['className']
    taken = 'const %s *' % listType
    return taken, '&%s' % name, ('address', 'list', listType)

  def handBack(self, written: str, giving: Record) -> Optional[HandedBack]:
    """
    Python gives the address of a C++ list, of a cute list or of one
    made of a list of Python, and the function gives a copy of it. A
    function that gives a list it keeps, as 'const QStringList &',
    cannot give one made for the call.
    """
    if '&' in written:
      return None
    listType = giving['className']
    given = 'const %s *' % listType
    return given, ('address', 'list', listType), '*cuteGiven'

  @staticmethod
  def _findNeeds(listed: Record) -> Tuple[str, ...]:
    """Gives the class whose header has to be known for a list: the
    class it holds. A number needs none, and an enum is known wherever
    the function naming its list is."""
    if listed['crossing'] == 'list':
      return ListExpert._findNeeds(listed['inner'])
    if listed['crossing'] in ('number', 'enum'):
      return ()
    return (listed['holds'],)

  def planLists(self) -> List[Record]:
    """
    Works out the five rituals of each specialization of a list that holds
    the class: the one making an empty list, the one adding an element, the
    one giving how many it holds, the one giving the element at a
    place, and the one removing the list; and, of kind 'meta type', the
    ones giving its QMetaType and its QMetaSequence.
    """
    from . import RitualFileExpert
    fileExpert = self.getGenerator().getExpert(RitualFileExpert)
    plans = []  # type: List[Record]
    for listed in self.getOwnListSpecializations():
      listType, element = listed['listType'], listed['element']
      container = listed['container']
      #  A list a list of lists holds crosses as a value does.
      byValue = listed['crossing'] in ('value', 'list')
      handed = 'const %s *' % element if byValue else element
      back = '%s *' % element if byValue else element
      #  An element goes by the address of its C++ object, or, for an
      #  enum, by the number the enum is kept as.
      word = 'address'
      if listed['crossing'] == 'enum':
        word = self.getGenerator()._findPassing(element, element)['word']
      if container == 'QSet':
        #  A set has no places: the element at a place is the one its
        #  iteration reaches there.
        adding = ('void %s::insert(const %s &value)' % (listType, element),
                  'self->insert(%selement);' % ('*' if byValue else ''))
        reached = '*std::next(self->cbegin(), index)'
        shownAt = 'const %s &%s::const_iterator::operator*() const' % (
            element, listType)
      else:
        adding = ('void %s::append(const %s &value)' % (listType, element),
                  'self->append(%selement);' % ('*' if byValue else ''))
        reached = 'self->at(index)'
        shownAt = 'const %s &%s::at(qsizetype i) const' % (
            element, listType)
      shapes = (
          ('make', '%s::%s()' % (listType, container), '%s *' % listType,
           (), ('address',), 'return new %s();' % listType),
          ('add', adding[0],
           'void', (('self', '%s *' % listType), ('element', handed)),
           ('nothing', 'address', word), adding[1]),
          ('size', 'qsizetype %s::size() const' % listType, 'long long',
           (('self', 'const %s *' % listType),), ('long long', 'address'),
           'return self->size();'),
          ('at', shownAt,
           back, (('self', 'const %s *' % listType), ('index', 'long long')),
           (word, 'address', 'long long'),
           'return new %s(%s);' % (element, reached) if byValue
           else 'return %s;' % reached),
          ('drop', '%s::~%s()' % (listType, container), 'void',
           (('self', '%s *' % listType),), ('nothing', 'address'),
           'delete self;'),
      )
      for role, shown, gives, takes, sigil, line in shapes:
        plan = dict(
            ritualName=listed['stem'] % role,
            function=shown, kind='list', gives=gives, takes=takes,
            sigil=sigil, needs=(), unknownTypes=(), unsureNumbers=(),
            words=(), variadic=False, name='', arguments=(), giving=None,
            inPlace=False, listed=listed, listRole=role,
        )
        plan['text'] = fileExpert.writeRitual(plan, ['  %s' % line])
        plans.append(plan)
      #  The QMetaType of the specialization, as 'QMetaType::fromType'
      #  gives it: Qt knows 'QList<int>' by its name only once something
      #  has registered it; see 'MetaTypeExpert'.
      plan = dict(
          ritualName=listed['stem'] % 'meta_type',
          function='the QMetaType of %s, as QMetaType::fromType gives it'
                   % listType,
          kind='meta type', gives='QMetaType *', takes=(),
          sigil=('address',), needs=(), unknownTypes=(), unsureNumbers=(),
          words=(), variadic=False, name='', arguments=(), giving=None,
          inPlace=False, listed=listed,
      )
      plan['text'] = fileExpert.writeRitual(plan, [
          '  return new QMetaType(QMetaType::fromType<%s>());' % listType])
      plans.append(plan)
      #  What Qt's meta-type system knows of it as a sequence, as
      #  'QMetaSequence::fromContainer' gives it; Qt gives it at run time
      #  only for a type 'qRegisterMetaType' was called for.
      plan = dict(
          ritualName=listed['stem'] % 'meta_sequence',
          function='the QMetaSequence of %s, as '
                   'QMetaSequence::fromContainer gives it' % listType,
          kind='meta type', gives='QMetaSequence *', takes=(),
          sigil=('address',), needs=(), unknownTypes=(), unsureNumbers=(),
          words=(), variadic=False, name='', arguments=(), giving=None,
          inPlace=False, listed=listed,
      )
      plan['text'] = fileExpert.writeRitual(plan, [
          '  return new QMetaSequence(QMetaSequence::fromContainer<%s>());'
          % listType])
      plans.append(plan)
    return plans
