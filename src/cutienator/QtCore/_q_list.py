"""
QList stands for the lists of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import BytesLike, CuteMixin, CuteNumber, CuteSpace
from ..cute import MetaCute, ShortNameMeta
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterator, Optional


class QList(CuteMixin, metaclass=MetaCute):
  """
  The lists of Qt. Qt has one class of list for each thing a list can
  hold, and so has cutienator: 'QList[QUrl]' is the class of the lists
  of QUrl, which C++ writes 'QList<QUrl>'.

    urls = QList[QUrl]([QUrl('a'), QUrl('b')])
    len(urls), urls[0]
    for url in urls: ...
    urls.append(QUrl('c'))

  This file is written by hand: Qt's QList is a pattern for classes and
  no class the dev tooling reads.

  Terms
  -----

  - A specialization is one class of list: the lists of QUrl are one
    specialization, the lists of QAction another. C++ has compiled code for
    the specializations its own functions hand around, and for no others.
  - The class of a specialization is a cute class built on this one,
    standing in front of one C++ list of that specialization.

  Where the specializations come from
  ------------------------------------

  - The class of a specialization that holds a class of Qt is completed at
    the end of the file of that class, by 'createSpecialization': there it
    learns its class and its rituals. It is made there as well, unless a
    class body named it before, as 'QList[QUrl]' with QUrl still the
    placeholder 'WAIT' gives; then it was made on that line, by the name
    alone.
  - The list of text is 'QStringList', as Qt names it, in a file of its
    own. 'QList[str]' is that class.
  - A list of a class or enum Qt writes inside a class is named by it
    as Python has it: 'QList[QTextEdit.ExtraSelection]' and
    'QList[QLocale.Country]'. Its specialization is completed at the end of
    the file of the outer class.
  - The lists of numbers are made here, as they are first asked for,
    one specialization for each number that is one type on every system:
    'QList[int]' is Qt's 'QList<int>' and 'QList[float]' its
    'QList<qreal>'. Every other specialization is named by the number as Qt
    writes it, as 'QList['quint32']' for 'QList<quint32>', and so by any
    name Qt has for the same number: 'QList['uint']' and
    'QList['QRgb']' are that class too. Their rituals are QtCore's,
    written by hand ('q_list_of_numbers.cpp').
  - A list of lists is named by the list it holds: 'QList[QList[
    QBarDataItem]]' is Qt's 'QList<QList<QBarDataItem>>'. It is completed
    at the end of the file of the class the inner list holds, right after
    the inner list; 'QList[QStringList]' at the end of the file of
    QStringList. An element is a list of the inner specialization, or a
    list or tuple of Python, which the inner specialization is made of.
  - Qt has names of its own for a few more specializations, as
    'QModelIndexList' for 'QList[QModelIndex]'. Each is a second name for
    the same class.

  What to expect
  --------------

  - A list holds its own specialization and nothing else. An element of
    another class is refused with 'TypeError', on the line that hands it
    over.
  - 'QList[...]' with something Qt has no list of raises 'TypeError'.
  - A function of Qt that takes a list takes a list or tuple of Python
    as well: the list of Qt is made from it, every element checked,
    and the call is refused when one does not fit.
  - A function of Qt that gives a list gives an object of the class of
    its specialization. It reads as a list of Python reads: 'len', '[index]'
    and 'for'. It is a copy, which Python owns: changing it changes nothing
    in Qt.
  - A list of objects Qt hands out by their address, as
    'QList[QAction]', holds the addresses. The objects have to be kept
    for as long as the list is used, as anywhere else.
  - A list never waits for what it holds. In the body of a class
    whose file does not bring in QUrl, 'QList[QUrl]' is the class of
    that specialization all the same, named after the class it will hold. The
    first time it needs that class, to make a C++ list or to hand out
    an element, it brings the file of the class in itself. So an empty
    list goes through a function that takes a list of QUrl whether or
    not the program ever made a QUrl.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  In the specialization: the name of the class a list of the template
  #  class holds, as 'QUrl' or 'QTextEdit.ExtraSelection'; that class, once
  #  its file is brought in; how one element crosses to C++ ('value',
  #  'address', 'text', 'enum', 'number', or 'list' for a list of lists);
  #  and the rituals of the list, under 'make', 'add', 'size', 'at' and
  #  'drop'. None in 'QList' itself.
  __element_name__: Optional[str] = None
  __element_class__: Optional[type] = None
  __element_crossing__: Optional[str] = None
  __list_rituals__: Optional[Dict[str, str]] = None
  #  In a list of lists named before the class its inner list holds was
  #  brought in: the inner specialization, completed first.
  __inner_specialization__: Optional[type] = None
  #  On 'QList' itself: the class of each specialization collected so far,
  #  under the name of what the specialization holds.
  __list_specializations__: Optional[Dict[str, type]] = None
  #  The specializations that hold no class of Qt, each under the name of
  #  what it holds, with the name it has in QtCore. They are brought in when
  #  asked for.
  __plain_specializations__ = {'str': 'QStringList'}
  #  The specializations of lists of numbers, under each name Qt writes the
  #  number by, as 'ListExpert.getNumberSpecializations' of the dev tooling
  #  has them: the name of the specialization, its name in Python, the
  #  class of Python its elements are, and the classes of Python it takes
  #  for an element.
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
  #  For each type of number: the C++ name it has in 'QList<...>', the
  #  name of its class in Python, and the classes of Python it takes for
  #  an element.
  __number_specializations__ = {
      'int': ('int', 'QList[int]', (int,)),
      'qreal': ('qreal', 'QList[float]', (float, int)),
      'float': ('float', "QList['float']", (float, int)),
      'quint32': ('quint32', "QList['quint32']", (int,)),
      'qint64': ('qint64', "QList['qint64']", (int,)),
      'quint64': ('quint64', "QList['quint64']", (int,)),
      'qsizetype': ('qsizetype', "QList['qsizetype']", (int,)),
      'qint16': ('qint16', "QList['qint16']", (int,)),
      'quint16': ('quint16', "QList['quint16']", (int,)),
      'quint8': ('quint8', "QList['quint8']", (int,)),
      'qint8': ('qint8', "QList['qint8']", (int,)),
      'bool': ('bool', "QList['bool']", (bool,)),
  }
  #  The class of Python that stands for one type of number: 'int' for
  #  Qt's 'int', 'float' for its 'qreal', 'bool' for 'bool'.
  __python_numbers__ = {int: 'int', float: 'qreal', bool: 'bool'}

  #  Fallback Variables

  #  Private Variables
  #  What a list was made of, kept until its C++ list is made.
  __kept_elements__: Optional[list] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findKey(element: Any) -> Optional[str]:
    """
    Gives the name a specialization of a list is kept under, by what it
    holds: the name Qt has for a class, with dots for '::', as
    'QTextEdit.ExtraSelection', and its part before a colon where two
    parts of Qt have a class of the name, as 'QtGraphs:QBarDataItem',
    as a 'WAIT' for it names it; the name Python has for an enum, as
    'QLocale.Country'; the name a placeholder of 'WAIT' stands for, as
    it waits; for a list of lists the key of the list it holds in
    'QList<...>', as 'QList<QUrl>'; the name of any other class, as
    'str'. None for what is no class.
    """
    waited = MetaCute.findPlaceholderName(element)
    if waited is not None:
      return waited
    if not isinstance(element, type):
      return None
    if QList._isListSpecialization(element):
      return 'QList<%s>' % element.__element_name__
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

  @staticmethod
  def _isListSpecialization(element: Any) -> bool:
    """Says whether something is the class of one specialization of a
    list, as 'QList[QUrl]', which a list of lists holds."""
    if not isinstance(element, type) or not issubclass(element, QList):
      return False
    return False if element.__element_name__ is None else True

  @classmethod
  def _getSpecializations(cls) -> Dict[str, type]:
    """Gives the classes of the specializations collected so far, each
    under the name of what it holds. Kept on 'QList' itself, since a program
    has one such table."""
    if QList.__list_specializations__ is None:
      type.__setattr__(QList, '__list_specializations__', dict())
    return QList.__list_specializations__

  @classmethod
  def _getSpecialization(cls) -> type:
    """
    Gives the specialization a class of lists is of: the class
    itself, or the specialization it is built on.

    Raises
    ------

    TypeError
      The class is 'QList' itself, which is of no specialization.
    """
    for one in cls.__mro__:
      if one.__dict__.get('__element_name__', None) is not None:
        return one
    infoSpec = """A list is of one kind, as QList[QUrl]([...]). 'QList'
    alone says nothing of what the list holds."""
    raise TypeError(' '.join(infoSpec.split()))

  @classmethod
  def _getMadeSpecialization(cls) -> type:
    """
    Gives the specialization a class of lists is of, completed: it
    knows the class it holds and its rituals.

    A specialization a class body named before the class it holds was
    brought in knows only the name of that class. The file of the class is
    brought in here, and ends with 'createSpecialization', which completes
    the specialization.

    Raises
    ------

    TypeError
      The class is 'QList' itself. Or no part of Qt has a class of the
      name, or its file completes no such specialization: Qt has no list of
      it.
    """
    kind = cls._getSpecialization()
    inner = kind.__dict__.get('__inner_specialization__', None)
    if kind.__element_class__ is None and inner is not None:
      #  A list of lists is completed in the file of the class the list
      #  it holds holds, which completing that list brings in.
      inner._getMadeSpecialization()
    elif kind.__element_class__ is None:
      #  The specialization of a class Qt writes inside another is completed
      #  in the file of the outer class, which bringing in the inner one
      #  brings in, and one of a class whose name two parts have is
      #  named with its part first, as 'QtGraphs:QBarSet'.
      partName, _, name = kind.__element_name__.rpartition(':')
      for partName in (partName,) if partName else Rituals.getComponents():
        try:
          CuteSpace.findInPart(partName, name)
        except AttributeError:
          continue
        break
    if kind.__element_class__ is None:
      infoSpec = """Qt has no list of '%s' that cutienator knows."""
      raise TypeError(infoSpec % kind.__element_name__)
    return kind

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def __class_getitem__(cls, element: Any) -> Any:
    """
    Gives the class of the lists of one specialization: 'QList[QUrl]'.

    Parameters
    ----------

    element : Any
      What the lists hold: a cute class or enum, 'str' for text, 'int',
      'float' or 'bool' for Qt's 'int', 'qreal' or 'bool', a sized number of
      'cutienator.cute', as quint32, or the name Qt writes a number by, as
      'qsizetype'. Or the placeholder a 'WAIT' gives
      for a class that is not brought in yet: the specialization is then
      given by the name alone, and completed later. Or the class of a
      specialization of a list, for a list of lists, as
      'QList[QList[QBarDataItem]]'.

    Raises
    ------

    TypeError
      Qt has no list of 'element' that cutienator knows, or the class
      subscripted is the specialization already.
    """
    if cls is not QList:
      infoSpec = """'%s' is one specialization of a list already."""
      raise TypeError(infoSpec % cls.__name__)
    infoSpec = """Qt has no list of '%s' that cutienator knows."""
    element = CuteNumber.nameOf(element)
    if isinstance(element, str):
      if element not in cls.__number_names__:
        raise TypeError(infoSpec % element)
      return cls._getNumberSpecialization(cls.__number_names__[element])
    if isinstance(element, type) and element in cls.__python_numbers__:
      return cls._getNumberSpecialization(cls.__python_numbers__[element])
    late = MetaCute.findPlaceholderName(element) is not None
    nested = cls._isListSpecialization(element)
    if nested and element.__element_class__ is None:
      #  A list of lists of a class not brought in yet.
      late = True
    name = cls._findKey(element)
    if name is None:
      raise TypeError(infoSpec % (element,))
    kinds = cls._getSpecializations()
    if name not in kinds and name in cls.__plain_specializations__:
      package = importlib.import_module('..QtCore', __package__)
      getattr(package, cls.__plain_specializations__[name])
    if name not in kinds and late:
      kinds[name] = cls._createNamedSpecialization(
          name, element if nested else None)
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
    Says what a signature naming one specialization of a list takes in the
    place of a list of that specialization: a list or tuple of Python whose
    every element fits. worktoy asks this when a call hands a function
    something else than a list of the specialization.

    Returns
    -------

    Any
      A new list of the specialization made of the elements, or
      'NotImplemented' for anything else, and for a list or tuple with an
      element the specialization does not hold.
    """
    if cls.__element_name__ is None:
      return NotImplemented
    if not isinstance(value, (list, tuple)):
      return NotImplemented
    try:
      return cls(value)
    except TypeError:
      return NotImplemented

  def __len__(self) -> int:
    """Gives how many elements the list holds."""
    return self.size()

  def __getitem__(self, index: int) -> Any:
    """Gives the element at a place, counted from the end for a
    negative one."""
    if isinstance(index, int) and index < 0:
      index += self.size()
    return self.at(index)

  def __iter__(self) -> Iterator:
    """Gives the elements, the first first."""
    for index in range(self.size()):
      yield self.at(index)

  def __eq__(self, other: object) -> Any:
    """
    Says whether two lists hold equal elements in the same places, as Qt's
    'bool QList::operator==(const QList &other) const'; a list of Python is
    compared so too: 'QList[int]([1, 2]) == [1, 2]'. NotImplemented for
    anything that is no list. As a list of Python, it has no hash: it can
    change.
    """
    if self is other:
      return True
    if not isinstance(other, (QList, list)):
      return NotImplemented
    if len(self) != len(other):
      return False
    told = self._equalInQt(other)
    if told is not None:
      return told
    return all(mine == given for mine, given in zip(self, other))

  __hash__ = None

  def __lt__(self, other: object) -> Any:
    """Says whether the list comes before another: the first elements that
    are not equal tell, as in Qt's 'bool QList::operator<(const QList &other)
    const' and for a list of Python, which is compared so too."""
    if not isinstance(other, (QList, list)):
      return NotImplemented
    return [*self] < [*other]

  def __gt__(self, other: object) -> Any:
    """Says whether the list comes after another; see '__lt__'."""
    if not isinstance(other, (QList, list)):
      return NotImplemented
    return [*self] > [*other]

  def __le__(self, other: object) -> Any:
    """Says whether the list comes before another or equals it; see
    '__lt__'."""
    if not isinstance(other, (QList, list)):
      return NotImplemented
    return [*self] <= [*other]

  def __ge__(self, other: object) -> Any:
    """Says whether the list comes after another or equals it; see
    '__lt__'."""
    if not isinstance(other, (QList, list)):
      return NotImplemented
    return [*self] >= [*other]

  def __str__(self) -> str:
    """Shows the list as it is made: its specialization and its elements."""
    shown = ', '.join(str(element) for element in self)
    return '%s([%s])' % (self._getSpecialization().__name__, shown)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getNumberSpecialization(cls, kindName: str) -> type:
    """Gives the class of the lists of one type of number, as 'int' or
    'quint32', making it at the first call. Its rituals are QtCore's."""
    kinds = cls._getSpecializations()
    key = 'number %s' % kindName
    try:
      return kinds[key]
    except KeyError:
      pass
    cppName, pythonName, taken = cls.__number_specializations__[kindName]
    space = dict(
        __qt_class__='QList<%s>' % cppName, __element_name__=key,
        __element_class__=taken[0], __element_crossing__='number',
        __number_classes__=taken,
        __list_rituals__={
            role: 'ritual_list_%s_%s' % (role, kindName)
            for role in ('make', 'add', 'size', 'at', 'drop')},
        __delete_ritual__='ritual_list_drop_%s' % kindName,
    )
    kind = type(cls)(pythonName, (cls,), space)
    kinds[key] = kind
    return kind

  @classmethod
  def _createNamedSpecialization(cls, name: str, inner: Any = None) -> type:
    """Makes the class of the lists of one specialization by the name of the
    class it holds alone, or for a list of lists by the specialization
    it holds, 'inner'. 'createSpecialization' completes it."""
    if inner is None:
      space = dict(__qt_class__='QList<%s>' % name, __element_name__=name)
      return type(cls)('QList[%s]' % name, (cls,), space)
    space = dict(
        __qt_class__='QList<%s>' % inner.__qt_class__,
        __element_name__=name, __inner_specialization__=inner)
    return type(cls)('QList[%s]' % inner.__name__, (cls,), space)

  @classmethod
  def createSpecialization(
      cls,
      element: type,
      crossing: str,
      name: Optional[str] = None,
      **rituals: str,
  ) -> type:
    """
    Completes the class of the lists of one specialization, making it first
    when no class body named it yet. The class files the dev tooling writes
    call this at their end, for a class some list of Qt holds.

    Parameters
    ----------

    element : type
      The cute class or enum the lists hold, or for a list of lists the
      class of the specialization it holds, as 'QList[QBarDataItem]'.

    crossing : str
      How one element crosses to C++: 'value' for a copy, 'address' for
      the address of an object, 'enum' for the number of a member,
      'list' for a list a list of lists holds, which crosses as a value.

    name : Optional[str]
      The name Qt has for the specialization, as 'QModelIndexList'. Without
      one the class is named as it is asked for: 'QList[QUrl]'.

    **rituals : str
      The rituals of the list: 'make', 'add', 'size', 'at' and 'drop'.

    Returns
    -------

    type
      The class of the specialization, which 'QList[element]' gives.
    """
    kinds = cls._getSpecializations()
    key = cls._findKey(element)
    try:
      kind = kinds[key]
    except KeyError:
      kind = cls._createNamedSpecialization(
          key, element if crossing == 'list' else None)
      kinds[key] = kind
    type.__setattr__(kind, '__element_class__', element)
    type.__setattr__(kind, '__element_crossing__', crossing)
    type.__setattr__(kind, '__list_rituals__', rituals)
    type.__setattr__(kind, '__delete_ritual__', rituals['drop'])
    if name is not None:
      type.__setattr__(kind, '__name__', name)
      type.__setattr__(kind, '__qualname__', name)
    return kind

  @classmethod
  def collect(cls, kind: type) -> type:
    """Collects the specialization written by hand, as 'QStringList',
    under the name of what it holds, and gives it back."""
    cls._getSpecializations()[kind.__element_name__] = kind
    return kind

  @classmethod
  def _getPartName(cls) -> Optional[str]:
    """
    Gives the part of Qt the rituals of the specialization are run from:
    the part of the class or enum it holds, whose ritual file has them,
    as 'QtGraphs' for 'QList[QBarSet]' of QtGraphs; QtCore for text and
    numbers, written by hand there. Of 'QList' itself, QtCore.
    """
    if cls.__element_name__ is None:
      return super()._getPartName()
    kind = cls._getMadeSpecialization()
    if kind.__element_crossing__ in ('text', 'number'):
      return 'QtCore'
    return CuteMixin._findPartOf(kind.__element_class__)

  @classmethod
  def _cuteOwning(cls, address: int) -> Any:
    """Gives a new list around a C++ list a ritual made for Python, as
    'CuteMixin._cuteOwning' does, completing the specialization first if need
    be."""
    cls._getMadeSpecialization()
    return super()._cuteOwning(address)

  @overload()
  def __init__(self) -> None:
    """Makes an empty list. The C++ list is made at the first use."""
    kind = self._getMadeSpecialization()
    make = kind.__list_rituals__['make']
    self._noteCreation(
        kind, lambda: Rituals.callFrom(kind._getPartName(), make))

  @overload(list)
  @overload(tuple)
  def __init__(self, elements: Any) -> None:
    """
    Makes a list of the elements of a list or tuple of Python. Each is
    checked here, on the line that makes the list. The C++ list is made
    at the first use.

    Raises
    ------

    TypeError
      An element is not of what the specialization holds.
    """
    kind = self._getMadeSpecialization()
    rituals = kind.__list_rituals__
    elements = [self._fitElement(element) for element in elements]
    handed = [self._handOver(element) for element in elements]

    def create() -> int:
      """Makes the C++ list and adds each element."""
      partName = kind._getPartName()
      address = Rituals.callFrom(partName, rituals['make'])
      for one in handed:
        Rituals.callFrom(partName, rituals['add'], address, one)
      self.__kept_elements__ = None
      return address

    #  What was handed over for an element is the address of its C++
    #  object, so the elements are kept until the C++ list is made.
    self.__kept_elements__ = elements
    self._noteCreation(kind, create)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _copyToKeep(self) -> Any:
    """Gives a list of the specialization made of the elements of this one;
    see 'CuteMixin._copyToKeep'."""
    return type(self)([*self])

  def _fitElement(self, element: Any) -> Any:
    """Gives a list of lists the list a list or tuple of Python stands
    for, made of its elements: 'QList[QList[QUrl]]([[url], []])', and a
    QList[QByteArray] the QByteArray Python's bytes stand for. The
    caller keeps it for as long as its address is used. Anything else
    is given back as it is."""
    kind = self._getMadeSpecialization()
    if kind.__element_crossing__ != 'list':
      return BytesLike.fit(kind.__element_class__, element)
    if not isinstance(element, (list, tuple)):
      return element
    return kind.__element_class__(element)

  def _handOver(self, element: Any) -> Any:
    """
    Turns an element into what the rituals of the list take in its
    place, and refuses one the specialization does not hold.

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
    if crossing in ('value', 'list'):
      return CuteMixin._valueOf(element)
    if crossing == 'address':
      return CuteMixin._addressOf(element)
    if crossing == 'enum':
      return element.value
    return element

  def _takeBack(self, given: Any) -> Any:
    """Turns what a ritual of the list gives for an element into the
    element: a new cute object around a copy, the cute object standing
    for an address, the member of an enum, or the text or number
    itself."""
    kind = self._getMadeSpecialization()
    wanted, crossing = kind.__element_class__, kind.__element_crossing__
    if crossing in ('value', 'list'):
      return wanted._cuteOwning(given)
    if crossing == 'address':
      return wanted._cuteAt(given)
    if crossing == 'enum':
      return wanted(given)
    return given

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

  def size(self) -> int:
    """Calls Qt's 'qsizetype QList::size() const'."""
    rituals = self._getMadeSpecialization().__list_rituals__
    return self.uglySide.call(rituals['size'])

  def at(self, index: int) -> Any:
    """
    Calls Qt's 'const T &QList::at(qsizetype i) const'.

    Qt ends the program for a place the list does not have, so such a
    place is refused here.

    Raises
    ------

    TypeError
      'index' is not an 'int'.

    IndexError
      The list has no such place.
    """
    if isinstance(index, bool) or not isinstance(index, int):
      infoSpec = """A place in a list is an 'int', but received '%s'."""
      raise TypeError(infoSpec % type(index).__name__)
    size = self.size()
    if not 0 <= index < size:
      infoSpec = """The list has %d elements and no place %d."""
      raise IndexError(infoSpec % (size, index))
    ritual = self._getMadeSpecialization().__list_rituals__['at']
    return self._takeBack(self.uglySide.call(ritual, index))

  def append(self, element: Any) -> None:
    """
    Calls Qt's 'void QList::append(const T &value)'.

    Raises
    ------

    TypeError
      The element is not of what the specialization holds.
    """
    ritual = self._getMadeSpecialization().__list_rituals__['add']
    #  What is made here, as of a list of Python, is kept until Qt
    #  copied it.
    element = self._fitElement(element)
    self.uglySide.call(ritual, self._handOver(element))
