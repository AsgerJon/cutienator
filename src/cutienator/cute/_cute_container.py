"""
CuteContainer is what the cute lists, sets and maps of Qt have in common.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import re
import threading
from typing import TYPE_CHECKING

from ..occult import Rituals, Ugly
from . import CuteMixin, MetaCute, Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

#  Says, for each thread apart, that a list, a set or a map of Python is
#  tried as it is; see 'CuteContainer._takeAsItIs'.
_TRYING = threading.local()

#  The classes of Qt whose objects look into memory they do not own; see
#  '_keepMemoryOf'.
VIEWS = ('QStringView', 'QAnyStringView', 'QByteArrayView', 'QLatin1String')


class CuteContainer(CuteMixin, metaclass=MetaCute):
  """
  What QList, QSet and the maps of Qt have in common here. In Qt they have
  nothing in common but that its meta-type system knows each of them: a
  QMetaSequence says how a list is changed, a QMetaAssociation how a set or a
  map is, each by functions C++ fills in for the specialization. A list
  inserts and removes by its QMetaSequence, and a set and a map look up,
  remove and are read by their QMetaAssociation. So a specialization needs
  one ritual for all of it, the one giving that object
  ('ritual_list_meta_sequence_QUrl'), and the rituals working on it are the
  same for every one ('cute_containers.cpp' of QtCore).

  You never use this class by name.

  Terms
  -----

  - A side of a container is what it holds at one end: 'element' for a list
    or a set, 'key' and 'value' for a map. The specialization says of each
    its name, its class and how one crosses to C++, as
    '__element_name__', '__element_class__' and '__element_crossing__'.
  - A cell is the memory one of a side lies in, as C++ has it: four bytes for
    a 'quint32', an address for a QAction. Qt's two classes take and give one
    by the address of its cell.
  """

  #@ NAMESPACE

  #  Class Variables
  #  In a class of containers: what its specializations are known by to Qt's
  #  meta-type system, as the names of their rituals have it.
  __meta_role__ = 'meta_association'
  #  In a specialization: the address of its QMetaSequence or its
  #  QMetaAssociation, asked for once and kept for good; and the type of
  #  'ctypes' of the cell of each side, under the name of the side.
  __meta_container__: Optional[int] = None
  __side_numbers__: Optional[Dict[str, Any]] = None
  #  The cute objects of what the container has the addresses of, by these,
  #  each with how often it was put in; see '_noteIn' and '_holdGiven'.
  __held_elements__: Optional[Dict[int, List[Any]]] = None
  #  The type of 'ctypes' of each type of number, under the name the
  #  specialization has it by; see 'QList.__number_specializations__'.
  __number_cells__ = {
      'int': ctypes.c_int, 'quint32': ctypes.c_uint,
      'qint64': ctypes.c_longlong, 'quint64': ctypes.c_ulonglong,
      'qsizetype': ctypes.c_ssize_t, 'qint16': ctypes.c_short,
      'quint16': ctypes.c_ushort, 'quint8': ctypes.c_ubyte,
      'qint8': ctypes.c_byte, 'qreal': ctypes.c_double,
      'float': ctypes.c_float, 'bool': ctypes.c_bool,
  }

  #@ GETTERS

  @staticmethod
  def getMetaRitual(make: str, role: str) -> str:
    """
    Gives the ritual of a specialization that gives what Qt's meta-type
    system knows of it, by the name of the one making it:
    'ritual_list_meta_type_QUrl' for 'ritual_list_make_QUrl', and
    'ritual_cute_shader_key_list_meta_type' for
    'ritual_cute_shader_key_list_make'.

    Parameters
    ----------

    make : str
      The ritual making one.

    role : str
      'meta_type', 'meta_sequence' or 'meta_association'.
    """
    return re.sub('_make(?=_|$)', '_%s' % role, make, count=1)

  @classmethod
  def _getRituals(cls) -> Dict[str, str]:
    """Gives the rituals of the specialization, completed: 'make', 'size' and
    so on."""
    kind = cls._getMadeSpecialization()
    for name in ('__list_rituals__', '__set_rituals__', '__map_rituals__'):
      rituals = kind.__dict__.get(name, None)
      if rituals:
        return rituals
    infoSpec = """'%s' is no specialization of a container of Qt."""
    raise TypeError(infoSpec % cls.__name__)

  @classmethod
  def _findMeta(cls) -> int:
    """
    Gives the address of the QMetaSequence or the QMetaAssociation of the
    specialization, which C++ makes once and nobody removes.

    Raises
    ------

    NotImplementedError
      The specialization has no ritual giving it, as a map whose values
      cannot be made of nothing, 'QMap[int, QEventPoint]': C++ has no
      QMetaAssociation of it.
    """
    kind = cls._getMadeSpecialization()
    meta = kind.__dict__.get('__meta_container__', None)
    if meta is None:
      name = cls.getMetaRitual(
          kind._getRituals()['make'], kind.__meta_role__)
      meta = Rituals.callFrom(kind._getPartName(), name)
      type.__setattr__(kind, '__meta_container__', meta)
    return meta

  @classmethod
  def _findNumber(cls, side: str) -> Any:
    """Gives the type of 'ctypes' a number, a member or an address lies in
    memory as, for one side of the specialization."""
    kind = cls._getMadeSpecialization()
    numbers = kind.__dict__.get('__side_numbers__', None)
    if numbers is None:
      numbers = dict()
      type.__setattr__(kind, '__side_numbers__', numbers)
    if side not in numbers:
      crossing = getattr(kind, '__%s_crossing__' % side)
      if crossing == 'address':
        numbers[side] = ctypes.c_void_p
      elif crossing == 'enum':
        metaType = kind._findMetaType(side)
        numbers[side] = Signal._enumNumber(
            metaType.sizeOf(), metaType.flags().value)
      else:
        name = getattr(kind, '__%s_name__' % side).rpartition(' ')[2]
        numbers[side] = cls.__number_cells__[name]
    return numbers[side]

  @classmethod
  def _findMetaType(cls, side: str) -> Any:
    """Gives the QMetaType of what one side of the specialization holds."""
    from ..QtCore import QMetaAssociation, QMetaSequence
    kind = cls._getMadeSpecialization()
    if kind.__meta_role__ == 'meta_sequence':
      return QMetaSequence.fromContainer(kind).valueMetaType()
    meta = QMetaAssociation.fromContainer(kind)
    return meta.mappedMetaType() if side == 'value' else meta.keyMetaType()

  #@ Python API

  def __len__(self) -> int:
    """Gives how many the container holds."""
    return self.size()

  def __copy__(self) -> Any:
    """Gives a new one holding what this one holds, for 'copy.copy': copies
    of its values, as C++ copies a container, and the same objects where it
    holds them by their address."""
    return self._copyToKeep()

  def __deepcopy__(self, memo: Dict[int, Any]) -> Any:
    """As '__copy__': C++ has one way to copy a container."""
    return self._copyToKeep()

  #@ DOMAIN SPECIFIC

  @staticmethod
  def _partOf(held: Any, wanted: type, kept: bool = True) -> Optional[int]:
    """
    Gives the address a container of addresses has for an object: that of the
    part of it belonging to the class the container holds. That is another
    than the address of the object where the class of the object is built on
    that one beside another, as a QGraphicsTextItem is a QObject first and a
    QGraphicsItem second.

    Parameters
    ----------

    held : Any
      The cute object.

    wanted : type
      The cute class the container holds, as 'QGraphicsItem'.

    kept : bool
      Whether Qt keeps the address, as in a list it is put into, or only
      compares it, as where it is looked for: the object stays Python's then.
      See 'CuteMixin._addressOf'.
    """
    qtClass = wanted.__dict__.get('__qt_class__', None)
    if held.__half_classes__:
      held = held._halfAs(qtClass) or held
    if qtClass is not None and not held.__half_classes__ and (
        held._findCast(qtClass) is None):
      qtClass = None
    if kept:
      return CuteMixin._addressOf(held, qtClass)
    if qtClass is None:
      return held.uglySide.getAddress()
    return held._addressAs(qtClass)

  @staticmethod
  def _fitPlain(wanted: Any, value: Any) -> Any:
    """
    Gives what is handed for an element, a key or a value of a container
    holding 'wanted': Python's bytes as a QByteArray where that is held
    (see 'BytesLike'), and a plain value as a QVariant where QVariant is
    held, as the "me" of 'QGeoServiceProvider("osm", {"osm.useragent":
    "me"})' (his word of 2026-12-20, the ledger's P173); None there as an
    empty QVariant. Anything else, or what a QVariant cannot be made of,
    is given back as it is, for the caller to refuse.

    Parameters
    ----------

    wanted : Any
      The class the container holds there.

    value : Any
      What was handed.
    """
    from . import BytesLike, CuteValue
    value = BytesLike.fit(wanted, value)
    if not isinstance(wanted, type) or isinstance(value, wanted):
      return value
    if wanted.__dict__.get('__qt_class__', None) != 'QVariant':
      return value
    if value is None:
      #  An empty QVariant, as None from the 'data' of a model is (the
      #  ledger's P103), not the text QVariant makes of a C string.
      return wanted()
    try:
      made = wanted(value)
    except (TypeError, ValueError, OverflowError):
      return value
    #  One that only carries an object of Python is none here; see
    #  '_convertItem'.
    return value if CuteValue.isCarrying(made) else made

  def _readsOthers(self, creationCall: Callable) -> bool:
    """Says no: a container holds what it was given in a list of its own,
    looked at as it is made, so nothing a program does after changes it. Its
    C++ container is made at the first use, and a specialization this machine
    has not fails there. Written by hand on 2026-12-26 (the ledger's
    P355)."""
    return False

  @staticmethod
  def _convertItem(crossing: Optional[str], wanted: Any, value: Any) -> Any:
    """
    Gives what C++ would make of an item by itself, where a container holds
    'wanted': a QKeySequence of the 'Ctrl+B' in 'action.setShortcuts([
    'Ctrl+B', 'Ctrl+C'])', or the number of the member in 'QList[int]([
    Qt.ItemDataRole.DisplayRole])' (his word of 2026-12-22, the ledger's
    P212). The container holds only what it is for, as before. Anything else
    is given back as it is, for the caller to refuse, and so is all while a
    list is tried as it is; see '_takeAsItIs'.

    Parameters
    ----------

    crossing : Optional[str]
      How the item crosses to C++. One held by its address is never made of
      something else, nor is a member of an enumerating class.

    wanted : Any
      The class the container holds there.

    value : Any
      What was handed.
    """
    if crossing not in ('value', 'number', 'text') or isinstance(
        value, wanted) or getattr(_TRYING, 'asItIs', False):
      return value
    from . import CuteSpace, PlainValue
    value = PlainValue.ofNumber(value)
    if isinstance(value, wanted):
      return value
    #  An object Qt has no QVariant of is refused here: Qt reads the items of
    #  most lists and maps itself. 'QVariant(thing)' says that it is meant.
    fitting = CuteSpace._fitImplicit(wanted, value, asCarried=False)
    return value if fitting is None else fitting[0]

  @classmethod
  def _takeAsItIs(cls, value: Any) -> Any:
    """Makes a container of the class of one of Python, none of whose items
    is converted: TypeError where one does not fit as it is."""
    before = getattr(_TRYING, 'asItIs', False)
    _TRYING.asItIs = True
    try:
      return cls(value)
    finally:
      _TRYING.asItIs = before

  @classmethod
  def __convert_as__(cls, value: Any) -> Any:
    """
    Says what a signature naming the class takes in the place of one, as
    '__cast_as__', with each item converted as C++ would. 'CuteSpace' asks
    this where no signature takes the call as it is: so 'drawLines([QPoint(
    1, 1), QPoint(2, 2)])' goes on picking the form for a QPoint, and not
    the one for a QPointF, which stands before it.
    """
    return cls._makeOfPython(value, False)

  def _cellOf(self, side: str, handed: Any) -> Tuple[int, Any]:
    """
    Lays what a ritual of the specialization takes for one of a side into
    memory, as Qt's QMetaSequence and QMetaAssociation want it.

    Parameters
    ----------

    side : str
      'element', 'key' or 'value'.

    handed : Any
      The address of a value of a class of Qt or of an object, the number of
      a member, a number, or a text.

    Returns
    -------

    Tuple[int, Any]
      The address of the cell, and what holds it: the caller keeps that until
      Qt has read the cell.

    Raises
    ------

    OverflowError
      A whole number does not fit in its type of C++.
    """
    kind = self._getMadeSpecialization()
    crossing = getattr(kind, '__%s_crossing__' % side)
    if crossing in ('value', 'list'):
      return handed, None
    if crossing == 'text':
      from ..QtCore import QString
      text = QString(handed)
      return text.uglySide.getAddress(), text
    number = self._findNumber(side)
    if crossing == 'number':
      self._checkWhole(number, handed, "A '%s' was handed" % kind.__name__)
    if crossing == 'address':
      #  No ritual of an object runs here, so no one else would forget the
      #  note that it was handed over: it stays kept until Qt removes it.
      Ugly.takeHanded(handed)
    cell = number(handed)
    return ctypes.addressof(cell), cell

  def _takeOf(self, side: str, given: Any) -> Any:
    """Turns what a ritual gives for one of a side into it: a new cute object
    around a copy, the cute object standing for an address, the member of an
    enumerating class, or the text or the number itself."""
    kind = self._getMadeSpecialization()
    wanted = getattr(kind, '__%s_class__' % side)
    crossing = getattr(kind, '__%s_crossing__' % side)
    if crossing in ('value', 'list'):
      made = wanted._cuteOwning(given)
      if vars(wanted).get('__qt_class__', None) in VIEWS:
        made.__kept_bytes__ = self.__kept_bytes__
      return made
    if crossing == 'address':
      held = self.__held_elements__
      if held is not None and given in held:
        return held[given][0]
      return wanted._cuteAt(given)
    if crossing == 'enum':
      return wanted(given)
    return given

  @classmethod
  def _cuteOwning(cls, address: int) -> Any:
    """Gives a new container around a C++ one a ritual made for Python, as
    'CuteMixin._cuteOwning' does, which holds what is in it; see
    '_holdGiven'."""
    made = super()._cuteOwning(address)
    made._holdGiven()
    return made

  def _standAlone(self, name: str) -> None:
    """Has a container Qt lent a function of the program, as the items of
    'mimeData', and that the program keeps, stand for a copy of its own, see
    'CuteMixin._standAlone', which guards or holds what is in it from here
    on, as one Qt gave. Written by hand on 2026-12-23 (the ledger's P227)."""
    super()._standAlone(name)
    if not self.uglySide.isEmptied():
      self._holdGiven()

  def _holdGiven(self) -> None:
    """
    Makes and holds the cute object of each object Qt gave the address of in
    this container, as the items of 'scene.items()': C++ holds the addresses
    alone, and Qt may remove an object before the program reads it. Its cute
    object says so then. So does that of one Qt is removing right now, as the
    QBarSet 'barsetsRemoved' tells of. Written by hand on 2026-12-23 (the
    ledger's P225).
    """
    kind = self._getMadeSpecialization()
    for side in ('element', 'key', 'value'):
      if getattr(kind, '__%s_crossing__' % side, None) != 'address':
        continue
      wanted = getattr(kind, '__%s_class__' % side)
      held = self.__held_elements__ = self.__held_elements__ or dict()
      for given in self._walk(side, True):
        if given is not None and given not in held:
          held[given] = [self._standingAt(wanted, given), 1]

  @staticmethod
  def _standingAt(wanted: type, given: int) -> Any:
    """Gives the cute object of an object at an address, that of the program
    for one Qt is removing right now, or one that stands for nothing."""
    before = Ugly.sideAt(given)
    try:
      return wanted._cuteAt(given)
    except RuntimeError:
      return wanted._cuteGoing(given) if before is None else before

  def _keepMemoryOf(self, *elements: Any) -> None:
    """Holds the memory a view put into the container looks into, as a
    QStringView does: its copy in there looks into it as well, and so does
    each one read out of it. By hand on 2026-12-25 (the ledger's P312)."""
    held = [*(self.__kept_bytes__ or ())]
    for element in elements:
      if getattr(type(element), '__qt_class__', None) in VIEWS:
        held.extend(element.__kept_bytes__ or ())
    if held:
      self.__kept_bytes__ = (*{id(one): one for one in held}.values(),)

  def _noteIn(self, given: Any, element: Any) -> None:
    """Holds the cute object of an address a program put into the
    container, as often as it is in there, as a list of Python does."""
    if element is None or given is None:
      return
    if self.__held_elements__ is None:
      self.__held_elements__ = dict()
    self.__held_elements__.setdefault(int(given), [element, 0])[1] += 1

  def _noteOut(self, *addresses: Any) -> None:
    """Lets go of the cute objects of addresses taken out of the container;
    see '_noteIn'."""
    held = self.__held_elements__ or dict()
    for given in addresses:
      if given in held:
        held[given][1] -= 1
        if held[given][1] < 1:
          del held[given]

  def _walk(self, side: str, bare: bool = False) -> List[Any]:
    """
    Gives every one of a side of a set or a map, in the order Qt goes through
    them, stepping from each to the next: so reading takes as many steps as
    there are elements. All of them are read before the first is given, so a
    program may change the container while it goes through them.

    Parameters
    ----------

    side : str
      'element' for a set, 'key' or 'value' for a map.

    bare : bool
      Whether each is given as the ritual gives it, as an address, and not
      as what it is in Python.
    """
    kind = self._getMadeSpecialization()
    meta, mapped = self._findMeta(), side == 'value'
    crossing = getattr(kind, '__%s_crossing__' % side)
    count, ritual, cell = self.size(), 'ritual_cute_association_next', None
    if crossing == 'text':
      ritual = 'ritual_cute_association_next_text'
    elif crossing in ('value', 'list'):
      ritual = 'ritual_cute_association_next_copy'
    else:
      cell = self._findNumber(side)()
    spot = Rituals.callFrom(
        'QtCore', 'ritual_ZNK14QMetaContainer10constBeginEPKv', meta,
        int(self.uglySide.getAddress()))
    out = []
    try:
      for _ in range(count):
        if cell is None:
          given = Rituals.callFrom('QtCore', ritual, meta, spot, mapped)
        else:
          Rituals.callFrom(
              'QtCore', ritual, meta, spot, mapped, ctypes.addressof(cell))
          given = cell.value
        out.append(given if bare else self._takeOf(side, given))
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_ZNK14QMetaContainer20destroyConstIteratorEPKv',
          meta, spot)
    return out

  @staticmethod
  def _elementsOf(given: Any) -> List[Any]:
    """
    Gives what a list or a set is made of where it is made of neither a list
    nor a tuple of Python: each element of anything Python goes through, as a
    'range', a set, or another list of Qt.

    Raises
    ------

    TypeError
      Nothing goes through it.
    """
    try:
      return [*given]
    except TypeError:
      if hasattr(type(given), '__iter__'):
        raise
      infoSpec = """A list or a set is made of elements, as of those of a
      list or a 'range', but was handed '%s'."""
      info = infoSpec % type(given).__name__
      raise TypeError(' '.join(info.split())) from None

  #@ PUBLIC METHODS

  def isEmpty(self) -> bool:
    """Calls Qt's 'bool isEmpty() const': whether it holds nothing."""
    return self.size() == 0

  def clear(self) -> None:
    """Calls Qt's 'void clear()': takes everything out. Objects held by their
    address are not removed."""
    Rituals.callFrom(
        'QtCore', 'ritual_ZNK14QMetaContainer5clearEPv', self._findMeta(),
        int(self.uglySide.getAddress()))
    self.__held_elements__ = None
