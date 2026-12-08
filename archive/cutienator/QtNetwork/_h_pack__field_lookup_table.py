"""
HPack::FieldLookupTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/hpacktable_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means HPack::FieldLookupTable to be private: it declares the class in a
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
from . import HPack

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FieldLookupTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HPack::FieldLookupTable: a plain Python object
  standing in front of one C++ HPack::FieldLookupTable.

  What exists
  -----------

  Every function of Qt's HPack::FieldLookupTable that has a ritual and that
  Python can call so far, 22 names in all: 'prependField', 'evictEntry',
  'numberOfEntries', 'numberOfStaticEntries', 'numberOfDynamicEntries',
  'dynamicDataSize', 'dynamicDataCapacity', 'maxDynamicDataCapacity',
  'clearDynamicTable', 'indexIsValid', 'indexOf', 'field', 'fieldName',
  'fieldValue', 'updateDynamicTableSize', 'setMaxDynamicTableSize',
  'frontKey', 'backKey', 'front', 'back', 'indexOfChunk', 'keyToIndex'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  HPack::FieldLookupTable that Python can read are attributes, 8 in all:
  'maxTableSize', 'tableCapacity', 'useIndex', 'nDynamic', 'begin', 'end',
  'dataSize', 'dummyDst'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const std::vector<HeaderField>
    &HPack::FieldLookupTable::staticPart()': gives
    'std::vector<HPack::HeaderField>', which has no cute class yet.
  - Qt's 'HeaderField &HPack::FieldLookupTable::front()': takes in Python
    what 'const HeaderField &HPack::FieldLookupTable::front() const' takes.
  - Qt's 'std::vector<HeaderField>::const_iterator
    HPack::FieldLookupTable::findInStaticPart(const HeaderField &field,
    CompareMode mode)': gives an iterator of C++,
    'std::vector<HPack::HeaderField>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.

  What has no ritual
  ------------------

  5 of the 32 functions Qt declares: 4 forbidden; 1 not a gap.

  What to expect
  --------------

  - The C++ HPack::FieldLookupTable is created at the first use, not by
    'HPack::FieldLookupTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ HPack::FieldLookupTable.
  - Each name of Qt's HPack::FieldLookupTable that has no cute function yet,
    'findInStaticPart', 'staticPart', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside HPack::FieldLookupTable, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class CompareMode(CuteNum, scoped=True):
    """
    The enum 'HPack::FieldLookupTable::CompareMode' of Qt, with the 2 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    nameOnly = Kee[int](0)
    nameAndValue = Kee[int](1)

  #  The classes Qt writes inside HPack::FieldLookupTable, each a class in
  #  here as in C++.

  class SearchEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's HPack::FieldLookupTable::SearchEntry: a plain
    Python object standing in front of one C++
    HPack::FieldLookupTable::SearchEntry.

    C++ hands a HPack::FieldLookupTable::SearchEntry around as a copy, so
    every C++ HPack::FieldLookupTable::SearchEntry behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's HPack::FieldLookupTable::SearchEntry that has a
    ritual and that Python can call so far, 1 name in all: '__lt__'. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    HPack::FieldLookupTable::SearchEntry that Python can read are attributes,
    4 in all: 'field', 'chunk', 'offset', 'table'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'HPack::FieldLookupTable::SearchEntry::~SearchEntry()': the
      destructor: Python removes its C++ HPack::FieldLookupTable::SearchEntry
      by it, and has no other use for it.
    - Qt's 'writes the data member const Chunk *
      HPack::FieldLookupTable::SearchEntry::chunk': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ HPack::FieldLookupTable::SearchEntry is created at the first
      use, not by 'HPack::FieldLookupTable::SearchEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a HPack::FieldLookupTable::SearchEntry back gives a
      copy the ritual made for Python, in a new cute
      HPack::FieldLookupTable::SearchEntry.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      FieldLookupTable = WAIT['HPack.FieldLookupTable']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'HPack::FieldLookupTable::SearchEntry'

    #  Qt's '~HPack::FieldLookupTable::SearchEntry()'. Naming it makes this a
    #  value class: Python owns every C++
    #  HPack::FieldLookupTable::SearchEntry behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN5HPack16FieldLookupTable11SearchEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's HPack::FieldLookupTable::SearchEntry, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    field = Field()
    chunk = Field()
    offset = Field()
    table = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @field.GET
    def _getField(self) -> Optional[HPack.HeaderField]:
      """
      Reads Qt's data member 'const HPack::HeaderField *
      HPack::FieldLookupTable::SearchEntry::field'.
      """
      #  reads the data member const HeaderField *
      #      HPack::FieldLookupTable::SearchEntry::field
      address = self.uglySide.call(
          'ritual_get_5HPack16FieldLookupTable11SearchEntry5field',
      )
      return HPack.HeaderField._cuteAt(address)

    @chunk.GET
    def _getChunk(self) -> Optional[int]:
      """
      Reads Qt's data member 'const HPack::FieldLookupTable::Chunk *
      HPack::FieldLookupTable::SearchEntry::chunk'.
      """
      #  reads the data member const Chunk *
      #      HPack::FieldLookupTable::SearchEntry::chunk
      return self.uglySide.call(
          'ritual_get_5HPack16FieldLookupTable11SearchEntry5chunk',
      )

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'quint32
      HPack::FieldLookupTable::SearchEntry::offset'.
      """
      #  reads the data member const quint32
      #      HPack::FieldLookupTable::SearchEntry::offset
      return self.uglySide.call(
          'ritual_get_5HPack16FieldLookupTable11SearchEntry6offset',
      )

    @table.GET
    def _getTable(self) -> Optional[FieldLookupTable]:
      """
      Reads Qt's data member 'const HPack::FieldLookupTable *
      HPack::FieldLookupTable::SearchEntry::table'.
      """
      #  reads the data member const FieldLookupTable *
      #      HPack::FieldLookupTable::SearchEntry::table
      address = self.uglySide.call(
          'ritual_get_5HPack16FieldLookupTable11SearchEntry5table',
      )
      return FieldLookupTable._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @field.SET
    def _setField(self, value: HPack.HeaderField) -> None:
      """
      Writes Qt's data member 'const HPack::HeaderField *
      HPack::FieldLookupTable::SearchEntry::field'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (HPack.HeaderField, NoneType)):
        raise TypeException('field', value, HPack.HeaderField, NoneType)
      #  writes the data member const HeaderField *
      #      HPack::FieldLookupTable::SearchEntry::field
      self.uglySide.call(
          'ritual_set_5HPack16FieldLookupTable11SearchEntry5field',
          self._addressOf(value),
      )

    @table.SET
    def _setTable(self, value: FieldLookupTable) -> None:
      """
      Writes Qt's data member 'const HPack::FieldLookupTable *
      HPack::FieldLookupTable::SearchEntry::table'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (FieldLookupTable, NoneType)):
        raise TypeException('table', value, FieldLookupTable, NoneType)
      #  writes the data member const FieldLookupTable *
      #      HPack::FieldLookupTable::SearchEntry::table
      self.uglySide.call(
          'ritual_set_5HPack16FieldLookupTable11SearchEntry5table',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SearchEntry:
      """
      Gives a new HPack::FieldLookupTable::SearchEntry made by Qt's copy
      constructor: a C++ HPack::FieldLookupTable::SearchEntry of its own,
      which Python owns, holding what this one holds.
      """
      return FieldLookupTable.SearchEntry(self)

    def __deepcopy__(self, memo: dict) -> SearchEntry:
      """As '__copy__': C++ copies a HPack::FieldLookupTable::SearchEntry whole."""
      return FieldLookupTable.SearchEntry(self)

    @overload(THIS)
    def __lt__(self, rhs: FieldLookupTable.SearchEntry) -> bool:
      """
      Calls Qt's 'bool HPack::FieldLookupTable::SearchEntry::operator<(const
      SearchEntry &rhs) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/hpack-fieldlookuptable-searchentry.html

      Parameters
      ----------

      rhs : FieldLookupTable.SearchEntry
        Passed on as a value: Qt reads the C++
        HPack::FieldLookupTable::SearchEntry, which stays Python's own.
      """
      #  bool HPack::FieldLookupTable::SearchEntry::operator<(const
      #      SearchEntry &rhs) const
      return self.uglySide.call(
          'ritual_ZNK5HPack16FieldLookupTable11SearchEntryltERKS1_',
          self._valueOf(rhs),
      )

    @overload.fallback
    def __lt__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'HPack::FieldLookupTable::SearchEntry::SearchEntry()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/hpack-fieldlookuptable-searchentry.html
      """
      #  HPack::FieldLookupTable::SearchEntry::SearchEntry()
      self._noteCreation(
          FieldLookupTable.SearchEntry, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN5HPack16FieldLookupTable11SearchEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: FieldLookupTable.SearchEntry) -> None:
      """
      Notes what was given, for Qt's
      'HPack::FieldLookupTable::SearchEntry::SearchEntry(const
      HPack::FieldLookupTable::SearchEntry &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/hpack-fieldlookuptable-searchentry.html

      Parameters
      ----------

      other : FieldLookupTable.SearchEntry
        Passed on as a value: Qt reads the C++
        HPack::FieldLookupTable::SearchEntry, which stays Python's own.
      """
      #  HPack::FieldLookupTable::SearchEntry::SearchEntry(const
      #      HPack::FieldLookupTable::SearchEntry &other)
      self._noteCreation(
          FieldLookupTable.SearchEntry, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN5HPack16FieldLookupTable11SearchEntryC1ERKS1_',
              self._valueOf(other),
          ))

    @overload(WAIT['HPack.HeaderField'], int, int, FieldLookupTable)
    @overload(WAIT['HPack.HeaderField'], int, int, NoneType)
    @overload(WAIT['HPack.HeaderField'], NoneType, int, FieldLookupTable)
    @overload(WAIT['HPack.HeaderField'], NoneType, int, NoneType)
    @overload(NoneType, int, int, FieldLookupTable)
    @overload(NoneType, int, int, NoneType)
    @overload(NoneType, NoneType, int, FieldLookupTable)
    @overload(NoneType, NoneType, int, NoneType)
    def __init__(
        self,
        f: Optional[HPack.HeaderField],
        c: Optional[int],
        o: int,
        t: Optional[FieldLookupTable],
    ) -> None:
      """
      Notes what was given, for Qt's
      'HPack::FieldLookupTable::SearchEntry::SearchEntry(const HeaderField
      *f, const Chunk *c, quint32 o, const FieldLookupTable *t)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/hpack-fieldlookuptable-searchentry.html

      Parameters
      ----------

      f : Optional[HPack.HeaderField]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      c : Optional[int]
        The address of a 'HPack::FieldLookupTable::Chunk', which no cute
        class stands for, as a number: an int, passed on as it is. None is
        passed on as no address.

      o : int
        Passed on as it is.

      t : Optional[FieldLookupTable]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  HPack::FieldLookupTable::SearchEntry::SearchEntry(const HeaderField
      #      *f, const Chunk *c, quint32 o, const FieldLookupTable *t)
      self._noteCreation(
          FieldLookupTable.SearchEntry, lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN5HPack16FieldLookupTable11SearchEntryC1EPKNS_11Head'
              'erFieldEPKSt6vectorIS2_SaIS2_EEjPKS0_',
              self._addressOf(f), c, o, self._addressOf(t),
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
  __qt_class__ = 'HPack::FieldLookupTable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HPack::FieldLookupTable, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  maxTableSize = Field()
  tableCapacity = Field()
  useIndex = Field()
  nDynamic = Field()
  begin = Field()
  end = Field()
  dataSize = Field()
  dummyDst = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxTableSize.GET
  def _getMaxTableSize(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::FieldLookupTable::maxTableSize'.
    """
    #  reads the data member quint32 HPack::FieldLookupTable::maxTableSize
    return self.uglySide.call(
        'ritual_get_5HPack16FieldLookupTable12maxTableSize',
    )

  @tableCapacity.GET
  def _getTableCapacity(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::FieldLookupTable::tableCapacity'.
    """
    #  reads the data member quint32 HPack::FieldLookupTable::tableCapacity
    return self.uglySide.call(
        'ritual_get_5HPack16FieldLookupTable13tableCapacity',
    )

  @useIndex.GET
  def _getUseIndex(self) -> bool:
    """
    Reads Qt's data member 'bool HPack::FieldLookupTable::useIndex'.
    """
    #  reads the data member bool HPack::FieldLookupTable::useIndex
    return self.uglySide.call('ritual_get_5HPack16FieldLookupTable8useIndex')

  @nDynamic.GET
  def _getNDynamic(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::FieldLookupTable::nDynamic'.
    """
    #  reads the data member quint32 HPack::FieldLookupTable::nDynamic
    return self.uglySide.call('ritual_get_5HPack16FieldLookupTable8nDynamic')

  @begin.GET
  def _getBegin(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::FieldLookupTable::begin'.
    """
    #  reads the data member quint32 HPack::FieldLookupTable::begin
    return self.uglySide.call('ritual_get_5HPack16FieldLookupTable5begin')

  @end.GET
  def _getEnd(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::FieldLookupTable::end'.
    """
    #  reads the data member quint32 HPack::FieldLookupTable::end
    return self.uglySide.call('ritual_get_5HPack16FieldLookupTable3end')

  @dataSize.GET
  def _getDataSize(self) -> int:
    """
    Reads Qt's data member 'quint32 HPack::FieldLookupTable::dataSize'.
    """
    #  reads the data member quint32 HPack::FieldLookupTable::dataSize
    return self.uglySide.call('ritual_get_5HPack16FieldLookupTable8dataSize')

  @dummyDst.GET
  def _getDummyDst(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray HPack::FieldLookupTable::dummyDst' in
    place: what it gives stands for the member itself, and a change made
    through it changes this HPack::FieldLookupTable. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray HPack::FieldLookupTable::dummyDst
    address = self.uglySide.call(
        'ritual_get_5HPack16FieldLookupTable8dummyDst',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def numberOfEntries(self) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::numberOfEntries() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#numberOfEntries
    """
    #  quint32 HPack::FieldLookupTable::numberOfEntries() const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable15numberOfEntriesEv',
    )

  def numberOfStaticEntries(self) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::numberOfStaticEntries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#numberOfStaticEntries
    """
    #  quint32 HPack::FieldLookupTable::numberOfStaticEntries() const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable21numberOfStaticEntriesEv',
    )

  def numberOfDynamicEntries(self) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::numberOfDynamicEntries()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#numberOfDynamicEntries
    """
    #  quint32 HPack::FieldLookupTable::numberOfDynamicEntries() const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable22numberOfDynamicEntriesEv',
    )

  def dynamicDataSize(self) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::dynamicDataSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#dynamicDataSize
    """
    #  quint32 HPack::FieldLookupTable::dynamicDataSize() const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable15dynamicDataSizeEv',
    )

  def dynamicDataCapacity(self) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::dynamicDataCapacity()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#dynamicDataCapacity
    """
    #  quint32 HPack::FieldLookupTable::dynamicDataCapacity() const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable19dynamicDataCapacityEv',
    )

  def maxDynamicDataCapacity(self) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::maxDynamicDataCapacity()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#maxDynamicDataCapacity
    """
    #  quint32 HPack::FieldLookupTable::maxDynamicDataCapacity() const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable22maxDynamicDataCapacityEv',
    )

  @overload(int)
  def indexIsValid(self, index: int) -> bool:
    """
    Calls Qt's 'bool HPack::FieldLookupTable::indexIsValid(quint32 index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#indexIsValid

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  bool HPack::FieldLookupTable::indexIsValid(quint32 index) const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable12indexIsValidEj', index,
    )

  @overload(QByteArray, QByteArray)
  def indexOf(self, name: QByteArray, value: QByteArray) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::indexOf(const QByteArray
    &name, const QByteArray &value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#indexOf

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  quint32 HPack::FieldLookupTable::indexOf(const QByteArray &name, const
    #      QByteArray &value) const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable7indexOfERK10QByteArrayS3_',
        self._valueOf(name), self._valueOf(value),
    )

  @overload(QByteArray)
  def indexOf(self, name: QByteArray) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::indexOf(const QByteArray
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#indexOf

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  quint32 HPack::FieldLookupTable::indexOf(const QByteArray &name) const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable7indexOfERK10QByteArray',
        self._valueOf(name),
    )

  @overload(int, QByteArray, QByteArray)
  @overload(int, QByteArray, NoneType)
  @overload(int, NoneType, QByteArray)
  @overload(int, NoneType, NoneType)
  def field(
      self,
      index: int,
      name: Optional[QByteArray],
      value: Optional[QByteArray],
  ) -> bool:
    """
    Calls Qt's 'bool HPack::FieldLookupTable::field(quint32 index, QByteArray
    *name, QByteArray *value) const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#field

    Parameters
    ----------

    index : int
      Passed on as it is.

    name : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool HPack::FieldLookupTable::field(quint32 index, QByteArray *name,
    #      QByteArray *value) const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable5fieldEjP10QByteArrayS2_',
        index, self._addressOf(name), self._addressOf(value),
    )

  @overload(int, QByteArray)
  @overload(int, NoneType)
  def fieldName(self, index: int, dst: Optional[QByteArray]) -> bool:
    """
    Calls Qt's 'bool HPack::FieldLookupTable::fieldName(quint32 index,
    QByteArray *dst) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#fieldName

    Parameters
    ----------

    index : int
      Passed on as it is.

    dst : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool HPack::FieldLookupTable::fieldName(quint32 index, QByteArray
    #      *dst) const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable9fieldNameEjP10QByteArray',
        index, self._addressOf(dst),
    )

  @overload(int, QByteArray)
  @overload(int, NoneType)
  def fieldValue(self, index: int, dst: Optional[QByteArray]) -> bool:
    """
    Calls Qt's 'bool HPack::FieldLookupTable::fieldValue(quint32 index,
    QByteArray *dst) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#fieldValue

    Parameters
    ----------

    index : int
      Passed on as it is.

    dst : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool HPack::FieldLookupTable::fieldValue(quint32 index, QByteArray
    #      *dst) const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable10fieldValueEjP10QByteArray',
        index, self._addressOf(dst),
    )

  def frontKey(self) -> SearchEntry:
    """
    Calls Qt's 'SearchEntry HPack::FieldLookupTable::frontKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#frontKey

    Returns
    -------

    SearchEntry
      A new cute HPack::FieldLookupTable::SearchEntry around the copy Qt gave
      back. Python owns it.
    """
    #  SearchEntry HPack::FieldLookupTable::frontKey() const
    address = self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable8frontKeyEv',
    )
    return HPack.FieldLookupTable.SearchEntry._cuteOwning(address)

  def backKey(self) -> SearchEntry:
    """
    Calls Qt's 'SearchEntry HPack::FieldLookupTable::backKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#backKey

    Returns
    -------

    SearchEntry
      A new cute HPack::FieldLookupTable::SearchEntry around the copy Qt gave
      back. Python owns it.
    """
    #  SearchEntry HPack::FieldLookupTable::backKey() const
    address = self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable7backKeyEv',
    )
    return HPack.FieldLookupTable.SearchEntry._cuteOwning(address)

  def front(self) -> HPack.HeaderField:
    """
    Calls Qt's 'const HeaderField &HPack::FieldLookupTable::front() const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#front

    Returns
    -------

    HPack.HeaderField
      A new cute HPack::HeaderField around the copy Qt gave back. Python owns
      it.
    """
    #  const HeaderField &HPack::FieldLookupTable::front() const
    address = self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable5frontEv',
    )
    return HPack.HeaderField._cuteOwning(address)

  def back(self) -> HPack.HeaderField:
    """
    Calls Qt's 'const HeaderField &HPack::FieldLookupTable::back() const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#back

    Returns
    -------

    HPack.HeaderField
      A new cute HPack::HeaderField around the copy Qt gave back. Python owns
      it.
    """
    #  const HeaderField &HPack::FieldLookupTable::back() const
    address = self.uglySide.call('ritual_ZNK5HPack16FieldLookupTable4backEv')
    return HPack.HeaderField._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def indexOfChunk(self, chunk: Optional[int]) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::indexOfChunk(const Chunk
    *chunk) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#indexOfChunk

    Parameters
    ----------

    chunk : Optional[int]
      The address of a 'HPack::FieldLookupTable::Chunk', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  quint32 HPack::FieldLookupTable::indexOfChunk(const Chunk *chunk)
    #      const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable12indexOfChunkEPKSt6vectorINS_11'
        'HeaderFieldESaIS2_EE',
        chunk,
    )

  @overload(SearchEntry)
  def keyToIndex(self, key: SearchEntry) -> int:
    """
    Calls Qt's 'quint32 HPack::FieldLookupTable::keyToIndex(const SearchEntry
    &key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#keyToIndex

    Parameters
    ----------

    key : SearchEntry
      Passed on as a value: Qt reads the C++
      HPack::FieldLookupTable::SearchEntry, which stays Python's own.
    """
    #  quint32 HPack::FieldLookupTable::keyToIndex(const SearchEntry &key)
    #      const
    return self.uglySide.call(
        'ritual_ZNK5HPack16FieldLookupTable10keyToIndexERKNS0_11SearchEntry'
        'E',
        self._valueOf(key),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maxTableSize.SET
  def _setMaxTableSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::FieldLookupTable::maxTableSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxTableSize', value, int)
    #  writes the data member quint32 HPack::FieldLookupTable::maxTableSize
    self.uglySide.call(
        'ritual_set_5HPack16FieldLookupTable12maxTableSize', value,
    )

  @tableCapacity.SET
  def _setTableCapacity(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::FieldLookupTable::tableCapacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tableCapacity', value, int)
    #  writes the data member quint32 HPack::FieldLookupTable::tableCapacity
    self.uglySide.call(
        'ritual_set_5HPack16FieldLookupTable13tableCapacity', value,
    )

  @useIndex.SET
  def _setUseIndex(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool HPack::FieldLookupTable::useIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useIndex', value, bool)
    #  writes the data member bool HPack::FieldLookupTable::useIndex
    self.uglySide.call('ritual_set_5HPack16FieldLookupTable8useIndex', value)

  @nDynamic.SET
  def _setNDynamic(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::FieldLookupTable::nDynamic'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nDynamic', value, int)
    #  writes the data member quint32 HPack::FieldLookupTable::nDynamic
    self.uglySide.call('ritual_set_5HPack16FieldLookupTable8nDynamic', value)

  @begin.SET
  def _setBegin(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::FieldLookupTable::begin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('begin', value, int)
    #  writes the data member quint32 HPack::FieldLookupTable::begin
    self.uglySide.call('ritual_set_5HPack16FieldLookupTable5begin', value)

  @end.SET
  def _setEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::FieldLookupTable::end'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('end', value, int)
    #  writes the data member quint32 HPack::FieldLookupTable::end
    self.uglySide.call('ritual_set_5HPack16FieldLookupTable3end', value)

  @dataSize.SET
  def _setDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 HPack::FieldLookupTable::dataSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataSize', value, int)
    #  writes the data member quint32 HPack::FieldLookupTable::dataSize
    self.uglySide.call('ritual_set_5HPack16FieldLookupTable8dataSize', value)

  @dummyDst.SET
  def _setDummyDst(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray HPack::FieldLookupTable::dummyDst'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('dummyDst', value, QByteArray)
    #  writes the data member QByteArray HPack::FieldLookupTable::dummyDst
    self.uglySide.call(
        'ritual_set_5HPack16FieldLookupTable8dummyDst', self._valueOf(value),
    )

  @overload(int)
  def setMaxDynamicTableSize(self, size: int) -> None:
    """
    Calls Qt's 'void HPack::FieldLookupTable::setMaxDynamicTableSize(quint32
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#setMaxDynamicTableSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void HPack::FieldLookupTable::setMaxDynamicTableSize(quint32 size)
    self.uglySide.call(
        'ritual_ZN5HPack16FieldLookupTable22setMaxDynamicTableSizeEj', size,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, bool)
  def __init__(self, maxTableSize: int, useIndex: bool) -> None:
    """
    Notes what was given, for Qt's
    'HPack::FieldLookupTable::FieldLookupTable(quint32 maxTableSize, bool
    useIndex)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#FieldLookupTable

    Parameters
    ----------

    maxTableSize : int
      Passed on as it is.

    useIndex : bool
      Passed on as it is.
    """
    #  HPack::FieldLookupTable::FieldLookupTable(quint32 maxTableSize, bool
    #      useIndex)
    self._noteCreation(FieldLookupTable, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack16FieldLookupTableC1Ejb',
        maxTableSize, useIndex,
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

  @overload(QByteArray, QByteArray)
  def prependField(self, name: QByteArray, value: QByteArray) -> bool:
    """
    Calls Qt's 'bool HPack::FieldLookupTable::prependField(const QByteArray
    &name, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#prependField

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool HPack::FieldLookupTable::prependField(const QByteArray &name,
    #      const QByteArray &value)
    return self.uglySide.call(
        'ritual_ZN5HPack16FieldLookupTable12prependFieldERK10QByteArrayS3_',
        self._valueOf(name), self._valueOf(value),
    )

  def evictEntry(self) -> None:
    """
    Calls Qt's 'void HPack::FieldLookupTable::evictEntry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#evictEntry
    """
    #  void HPack::FieldLookupTable::evictEntry()
    self.uglySide.call('ritual_ZN5HPack16FieldLookupTable10evictEntryEv')

  def clearDynamicTable(self) -> None:
    """
    Calls Qt's 'void HPack::FieldLookupTable::clearDynamicTable()'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#clearDynamicTable
    """
    #  void HPack::FieldLookupTable::clearDynamicTable()
    self.uglySide.call(
        'ritual_ZN5HPack16FieldLookupTable17clearDynamicTableEv',
    )

  @overload(int)
  def updateDynamicTableSize(self, size: int) -> bool:
    """
    Calls Qt's 'bool HPack::FieldLookupTable::updateDynamicTableSize(quint32
    size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/hpack-fieldlookuptable.html#updateDynamicTableSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  bool HPack::FieldLookupTable::updateDynamicTableSize(quint32 size)
    return self.uglySide.call(
        'ritual_ZN5HPack16FieldLookupTable22updateDynamicTableSizeEj', size,
    )

  @staticmethod
  def findInStaticPart(*__, **_) -> Never:
    """
    Qt's 'std::vector<HeaderField>::const_iterator
    HPack::FieldLookupTable::findInStaticPart(const HeaderField &field,
    CompareMode mode)': gives an iterator of C++,
    'std::vector<HPack::HeaderField>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'HPack.FieldLookupTable.findInStaticPart' has no cute function "
        "yet. Qt's 'std::vector<HeaderField>::const_iterator "
        "HPack::FieldLookupTable::findInStaticPart(const HeaderField "
        "&field, CompareMode mode)': gives an iterator of C++, "
        "'std::vector<HPack::HeaderField>::const_iterator', which has no "
        "cute class: '__iter__' goes through the elements where the class "
        "has 'at' and 'size'.")

  @staticmethod
  def staticPart(*__, **_) -> Never:
    """
    Qt's 'const std::vector<HeaderField>
    &HPack::FieldLookupTable::staticPart()': gives
    'std::vector<HPack::HeaderField>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'HPack.FieldLookupTable.staticPart' has no cute function yet. Qt's "
        "'const std::vector<HeaderField> "
        "&HPack::FieldLookupTable::staticPart()': gives "
        "'std::vector<HPack::HeaderField>', which has no cute class yet.")
