"""
QV4::IdentifierTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4identifiertable_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::IdentifierTable to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class IdentifierTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::IdentifierTable: a plain Python object standing
  in front of one C++ QV4::IdentifierTable.

  C++ hands a QV4::IdentifierTable around as a copy, so every C++
  QV4::IdentifierTable behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::IdentifierTable that has a ritual and that
  Python can call so far, 13 names in all: 'addEntry', 'insertString',
  'insertSymbol', 'asPropertyKey', 'asPropertyKeyImpl', 'resolveId',
  'stringForId', 'symbolForId', 'markObjects', 'sweep', 'addIdentifierHash',
  'removeIdentifierHash', 'resolveStringEntry'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QV4::IdentifierTable
  that Python can read are attributes, 7 in all: 'engine', 'alloc', 'size',
  'numBits', 'entriesByHash', 'entriesById', 'idHashes'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::IdentifierTable::~IdentifierTable()': the destructor: Python
    removes its C++ QV4::IdentifierTable by it, and has no other use for it.
  - Qt's 'writes the data member Heap::StringOrSymbol **
    QV4::IdentifierTable::entriesByHash': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member Heap::StringOrSymbol **
    QV4::IdentifierTable::entriesById': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QV4::IdentifierTable is created at the first use, not by
    'QV4::IdentifierTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::IdentifierTable back gives a copy the ritual
    made for Python, in a new cute QV4::IdentifierTable.
  """

  #  The enums Qt writes inside QV4::IdentifierTable, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class KeyConversionBehavior(CuteNum):
    """
    The enum 'QV4::IdentifierTable::KeyConversionBehavior' of Qt, with the 2
    names Qt gives in it.
    """

    Default = Kee[int](0)
    ForceConversionToId = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::IdentifierTable'

  #  What C++ makes a QV4::IdentifierTable of, unasked, where a
  #  QV4::IdentifierTable is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QV4::IdentifierTable is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.ExecutionEngine',)

  #  Qt's '~QV4::IdentifierTable()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::IdentifierTable behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV415IdentifierTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::IdentifierTable, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  alloc = Field()
  size = Field()
  numBits = Field()
  entriesByHash = Field()
  entriesById = Field()
  idHashes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::IdentifierTable::engine'.
    """
    #  reads the data member ExecutionEngine * QV4::IdentifierTable::engine
    address = self.uglySide.call('ritual_get_3QV415IdentifierTable6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  @alloc.GET
  def _getAlloc(self) -> int:
    """
    Reads Qt's data member 'uint QV4::IdentifierTable::alloc'.
    """
    #  reads the data member uint QV4::IdentifierTable::alloc
    return self.uglySide.call('ritual_get_3QV415IdentifierTable5alloc')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'uint QV4::IdentifierTable::size'.
    """
    #  reads the data member uint QV4::IdentifierTable::size
    return self.uglySide.call('ritual_get_3QV415IdentifierTable4size')

  @numBits.GET
  def _getNumBits(self) -> int:
    """
    Reads Qt's data member 'int QV4::IdentifierTable::numBits'.
    """
    #  reads the data member int QV4::IdentifierTable::numBits
    return self.uglySide.call('ritual_get_3QV415IdentifierTable7numBits')

  @entriesByHash.GET
  def _getEntriesByHash(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::StringOrSymbol **
    QV4::IdentifierTable::entriesByHash'.
    """
    #  reads the data member Heap::StringOrSymbol **
    #      QV4::IdentifierTable::entriesByHash
    return self.uglySide.call(
        'ritual_get_3QV415IdentifierTable13entriesByHash',
    )

  @entriesById.GET
  def _getEntriesById(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::StringOrSymbol **
    QV4::IdentifierTable::entriesById'.
    """
    #  reads the data member Heap::StringOrSymbol **
    #      QV4::IdentifierTable::entriesById
    return self.uglySide.call(
        'ritual_get_3QV415IdentifierTable11entriesById',
    )

  @idHashes.GET
  def _getIdHashes(self) -> QSet[QV4.IdentifierHashData]:
    """
    Reads Qt's data member 'QSet<QV4::IdentifierHashData *>
    QV4::IdentifierTable::idHashes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::IdentifierTable. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<IdentifierHashData *>
    #      QV4::IdentifierTable::idHashes
    address = self.uglySide.call('ritual_get_3QV415IdentifierTable8idHashes')
    return QSet[QV4.IdentifierHashData]._cuteInside(address, self)

  @overload(WAIT['QV4.PropertyKey'])
  def resolveId(
      self,
      i: QV4.PropertyKey,
  ) -> Optional[QV4.Heap.StringOrSymbol]:
    """
    Calls Qt's 'Heap::StringOrSymbol
    *QV4::IdentifierTable::resolveId(PropertyKey i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-identifiertable.html#resolveId

    Parameters
    ----------

    i : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.

    Returns
    -------

    Optional[QV4.Heap.StringOrSymbol]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::StringOrSymbol *QV4::IdentifierTable::resolveId(PropertyKey i)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV415IdentifierTable9resolveIdENS_11PropertyKeyE',
        self._valueOf(i),
    )
    return QV4.Heap.StringOrSymbol._cuteAt(address)

  @overload(WAIT['QV4.PropertyKey'])
  def stringForId(self, i: QV4.PropertyKey) -> Optional[QV4.Heap.String]:
    """
    Calls Qt's 'Heap::String *QV4::IdentifierTable::stringForId(PropertyKey
    i) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#stringForId

    Parameters
    ----------

    i : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.

    Returns
    -------

    Optional[QV4.Heap.String]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::String *QV4::IdentifierTable::stringForId(PropertyKey i) const
    address = self.uglySide.call(
        'ritual_ZNK3QV415IdentifierTable11stringForIdENS_11PropertyKeyE',
        self._valueOf(i),
    )
    return QV4.Heap.String._cuteAt(address)

  @overload(WAIT['QV4.PropertyKey'])
  def symbolForId(self, i: QV4.PropertyKey) -> Optional[QV4.Heap.Symbol]:
    """
    Calls Qt's 'Heap::Symbol *QV4::IdentifierTable::symbolForId(PropertyKey
    i) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#symbolForId

    Parameters
    ----------

    i : QV4.PropertyKey
      Passed on as a value: Qt reads the C++ QV4::PropertyKey, which stays
      Python's own.

    Returns
    -------

    Optional[QV4.Heap.Symbol]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Symbol *QV4::IdentifierTable::symbolForId(PropertyKey i) const
    address = self.uglySide.call(
        'ritual_ZNK3QV415IdentifierTable11symbolForIdENS_11PropertyKeyE',
        self._valueOf(i),
    )
    return QV4.Heap.Symbol._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::IdentifierTable::engine'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine * QV4::IdentifierTable::engine
    self.uglySide.call(
        'ritual_set_3QV415IdentifierTable6engine', self._addressOf(value),
    )

  @alloc.SET
  def _setAlloc(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::IdentifierTable::alloc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alloc', value, int)
    #  writes the data member uint QV4::IdentifierTable::alloc
    self.uglySide.call('ritual_set_3QV415IdentifierTable5alloc', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::IdentifierTable::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member uint QV4::IdentifierTable::size
    self.uglySide.call('ritual_set_3QV415IdentifierTable4size', value)

  @numBits.SET
  def _setNumBits(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::IdentifierTable::numBits'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numBits', value, int)
    #  writes the data member int QV4::IdentifierTable::numBits
    self.uglySide.call('ritual_set_3QV415IdentifierTable7numBits', value)

  @idHashes.SET
  def _setIdHashes(self, value: QSet[QV4.IdentifierHashData]) -> None:
    """
    Writes Qt's data member 'QSet<QV4::IdentifierHashData *>
    QV4::IdentifierTable::idHashes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QV4.IdentifierHashData](value)
    if not isinstance(value, QSet[QV4.IdentifierHashData]):
      raise TypeException('idHashes', value, QSet[QV4.IdentifierHashData])
    #  writes the data member QSet<IdentifierHashData *>
    #      QV4::IdentifierTable::idHashes
    self.uglySide.call(
        'ritual_set_3QV415IdentifierTable8idHashes', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> IdentifierTable:
    """
    Gives a new QV4::IdentifierTable made by Qt's copy constructor: a C++
    QV4::IdentifierTable of its own, which Python owns, holding what this one
    holds.
    """
    return IdentifierTable(self)

  def __deepcopy__(self, memo: dict) -> IdentifierTable:
    """As '__copy__': C++ copies a QV4::IdentifierTable whole."""
    return IdentifierTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  @overload(WAIT['QV4.ExecutionEngine'], int)
  @overload(NoneType, int)
  def __init__(
      self,
      engine: Optional[QV4.ExecutionEngine],
      numBits: int = 8,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::IdentifierTable::IdentifierTable(ExecutionEngine *engine, int
    numBits)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#IdentifierTable

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    numBits : int
      Passed on as it is. May be left out, as in Qt: it is then 8.
    """
    #  QV4::IdentifierTable::IdentifierTable(ExecutionEngine *engine, int
    #      numBits)
    self._noteCreation(IdentifierTable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV415IdentifierTableC1EPNS_15ExecutionEngineEi',
        self._addressOf(engine), numBits,
    ))

  @overload(THIS)
  def __init__(self, other: IdentifierTable) -> None:
    """
    Notes what was given, for Qt's
    'QV4::IdentifierTable::IdentifierTable(const QV4::IdentifierTable
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#IdentifierTable

    Parameters
    ----------

    other : IdentifierTable
      Passed on as a value: Qt reads the C++ QV4::IdentifierTable, which
      stays Python's own.
    """
    #  QV4::IdentifierTable::IdentifierTable(const QV4::IdentifierTable
    #      &other)
    self._noteCreation(IdentifierTable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV415IdentifierTableC1ERKS0_',
        self._valueOf(other),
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

  @overload(WAIT['QV4.Heap.StringOrSymbol'])
  @overload(NoneType)
  def addEntry(self, str: Optional[QV4.Heap.StringOrSymbol]) -> None:
    """
    Calls Qt's 'void QV4::IdentifierTable::addEntry(Heap::StringOrSymbol
    *str)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-identifiertable.html#addEntry

    Parameters
    ----------

    str : Optional[QV4.Heap.StringOrSymbol]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::IdentifierTable::addEntry(Heap::StringOrSymbol *str)
    self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable8addEntryEPNS_4Heap14StringOrSymbolE',
        self._addressOf(str),
    )

  @overload(str)
  def insertString(self, s: str) -> Optional[QV4.Heap.String]:
    """
    Calls Qt's 'Heap::String *QV4::IdentifierTable::insertString(const
    QString &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#insertString

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QV4.Heap.String]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::String *QV4::IdentifierTable::insertString(const QString &s)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable12insertStringERK7QString', s,
    )
    return QV4.Heap.String._cuteAt(address)

  @overload(str)
  def insertSymbol(self, s: str) -> Optional[QV4.Heap.Symbol]:
    """
    Calls Qt's 'Heap::Symbol *QV4::IdentifierTable::insertSymbol(const
    QString &s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#insertSymbol

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QV4.Heap.Symbol]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Symbol *QV4::IdentifierTable::insertSymbol(const QString &s)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable12insertSymbolERK7QString', s,
    )
    return QV4.Heap.Symbol._cuteAt(address)

  @overload(WAIT['QV4.Heap.String'])
  @overload(NoneType)
  def asPropertyKey(self, str: Optional[QV4.Heap.String]) -> QV4.PropertyKey:
    """
    Calls Qt's 'PropertyKey QV4::IdentifierTable::asPropertyKey(const
    Heap::String *str)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#asPropertyKey

    Parameters
    ----------

    str : Optional[QV4.Heap.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QV4.PropertyKey
      A new cute QV4::PropertyKey around the copy Qt gave back. Python owns
      it.
    """
    #  PropertyKey QV4::IdentifierTable::asPropertyKey(const Heap::String
    #      *str)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable13asPropertyKeyEPKNS_4Heap6StringE',
        self._addressOf(str),
    )
    return QV4.PropertyKey._cuteOwning(address)

  @overload(WAIT['QV4.String'])
  def asPropertyKey(self, str: Optional[QV4.String]) -> QV4.PropertyKey:
    """
    Calls Qt's 'PropertyKey QV4::IdentifierTable::asPropertyKey(const
    QV4::String *str)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#asPropertyKey

    Parameters
    ----------

    str : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QV4.PropertyKey
      A new cute QV4::PropertyKey around the copy Qt gave back. Python owns
      it.
    """
    #  PropertyKey QV4::IdentifierTable::asPropertyKey(const QV4::String
    #      *str)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable13asPropertyKeyEPKNS_6StringE',
        self._addressOf(str),
    )
    return QV4.PropertyKey._cuteOwning(address)

  @overload(str)
  @overload(str, KeyConversionBehavior)
  def asPropertyKey(
      self,
      s: str,
      conversionBehavior: KeyConversionBehavior = (
          KeyConversionBehavior.Default),
  ) -> QV4.PropertyKey:
    """
    Calls Qt's 'PropertyKey QV4::IdentifierTable::asPropertyKey(const QString
    &s, KeyConversionBehavior conversionBehavior)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#asPropertyKey

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    conversionBehavior : KeyConversionBehavior
      Passed on as its number. May be left out, as in Qt: it is then
      KeyConversionBehavior.Default.

    Returns
    -------

    QV4.PropertyKey
      A new cute QV4::PropertyKey around the copy Qt gave back. Python owns
      it.
    """
    #  PropertyKey QV4::IdentifierTable::asPropertyKey(const QString &s,
    #      KeyConversionBehavior conversionBehavior)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable13asPropertyKeyERK7QStringNS0_21KeyC'
        'onversionBehaviorE',
        s, conversionBehavior.value,
    )
    return QV4.PropertyKey._cuteOwning(address)

  @overload(WAIT['QV4.Heap.String'])
  @overload(NoneType)
  def asPropertyKeyImpl(
      self,
      str: Optional[QV4.Heap.String],
  ) -> QV4.PropertyKey:
    """
    Calls Qt's 'PropertyKey QV4::IdentifierTable::asPropertyKeyImpl(const
    Heap::String *str)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#asPropertyKeyImpl

    Parameters
    ----------

    str : Optional[QV4.Heap.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QV4.PropertyKey
      A new cute QV4::PropertyKey around the copy Qt gave back. Python owns
      it.
    """
    #  PropertyKey QV4::IdentifierTable::asPropertyKeyImpl(const Heap::String
    #      *str)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable17asPropertyKeyImplEPKNS_4Heap6Strin'
        'gE',
        self._addressOf(str),
    )
    return QV4.PropertyKey._cuteOwning(address)

  @overload(WAIT['QV4.MarkStack'])
  @overload(NoneType)
  def markObjects(self, markStack: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QV4::IdentifierTable::markObjects(MarkStack *markStack)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#markObjects

    Parameters
    ----------

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::IdentifierTable::markObjects(MarkStack *markStack) const
    self.uglySide.call(
        'ritual_ZNK3QV415IdentifierTable11markObjectsEPNS_9MarkStackE',
        self._addressOf(markStack),
    )

  def sweep(self) -> None:
    """
    Calls Qt's 'void QV4::IdentifierTable::sweep()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-identifiertable.html#sweep
    """
    #  void QV4::IdentifierTable::sweep()
    self.uglySide.call('ritual_ZN3QV415IdentifierTable5sweepEv')

  @overload(WAIT['QV4.IdentifierHashData'])
  @overload(NoneType)
  def addIdentifierHash(self, h: Optional[QV4.IdentifierHashData]) -> None:
    """
    Calls Qt's 'void
    QV4::IdentifierTable::addIdentifierHash(IdentifierHashData *h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#addIdentifierHash

    Parameters
    ----------

    h : Optional[QV4.IdentifierHashData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::IdentifierTable::addIdentifierHash(IdentifierHashData *h)
    self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable17addIdentifierHashEPNS_18Identifier'
        'HashDataE',
        self._addressOf(h),
    )

  @overload(WAIT['QV4.IdentifierHashData'])
  @overload(NoneType)
  def removeIdentifierHash(
      self,
      h: Optional[QV4.IdentifierHashData],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::IdentifierTable::removeIdentifierHash(IdentifierHashData *h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#removeIdentifierHash

    Parameters
    ----------

    h : Optional[QV4.IdentifierHashData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::IdentifierTable::removeIdentifierHash(IdentifierHashData *h)
    self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable20removeIdentifierHashEPNS_18Identif'
        'ierHashDataE',
        self._addressOf(h),
    )

  @overload(str, int, int)
  def resolveStringEntry(
      self,
      s: str,
      hash: int,
      subtype: int,
  ) -> Optional[QV4.Heap.String]:
    """
    Calls Qt's 'Heap::String *QV4::IdentifierTable::resolveStringEntry(const
    QString &s, uint hash, uint subtype)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifiertable.html#resolveStringEntry

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    hash : int
      Passed on as it is.

    subtype : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.Heap.String]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::String *QV4::IdentifierTable::resolveStringEntry(const QString
    #      &s, uint hash, uint subtype)
    address = self.uglySide.call(
        'ritual_ZN3QV415IdentifierTable18resolveStringEntryERK7QStringjj',
        s, hash, subtype,
    )
    return QV4.Heap.String._cuteAt(address)
