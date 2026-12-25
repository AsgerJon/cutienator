"""
QList stands for the lists of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import importlib
import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import BytesLike, CuteContainer, CuteMixin, CuteNumber
from ..cute import CuteSpace, MetaCute, PlainValue, ShortNameMeta
from ..occult import EndMark, IndexUgly, Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Iterator, List, Optional
  from typing import Tuple, Union


class QList(CuteContainer):
  """
  The lists of Qt. Qt has one class of list for each thing a list can
  hold, and so has cutienator: 'QList[QUrl]' is the class of the lists
  of QUrl, which C++ writes 'QList<QUrl>'.

    urls = QList[QUrl]([QUrl('a'), QUrl('b')])
    len(urls), urls[0]
    for url in urls: ...
    urls.append(QUrl('c'))
    urls.insert(0, QUrl('d'))
    urls[1] = QUrl('e')
    del urls[2]
    urls.takeLast(), urls.indexOf(QUrl('d')), urls[0:1]

  This file is written by hand: Qt's QList is a pattern for classes and
  no class the dev tooling reads.

  Terms
  -----

  - A specialization is one class of list: the lists of QUrl are one
    specialization, the lists of QAction another. C++ has compiled code for
    the specializations its own functions hand around, and for no others.
    A class Qt builds on one, as QPolygon on the lists of QPoint, is a class
    of its own and no specialization: it names the ritual making an empty
    one in '__empty_ritual__', and has all a list has.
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
  - 'QList[QByteArray]', Qt's QByteArrayList, can do one thing more, 'join':
    it is built on 'ByteArrayJoins', in a file of its own.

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
  - A list is made of a list or a tuple of Python, or of anything else
    Python goes through: 'QList[int](range(3))', and 'QList[int](other)'
    for a copy of another one.
  - The functions changing a list are Qt's, by Qt's names: 'remove(0)' takes
    out what stands at a place, 'removeOne(url)' the first that equals one.
    Python's own signs do the same: 'urls[0] = url', 'del urls[0]',
    'urls += more', and a piece as 'urls[1:3]', which is a new list. A
    place the list does not have raises 'IndexError', where C++ would read
    or write past its end.
  - Elements are compared by '==' as Python has it for them, where Qt's
    'indexOf' and its like compare by C++'s. Two objects held by their
    address are equal where they are the same one.
  - An object held by its address and taken out of a list is not removed.
  - A list never waits for what it holds. In the body of a class
    whose file does not bring in QUrl, 'QList[QUrl]' is the class of
    that specialization all the same, named after the class it will hold. The
    first time it needs that class, to make a C++ list or to hand out
    an element, it brings the file of the class in itself. So an empty
    list goes through a function that takes a list of QUrl whether or
    not the program ever made a QUrl.

  What is left out, and why
  -------------------------

  Qt's functions that help C++ alone: those giving iterators ('begin',
  'cend') or memory ('data', 'reserve', 'squeeze', 'capacity'), and a second
  name of another one ('push_back' is 'append', 'front' is 'first').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  What Qt's meta-type system knows a list by; see 'CuteContainer'.
  __meta_role__ = 'meta_sequence'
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
  #  In a class Qt builds on a list, as QPolygon: the ritual making an empty
  #  one. What is in it is added, read and changed as in any list.
  __empty_ritual__: Optional[str] = None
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
  #  What was put into a list of addresses and stays Python's own, as each
  #  QImage of a 'QList[QImage]': kept as long as the list is there; see
  #  '_handOver'.
  __lent_elements__: Optional[list] = None
  #  In a list Qt gave: the mark of that moment, what watches the QObjects in
  #  it, as the part of Qt and the address of the guard, and the Uglies of
  #  the models of the indexes in it; see '_holdGiven'.
  __given_mark__: Optional[EndMark] = None
  __given_guard__: Optional[tuple] = None
  #  The classes of objects that are no QObject and tell of their end, with
  #  the part of Qt whose rituals have those of a list told.
  __telling_items__ = {
      'QStandardItem': 'QtGui', 'QListWidgetItem': 'QtWidgets',
      'QTableWidgetItem': 'QtWidgets', 'QTreeWidgetItem': 'QtWidgets',
      'QGraphicsItem': 'QtWidgets',
  }
  #  Whether it is looked at before Qt is handed the whole of it; see
  #  '_lookBeforeHanding'.
  __looks_at_value__ = True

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
    list, as 'QList[QUrl]', which a list of lists holds. A class built on
    one, as QPolygon, is none: 'QList[QPolygonF]' holds polygons."""
    if not isinstance(element, type) or not issubclass(element, QList):
      return False
    return element.__dict__.get('__element_name__', None) is not None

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
  def _getOwnClass(cls) -> type:
    """Gives the class that says which class of Qt this one stands for: the
    specialization, or a class Qt builds on it, as QPolygon, also for a class
    of a program built on either."""
    for one in cls.__mro__:
      if one.__dict__.get('__qt_class__', None) is not None:
        return one
    return cls._getSpecialization()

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
    every element fits as it is; '__convert_as__' converts. worktoy
    asks this when a call hands a function
    something else than a list of the specialization.

    Returns
    -------

    Any
      A new list of the specialization made of the elements, or
      'NotImplemented' for anything else, and for a list or tuple with an
      element the specialization does not hold.
    """
    return cls._makeOfPython(value, True)

  @classmethod
  def _makeOfPython(cls, value: Any, asItIs: bool) -> Any:
    """Makes a list of the specialization of one of Python, each item as it
    is or converted as C++ does; 'NotImplemented' where it cannot be. See
    '__cast_as__' and '__convert_as__'."""
    if cls.__element_name__ is None:
      return NotImplemented
    if not asItIs:
      value = PlainValue.ofList(value)
    if not isinstance(value, (list, tuple)):
      return NotImplemented
    try:
      return cls._takeAsItIs(value) if asItIs else cls(value)
    except TypeError:
      return NotImplemented

  def __getitem__(self, index: Union[int, slice]) -> Any:
    """Gives the element at a place, counted from the end for a negative
    one; or for a piece, as 'urls[1:3]', a new list of the same
    specialization."""
    if isinstance(index, slice):
      return self._getSpecialization()(
          [self.at(place) for place in range(*index.indices(self.size()))])
    return self.at(self._fromEnd(index))

  def __setitem__(self, index: Union[int, slice], element: Any) -> None:
    """
    Puts an element in the place of the one at a place, as 'replace'; or the
    elements of a list in the place of a piece, as a list of Python does:
    'urls[1:3] = [url]'. Nothing is changed where one of them is refused.

    Raises
    ------

    TypeError
      An element is not of what the specialization holds.

    IndexError
      The list has no such place.

    ValueError
      A piece of every other element, as 'urls[::2]', is not given as many as
      it has.
    """
    if not isinstance(index, slice):
      return self.replace(self._fromEnd(index), element)
    places = range(*index.indices(self.size()))
    given = self._layAll(self._elementsOf(element))
    if places.step == 1:
      self._erase(places.start, len(places))
      return self._layIn(places.start, given)
    if len(given) != len(places):
      infoSpec = """A piece of %d elements was given %d."""
      raise ValueError(infoSpec % (len(places), len(given)))
    for place, laid in zip(places, given):
      self._write(place, laid)

  def __delitem__(self, index: Union[int, slice]) -> None:
    """Takes the element at a place out, or the elements of a piece, as
    'del urls[1:3]'. IndexError for a place the list does not have."""
    if not isinstance(index, slice):
      return self.remove(self._fromEnd(index))
    places = range(*index.indices(self.size()))
    if places.step in (1, -1):
      if places:
        self._erase(min(places), len(places))
      return
    for place in sorted(places, reverse=True):
      self._erase(place, 1)

  def __iter__(self) -> Iterator:
    """Gives the elements, the first first. One put in or taken out while a
    program goes through them is seen as in a list of Python."""
    place = 0
    while place < self.size():
      yield self._read(place)
      place += 1

  def __add__(self, other: Any) -> Any:
    """Gives a new list of the elements of this one and then those of
    another, as Qt's 'QList operator+(const QList &lhs, const QList &rhs)';
    of a list or a tuple of Python as well."""
    if not isinstance(other, (QList, list, tuple)):
      return NotImplemented
    return self._getSpecialization()([*self, *other])

  def __radd__(self, other: Any) -> Any:
    """Gives a new list of the elements of a list or a tuple of Python and
    then those of this one."""
    if not isinstance(other, (list, tuple)):
      return NotImplemented
    return self._getSpecialization()([*other, *self])

  def __iadd__(self, other: Any) -> Any:
    """Adds what 'append' takes, as Qt's 'QList &QList::operator+=': 'urls +=
    more' or 'urls += url'. Of a list or tuple of Python it adds each
    element, as Python does, also to a list of lists."""
    if isinstance(other, (list, tuple)):
      self._layIn(self.size(), self._layAll([*other]))
    else:
      self.append(other)
    return self

  def __lshift__(self, other: Any) -> Any:
    """Adds what 'append' takes and gives the list, as Qt's 'QList
    &QList::operator<<': 'urls << url << more'."""
    self.append(other)
    return self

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
    return '%s([%s])' % (self._getOwnClass().__name__, shown)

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
      bases = (cls,)
      if name == 'QByteArray':
        #  Qt's 'QListSpecialMethods<QByteArray>': what this one has more.
        from ._byte_array_joins import ByteArrayJoins
        bases = (ByteArrayJoins,)
      return type(cls)('QList[%s]' % name, bases, space)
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
    numbers, written by hand there. Of 'QList' itself, QtCore, and of a class
    Qt builds on a list, as QPolygon, its own.
    """
    if cls.__element_name__ is None or cls.__empty_ritual__ is not None:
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
    self._getMadeSpecialization()
    self._noteCreation(self._getOwnClass(), self._makeEmpty)

  @overload(object)
  @overload(list)
  @overload(tuple)
  def __init__(self, elements: Any) -> None:
    """
    Makes a list of the elements of a list or tuple of Python, or of anything
    else Python goes through, as a 'range' or another list of Qt, which is
    copied so. Each is checked here, on the line that makes the list. The C++
    list is made at the first use.

    Raises
    ------

    TypeError
      An element is not of what the specialization holds, or what was handed
      has no elements.
    """
    self._makeOf(self._elementsOf(elements))

  def _makeOf(self, elements: List[Any]) -> None:
    """Notes how the C++ list is made of elements of Python, each checked
    here."""
    kind = self._getMadeSpecialization()
    rituals = kind.__list_rituals__
    elements = [self._fitElement(element) for element in elements]
    handed = [self._handOver(element) for element in elements]

    def create() -> int:
      """Makes the C++ list and adds each element."""
      partName = kind._getPartName()
      address = self._makeEmpty()
      for one in handed:
        Rituals.callFrom(partName, rituals['add'], address, one)
      self.__kept_elements__ = None
      return address

    if kind.__element_crossing__ == 'address':
      for one, element in zip(handed, elements):
        self._noteIn(one, element)

    self._keepMemoryOf(*elements)
    #  What was handed over for an element is the address of its C++
    #  object, so the elements are kept until the C++ list is made.
    self.__kept_elements__ = elements
    self._noteCreation(self._getOwnClass(), create)

  def _makeEmpty(self) -> int:
    """Makes an empty C++ list, or one of the class Qt builds on it, and
    gives its address."""
    if self.__empty_ritual__ is not None:
      return Rituals.callFrom(self._getPartName(), self.__empty_ritual__)
    kind = self._getMadeSpecialization()
    return Rituals.callFrom(
        kind._getPartName(), kind.__list_rituals__['make'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _bytesToOwn(
      data: Any,
      function: str,
      least: int = 0,
  ) -> Optional[int]:
    """
    Gives the address of a new C++ 'QList<uchar>' of the bytes handed over,
    for a function of Qt that takes such a list by its address and removes
    it itself, as 'QCustom3DVolume::setTextureData'. What was handed over
    stays the program's.

    Parameters
    ----------

    data : Any
      The bytes: any object with the buffer protocol, as bytes, a bytearray
      or an array of numpy, a list or tuple of numbers from 0 to 255, or a
      'QList['uchar']'. None gives None, no list.

    function : str
      The function of Qt, for the words of an error; see
      'CuteMixin._roomFor'.

    least : int
      How many bytes Qt reads there without a look, where that is known.

    Raises
    ------

    TypeException
      'data' holds no bytes, as an int, which is no address here.

    TypeError
      A list or tuple of Python holds something else than numbers.

    ValueError
      A number of a list or tuple is no byte, or the bytes are fewer than Qt
      reads.

    MemoryError
      The system has no room for so many.
    """
    if data is None:
      return None
    kind = QList['quint8']
    if isinstance(data, (list, tuple)):
      data = bytes(data)
    #  A class a program built on 'bytes' may say another length than it has.
    if type(data) is not bytes and not isinstance(data, kind):
      try:
        data = memoryview(data).tobytes()
      except TypeError:
        raise TypeException(
            'data', data, kind, bytes, bytearray, memoryview, list,
            tuple) from None
    if len(data) < least:
      infoSpec = """Qt's '%s' reads %d bytes, without a look, and %d were
      handed over."""
      info = infoSpec % (function, least, len(data))
      raise ValueError(' '.join(info.split()))
    if isinstance(data, kind):
      return Rituals.callFrom(
          'QtCore', 'ritual_cute_list_copy_quint8', CuteMixin._valueOf(data))
    CuteMixin._roomFor(len(data), 1, function)
    address, _ = CuteMixin._memoryOf(data)
    return Rituals.callFrom(
        'QtCore', 'ritual_cute_list_of_bytes', address, len(data))

  def _copyToKeep(self) -> Any:
    """Gives a list of the specialization made of the elements of this one;
    see 'CuteMixin._copyToKeep'."""
    return type(self)([*self])

  def _fitElement(self, element: Any) -> Any:
    """Gives a list of lists the list a list or tuple of Python stands
    for, made of its elements: 'QList[QList[QUrl]]([[url], []])', and a
    QList[QByteArray] the QByteArray Python's bytes stand for, and a
    QList[QVariant] the QVariant a plain value stands for; see
    '_fitPlain'. What C++ makes an element of by itself is made one; see
    '_convertItem'. The caller keeps it for as long as its address is used.
    Anything else is given back as it is."""
    kind = self._getMadeSpecialization()
    crossing, wanted = kind.__element_crossing__, kind.__element_class__
    if crossing != 'list':
      return self._convertItem(
          crossing, wanted, self._fitPlain(wanted, element))
    if not isinstance(element, (list, tuple)):
      return element
    return kind.__element_class__(element)

  def _handOver(self, element: Any, kept: bool = True) -> Any:
    """
    Turns an element into what the rituals of the list take in its
    place, and refuses one the specialization does not hold.

    Parameters
    ----------

    element : Any
      The element.

    kept : bool
      Whether it goes into the list. One that is only looked for, or stands
      in the list already, stays whose it is.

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
      qtClass = vars(wanted).get('__qt_class__', None)
      if qtClass != 'QModelIndex':
        return CuteMixin._valueOf(element, qtClass)
      #  C++ copies or compares it, and reads nothing of its model: what is
      #  handed the list looks; see '_lookBeforeHanding'.
      return CuteMixin._bareValueOf(element, qtClass)
    if crossing == 'address':
      if kept and element._isLentClass():
        #  Nobody takes it over, and the list has its address alone.
        self.__lent_elements__ = self.__lent_elements__ or []
        self.__lent_elements__.append(element)
      return self._partOf(element, wanted, kept)
    if crossing == 'enum':
      return element.value
    return element

  def _takeBack(self, given: Any) -> Any:
    """Turns what a ritual of the list gives for an element into the
    element; see 'CuteContainer._takeOf'. One Qt gave the address of may be
    gone since; see '_holdGiven'."""
    held = self.__held_elements__
    if self.__given_mark__ is not None and given is not None and (
        not held or given not in held):
      wanted = self._getMadeSpecialization().__element_class__
      if self._isGoneSince(given):
        found = Ugly.sideAt(given)
        if found is None or not found.uglySide.isGone():
          found = wanted._cuteGoing(given)
      else:
        found = self._standingAt(wanted, given)
      #  From here on it is the program's, with all it puts on it, for as
      #  long as the list has it, as with a list of Python.
      self._noteIn(given, found)
      return found
    return self._takeOf('element', given)

  def _holdGiven(self) -> None:
    """
    Guards what is in a list Qt gave, in one call or two for the whole of it:
    C++ holds the addresses of objects alone, as those of the items of
    'scene.items()', and Qt may remove one before the program reads it. Its
    cute object, made as it is read, says so then. In the place of making
    every one at once, as a set or a map does, the list holds the cute
    objects there are already, and each it makes later: a row that was looked
    at and is taken out of its tree is the program's by this list alone. Of
    a list of indexes C++ notes what each stands for; see 'IndexUgly'.
    Written by hand on 2026-12-23 (the
    ledger's P227).
    """
    kind = self._getMadeSpecialization()
    wanted, crossing = kind.__element_class__, kind.__element_crossing__
    from . import QModelIndex, QObject
    address = int(self.uglySide.getAddress())
    if crossing == 'value' and wanted is QModelIndex:
      IndexUgly.keepAll(address)
    if crossing != 'address':
      return
    qtClass = vars(wanted).get('__qt_class__', None)
    partName, guard = QList.__telling_items__.get(qtClass, None), None
    if partName is not None:
      Ugly.startTelling(partName)
      if qtClass == 'QGraphicsItem':
        guard = Rituals.callFrom(
            partName, 'ritual_cute_guard_items', address)
      else:
        Rituals.callFrom(
            partName, 'ritual_cute_list_tells_%s' % qtClass, address)
    elif issubclass(wanted, QObject):
      partName = 'QtCore'
      guard = Rituals.callFrom(
          partName, 'ritual_cute_guard_objects', address)
    self.__given_mark__ = EndMark()
    count = self.size()
    if count:
      #  Where C++ has them, one address after the other.
      cells = (ctypes.c_void_p * count).from_address(Rituals.callFrom(
          'QtCore', 'ritual_cute_list_begin', address))
      known = Ugly.__by_address__
      for each in {*cells}:
        ugly = known.get(each, None)
        #  One of a QObject that is gone may be known by the place still, at
        #  which another stands now.
        if ugly is not None and not ugly.isGone():
          self._noteIn(each, Ugly.sideAt(each))
    if guard is not None:
      self.__given_guard__ = partName, guard
      weakref.finalize(
          self, Rituals.callFrom, partName, 'ritual_cute_guard_drop',
          guard).atexit = False

  def _isGoneSince(self, given: int) -> bool:
    """Says whether the object at an address that Qt gave in this list has
    been removed since; see '_holdGiven'."""
    if self.__given_mark__.isGone(given):
      return True
    if self.__given_guard__ is None:
      return False
    partName, guard = self.__given_guard__
    return Rituals.callFrom(partName, 'ritual_cute_guard_gone', guard, given)

  def _lookBeforeHanding(self) -> None:
    """
    Looks whether each object the list has the address of is still there,
    and what each index in it stands for, as Qt is handed the whole list and
    reads them. Written by hand on 2026-12-23 (the ledger's P227 and P237).

    Raises
    ------

    RuntimeError
      One is gone.
    """
    kind = self._getMadeSpecialization()
    if self._isOfIndexes():
      IndexUgly.needAll(int(self.uglySide.getAddress()))
    if kind.__element_crossing__ != 'address':
      return
    wanted, held = kind.__element_class__, self.__held_elements__ or dict()
    for side, _ in list(held.values()):
      side._halfOn(wanted).uglySide.getAddress()
    mark = self.__given_mark__
    if mark is None:
      return
    if not mark.isAnyGone():
      if self.__given_guard__ is None or not Rituals.callFrom(
          self.__given_guard__[0], 'ritual_cute_guard_any_gone',
          self.__given_guard__[1]):
        return
    for given in self._walk('element', True):
      if given is None or given in held:
        continue
      if self._isGoneSince(given):
        self._takeBack(given).uglySide.getAddress()

  def _isOfIndexes(self) -> bool:
    """Says whether this is a list of QModelIndex, which C++ knows more of;
    see 'IndexUgly'. Written by hand on 2026-12-23 (the ledger's P237)."""
    kind = self._getMadeSpecialization()
    if kind.__element_crossing__ != 'value':
      return False
    qtClass = vars(kind.__element_class__).get('__qt_class__', None)
    return True if qtClass == 'QModelIndex' else False

  def _fromEnd(self, index: Any) -> int:
    """
    Gives the place in the list '[]' names: as it is, or counted from the end
    for a negative one.

    Raises
    ------

    TypeError
      'index' is not an 'int'.

    IndexError
      The list has no such place.
    """
    return self._placeFromEnd(self._checkedInt(index), self.size())

  @staticmethod
  def _checkedInt(index: Any) -> int:
    """Gives a place as it is. TypeError for what is no 'int', a 'bool' among
    them."""
    if isinstance(index, bool) or not isinstance(index, int):
      infoSpec = """A place in a list is an 'int', but received '%s'."""
      raise TypeError(infoSpec % type(index).__name__)
    return index

  def _layAll(self, elements: List[Any]) -> List[Tuple[int, Any]]:
    """Lays elements into memory as C++ has them, every one checked before
    the list is changed: the address of each, and what holds it until Qt has
    copied it. See 'CuteContainer._cellOf'."""
    elements = [self._fitElement(element) for element in elements]
    handed = [self._handOver(element) for element in elements]
    out = []
    for element, one in zip(elements, handed):
      address, cell = self._cellOf('element', one)
      out.append((address, (element, cell)))
    #  Qt is handed where they were laid, and no address of theirs.
    Rituals.forgetLoose(handed)
    return out

  def _layIn(self, place: int, given: List[Tuple[int, Any]]) -> None:
    """Puts what '_layAll' gave into the list, in front of what stands at a
    place, which is there, or is the end."""
    meta, address = self._findMeta(), int(self.uglySide.getAddress())
    for offset, laid in enumerate(given):
      Rituals.callFrom(
          'QtCore', 'ritual_cute_sequence_insert', meta, address,
          place + offset, laid[0])
      self._noteLaid(laid)

  def _noteLaid(self, laid: Tuple[int, Any]) -> None:
    """Holds the cute object of an element that crosses by its address, as
    '_lay' or '_layAll' laid it, once it is in the list. Of an index the list
    knows from here on what is known of it."""
    if self._isOfIndexes():
      IndexUgly.giveTo(int(self.uglySide.getAddress()), int(laid[0]))
    self._keepMemoryOf(laid[1][0])
    if self._getMadeSpecialization().__element_crossing__ == 'address':
      self._noteIn(
          ctypes.c_void_p.from_address(laid[0]).value, laid[1][0])

  def _lay(self, element: Any) -> Tuple[int, Any]:
    """Lays an element the list has itself, or one '_blank' gave, into
    memory, as '_layAll' does: None, the address of no object, among them."""
    handed = None
    if element is not None:
      handed = self._handOver(element, kept=False)
    address, cell = self._cellOf('element', handed)
    return address, (element, cell)

  def _checkCount(self, count: int, place: int = 0) -> int:
    """Gives a number of elements as it is. IndexError where the list does
    not have as many, counted from a place on."""
    self._checkPart(place, count, self.size())
    return count

  @staticmethod
  def _checkMany(count: int) -> int:
    """Gives how many elements there shall be as it is. ValueError for fewer
    than none."""
    if count < 0:
      infoSpec = """A list cannot have %d elements."""
      raise ValueError(infoSpec % count)
    return count

  def _write(self, place: int, laid: Tuple[int, Any]) -> None:
    """Writes an element, as '_lay' or '_layAll' gave it, over the one at a
    place that is there."""
    before = self._addressesAt(place, 1)
    Rituals.callFrom(
        'QtCore', 'ritual_ZNK13QMetaSequence15setValueAtIndexEPvxPKv',
        self._findMeta(), int(self.uglySide.getAddress()), place, laid[0])
    self._noteLaid(laid)
    self._noteOut(*before)

  def _addressesAt(self, place: int, count: int) -> List[Any]:
    """Gives the addresses at some places that are there, where the list
    holds cute objects by them; see '_noteIn'."""
    if not self.__held_elements__:
      return []
    ritual = self._getMadeSpecialization().__list_rituals__['at']
    return [
        self.uglySide.call(ritual, k) for k in range(place, place + count)]

  def _erase(self, place: int, count: int) -> None:
    """Takes as many elements as 'count' says out, from a place on. They are
    all there."""
    if count:
      before = self._addressesAt(place, count)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_sequence_erase', self._findMeta(),
          int(self.uglySide.getAddress()), place, count)
      self._noteOut(*before)

  def _read(self, place: int) -> Any:
    """Gives the element at a place that is there."""
    ritual = self._getMadeSpecialization().__list_rituals__['at']
    return self._takeBack(self.uglySide.call(ritual, place))

  def _walk(self, side: str, bare: bool = False) -> List[Any]:
    """Gives every element, as 'CuteContainer._walk' does for a set."""
    ritual = self._getMadeSpecialization().__list_rituals__['at']
    found = [self.uglySide.call(ritual, k) for k in range(self.size())]
    return found if bare else [self._takeBack(one) for one in found]

  def _blank(self) -> Any:
    """Gives an element made from nothing, as C++ makes one: 0, an empty
    text, a 'QUrl()', or None for an object held by its address."""
    kind = self._getMadeSpecialization()
    if kind.__element_crossing__ == 'address':
      return None
    if kind.__element_crossing__ == 'enum':
      return kind.__element_class__(0)
    return kind.__element_class__()

  def _isMore(self, given: Any) -> bool:
    """Says whether 'append' is handed elements and not one: another list of
    the specialization, or a list or tuple of Python, which in a list of
    lists is one element."""
    kind = self._getMadeSpecialization()
    if isinstance(given, QList):
      return not isinstance(given, kind.__element_class__)
    if kind.__element_crossing__ == 'list':
      return False
    return isinstance(given, (list, tuple))

  def _placesOf(self, element: Any) -> Iterator:
    """Gives each place an element equal to the one given stands at, the
    first first. TypeError, at once, for one the list does not hold."""
    element = self._fitElement(element)
    self._handOver(element, kept=False)
    return (place for place in range(self.size())
            if self._read(place) == element)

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

  def length(self) -> int:
    """Gives what 'size' gives, as Qt's 'qsizetype QList::length() const'."""
    return self.size()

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
    place = self._placeAt(self._checkedInt(index), self.size())
    return self._read(place)

  @overload(int)
  def value(self, index: int) -> Any:
    """Gives the element at a place, as Qt's 'T QList::value(qsizetype i)
    const': for a place the list does not have one made from nothing, as 0,
    '' or 'QUrl()', and None for an object held by its address."""
    if 0 <= index < self.size():
      return self._read(index)
    return self._blank()

  @overload(int, object)
  def value(self, index: int, defaultValue: object) -> Any:
    """Gives the element at a place, as Qt's 'T QList::value(qsizetype i,
    parameter_type defaultValue) const', and 'defaultValue' as it is for a
    place the list does not have."""
    return self._read(index) if 0 <= index < self.size() else defaultValue

  @overload()
  def first(self) -> Any:
    """Gives the first element, as Qt's 'const T &QList::first() const'.
    IndexError where the list is empty."""
    return self.at(0)

  @overload(int)
  def first(self, n: int) -> Any:
    """Gives a new list of the first 'n' elements, as Qt's 'QList<T>
    QList::first(qsizetype n) const'. IndexError where there are fewer."""
    return self.sliced(0, n)

  @overload()
  def last(self) -> Any:
    """Gives the last element, as Qt's 'const T &QList::last() const'.
    IndexError where the list is empty."""
    return self.at(max(self.size() - 1, 0))

  @overload(int)
  def last(self, n: int) -> Any:
    """Gives a new list of the last 'n' elements, as Qt's 'QList<T>
    QList::last(qsizetype n) const'. IndexError where there are fewer."""
    return self.sliced(self.size() - self._checkCount(n), n)

  @overload(int)
  def sliced(self, pos: int) -> Any:
    """Gives a new list of the elements from a place on, as Qt's 'QList<T>
    QList::sliced(qsizetype pos) const'. IndexError for a place past the
    end."""
    size = self.size()
    return self[self._placeAt(pos, size + 1):]

  @overload(int, int)
  def sliced(self, pos: int, n: int) -> Any:
    """Gives a new list of 'n' elements from a place on, as Qt's 'QList<T>
    QList::sliced(qsizetype pos, qsizetype n) const'. IndexError where they
    are not all there."""
    self._checkCount(n, pos)
    return self[pos:pos + n]

  @overload(int)
  @overload(int, int)
  def mid(self, pos: int, length: int = -1) -> Any:
    """Gives a new list of the elements from a place on, or of 'length' of
    them, as Qt's 'QList<T> QList::mid(qsizetype pos, qsizetype length = -1)
    const': of those that are there, where 'sliced' refuses. One before the
    start counts for the length all the same, as in Qt."""
    size = self.size()
    end = size if length < 0 else min(pos + length, size)
    return self[max(pos, 0):max(end, 0)]

  def chopped(self, n: int) -> Any:
    """Gives a new list without the last 'n' elements, as Qt's 'QList<T>
    QList::chopped(qsizetype n) const'. IndexError where there are fewer."""
    return self.sliced(0, self.size() - self._checkCount(n))

  @overload()
  def count(self) -> int:
    """Gives what 'size' gives, as Qt's 'qsizetype QList::count() const'."""
    return self.size()

  @overload(object)
  def count(self, value: object) -> int:
    """Gives how many elements equal one, as Qt's 'template <typename AT>
    qsizetype QList::count(const AT &value) const'. TypeError for one the
    list does not hold."""
    return sum(1 for _ in self._placesOf(value))

  def contains(self, value: Any) -> bool:
    """Says whether an element equals one, as Qt's 'template <typename AT>
    bool QList::contains(const AT &value) const'. TypeError for one the list
    does not hold; 'value in urls' is false there."""
    return self.indexOf(value) != -1

  @overload(object)
  @overload(object, int)
  def indexOf(self, value: object, start: int = 0) -> int:
    """Gives the place of the first element that equals one, or -1, as Qt's
    'template <typename AT> qsizetype QList::indexOf(const AT &value,
    qsizetype from = 0) const': from a place on, counted from the end for a
    negative one. TypeError for one the list does not hold."""
    if start < 0:
      start = max(start + self.size(), 0)
    for place in self._placesOf(value):
      if place >= start:
        return place
    return -1

  @overload(object)
  @overload(object, int)
  def lastIndexOf(self, value: object, start: int = -1) -> int:
    """Gives the place of the last element that equals one, or -1, as Qt's
    'template <typename AT> qsizetype QList::lastIndexOf(const AT &value,
    qsizetype from = -1) const': from a place backwards, counted from the end
    for a negative one. TypeError for one the list does not hold."""
    if start < 0:
      start += self.size()
    return max((place for place in self._placesOf(value)
                if place <= start), default=-1)

  def startsWith(self, value: Any) -> bool:
    """Says whether the first element equals one, as Qt's 'bool
    QList::startsWith(parameter_type value) const'; false for an empty
    list."""
    return next(self._placesOf(value), -1) == 0

  def endsWith(self, value: Any) -> bool:
    """Says whether the last element equals one, as Qt's 'bool
    QList::endsWith(parameter_type value) const'; false for an empty
    list."""
    return self.size() - 1 in self._placesOf(value)

  def append(self, element: Any) -> None:
    """
    Calls Qt's 'void QList::append(const T &value)'. Handed another list of
    the specialization, or a list or tuple of Python, it adds each of its
    elements, as Qt's 'void QList::append(const QList<T> &value)'; in a list
    of lists those of Python are one element.

    Raises
    ------

    TypeError
      The element is not of what the specialization holds, or one of them is
      not; nothing is added then.
    """
    given = [*element] if self._isMore(element) else [element]
    ritual = self._getMadeSpecialization().__list_rituals__['add']
    #  What is made here, as of a list of Python, is kept until Qt
    #  copied it.
    given = [self._fitElement(one) for one in given]
    for one in [self._handOver(one) for one in given]:
      self.uglySide.call(ritual, one)
    self._keepMemoryOf(*given)

  def prepend(self, value: Any) -> None:
    """Puts an element in front of the first, as Qt's 'void
    QList::prepend(parameter_type value)'."""
    self._layIn(0, self._layAll([value]))

  @overload(int, object)
  def insert(self, i: int, value: object) -> None:
    """
    Puts an element in front of the one at a place, as Qt's 'QList::iterator
    QList::insert(qsizetype i, parameter_type value)'; at the end for the
    place after the last. Nothing is given back: Qt's iterator has no meaning
    in Python.

    Raises
    ------

    TypeError
      The element is not of what the specialization holds.

    IndexError
      The list has no such place.
    """
    self._layIn(self._placeAt(i, self.size() + 1), self._layAll([value]))

  @overload(int, int, object)
  def insert(self, i: int, count: int, value: object) -> None:
    """Puts an element 'count' times in front of the one at a place, as Qt's
    'QList::iterator QList::insert(qsizetype i, qsizetype count,
    parameter_type value)'. Refuses what the form above refuses, and fewer
    than none with ValueError."""
    place = self._placeAt(i, self.size() + 1)
    self._layIn(place, self._layAll([value]) * self._checkMany(count))

  def replace(self, i: int, value: Any) -> None:
    """Puts an element in the place of the one at a place, as Qt's 'void
    QList::replace(qsizetype i, parameter_type value)'. IndexError for a
    place the list does not have, TypeError for an element it does not
    hold."""
    place = self._placeAt(self._checkedInt(i), self.size())
    self._write(place, self._layAll([value])[0])

  @overload(int)
  @overload(int, int)
  def remove(self, i: int, n: int = 1) -> None:
    """Takes the element at a place out, or 'n' elements from there on, as
    Qt's 'void QList::remove(qsizetype i, qsizetype n = 1)'. IndexError where
    they are not all there. Python's 'remove', which takes an element, is
    Qt's 'removeOne'."""
    self._checkCount(n, i)
    self._erase(i, n)

  def removeAt(self, i: int) -> None:
    """Takes the element at a place out, as Qt's 'void
    QList::removeAt(qsizetype i)'. IndexError for a place the list does not
    have."""
    self._erase(self._placeAt(self._checkedInt(i), self.size()), 1)

  def removeFirst(self) -> None:
    """Takes the first element out, as Qt's 'void QList::removeFirst()'.
    IndexError where the list is empty."""
    self.removeAt(0)

  def removeLast(self) -> None:
    """Takes the last element out, as Qt's 'void QList::removeLast()'.
    IndexError where the list is empty."""
    self.removeAt(max(self.size() - 1, 0))

  def removeOne(self, value: Any) -> bool:
    """Takes the first element that equals one out and says whether there was
    one, as Qt's 'template <typename AT> bool QList::removeOne(const AT
    &value)'. TypeError for one the list does not hold."""
    place = self.indexOf(value)
    if place < 0:
      return False
    self._erase(place, 1)
    return True

  def removeAll(self, value: Any) -> int:
    """Takes every element that equals one out and gives how many there were,
    as Qt's 'template <typename AT> qsizetype QList::removeAll(const AT
    &value)'. TypeError for one the list does not hold."""
    places = [*self._placesOf(value)]
    for place in reversed(places):
      self._erase(place, 1)
    return len(places)

  def removeIf(self, pred: Callable) -> int:
    """Takes every element out for which a function gives true, and gives how
    many there were, as Qt's 'template <typename Predicate> qsizetype
    QList::removeIf(Predicate pred)'. The function is called once with each,
    before the first is taken out."""
    places = [place for place, one in enumerate([*self]) if pred(one)]
    for place in reversed(places):
      self._erase(place, 1)
    return len(places)

  def takeAt(self, i: int) -> Any:
    """Takes the element at a place out and gives it, as Qt's 'T
    QList::takeAt(qsizetype i)'. IndexError for a place the list does not
    have."""
    out = self.at(i)
    self._erase(i, 1)
    return out

  def takeFirst(self) -> Any:
    """Takes the first element out and gives it, as Qt's 'value_type
    QList::takeFirst()'. IndexError where the list is empty."""
    return self.takeAt(0)

  def takeLast(self) -> Any:
    """Takes the last element out and gives it, as Qt's 'value_type
    QList::takeLast()'. IndexError where the list is empty."""
    return self.takeAt(max(self.size() - 1, 0))

  def swapItemsAt(self, i: int, j: int) -> None:
    """Puts the elements at two places each in the other's, as Qt's 'void
    QList::swapItemsAt(qsizetype i, qsizetype j)'. IndexError for a place the
    list does not have."""
    size = self.size()
    first = self._placeAt(self._checkedInt(i), size)
    second = self._placeAt(self._checkedInt(j), size)
    one = self._lay(self._read(first))
    other = self._lay(self._read(second))
    self._write(first, other)
    self._write(second, one)

  def move(self, source: int, to: int) -> None:
    """Takes the element at one place out and puts it in so that it stands at
    another, as Qt's 'void QList::move(qsizetype from, qsizetype to)'.
    IndexError for a place the list does not have."""
    size = self.size()
    source = self._placeAt(self._checkedInt(source), size)
    to = self._placeAt(self._checkedInt(to), size)
    lifted = self._lay(self._read(source))
    self._erase(source, 1)
    self._layIn(to, [lifted])

  @overload(int)
  def resize(self, size: int) -> None:
    """Makes the list as long as 'size' says, as Qt's 'void
    QList::resize(qsizetype size)': takes the last elements out, or adds ones
    made from nothing, as 0, '' or 'QUrl()'."""
    more = self._checkMany(size) - self.size()
    if more < 0:
      return self._erase(size, -more)
    if more:
      self._layIn(self.size(), [self._lay(self._blank())] * more)

  @overload(int, object)
  def resize(self, size: int, c: object) -> None:
    """Makes the list as long as 'size' says, as Qt's 'void
    QList::resize(qsizetype size, parameter_type c)', adding 'c' where it is
    shorter. TypeError for a 'c' the list does not hold."""
    given = self._layAll([c])
    more = self._checkMany(size) - self.size()
    if more < 0:
      return self._erase(size, -more)
    self._layIn(self.size(), given * more)

  #  What a list of Python has and Qt's has under another name or not at
  #  all, by hand on 2026-12-23 (the ledger's P230). Where both have a name
  #  it is Qt's: 'remove', 'insert' and 'count'.

  def index(self, value: Any, start: int = 0,
            stop: Optional[int] = None) -> int:
    """Gives the place of the first element that equals one, as a list of
    Python: within a piece where that is given. ValueError where none does;
    'indexOf' gives -1."""
    start, stop, _ = slice(start, stop).indices(self.size())
    place = QList.indexOf(self, value, start)
    if not 0 <= place < stop:
      raise ValueError('%r is not in the list' % (value,))
    return place

  def extend(self, elements: Any) -> None:
    """Adds each of some elements, as a list of Python. None is added where
    one of them is refused."""
    self._layIn(self.size(), self._layAll([*elements]))

  def pop(self, index: int = -1) -> Any:
    """Takes the element at a place out and gives it, the last one with no
    place, as a list of Python. IndexError for a place the list does not
    have."""
    return QList.takeAt(self, self._fromEnd(index))

  def reverse(self) -> None:
    """Turns the order of the elements around, as a list of Python."""
    self[:] = [*self][::-1]

  def sort(self, *, key: Any = None, reverse: bool = False) -> None:
    """Sorts the elements, as a list of Python: by what 'key' gives for
    each, and from the greatest down with 'reverse'."""
    self[:] = sorted(self, key=key, reverse=reverse)

  def copy(self) -> Any:
    """Gives a new list of the same elements, as a list of Python."""
    return self[:]

  @overload(object)
  @overload(object, int)
  def fill(self, value: object, size: int = -1) -> Any:
    """Puts one element in every place, and gives the list, as Qt's 'QList<T>
    &QList::fill(parameter_type value, qsizetype size = -1)': in as many as
    'size' says, and as many as there are without it."""
    given = self._layAll([value])
    count = self.size() if size < 0 else size
    self.clear()
    self._layIn(0, given * count)
    return self
