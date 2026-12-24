"""
QSet stands for the sets of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import BytesLike, CuteContainer, CuteMixin, CuteNumber
from ..cute import CuteSpace, MetaCute, PlainValue, ShortNameMeta
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Iterator, List, Optional
  from typing import Tuple


class QSet(CuteContainer):
  """
  The sets of Qt. Qt has one class of set for each thing a set can
  hold, and so has cutienator: 'QSet[QByteArray]' is the class of the sets
  of QByteArray, which C++ writes 'QSet<QByteArray>'. A set is made and read
  as 'QList' makes and reads a list, and as a set of Python reads: no
  element twice, and no places.

    names = QSet[str]({'a', 'b'})
    len(names), 'a' in names
    for name in names: ...
    names.insert('c')
    names.remove('a')
    names | other, names & other, names - other

  This file is written by hand: Qt's QSet is a pattern for classes and
  no class the dev tooling reads.

  Terms
  -----

  - A specialization is one class of set: the sets of QByteArray are one,
    the sets of QString another. C++ has compiled code for the
    specializations its own functions hand around, and for no others.
  - The class of a specialization is a cute class built on this one,
    standing in front of one C++ set of that specialization.

  Where the specializations come from
  ------------------------------------

  As those of 'QList' do. The class of a specialization that holds a class
  of Qt is completed at the end of the file of that class, by
  'createSpecialization', and made there unless a class body named it before
  by the name alone. The set of text is 'QSet[str]', and the sets of numbers
  'QSet[int]', 'QSet[float]' and, by the name Qt writes the number by, as
  'QSet['quint32']': these are made here as they are first asked for,
  and their rituals are QtCore's, written by hand ('q_set_of_text.cpp'
  and 'q_set_of_numbers.cpp').

  What to expect
  --------------

  - A set holds its own specialization and nothing else. An element of
    another class is refused with 'TypeError', on the line that hands it
    over.
  - 'QSet[...]' with something Qt has no set of raises 'TypeError'.
  - A function of Qt that takes a set takes a set, frozenset, list or
    tuple of Python as well: the set of Qt is made from it, every
    element checked, and the call is refused when one does not fit.
  - A function of Qt that gives a set gives an object of the class of
    its specialization, a copy Python owns: changing it changes nothing in
    Qt.
  - 'len', 'for' and 'in' read it. 'in' and 'contains' ask Qt, which goes
    by the hash of the element, as quick in a large set as in a small one.
    What is no element of the specialization is compared with each by '=='
    in Python, so that 1.0 is in a set of the number 1.
  - Going through a set reads every element first, so a program may change
    the set meanwhile.
  - An object held by its address and taken out of a set is not removed.

  What is left out, and why
  -------------------------

  Qt's functions that help C++ alone: those giving iterators ('begin',
  'find', 'erase') and memory ('reserve', 'squeeze', 'capacity').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  In the specialization: the name of what a set of the specialization
  #  holds, as 'QUrl'; that class, once its file is brought in; how one
  #  element crosses to C++ ('value', 'address', 'text', 'enum' or
  #  'number'); and the rituals of the set, under 'make', 'add', 'size',
  #  'at' and 'drop'. None in 'QSet' itself.
  __element_name__: Optional[str] = None
  __element_class__: Optional[type] = None
  __element_crossing__: Optional[str] = None
  __set_rituals__: Optional[Dict[str, str]] = None
  #  On 'QSet' itself: the class of each specialization collected so far,
  #  under the name of what the specialization holds.
  __set_specializations__: Optional[Dict[str, type]] = None
  #  The specializations of sets of numbers, under each name Qt writes the
  #  number by, as for 'QList'; see 'QList.__number_names__'.
  __number_names__ = {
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
  #  For each type of number: the C++ name it has in 'QSet<...>', the
  #  name of its class in Python, and the classes of Python it takes for
  #  an element.
  __number_specializations__ = {
      'int': ('int', 'QSet[int]', (int,)),
      'qreal': ('qreal', 'QSet[float]', (float, int)),
      'float': ('float', "QSet['float']", (float, int)),
      'quint32': ('quint32', "QSet['quint32']", (int,)),
      'qint64': ('qint64', "QSet['qint64']", (int,)),
      'quint64': ('quint64', "QSet['quint64']", (int,)),
      'qsizetype': ('qsizetype', "QSet['qsizetype']", (int,)),
      'qint16': ('qint16', "QSet['qint16']", (int,)),
      'quint16': ('quint16', "QSet['quint16']", (int,)),
      'quint8': ('quint8', "QSet['quint8']", (int,)),
      'qint8': ('qint8', "QSet['qint8']", (int,)),
      'bool': ('bool', "QSet['bool']", (bool,)),
  }
  #  The class of Python that stands for one type of number: 'int' for
  #  Qt's 'int', 'float' for its 'qreal'.
  __python_numbers__ = {int: 'int', float: 'qreal', bool: 'bool'}
  #  The roles of the rituals of a set.
  __set_roles__ = ('make', 'add', 'size', 'at', 'drop')

  #  Fallback Variables

  #  Private Variables
  #  What a set was made of, kept until its C++ set is made.
  __kept_elements__: Optional[list] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findKey(element: Any) -> Optional[str]:
    """Gives the name a specialization of a set is kept under, by what it
    holds, as 'QList._findKey' gives it for a list."""
    waited = MetaCute.findPlaceholderName(element)
    if waited is not None:
      return waited
    if not isinstance(element, type):
      return None
    qtClass = element.__dict__.get('__qt_class__', None)
    if isinstance(qtClass, str):
      qtPart = element.__dict__.get('__qt_part__', None)
      if isinstance(qtPart, str):
        return '%s:%s' % (qtPart, qtClass.replace('::', '.'))
      return qtClass.replace('::', '.')
    if isinstance(element, ShortNameMeta):
      return element.getQtName()
    if element.__module__ != 'builtins':
      return element.__qualname__
    return element.__name__

  @classmethod
  def _getSpecializations(cls) -> Dict[str, type]:
    """Gives the classes of the specializations collected so far, each
    under the name of what it holds. Kept on 'QSet' itself."""
    if QSet.__set_specializations__ is None:
      type.__setattr__(QSet, '__set_specializations__', dict())
    return QSet.__set_specializations__

  @classmethod
  def _getSpecialization(cls) -> type:
    """
    Gives the specialization a class of sets is of.

    Raises
    ------

    TypeError
      The class is 'QSet' itself, which is of no specialization.
    """
    for one in cls.__mro__:
      if one.__dict__.get('__element_name__', None) is not None:
        return one
    infoSpec = """A set is of one kind, as QSet[QUrl]({...}). 'QSet'
    alone says nothing of what the set holds."""
    raise TypeError(' '.join(infoSpec.split()))

  @classmethod
  def _getMadeSpecialization(cls) -> type:
    """
    Gives the specialization a class of sets is of, completed, as
    'QList._getMadeSpecialization' does: the file of the class it holds is
    brought in, which completes the specialization at its end.

    Raises
    ------

    TypeError
      The class is 'QSet' itself, or Qt has no set of the class.
    """
    kind = cls._getSpecialization()
    if kind.__element_class__ is None:
      partName, _, name = kind.__element_name__.rpartition(':')
      for partName in (partName,) if partName else Rituals.getComponents():
        try:
          CuteSpace.findInPart(partName, name)
        except AttributeError:
          continue
        break
    if kind.__element_class__ is None:
      infoSpec = """Qt has no set of '%s' that cutienator knows."""
      raise TypeError(infoSpec % kind.__element_name__)
    return kind

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def __class_getitem__(cls, element: Any) -> Any:
    """
    Gives the class of the sets of one specialization: 'QSet[QUrl]'.

    Parameters
    ----------

    element : Any
      What the sets hold: a cute class or enum, 'str' for text, 'int' or
      'float' for Qt's 'int' or 'qreal', or the name Qt writes any other
      number by, as 'quint32'. Or the placeholder a 'WAIT' gives for a
      class that is not brought in yet.

    Raises
    ------

    TypeError
      Qt has no set of 'element' that cutienator knows, or the class
      subscripted is the specialization already.
    """
    if cls is not QSet:
      infoSpec = """'%s' is one specialization of a set already."""
      raise TypeError(infoSpec % cls.__name__)
    infoSpec = """Qt has no set of '%s' that cutienator knows."""
    if element is str:
      return cls._getTextSpecialization()
    element = CuteNumber.nameOf(element)
    if isinstance(element, str):
      if element not in cls.__number_names__:
        raise TypeError(infoSpec % element)
      return cls._getNumberSpecialization(cls.__number_names__[element])
    if isinstance(element, type) and element in cls.__python_numbers__:
      return cls._getNumberSpecialization(cls.__python_numbers__[element])
    late = MetaCute.findPlaceholderName(element) is not None
    name = cls._findKey(element)
    if name is None:
      raise TypeError(infoSpec % (element,))
    kinds = cls._getSpecializations()
    if name not in kinds and late:
      kinds[name] = cls._createNamedSpecialization(name)
    try:
      kind = kinds[name]
    except KeyError:
      raise TypeError(infoSpec % name) from None
    if not late and kind.__element_class__ is not element:
      #  Another class of the same name, as one of a program.
      raise TypeError(infoSpec % name)
    return kind

  @classmethod
  def __cast_as__(cls, value: Any) -> Any:
    """
    Says what a signature naming one specialization of a set takes in the
    place of a set of that specialization: a set, frozenset, list or tuple
    of Python whose every element fits.

    Returns
    -------

    Any
      A new set of the specialization made of the elements, or
      'NotImplemented' for anything else, and for one with an element the
      specialization does not hold.
    """
    return cls._makeOfPython(value, True)

  @classmethod
  def _makeOfPython(cls, value: Any, asItIs: bool) -> Any:
    """Makes a set of the specialization of one of Python, each item as it
    is or converted as C++ does; 'NotImplemented' where it cannot be. See
    '__cast_as__' and '__convert_as__'."""
    if cls.__element_name__ is None:
      return NotImplemented
    if not asItIs:
      value = PlainValue.ofList(value)
    if not isinstance(value, (set, frozenset, list, tuple)):
      return NotImplemented
    try:
      return cls._takeAsItIs(value) if asItIs else cls(value)
    except TypeError:
      return NotImplemented

  def __iter__(self) -> Iterator:
    """Gives the elements, in the order Qt's iteration of the set has
    them."""
    yield from self.values()

  def __contains__(self, element: Any) -> bool:
    """Says whether an element equal to the one given is in the set."""
    try:
      return self._hasElement(element)
    except (TypeError, OverflowError):
      return any(held == element for held in self)

  def __or__(self, other: Any) -> Any:
    """Gives a new set of the elements in either of two, as Qt's 'QSet
    operator|(const QSet &lhs, const QSet &rhs)'; of a set of Python as
    well."""
    if not isinstance(other, (QSet, set, frozenset)):
      return NotImplemented
    return self._copyToKeep().unite(other)

  __ror__ = __add__ = __radd__ = __or__

  def __and__(self, other: Any) -> Any:
    """Gives a new set of the elements in both of two, as Qt's 'QSet
    operator&(const QSet &lhs, const QSet &rhs)'; of a set of Python as
    well."""
    if not isinstance(other, (QSet, set, frozenset)):
      return NotImplemented
    return self._copyToKeep().intersect(other)

  __rand__ = __and__

  def __sub__(self, other: Any) -> Any:
    """Gives a new set of the elements of this one that are not in another,
    as Qt's 'QSet operator-(const QSet &lhs, const QSet &rhs)'; of a set of
    Python as well."""
    if not isinstance(other, (QSet, set, frozenset)):
      return NotImplemented
    return self._copyToKeep().subtract(other)

  def __rsub__(self, other: Any) -> Any:
    """Gives a new set of the elements of a set of Python that are not in
    this one."""
    if not isinstance(other, (set, frozenset)):
      return NotImplemented
    return self._getSpecialization()(other).subtract(self)

  def __ior__(self, other: Any) -> Any:
    """Puts the elements of another set in, as Qt's 'QSet
    &QSet::operator|=(const QSet &other)'; or one element, as its
    'operator|=(const T &value)'."""
    return self.unite(self._severalOf(other))

  __iadd__ = __ior__

  def __iand__(self, other: Any) -> Any:
    """Takes out every element that is not in another set, as Qt's 'QSet
    &QSet::operator&=(const QSet &other)'; or that is not the one given, as
    its 'operator&=(const T &value)'."""
    return self.intersect(self._severalOf(other))

  def __isub__(self, other: Any) -> Any:
    """Takes the elements of another set out, as Qt's 'QSet
    &QSet::operator-=(const QSet &other)'; or one element, as its
    'operator-=(const T &value)'."""
    return self.subtract(self._severalOf(other))

  def __lshift__(self, other: Any) -> Any:
    """Puts one element in and gives the set, as Qt's 'QSet
    &QSet::operator<<(const T &value)'."""
    self.insert(other)
    return self

  def __eq__(self, other: object) -> Any:
    """
    Says whether two sets hold equal elements, as Qt's 'bool
    QSet::operator==(const QSet &other) const'; a set or frozenset of Python
    is compared so too. NotImplemented for anything that is no set. As a set
    of Python, it has no hash: it can change.
    """
    if self is other:
      return True
    if not isinstance(other, (QSet, set, frozenset)):
      return NotImplemented
    if len(self) != len(other):
      return False
    told = self._equalInQt(other)
    if told is not None:
      return told
    given = [*other]
    return all(any(mine == one for one in given) for mine in self)

  __hash__ = None

  def __str__(self) -> str:
    """Shows the set as it is made: its specialization and its elements."""
    shown = ', '.join(str(element) for element in self)
    return '%s({%s})' % (self._getSpecialization().__name__, shown)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _createPlainSpecialization(
      cls,
      key: str,
      cppName: str,
      pythonName: str,
      stem: str,
      taken: tuple,
      crossing: str,
  ) -> type:
    """Gives the class of the sets of text or of one type of number,
    making it at the first call. Its rituals are QtCore's."""
    kinds = cls._getSpecializations()
    try:
      return kinds[key]
    except KeyError:
      pass
    space = dict(
        __qt_class__='QSet<%s>' % cppName, __element_name__=key,
        __element_class__=taken[0], __element_crossing__=crossing,
        __number_classes__=taken,
        __set_rituals__={
            role: 'ritual_qset_%s_%s' % (role, stem)
            for role in cls.__set_roles__},
        __delete_ritual__='ritual_qset_drop_%s' % stem,
    )
    kind = type(cls)(pythonName, (cls,), space)
    kinds[key] = kind
    return kind

  @classmethod
  def _getTextSpecialization(cls) -> type:
    """Gives the class of the sets of text, Qt's 'QSet<QString>'."""
    return cls._createPlainSpecialization(
        'str', 'QString', 'QSet[str]', 'QString', (str,), 'text')

  @classmethod
  def _getNumberSpecialization(cls, kindName: str) -> type:
    """Gives the class of the sets of one type of number, as 'int' or
    'quint32'."""
    cppName, pythonName, taken = cls.__number_specializations__[kindName]
    return cls._createPlainSpecialization(
        'number %s' % kindName, cppName, pythonName, kindName, taken,
        'number')

  @classmethod
  def _createNamedSpecialization(cls, name: str) -> type:
    """Makes the class of the sets of one specialization by the name of the
    class it holds alone. 'createSpecialization' completes it."""
    space = dict(__qt_class__='QSet<%s>' % name, __element_name__=name)
    return type(cls)('QSet[%s]' % name, (cls,), space)

  @classmethod
  def createSpecialization(
      cls,
      element: type,
      crossing: str,
      name: Optional[str] = None,
      **rituals: str,
  ) -> type:
    """
    Completes the class of the sets of one specialization, making it first
    when no class body named it yet. The class files the dev tooling writes
    call this at their end, for a class some set of Qt holds.

    Parameters
    ----------

    element : type
      The cute class or enum the sets hold.

    crossing : str
      How one element crosses to C++: 'value' for a copy, 'address' for
      the address of an object, 'enum' for the number of a member.

    name : Optional[str]
      The name Qt has for the specialization. Without one the class is named
      as it is asked for: 'QSet[QUrl]'.

    **rituals : str
      The rituals of the set: 'make', 'add', 'size', 'at' and 'drop'.

    Returns
    -------

    type
      The class of the specialization, which 'QSet[element]' gives.
    """
    kinds = cls._getSpecializations()
    key = cls._findKey(element)
    try:
      kind = kinds[key]
    except KeyError:
      kind = cls._createNamedSpecialization(key)
      kinds[key] = kind
    type.__setattr__(kind, '__element_class__', element)
    type.__setattr__(kind, '__element_crossing__', crossing)
    type.__setattr__(kind, '__set_rituals__', rituals)
    type.__setattr__(kind, '__delete_ritual__', rituals['drop'])
    if name is not None:
      type.__setattr__(kind, '__name__', name)
      type.__setattr__(kind, '__qualname__', name)
    return kind

  @classmethod
  def _getPartName(cls) -> Optional[str]:
    """
    Gives the part of Qt the rituals of the specialization are run from:
    the part of the class or enum it holds, whose ritual file has them,
    as 'QtGraphs' for 'QList[QBarSet]' of QtGraphs; QtCore for text and
    numbers, written by hand there. Of 'QSet' itself, QtCore.
    """
    if cls.__element_name__ is None:
      return super()._getPartName()
    kind = cls._getMadeSpecialization()
    if kind.__element_crossing__ in ('text', 'number'):
      return 'QtCore'
    return CuteMixin._findPartOf(kind.__element_class__)

  @classmethod
  def _cuteOwning(cls, address: int) -> Any:
    """Gives a new set around a C++ set a ritual made for Python,
    completing the specialization first if need be."""
    cls._getMadeSpecialization()
    return super()._cuteOwning(address)

  @overload()
  def __init__(self) -> None:
    """Makes an empty set. The C++ set is made at the first use."""
    kind = self._getMadeSpecialization()
    make = kind.__set_rituals__['make']
    self._noteCreation(
        kind, lambda: Rituals.callFrom(kind._getPartName(), make))

  @overload(object)
  @overload(set)
  @overload(frozenset)
  @overload(list)
  @overload(tuple)
  def __init__(self, elements: Any) -> None:
    """
    Makes a set of the elements of a set, frozenset, list or tuple of
    Python, or of anything else Python goes through, as a 'range' or another
    set of Qt, which is copied so. Each is checked here, on the line that
    makes the set. The C++ set is made at the first use; Qt keeps one of
    elements it finds equal.

    Raises
    ------

    TypeError
      An element is not of what the specialization holds, or what was
      handed has no elements.
    """
    elements = self._elementsOf(elements)
    kind = self._getMadeSpecialization()
    rituals = kind.__set_rituals__
    #  A QSet[QByteArray] takes Python's bytes, and each what C++ makes an
    #  element of by itself; what is made of them is kept with the elements.
    elements = [self._fitElement(element) for element in elements]
    handed = [self._handOver(element) for element in elements]

    def create() -> int:
      """Makes the C++ set and adds each element."""
      partName = kind._getPartName()
      address = Rituals.callFrom(partName, rituals['make'])
      for one in handed:
        Rituals.callFrom(partName, rituals['add'], address, one)
      self.__kept_elements__ = None
      return address

    #  What was handed over for an element is the address of its C++
    #  object, so the elements are kept until the C++ set is made.
    self.__kept_elements__ = elements
    self._noteCreation(kind, create)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _copyToKeep(self) -> Any:
    """Gives a new set of the elements of this one; see
    'CuteMixin._copyToKeep'."""
    return self._getSpecialization()(self.values())

  def _severalOf(self, given: Any) -> Any:
    """Gives the elements 'names |= ...' and its like are handed: another set
    as it is, or the one element in a list."""
    if isinstance(given, (QSet, set, frozenset)):
      return given
    return [given]

  def _checkedOf(self, elements: Any) -> List[Any]:
    """Gives the elements of another set, or of anything Python goes through,
    in a list. TypeError where the set cannot hold one of them, before it is
    changed."""
    elements = self._elementsOf(elements)
    for element in elements:
      self._lookedFor(element)
    return elements

  def _hasElement(self, element: Any) -> bool:
    """Asks Qt whether an element is in the set. TypeError and OverflowError
    for one the set cannot hold."""
    cell, kept = self._lookedFor(element)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZNK16QMetaAssociation11containsKeyEPKvS1_',
        self._findMeta(), int(self.uglySide.getAddress()), cell)

  def _fitElement(self, element: Any) -> Any:
    """Gives the QByteArray Python's bytes stand for where the set holds
    those, what C++ makes of anything else by itself, and else what was
    given; see 'CuteContainer._convertItem'."""
    kind = self._getMadeSpecialization()
    wanted = kind.__element_class__
    return self._convertItem(kind.__element_crossing__, wanted,
                             BytesLike.fit(wanted, element))

  def _lookedFor(self, element: Any) -> Tuple[int, Any]:
    """Lays an element that is looked for into memory as C++ has it: its
    address, and what holds it until Qt has read it. It stays whose it is."""
    element = self._fitElement(element)
    cell, kept = self._cellOf(
        'element', self._handOver(element, kept=False))
    return cell, (element, kept)

  def _handOver(self, element: Any, kept: bool = True) -> Any:
    """
    Turns an element into what the rituals of the set take in its place,
    and refuses one the specialization does not hold. One that is not 'kept'
    is only looked for, and stays whose it is.

    Raises
    ------

    TypeError
      The element is not of what the specialization holds.
    """
    kind = self._getMadeSpecialization()
    wanted, crossing = kind.__element_class__, kind.__element_crossing__
    taken = kind.__dict__.get('__number_classes__', None) or (wanted,)
    if not isinstance(element, taken):
      infoSpec = """A '%s' holds '%s' and nothing else, but was handed
      '%s'."""
      info = infoSpec % (
          kind.__name__, wanted.__name__, type(element).__name__)
      raise TypeError(' '.join(info.split()))
    if crossing == 'value':
      return CuteMixin._valueOf(element)
    if crossing == 'address':
      return self._partOf(element, wanted, kept)
    if crossing == 'enum':
      return element.value
    return element

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def size(self) -> int:
    """Calls Qt's 'qsizetype QSet::size() const'."""
    rituals = self._getMadeSpecialization().__set_rituals__
    return self.uglySide.call(rituals['size'])

  def count(self) -> int:
    """Gives what 'size' gives, as Qt's 'qsizetype QSet::count() const'."""
    return self.size()

  def values(self) -> List[Any]:
    """Gives the elements as a list of Python, as Qt's 'QList<T>
    QSet::values() const', in the order Qt's iteration has them."""
    return self._walk('element')

  def contains(self, value: Any) -> bool:
    """
    Calls Qt's 'bool QSet::contains(const T &value) const'. Handed another
    set, also one of Python, it says whether each of its elements is in this
    one, as Qt's 'bool QSet::contains(const QSet<T> &other) const'.

    Raises
    ------

    TypeError
      The element is not of what the specialization holds; 'value in
      names' is false there.
    """
    if isinstance(value, (QSet, set, frozenset)):
      return all(self._hasElement(one) for one in value)
    return self._hasElement(value)

  def intersects(self, other: Any) -> bool:
    """Says whether an element is in both sets, as Qt's 'bool
    QSet::intersects(const QSet<T> &other) const'."""
    return any(self._hasElement(one) for one in other)

  def insert(self, element: Any) -> None:
    """
    Calls Qt's 'QSet::iterator QSet::insert(const T &value)', giving
    nothing back: Qt's iterator has no meaning in Python.

    Raises
    ------

    TypeError
      The element is not of what the specialization holds.
    """
    kind = self._getMadeSpecialization()
    element = BytesLike.fit(kind.__element_class__, element)
    self.uglySide.call(
        kind.__set_rituals__['add'], self._handOver(element))

  def remove(self, element: Any) -> bool:
    """Calls Qt's 'bool QSet::remove(const T &value)': takes an element out
    and says whether it was there. TypeError for one the set does not
    hold."""
    cell, kept = self._lookedFor(element)
    before = self.size()
    Rituals.callFrom(
        'QtCore', 'ritual_ZNK16QMetaAssociation9removeKeyEPvPKv',
        self._findMeta(), int(self.uglySide.getAddress()), cell)
    return self.size() < before

  def removeIf(self, pred: Callable) -> int:
    """Takes every element out for which a function gives true, and gives how
    many there were, as Qt's 'template <typename Pred> qsizetype
    QSet::removeIf(Pred pred)'. The function is called once with each, before
    the first is taken out."""
    gone = [one for one in self.values() if pred(one)]
    for one in gone:
      self.remove(one)
    return len(gone)

  def unite(self, other: Any) -> Any:
    """Puts the elements of another set in, and gives this one, as Qt's
    'QSet<T> &QSet::unite(const QSet<T> &other)'."""
    for one in self._checkedOf(other):
      self.insert(one)
    return self

  def intersect(self, other: Any) -> Any:
    """Takes out every element that is not in another set, and gives this
    one, as Qt's 'QSet<T> &QSet::intersect(const QSet<T> &other)'."""
    stays = other
    if not isinstance(other, QSet):
      stays = self._checkedOf(other)
      if self._getMadeSpecialization().__element_crossing__ != 'address':
        stays = self._getSpecialization()(stays)
    for one in self.values():
      if one not in stays:
        self.remove(one)
    return self

  def subtract(self, other: Any) -> Any:
    """Takes the elements of another set out, and gives this one, as Qt's
    'QSet<T> &QSet::subtract(const QSet<T> &other)'."""
    for one in self._checkedOf(other):
      self.remove(one)
    return self
