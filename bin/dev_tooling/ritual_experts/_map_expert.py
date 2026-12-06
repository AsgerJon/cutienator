"""MapExpert says how a map of Qt crosses, and writes the rituals of
each specialization of a map."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from . import TypeExpert, ValueExpert

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]
  Taken = Tuple[str, str, Tuple[str, ...]]
  Given = Tuple[str, str, str, Tuple[str, ...]]
  Handed = Tuple[str, str, Tuple[str, str, str]]
  HandedBack = Tuple[str, Tuple[str, str, str], str]


class MapExpert(TypeExpert):
  """
  Says how a map of Qt crosses: as a value does, by the address of the
  C++ map. Qt has one class of map for each type of key and value:
  'QMap<int, QVariant>', 'QHash<int, QByteArray>', and 'QVariantMap',
  its second name for 'QMap<QString, QVariant>'.

  A map needs rituals of its own, which the class of its values
  writes; see 'planMaps'. The specializations of maps the functions of the
  tree hand around are found in the same going through the tree as those of
  the lists; see 'ListExpert.getListSpecializations'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isUsedBy(plan: Record) -> bool:
    """Says whether a ritual takes or gives a map, or is one of the
    rituals of a map itself."""
    if plan['kind'] == 'map':
      return True
    giving = plan.get('giving') or dict()
    if giving.get('kind') == 'map':
      return True
    arguments = plan.get('arguments') or ()
    return any(a['passing'].get('kind') == 'map' for a in arguments)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The maps of Qt, each a pattern for one class for each type of key
  #  and value.
  __map_patterns__ = ('QMap', 'QHash', 'QMultiMap', 'QMultiHash')
  #  The specializations of maps of text and numbers alone; see
  #  'getPlainSpecializations'.
  __plain_specializations__ = (
      ('QHash', 'int', 'int'),
      ('QHash', 'int', 'QString'),
      ('QHash', 'qsizetype', 'qsizetype'),
      ('QMap', 'QString', 'QString'),
      ('QMultiMap', 'int', 'QString'),
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKinds(self) -> Tuple[str, ...]:
    """Gives the one kind of record this expert gives."""
    return ('map',)

  def getOwnMapSpecializations(self) -> List[Record]:
    """Gives the specializations of maps whose values are of the class, as
    'QMap<int, QVariant>' for QVariant: most classes none. They are
    found in the same going through the tree as the lists."""
    generator = self.getGenerator()
    className, partName = generator.getClassName(), generator.getPartName()
    return [
        mapped
        for (holder, _), mapped in generator.getListSpecializations().items()
        if 'mapType' in mapped and mapped['holds'] == className
        and holder == partName
    ]

  def getMapNames(self, mapped: Record) -> List[str]:
    """Gives the names Qt itself has for one specialization of a map, as
    'QVariantMap' for 'QMap<QString, QVariant>': for most specializations
    none."""
    aliases = self.getGenerator()._getTypeTables()['aliases']
    return sorted(
        name for name, meant in aliases.items()
        if meant == mapped['mapType'] and name.isidentifier()
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getPlainSpecializations(cls) -> Tuple[Tuple[str, str, str], ...]:
    """
    Gives the specializations of maps that hold only text and numbers, as
    the pattern and the tags of the keys and the values: ('QMap', 'QString',
    'QString') for 'QMap<QString, QString>'. No class holds them, so
    their rituals are written by hand in QtCore's
    'q_map_of_numbers_and_text.cpp', as those of the lists of numbers
    are; a map of text and numbers not named here has no specialization.
    """
    return cls.__plain_specializations__

  def findSide(self, cppType: str) -> Optional[Record]:
    """
    Says how one side of a map, its keys or its values, crosses, as a
    list says it of what it holds.

    Parameters
    ----------

    cppType : str
      The keys or the values as C++ writes them, as 'QByteArray',
      'int' or 'QObject *'.

    Returns
    -------

    Optional[Record]
      None where the side cannot cross yet. Else 'cpp': the type as C++
      writes it; 'crossing': 'text', 'number', 'enum', 'value' or
      'address'; 'holds': the class, the enum, or for a number the name
      of its specialization, as 'quint32' (see
      'ListExpert.getNumberSpecializations'), or 'QString' for text; 'tag':
      the side as the names of the rituals have it, as 'QByteArray',
      'quint32' or 'QObject_ptr'.
    """
    from . import ListExpert
    generator = self.getGenerator()
    tables = generator._getTypeTables()
    cpp = cppType.strip()
    numbers = ListExpert.getNumberSpecializations()
    numberKind = numbers.get(cpp)
    if numberKind is None:
      listExpert = generator.getExpert(ListExpert)
      numberKind = listExpert._findNumberSpecialization(cpp)
    if numberKind is not None:
      return dict(cpp=cpp, crossing='number', holds=numberKind,
                  tag=numberKind)
    followed = generator._followAliases(cpp)
    if followed == ValueExpert.getTextName():
      return dict(cpp=followed, crossing='text', holds=followed,
                  tag=followed)
    if followed.endswith(' *') and followed[:-2] in tables['classes']:
      holds = followed[:-2]
      return dict(cpp=followed, crossing='address', holds=holds,
                  tag='%s_ptr' % holds.replace('::', '__'))
    if followed in tables['copyable']:
      return dict(cpp=followed, crossing='value', holds=followed,
                  tag=followed.replace('::', '__'))
    if followed in tables['enums']:
      return dict(cpp=followed, crossing='enum', holds=followed,
                  tag=followed.replace('::', '__'))
    return None

  def _findHolder(self, side: Record) -> str:
    """Gives the class whose ritual file writes the rituals of a template
    class of map, for one side of it: the class of a value or an address, or
    the class declaring an enum; '' for text, a number, and an enum of a
    namespace, which no class declares."""
    crossing = side['crossing']
    if crossing in ('value', 'address'):
      return side['holds']
    if crossing == 'enum':
      owner = side['holds'].rpartition('::')[0]
      if owner in self.getGenerator()._getTypeTables()['classes']:
        return owner
    return ''

  def _seesPart(self, partName: str, other: str) -> bool:
    """Says whether one part of Qt builds on another, at any depth, so
    that its ritual files may name the classes of the other."""
    from .._header_folder import HeaderFolder
    seen, waiting = set(), [partName]
    while waiting:
      one = waiting.pop()
      if one == other:
        return True
      if one in seen:
        continue
      seen.add(one)
      try:
        waiting.extend(HeaderFolder.getPartNeeds(one))
      except LookupError:
        continue
    return False

  def _chooseHolder(self, keySide: Record, valueSide: Record) -> Any:
    """
    Gives the class whose ritual file writes the rituals of a
    specialization of a map: the class of the values where it has one,
    else that of the keys; an enum is held by the class declaring it.
    The class has to be of a part of Qt that builds on the part of the
    other side, as QtNetwork's 'QNetworkRequest' for
    'QHash<QNetworkRequest::Attribute, QVariant>': QtCore's ritual files
    cannot name QtNetwork's classes. '' for text and numbers alone, whose
    rituals QtCore has by hand; None where no class can hold it: an
    enum of a namespace, which no class declares, or two parts neither
    of which builds on the other.
    """
    generator = self.getGenerator()
    holders, parts = [], []
    for side in (valueSide, keySide):
      if side['crossing'] in ('text', 'number'):
        continue
      holder = self._findHolder(side)
      if not holder:
        return None
      try:
        part = generator._keyOf(holder)[0]
      except LookupError:
        return None
      holders.append(holder)
      parts.append(part)
    if not holders:
      return ''
    for holder, part in zip(holders, parts):
      if all(other == part or self._seesPart(part, other)
             for other in parts):
        return holder
    return None

  def findMapSpecialization(self, cppType: str) -> Optional[Record]:
    """
    Says which specialization of a map a type hands around as a value. Qt
    has one class of map for each type of key and value: 'QMap<int,
    QVariant>', 'QHash<QByteArray, QByteArray>', 'QMultiMap<QString,
    QString>', and 'QVariantMap', its second name for 'QMap<QString,
    QVariant>'.

    Parameters
    ----------

    cppType : str
      A type with every name in full.

    Returns
    -------

    Optional[Record]
      None for a type that is no map handed around as a value, and for
      a map that cannot be passed yet: a side that cannot cross (see
      'findSide'), a specialization no class writes the rituals of, or one
      whose class stands inside another class. Else 'mapType': the map as C++
      writes it; 'pattern': 'QMap', 'QHash', 'QMultiMap' or
      'QMultiHash'; 'key' and 'value': the keys and the values, as C++
      writes them; 'keySide' and 'valueSide': how each crosses, as
      'findSide' says; 'holds': the class whose ritual file writes the
      rituals of the specialization, the class of the values where it has
      one, else that of the keys, or '' for a specialization of text and
      numbers alone, whose rituals QtCore has by hand (see
      'getPlainSpecializations'); 'tag': the specialization as the names of
      its rituals have it, as 'QMap_int_QVariant'.
    """
    if cppType.endswith(' &'):
      if not cppType.startswith('const '):
        return None
      cppType = cppType[:-2]
    if cppType.startswith('const '):
      cppType = cppType[6:]
    generator = self.getGenerator()
    cppType = generator._followAliases(cppType.strip())
    pattern = cppType.partition('<')[0]
    if pattern not in self.__map_patterns__ or not cppType.endswith('>'):
      return None
    inside = cppType[len(pattern) + 1:-1]
    depth, cut = 0, -1
    for at, letter in enumerate(inside):
      depth += 1 if letter == '<' else -1 if letter == '>' else 0
      if letter == ',' and depth == 0:
        cut = at
        break
    if cut < 0:
      return None
    keySide = self.findSide(inside[:cut])
    valueSide = self.findSide(inside[cut + 1:])
    if keySide is None or valueSide is None:
      return None
    holds = self._chooseHolder(keySide, valueSide)
    tag = '%s_%s_%s' % (pattern, keySide['tag'], valueSide['tag'])
    if holds is None:
      return None
    if not holds:
      plain = (pattern, keySide['tag'], valueSide['tag'])
      if plain not in self.getPlainSpecializations():
        return None
    elif '::' in holds:
      return None
    return dict(
        mapType='%s<%s, %s>' % (pattern, keySide['cpp'], valueSide['cpp']),
        pattern=pattern, key=keySide['cpp'], value=valueSide['cpp'],
        keySide=keySide, valueSide=valueSide, holds=holds, tag=tag,
    )

  def claims(self, written: str, plain: str) -> bool:
    """Claims a map handed around as a value; see 'findMapSpecialization'."""
    return True if self.findMapSpecialization(plain) else False

  def findPassing(self, written: str, plain: str) -> Optional[Record]:
    """Says that the map crosses as a value does too. The specialization is
    under 'mapped'."""
    mapped = self.findMapSpecialization(plain)
    return dict(
        kind='map', word='address', className=mapped['mapType'],
        mapped=mapped,
    )

  def writeTaken(self, name: str, written: str, passing: Record) -> Taken:
    """Qt reads the map at the address, and the header of what it holds
    has to be known for that."""
    taken = 'const %s *' % passing['className']
    return taken, '*%s' % name, self.getNeeds(passing['mapped'])

  def writeGiven(self, given: str, giving: Record) -> Given:
    """A copy of the map is made here, and its address goes back."""
    className = giving['className']
    opening = 'return new %s(' % className
    return '%s *' % className, opening, '));', self.getNeeds(
        giving['mapped'])

  def handOver(
      self,
      name: str,
      written: str,
      passing: Record,
  ) -> Optional[Handed]:
    """
    A map Qt hands a function Python took over goes by the address of
    the C++ map, as a list does: the Python function gets a cute map
    standing for Qt's, for as long as the call lasts. For Python, its
    word is 'map', with the specialization of a map as C++ writes it, as
    'QMap<int, QVariant>'; the class generator says where Python finds
    the class of that specialization.
    """
    mapType = passing['className']
    taken = 'const %s *' % mapType
    return taken, '&%s' % name, ('address', 'map', mapType)

  def handBack(self, written: str, giving: Record) -> Optional[HandedBack]:
    """
    Python gives the address of a C++ map, of a cute map or of one made
    of a dict of Python, and the function gives a copy of it. A function
    that gives a map it keeps, by reference, cannot give one made for
    the call.
    """
    if '&' in written:
      return None
    mapType = giving['className']
    given = 'const %s *' % mapType
    return given, ('address', 'map', mapType), '*cuteGiven'

  def _sideShapes(self, side: Record) -> Record:
    """
    Gives how one side of a map is written in its rituals: 'taken', the
    type a ritual takes it as; 'handed', how a ritual hands what it took
    to Qt, with '%s' for the name; 'given', the type a ritual gives it
    back as; 'back', how a ritual gives back what Qt has, with '%s' for
    it; 'word', its word in a sigil. Text and a value go by the address
    of a C++ object, a new one going back; an address as it is; a number
    and an enum as the number.
    """
    cpp, crossing = side['cpp'], side['crossing']
    if crossing in ('text', 'value'):
      return dict(taken='const %s *' % cpp, handed='*%s',
                  given='%s *' % cpp, back='new %s(%%s)' % cpp,
                  word='text' if crossing == 'text' else 'address')
    if crossing == 'address':
      return dict(taken=cpp, handed='%s', given=cpp, back='%s',
                  word='address')
    word = self.getGenerator()._findPassing(cpp, cpp)['word']
    return dict(taken=cpp, handed='%s', given=cpp, back='%s', word=word)

  def getNeeds(self, mapped: Record) -> Tuple[str, ...]:
    """Gives the classes whose headers a ritual handing a map around
    needs: the class of each side, or the class declaring its enum."""
    found = [self._findHolder(side)
             for side in (mapped['keySide'], mapped['valueSide'])]
    return (*(one for one in found if one),)

  def planMaps(self) -> List[Record]:
    """
    Works out the eight rituals of each specialization of a map the class
    writes (see 'findMapSpecialization'): the one making an empty map, the
    one putting a value at a key, the one giving how many keys it has, the
    ones giving the key and the value at a place, the one saying whether it
    has a key, the one giving the value at a key, and the one removing the
    map. Putting a value at a key is Qt's 'insert', which in a QMap and
    a QHash puts the value in the place of the one there, and in a
    QMultiMap and a QMultiHash puts it beside it. Last, of kind 'meta
    type', the ones giving its QMetaType and its QMetaAssociation.
    """
    from . import RitualFileExpert
    fileExpert = self.getGenerator().getExpert(RitualFileExpert)
    plans = []  # type: List[Record]
    for mapped in self.getOwnMapSpecializations():
      mapType = mapped['mapType']
      key = self._sideShapes(mapped['keySide'])
      value = self._sideShapes(mapped['valueSide'])
      own, read = '%s *' % mapType, 'const %s *' % mapType
      keyHanded, valueHanded = key['handed'] % 'key', value['handed'] % (
          'value')
      shapes = (
          ('make', '%s()' % mapType, own, (), ('address',),
           'return new %s();' % mapType),
          ('put', 'insert(const Key &key, const T &value)', 'void',
           (('self', own), ('key', key['taken']), ('value', value['taken'])),
           ('nothing', 'address', key['word'], value['word']),
           'self->insert(%s, %s);' % (keyHanded, valueHanded)),
          ('size', 'size() const', 'long long', (('self', read),),
           ('long long', 'address'), 'return self->size();'),
          ('key', 'the key at a place', key['given'],
           (('self', read), ('index', 'long long')),
           (key['word'], 'address', 'long long'),
           'return %s;' % (key['back'] % (
               '*std::next(self->keyBegin(), index)'))),
          ('value', 'the value at a place', value['given'],
           (('self', read), ('index', 'long long')),
           (value['word'], 'address', 'long long'),
           'return %s;' % (value['back'] % (
               '*std::next(self->constBegin(), index)'))),
          ('has', 'contains(const Key &key) const', 'bool',
           (('self', read), ('key', key['taken'])),
           ('bool', 'address', key['word']),
           'return self->contains(%s);' % keyHanded),
          ('get', 'value(const Key &key) const', value['given'],
           (('self', read), ('key', key['taken'])),
           (value['word'], 'address', key['word']),
           'return %s;' % (value['back'] % ('self->value(%s)' % keyHanded))),
          ('drop', '~%s()' % mapped['pattern'], 'void', (('self', own),),
           ('nothing', 'address'), 'delete self;'),
      )
      for role, shown, gives, takes, sigil, line in shapes:
        plan = dict(
            ritualName='ritual_map_%s_%s' % (role, mapped['tag']),
            function='%s: %s' % (mapType, shown), kind='map',
            gives=gives, takes=takes, sigil=sigil, needs=(),
            unknownTypes=(), unsureNumbers=(), words=(), variadic=False,
            name='', arguments=(), giving=None, inPlace=False,
            mapped=mapped, mapRole=role,
        )
        plan['text'] = fileExpert.writeRitual(plan, ['  %s' % line])
        plans.append(plan)
      #  The QMetaType of the specialization, as 'QMetaType::fromType'
      #  gives it; see 'MetaTypeExpert'.
      plan = dict(
          ritualName='ritual_map_meta_type_%s' % mapped['tag'],
          function='the QMetaType of %s, as QMetaType::fromType gives it'
                   % mapType,
          kind='meta type', gives='QMetaType *', takes=(),
          sigil=('address',), needs=(), unknownTypes=(), unsureNumbers=(),
          words=(), variadic=False, name='', arguments=(), giving=None,
          inPlace=False, mapped=mapped,
      )
      plan['text'] = fileExpert.writeRitual(plan, [
          '  return new QMetaType(QMetaType::fromType<%s>());' % mapType])
      plans.append(plan)
      #  What Qt's meta-type system knows of it as an association, as
      #  'QMetaAssociation::fromContainer' gives it.
      plan = dict(
          ritualName='ritual_map_meta_association_%s' % mapped['tag'],
          function='the QMetaAssociation of %s, as '
                   'QMetaAssociation::fromContainer gives it' % mapType,
          kind='meta type', gives='QMetaAssociation *', takes=(),
          sigil=('address',), needs=(), unknownTypes=(), unsureNumbers=(),
          words=(), variadic=False, name='', arguments=(), giving=None,
          inPlace=False, mapped=mapped,
      )
      plan['text'] = fileExpert.writeRitual(plan, [
          '  return new QMetaAssociation('
          'QMetaAssociation::fromContainer<%s>());' % mapType])
      plans.append(plan)
    return plans
