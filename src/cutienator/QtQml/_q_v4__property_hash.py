"""
QV4::PropertyHash binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4internalclass_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::PropertyHash to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PropertyHash(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::PropertyHash: a plain Python object standing in
  front of one C++ QV4::PropertyHash.

  C++ hands a QV4::PropertyHash around as a copy, so every C++
  QV4::PropertyHash behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::PropertyHash that has a ritual and that Python
  can call so far, 3 names in all: 'addEntry', 'lookup', 'detach'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::PropertyHash that Python can read are attributes, 1 in all: 'd'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::PropertyHash::~PropertyHash()': the destructor: Python removes
    its C++ QV4::PropertyHash by it, and has no other use for it.
  - Qt's 'PropertyHash &QV4::PropertyHash::operator=(const PropertyHash
    &other)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QV4::PropertyHash is created at the first use, not by
    'QV4::PropertyHash(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::PropertyHash back gives a copy the ritual made
    for Python, in a new cute QV4::PropertyHash.
  """

  #  The classes Qt writes inside QV4::PropertyHash, each a class in here as
  #  in C++.

  class Entry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::PropertyHash::Entry: a plain Python object
    standing in front of one C++ QV4::PropertyHash::Entry.

    C++ hands a QV4::PropertyHash::Entry around as a copy, so every C++
    QV4::PropertyHash::Entry behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QV4::PropertyHash::Entry yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::PropertyHash::Entry that Python can read are attributes, 3 in all:
    'identifier', 'index', 'setterIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::PropertyHash::Entry::~Entry()': the destructor: Python
      removes its C++ QV4::PropertyHash::Entry by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::PropertyHash::Entry is created at the first use, not by
      'QV4::PropertyHash::Entry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::PropertyHash::Entry back gives a copy the
      ritual made for Python, in a new cute QV4::PropertyHash::Entry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::PropertyHash::Entry'

    #  Qt's '~QV4::PropertyHash::Entry()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::PropertyHash::Entry behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV412PropertyHash5EntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::PropertyHash::Entry, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    identifier = Field()
    index = Field()
    setterIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @identifier.GET
    def _getIdentifier(self) -> QV4.PropertyKey:
      """
      Reads Qt's data member 'QV4::PropertyKey
      QV4::PropertyHash::Entry::identifier' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QV4::PropertyHash::Entry. It keeps this object alive while it is held.
      """
      #  reads the data member PropertyKey
      #      QV4::PropertyHash::Entry::identifier
      address = self.uglySide.call(
          'ritual_get_3QV412PropertyHash5Entry10identifier',
      )
      return QV4.PropertyKey._cuteInside(address, self)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'uint QV4::PropertyHash::Entry::index'.
      """
      #  reads the data member uint QV4::PropertyHash::Entry::index
      return self.uglySide.call('ritual_get_3QV412PropertyHash5Entry5index')

    @setterIndex.GET
    def _getSetterIndex(self) -> int:
      """
      Reads Qt's data member 'uint QV4::PropertyHash::Entry::setterIndex'.
      """
      #  reads the data member uint QV4::PropertyHash::Entry::setterIndex
      return self.uglySide.call(
          'ritual_get_3QV412PropertyHash5Entry11setterIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @identifier.SET
    def _setIdentifier(self, value: QV4.PropertyKey) -> None:
      """
      Writes Qt's data member 'QV4::PropertyKey
      QV4::PropertyHash::Entry::identifier'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.PropertyKey):
        raise TypeException('identifier', value, QV4.PropertyKey)
      #  writes the data member PropertyKey
      #      QV4::PropertyHash::Entry::identifier
      self.uglySide.call(
          'ritual_set_3QV412PropertyHash5Entry10identifier',
          self._valueOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QV4::PropertyHash::Entry::index'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member uint QV4::PropertyHash::Entry::index
      self.uglySide.call('ritual_set_3QV412PropertyHash5Entry5index', value)

    @setterIndex.SET
    def _setSetterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QV4::PropertyHash::Entry::setterIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('setterIndex', value, int)
      #  writes the data member uint QV4::PropertyHash::Entry::setterIndex
      self.uglySide.call(
          'ritual_set_3QV412PropertyHash5Entry11setterIndex', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Entry:
      """
      Gives a new QV4::PropertyHash::Entry made by Qt's copy constructor: a
      C++ QV4::PropertyHash::Entry of its own, which Python owns, holding
      what this one holds.
      """
      return PropertyHash.Entry(self)

    def __deepcopy__(self, memo: dict) -> Entry:
      """As '__copy__': C++ copies a QV4::PropertyHash::Entry whole."""
      return PropertyHash.Entry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::PropertyHash::Entry::Entry()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-propertyhash-entry.html#Entry
      """
      #  QV4::PropertyHash::Entry::Entry()
      self._noteCreation(PropertyHash.Entry, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV412PropertyHash5EntryC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: PropertyHash.Entry) -> None:
      """
      Notes what was given, for Qt's 'QV4::PropertyHash::Entry::Entry(const
      QV4::PropertyHash::Entry &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-propertyhash-entry.html#Entry

      Parameters
      ----------

      other : PropertyHash.Entry
        Passed on as a value: Qt reads the C++ QV4::PropertyHash::Entry,
        which stays Python's own.
      """
      #  QV4::PropertyHash::Entry::Entry(const QV4::PropertyHash::Entry
      #      &other)
      self._noteCreation(PropertyHash.Entry, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV412PropertyHash5EntryC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::PropertyHash'

  #  Qt's '~QV4::PropertyHash()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::PropertyHash behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412PropertyHashD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::PropertyHash, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QV4.PropertyHashData]:
    """
    Reads Qt's data member 'QV4::PropertyHashData * QV4::PropertyHash::d'.
    """
    #  reads the data member PropertyHashData * QV4::PropertyHash::d
    address = self.uglySide.call('ritual_get_3QV412PropertyHash1d')
    return QV4.PropertyHashData._cuteAt(address)

  @overload(WAIT['QV4.PropertyKey'])
  def lookup(self, identifier: QV4.PropertyKey) -> Optional[Entry]:
    """
    Calls Qt's 'Entry *QV4::PropertyHash::lookup(PropertyKey identifier)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyhash.html#lookup

    Parameters
    ----------

    identifier : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.

    Returns
    -------

    Optional[Entry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Entry *QV4::PropertyHash::lookup(PropertyKey identifier) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412PropertyHash6lookupENS_11PropertyKeyE',
        self._valueOf(identifier),
    )
    return QV4.PropertyHash.Entry._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QV4.PropertyHashData) -> None:
    """
    Writes Qt's data member 'QV4::PropertyHashData * QV4::PropertyHash::d'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.PropertyHashData, NoneType)):
      raise TypeException('d', value, QV4.PropertyHashData, NoneType)
    #  writes the data member PropertyHashData * QV4::PropertyHash::d
    self.uglySide.call(
        'ritual_set_3QV412PropertyHash1d', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertyHash:
    """
    Gives a new QV4::PropertyHash made by Qt's copy constructor: a C++
    QV4::PropertyHash of its own, which Python owns, holding what this one
    holds.
    """
    return PropertyHash(self)

  def __deepcopy__(self, memo: dict) -> PropertyHash:
    """As '__copy__': C++ copies a QV4::PropertyHash whole."""
    return PropertyHash(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::PropertyHash::PropertyHash()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyhash.html#PropertyHash
    """
    #  QV4::PropertyHash::PropertyHash()
    self._noteCreation(PropertyHash, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412PropertyHashC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertyHash) -> None:
    """
    Notes what was given, for Qt's 'QV4::PropertyHash::PropertyHash(const
    PropertyHash &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyhash.html#PropertyHash

    Parameters
    ----------

    other : PropertyHash
      Passed on as a value: Qt reads the C++ QV4::PropertyHash, which stays
      Python's own.
    """
    #  QV4::PropertyHash::PropertyHash(const PropertyHash &other)
    self._noteCreation(PropertyHash, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412PropertyHashC1ERKS0_', self._valueOf(other),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(Entry, int)
  def addEntry(self, entry: Entry, classSize: int) -> None:
    """
    Calls Qt's 'void QV4::PropertyHash::addEntry(const Entry &entry, int
    classSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyhash.html#addEntry

    Parameters
    ----------

    entry : Entry
      Passed on as a value: Qt reads the C++ QV4::PropertyHash::Entry, which
      stays Python's own.

    classSize : int
      Passed on as it is.
    """
    #  void QV4::PropertyHash::addEntry(const Entry &entry, int classSize)
    self.uglySide.call(
        'ritual_ZN3QV412PropertyHash8addEntryERKNS0_5EntryEi',
        self._valueOf(entry), classSize,
    )

  @overload(bool, int)
  def detach(self, grow: bool, classSize: int) -> None:
    """
    Calls Qt's 'void QV4::PropertyHash::detach(bool grow, int classSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-propertyhash.html#detach

    Parameters
    ----------

    grow : bool
      Passed on as it is.

    classSize : int
      Passed on as it is.
    """
    #  void QV4::PropertyHash::detach(bool grow, int classSize)
    self.uglySide.call(
        'ritual_ZN3QV412PropertyHash6detachEbi', grow, classSize,
    )
