"""
QLocaleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QLocaleData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute
from ..occult import Rituals
from . import QList, QLocale

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QChar, QLocaleId

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLocaleData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLocaleData: a plain Python object standing in front
  of one C++ QLocaleData.

  C++ hands a QLocaleData around as a copy, so every C++ QLocaleData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QLocaleData that has a ritual and that Python can
  call so far, 41 names in all: 'convertDoubleToFloat', 'validateChars',
  'id', 'groupSizes', 'startListPattern', 'midListPattern', 'endListPattern',
  'pairListPattern', 'listDelimit', 'decimalSeparator', 'groupDelim',
  'percent', 'zero', 'minus', 'plus', 'exponential', 'quoteStart',
  'quoteEnd', 'quoteStartAlternate', 'quoteEndAlternate', 'longDateFormat',
  'shortDateFormat', 'longTimeFormat', 'shortTimeFormat',
  'longDayNamesStandalone', 'longDayNames', 'shortDayNamesStandalone',
  'shortDayNames', 'narrowDayNamesStandalone', 'narrowDayNames',
  'anteMeridiem', 'postMeridiem', 'byteCount', 'byteAmountSI',
  'byteAmountIEC', 'currencySymbol', 'currencyDisplayName', 'currencyFormat',
  'currencyFormatNegative', 'endonymLanguage', 'endonymTerritory'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QLocaleData that Python can read are attributes, 85 in all:
  'm_language_id', 'm_script_id', 'm_territory_id', 'm_startListPattern_idx',
  'm_midListPattern_idx', 'm_endListPattern_idx', 'm_pairListPattern_idx',
  'm_listDelimit_idx', 'm_decimalSeparator_idx', 'm_groupDelim_idx',
  'm_percent_idx', 'm_zero_idx', 'm_minus_idx', 'm_plus_idx',
  'm_exponential_idx', 'm_quoteStart_idx', 'm_quoteEnd_idx',
  'm_quoteStartAlternate_idx', 'm_quoteEndAlternate_idx',
  'm_longDateFormat_idx', 'm_shortDateFormat_idx', 'm_longTimeFormat_idx',
  'm_shortTimeFormat_idx', 'm_longDayNamesStandalone_idx',
  'm_longDayNames_idx', 'm_shortDayNamesStandalone_idx',
  'm_shortDayNames_idx', 'm_narrowDayNamesStandalone_idx',
  'm_narrowDayNames_idx', 'm_anteMeridiem_idx', 'm_postMeridiem_idx',
  'm_byteCount_idx', 'm_byteAmountSI_idx', 'm_byteAmountIEC_idx',
  'm_currencySymbol_idx', 'm_currencyDisplayName_idx',
  'm_currencyFormat_idx', 'm_currencyFormatNegative_idx',
  'm_endonymLanguage_idx', 'm_endonymTerritory_idx',
  'm_startListPattern_size', 'm_midListPattern_size',
  'm_endListPattern_size', 'm_pairListPattern_size', 'm_listDelimit_size',
  'm_decimalSeparator_size', 'm_groupDelim_size', 'm_percent_size',
  'm_zero_size', 'm_minus_size', 'm_plus_size', 'm_exponential_size',
  'm_quoteStart_size', 'm_quoteEnd_size', 'm_quoteStartAlternate_size',
  'm_quoteEndAlternate_size', 'm_longDateFormat_size',
  'm_shortDateFormat_size', 'm_longTimeFormat_size',
  'm_shortTimeFormat_size', 'm_longDayNamesStandalone_size',
  'm_longDayNames_size', 'm_shortDayNamesStandalone_size',
  'm_shortDayNames_size', 'm_narrowDayNamesStandalone_size',
  'm_narrowDayNames_size', 'm_anteMeridiem_size', 'm_postMeridiem_size',
  'm_byteCount_size', 'm_byteAmountSI_size', 'm_byteAmountIEC_size',
  'm_currencySymbol_size', 'm_currencyDisplayName_size',
  'm_currencyFormat_size', 'm_currencyFormatNegative_size',
  'm_endonymLanguage_size', 'm_endonymTerritory_size', 'm_currency_digits',
  'm_currency_rounding', 'm_first_day_of_week', 'm_weekend_start',
  'm_weekend_end', 'm_grouping_first', 'm_grouping_higher',
  'm_grouping_least'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSimpleParsedNumber<qint64>
    QLocaleData::bytearrayToLongLong(QByteArrayView num, int base)': gives a
    type Python has no way to take yet.
  - Qt's 'QLocaleData::~QLocaleData()': the destructor: Python removes its
    C++ QLocaleData by it, and has no other use for it.

  What has no ritual
  ------------------

  26 of the 71 functions Qt declares: 15 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 8 leans on
  'QLocaleData; 2 leans on 'qstrntoull(char const*, long long, int)', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken; 1 leans on 'qt_asciiToDouble(char const*, long long,
  StrayCharacterMode)', which Qt's source does not mark for use from outside
  Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QLocaleData is created at the first use, not by
    'QLocaleData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLocaleData back gives a copy the ritual made for
    Python, in a new cute QLocaleData.
  - Each name of Qt's QLocaleData that has no cute function yet,
    'allLocaleDataRows', 'applyIntegerFormatting', 'bytearrayToLongLong',
    'bytearrayToUnsLongLong', 'c', 'dataForLocaleIndex', 'decimalForm',
    'decimalPoint', 'digitSequence', 'doubleToString', 'exponentForm',
    'exponentSeparator', 'findLocaleIndex', 'groupSeparator',
    'listSeparator', 'longLongToString', 'negativeSign', 'numberToCLocale',
    'percentSign', 'positiveSign', 'signPrefix', 'stringToDouble',
    'stringToLongLong', 'stringToUnsLongLong', 'unsLongLongToString',
    'zeroDigit', 'zeroUcs', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QLocaleData, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class DoubleForm(CuteNum):
    """
    The enum 'QLocaleData::DoubleForm' of Qt, with the 4 names Qt gives in
    it.
    """

    DFExponent = Kee[int](0)
    DFDecimal = Kee[int](1)
    DFSignificantDigits = Kee[int](2)
    _DFMax = Kee[int](2)

  class Flags(CuteNum):
    """
    The enum 'QLocaleData::Flags' of Qt, with the 12 names Qt gives in it.
    """

    NoFlags = Kee[int](0)
    AddTrailingZeroes = Kee[int](1)
    ZeroPadded = Kee[int](2)
    LeftAdjusted = Kee[int](4)
    BlankBeforePositive = Kee[int](8)
    AlwaysShowSign = Kee[int](16)
    GroupDigits = Kee[int](32)
    CapitalEorX = Kee[int](64)
    ShowBase = Kee[int](128)
    UppercaseBase = Kee[int](256)
    ZeroPadExponent = Kee[int](512)
    ForcePoint = Kee[int](1024)

  class NumberMode(CuteNum):
    """
    The enum 'QLocaleData::NumberMode' of Qt, with the 3 names Qt gives in
    it.
    """

    IntegerMode = Kee[int](0)
    DoubleStandardMode = Kee[int](1)
    DoubleScientificMode = Kee[int](2)

  class PrecisionMode(CuteNum):
    """
    The enum 'QLocaleData::PrecisionMode' of Qt, with the 3 names Qt gives in
    it.
    """

    PMDecimalDigits = Kee[int](1)
    PMSignificantDigits = Kee[int](2)
    PMChopTrailingZeros = Kee[int](3)

  #  The classes Qt writes inside QLocaleData, each a class in here as in
  #  C++.

  class DataRange(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLocaleData::DataRange: a plain Python object
    standing in front of one C++ QLocaleData::DataRange.

    C++ hands a QLocaleData::DataRange around as a copy, so every C++
    QLocaleData::DataRange behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QLocaleData::DataRange that has a ritual and that
    Python can call so far, 8 names in all: 'getData', 'viewData',
    'getListEntry', 'viewListEntry', 'ucsFirst', 'stringStart', 'stringSize',
    'listEntry'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QLocaleData::DataRange that Python can read are
    attributes, 2 in all: 'offset', 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLocaleData::DataRange::~DataRange()': the destructor: Python
      removes its C++ QLocaleData::DataRange by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QLocaleData::DataRange is created at the first use, not by
      'QLocaleData::DataRange(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocaleData::DataRange back gives a copy the ritual
      made for Python, in a new cute QLocaleData::DataRange.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocaleData::DataRange'

    #  Qt's '~QLocaleData::DataRange()'. Naming it makes this a value class:
    #  Python owns every C++ QLocaleData::DataRange behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QLocaleData9DataRangeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLocaleData::DataRange, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    offset = Field()
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'QLocaleData::DataRange::Index
      QLocaleData::DataRange::offset'.
      """
      #  reads the data member Index QLocaleData::DataRange::offset
      return self.uglySide.call('ritual_get_11QLocaleData9DataRange6offset')

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'QLocaleData::DataRange::Index
      QLocaleData::DataRange::size'.
      """
      #  reads the data member Index QLocaleData::DataRange::size
      return self.uglySide.call('ritual_get_11QLocaleData9DataRange4size')

    @overload(object)
    def getData(self, table: object) -> str:
      """
      Calls Qt's 'QString QLocaleData::DataRange::getData(const char16_t
      *table) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#getData

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QLocaleData::DataRange::getData(const char16_t *table) const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange7getDataEPKDs', table[0],
      )

    @overload(object)
    def viewData(self, table: object) -> str:
      """
      Calls Qt's 'QStringView QLocaleData::DataRange::viewData(const char16_t
      *table) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#viewData

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QStringView QLocaleData::DataRange::viewData(const char16_t *table)
      #      const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange8viewDataEPKDs', table[0],
      )

    @overload(object, int)
    def getListEntry(self, table: object, index: int) -> str:
      """
      Calls Qt's 'QString QLocaleData::DataRange::getListEntry(const char16_t
      *table, qsizetype index) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#getListEntry

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      index : int
        Passed on as it is.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QLocaleData::DataRange::getListEntry(const char16_t *table,
      #      qsizetype index) const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange12getListEntryEPKDsx',
          table[0], index,
      )

    @overload(object, int)
    def viewListEntry(self, table: object, index: int) -> str:
      """
      Calls Qt's 'QStringView QLocaleData::DataRange::viewListEntry(const
      char16_t *table, qsizetype index) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#viewListEntry

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      index : int
        Passed on as it is.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QStringView QLocaleData::DataRange::viewListEntry(const char16_t
      #      *table, qsizetype index) const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange13viewListEntryEPKDsx',
          table[0], index,
      )

    @overload(object)
    def ucsFirst(self, table: object) -> int:
      """
      Calls Qt's 'char32_t QLocaleData::DataRange::ucsFirst(const char16_t
      *table) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#ucsFirst

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.
      """
      #  char32_t QLocaleData::DataRange::ucsFirst(const char16_t *table)
      #      const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange8ucsFirstEPKDs', table[0],
      )

    @overload(object)
    def stringStart(self, table: object) -> Optional[QChar]:
      """
      Calls Qt's 'const QChar *QLocaleData::DataRange::stringStart(const
      char16_t *table) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#stringStart

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      Returns
      -------

      Optional[QChar]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QChar *QLocaleData::DataRange::stringStart(const char16_t
      #      *table) const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      address = self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange11stringStartEPKDs', table[0],
      )
      from . import QChar
      return QChar._cuteAt(address)

    def stringSize(self) -> int:
      """
      Calls Qt's 'qsizetype QLocaleData::DataRange::stringSize() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#stringSize
      """
      #  qsizetype QLocaleData::DataRange::stringSize() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange10stringSizeEv',
      )

    @overload(object, int)
    def listEntry(self, table: object, index: int) -> QLocaleData.DataRange:
      """
      Calls Qt's 'DataRange QLocaleData::DataRange::listEntry(const char16_t
      *table, qsizetype index) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#listEntry

      Parameters
      ----------

      table : object
        Memory Qt reads: any object with the buffer protocol, as bytes, a
        bytearray, a memoryview or an array.array. Qt is handed where it
        begins and reads as much as it needs, as in C++. A list or tuple of
        numbers is made into numbers as C has them for the call. An int is
        taken as an address and passed on as it is, and None as no address.

      index : int
        Passed on as it is.

      Returns
      -------

      QLocaleData.DataRange
        A new cute QLocaleData::DataRange around the copy Qt gave back.
        Python owns it.
      """
      #  DataRange QLocaleData::DataRange::listEntry(const char16_t *table,
      #      qsizetype index) const
      table = self._memoryOf(table, ctypes.c_ushort, False)
      address = self.uglySide.call(
          'ritual_ZNK11QLocaleData9DataRange9listEntryEPKDsx',
          table[0], index,
      )
      return QLocaleData.DataRange._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'QLocaleData::DataRange::Index
      QLocaleData::DataRange::offset'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member Index QLocaleData::DataRange::offset
      self.uglySide.call('ritual_set_11QLocaleData9DataRange6offset', value)

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'QLocaleData::DataRange::Index
      QLocaleData::DataRange::size'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member Index QLocaleData::DataRange::size
      self.uglySide.call('ritual_set_11QLocaleData9DataRange4size', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DataRange:
      """
      Gives a new QLocaleData::DataRange made by Qt's copy constructor: a C++
      QLocaleData::DataRange of its own, which Python owns, holding what this
      one holds.
      """
      return QLocaleData.DataRange(self)

    def __deepcopy__(self, memo: dict) -> DataRange:
      """As '__copy__': C++ copies a QLocaleData::DataRange whole."""
      return QLocaleData.DataRange(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QLocaleData::DataRange::DataRange()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#DataRange
      """
      #  QLocaleData::DataRange::DataRange()
      self._noteCreation(QLocaleData.DataRange, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData9DataRangeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QLocaleData.DataRange) -> None:
      """
      Notes what was given, for Qt's 'QLocaleData::DataRange::DataRange(const
      QLocaleData::DataRange &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-datarange.html#DataRange

      Parameters
      ----------

      other : QLocaleData.DataRange
        Passed on as a value: Qt reads the C++ QLocaleData::DataRange, which
        stays Python's own.
      """
      #  QLocaleData::DataRange::DataRange(const QLocaleData::DataRange
      #      &other)
      self._noteCreation(QLocaleData.DataRange, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData9DataRangeC1ERKS0_',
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

  class DigitSequence(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLocaleData::DigitSequence: a plain Python object
    standing in front of one C++ QLocaleData::DigitSequence.

    C++ hands a QLocaleData::DigitSequence around as a copy, so every C++
    QLocaleData::DigitSequence behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QLocaleData::DigitSequence that has a ritual and
    that Python can call so far, 9 names in all: 'endIndex', 'size',
    'isEmpty', 'hasSign', 'transcribeTo', 'first', 'last', 'sliced', 'used'.
    It can be made from Python, in 1 way; see '__init__'. The data members of
    Qt's QLocaleData::DigitSequence that Python can read are attributes, 3 in
    all: 'digits', 'digitBounds', 'sign'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLocaleData::DigitSequence::DigitSequence(DigitSequence &&a0)':
      takes a type Python has no way to hand over yet.
    - Qt's 'DigitSequence &QLocaleData::DigitSequence::operator=(const
      DigitSequence &a0)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'DigitSequence
      &QLocaleData::DigitSequence::operator=(DigitSequence &&a0)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'QLocaleData::DigitSequence::~DigitSequence()': the destructor:
      Python removes its C++ QLocaleData::DigitSequence by it, and has no
      other use for it.
    - Qt's 'QLocaleData::DigitSequence::DigitSequence(QByteArray &&digs,
      QList<qsizetype> &&bounds, char sgn)': takes a type Python has no way
      to hand over yet.
    - Qt's 'writes the data member char QLocaleData::DigitSequence::sign': a
      data member of a type Python has no way to hand over yet.

    What has no ritual
    ------------------

    1 of the 18 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QLocaleData::DigitSequence is created at the first use, not by
      'QLocaleData::DigitSequence(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocaleData::DigitSequence back gives a copy the
      ritual made for Python, in a new cute QLocaleData::DigitSequence.
    """

    #  The enums Qt writes inside QLocaleData::DigitSequence, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Option(CuteFlags, scoped=True):
      """
      The flags enum 'QLocaleData::DigitSequence::Option' of Qt, with the 2
      names Qt gives in it. Qt names the type of its combinations
      'QLocaleData::DigitSequence::Options'. C++ keeps these names inside the
      enum, so the class that holds the enum does not have them.
      """

      Default = 0x0
      AllowSign = 0x1

    Options = Option

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocaleData::DigitSequence'

    #  Qt's '~QLocaleData::DigitSequence()'. Naming it makes this a value
    #  class: Python owns every C++ QLocaleData::DigitSequence behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QLocaleData13DigitSequenceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLocaleData::DigitSequence, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    digits = Field()
    digitBounds = Field()
    sign = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @digits.GET
    def _getDigits(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QLocaleData::DigitSequence::digits'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QLocaleData::DigitSequence. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QLocaleData::DigitSequence::digits
      address = self.uglySide.call(
          'ritual_get_11QLocaleData13DigitSequence6digits',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @digitBounds.GET
    def _getDigitBounds(self) -> QList['qint64']:
      """
      Reads Qt's data member 'QList<qsizetype>
      QLocaleData::DigitSequence::digitBounds' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QLocaleData::DigitSequence. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<qsizetype>
      #      QLocaleData::DigitSequence::digitBounds
      address = self.uglySide.call(
          'ritual_get_11QLocaleData13DigitSequence11digitBounds',
      )
      return QList['qint64']._cuteInside(address, self)

    @sign.GET
    def _getSign(self) -> str:
      """
      Reads Qt's data member 'char QLocaleData::DigitSequence::sign'.
      """
      #  reads the data member char QLocaleData::DigitSequence::sign
      letter = self.uglySide.call(
          'ritual_get_11QLocaleData13DigitSequence4sign',
      )
      return letter.decode('latin-1')

    def endIndex(self) -> int:
      """
      Calls Qt's 'qsizetype QLocaleData::DigitSequence::endIndex() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#endIndex
      """
      #  qsizetype QLocaleData::DigitSequence::endIndex() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence8endIndexEv',
      )

    def size(self) -> int:
      """
      Calls Qt's 'qsizetype QLocaleData::DigitSequence::size() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#size
      """
      #  qsizetype QLocaleData::DigitSequence::size() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence4sizeEv',
      )

    def isEmpty(self) -> bool:
      """
      Calls Qt's 'bool QLocaleData::DigitSequence::isEmpty() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#isEmpty
      """
      #  bool QLocaleData::DigitSequence::isEmpty() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence7isEmptyEv',
      )

    def hasSign(self) -> bool:
      """
      Calls Qt's 'bool QLocaleData::DigitSequence::hasSign() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#hasSign
      """
      #  bool QLocaleData::DigitSequence::hasSign() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence7hasSignEv',
      )

    @overload(int)
    def first(self, count: int) -> QLocaleData.DigitSequence:
      """
      Calls Qt's 'DigitSequence QLocaleData::DigitSequence::first(qsizetype
      count) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#first

      Parameters
      ----------

      count : int
        Passed on as it is.

      Returns
      -------

      QLocaleData.DigitSequence
        A new cute QLocaleData::DigitSequence around the copy Qt gave back.
        Python owns it.
      """
      #  DigitSequence QLocaleData::DigitSequence::first(qsizetype count)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence5firstEx', count,
      )
      return QLocaleData.DigitSequence._cuteOwning(address)

    @overload(int)
    def last(self, count: int) -> QLocaleData.DigitSequence:
      """
      Calls Qt's 'DigitSequence QLocaleData::DigitSequence::last(qsizetype
      count) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#last

      Parameters
      ----------

      count : int
        Passed on as it is.

      Returns
      -------

      QLocaleData.DigitSequence
        A new cute QLocaleData::DigitSequence around the copy Qt gave back.
        Python owns it.
      """
      #  DigitSequence QLocaleData::DigitSequence::last(qsizetype count)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence4lastEx', count,
      )
      return QLocaleData.DigitSequence._cuteOwning(address)

    @overload(int)
    def sliced(self, from_: int) -> QLocaleData.DigitSequence:
      """
      Calls Qt's 'DigitSequence QLocaleData::DigitSequence::sliced(qsizetype
      from) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#sliced

      Parameters
      ----------

      from_ : int
        Passed on as it is.

      Returns
      -------

      QLocaleData.DigitSequence
        A new cute QLocaleData::DigitSequence around the copy Qt gave back.
        Python owns it.
      """
      #  DigitSequence QLocaleData::DigitSequence::sliced(qsizetype from)
      #      const
      address = self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence6slicedEx', from_,
      )
      return QLocaleData.DigitSequence._cuteOwning(address)

    @overload(int, int)
    def sliced(self, from_: int, count: int) -> QLocaleData.DigitSequence:
      """
      Calls Qt's 'DigitSequence QLocaleData::DigitSequence::sliced(qsizetype
      from, qsizetype count) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#sliced

      Parameters
      ----------

      from_ : int
        Passed on as it is.

      count : int
        Passed on as it is.

      Returns
      -------

      QLocaleData.DigitSequence
        A new cute QLocaleData::DigitSequence around the copy Qt gave back.
        Python owns it.
      """
      #  DigitSequence QLocaleData::DigitSequence::sliced(qsizetype from,
      #      qsizetype count) const
      address = self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence6slicedExx', from_, count,
      )
      return QLocaleData.DigitSequence._cuteOwning(address)

    @overload(str, int)
    def used(self, text: str, from_: int) -> str:
      """
      Calls Qt's 'QStringView QLocaleData::DigitSequence::used(const
      QStringView text, qsizetype from) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#used

      Parameters
      ----------

      text : str
        Passed on as it is: a QString is made of it for the call.

      from_ : int
        Passed on as it is.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QStringView QLocaleData::DigitSequence::used(const QStringView text,
      #      qsizetype from) const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence4usedE11QStringViewx',
          text, from_,
      )

    @overload(str)
    def used(self, text: str) -> str:
      """
      Calls Qt's 'QStringView QLocaleData::DigitSequence::used(const
      QStringView text) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#used

      Parameters
      ----------

      text : str
        Passed on as it is: a QString is made of it for the call.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QStringView QLocaleData::DigitSequence::used(const QStringView text)
      #      const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence4usedE11QStringView', text,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @digits.SET
    def _setDigits(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QLocaleData::DigitSequence::digits'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('digits', value, QByteArray)
      #  writes the data member QByteArray QLocaleData::DigitSequence::digits
      self.uglySide.call(
          'ritual_set_11QLocaleData13DigitSequence6digits',
          self._valueOf(value),
      )

    @digitBounds.SET
    def _setDigitBounds(self, value: QList['qint64']) -> None:
      """
      Writes Qt's data member 'QList<qsizetype>
      QLocaleData::DigitSequence::digitBounds'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['qint64'](value)
      if not isinstance(value, QList['qint64']):
        raise TypeException('digitBounds', value, QList['qint64'])
      #  writes the data member QList<qsizetype>
      #      QLocaleData::DigitSequence::digitBounds
      self.uglySide.call(
          'ritual_set_11QLocaleData13DigitSequence11digitBounds',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DigitSequence:
      """
      Gives a new QLocaleData::DigitSequence made by Qt's copy constructor: a
      C++ QLocaleData::DigitSequence of its own, which Python owns, holding
      what this one holds.
      """
      return QLocaleData.DigitSequence(self)

    def __deepcopy__(self, memo: dict) -> DigitSequence:
      """As '__copy__': C++ copies a QLocaleData::DigitSequence whole."""
      return QLocaleData.DigitSequence(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, a0: QLocaleData.DigitSequence) -> None:
      """
      Notes what was given, for Qt's
      'QLocaleData::DigitSequence::DigitSequence(const DigitSequence &a0)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#DigitSequence

      Parameters
      ----------

      a0 : QLocaleData.DigitSequence
        Passed on as a value: Qt reads the C++ QLocaleData::DigitSequence,
        which stays Python's own.
      """
      #  QLocaleData::DigitSequence::DigitSequence(const DigitSequence &a0)
      self._noteCreation(QLocaleData.DigitSequence, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData13DigitSequenceC1ERKS0_',
          self._valueOf(a0),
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

    @overload(int)
    @overload(NoneType)
    def transcribeTo(self, buff: Optional[int]) -> None:
      """
      Calls Qt's 'void QLocaleData::DigitSequence::transcribeTo(CharBuff
      *buff) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-digitsequence.html#transcribeTo

      Parameters
      ----------

      buff : Optional[int]
        The address of a 'QLocaleData::CharBuff', which no cute class stands
        for, as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  void QLocaleData::DigitSequence::transcribeTo(CharBuff *buff) const
      self.uglySide.call(
          'ritual_ZNK11QLocaleData13DigitSequence12transcribeToEP15QVarLeng'
          'thArrayIcLx256EE',
          buff,
      )

  class GroupSizes(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLocaleData::GroupSizes: a plain Python object
    standing in front of one C++ QLocaleData::GroupSizes.

    C++ hands a QLocaleData::GroupSizes around as a copy, so every C++
    QLocaleData::GroupSizes behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QLocaleData::GroupSizes that has a ritual and that
    Python can call so far, 1 name in all: 'isValid'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QLocaleData::GroupSizes that Python can read are attributes, 3 in all:
    'first', 'higher', 'least'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLocaleData::GroupSizes::~GroupSizes()': the destructor: Python
      removes its C++ QLocaleData::GroupSizes by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QLocaleData::GroupSizes is created at the first use, not by
      'QLocaleData::GroupSizes(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocaleData::GroupSizes back gives a copy the
      ritual made for Python, in a new cute QLocaleData::GroupSizes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocaleData::GroupSizes'

    #  Qt's '~QLocaleData::GroupSizes()'. Naming it makes this a value class:
    #  Python owns every C++ QLocaleData::GroupSizes behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QLocaleData10GroupSizesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLocaleData::GroupSizes, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    first = Field()
    higher = Field()
    least = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @first.GET
    def _getFirst(self) -> int:
      """
      Reads Qt's data member 'int QLocaleData::GroupSizes::first'.
      """
      #  reads the data member int QLocaleData::GroupSizes::first
      return self.uglySide.call('ritual_get_11QLocaleData10GroupSizes5first')

    @higher.GET
    def _getHigher(self) -> int:
      """
      Reads Qt's data member 'int QLocaleData::GroupSizes::higher'.
      """
      #  reads the data member int QLocaleData::GroupSizes::higher
      return self.uglySide.call(
          'ritual_get_11QLocaleData10GroupSizes6higher',
      )

    @least.GET
    def _getLeast(self) -> int:
      """
      Reads Qt's data member 'int QLocaleData::GroupSizes::least'.
      """
      #  reads the data member int QLocaleData::GroupSizes::least
      return self.uglySide.call('ritual_get_11QLocaleData10GroupSizes5least')

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QLocaleData::GroupSizes::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-groupsizes.html#isValid
      """
      #  bool QLocaleData::GroupSizes::isValid() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData10GroupSizes7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @first.SET
    def _setFirst(self, value: int) -> None:
      """
      Writes Qt's data member 'int QLocaleData::GroupSizes::first'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('first', value, int)
      #  writes the data member int QLocaleData::GroupSizes::first
      self.uglySide.call('ritual_set_11QLocaleData10GroupSizes5first', value)

    @higher.SET
    def _setHigher(self, value: int) -> None:
      """
      Writes Qt's data member 'int QLocaleData::GroupSizes::higher'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('higher', value, int)
      #  writes the data member int QLocaleData::GroupSizes::higher
      self.uglySide.call(
          'ritual_set_11QLocaleData10GroupSizes6higher', value,
      )

    @least.SET
    def _setLeast(self, value: int) -> None:
      """
      Writes Qt's data member 'int QLocaleData::GroupSizes::least'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('least', value, int)
      #  writes the data member int QLocaleData::GroupSizes::least
      self.uglySide.call('ritual_set_11QLocaleData10GroupSizes5least', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GroupSizes:
      """
      Gives a new QLocaleData::GroupSizes made by Qt's copy constructor: a
      C++ QLocaleData::GroupSizes of its own, which Python owns, holding what
      this one holds.
      """
      return QLocaleData.GroupSizes(self)

    def __deepcopy__(self, memo: dict) -> GroupSizes:
      """As '__copy__': C++ copies a QLocaleData::GroupSizes whole."""
      return QLocaleData.GroupSizes(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QLocaleData::GroupSizes::GroupSizes()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-groupsizes.html#GroupSizes
      """
      #  QLocaleData::GroupSizes::GroupSizes()
      self._noteCreation(QLocaleData.GroupSizes, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData10GroupSizesC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QLocaleData.GroupSizes) -> None:
      """
      Notes what was given, for Qt's
      'QLocaleData::GroupSizes::GroupSizes(const QLocaleData::GroupSizes
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-groupsizes.html#GroupSizes

      Parameters
      ----------

      other : QLocaleData.GroupSizes
        Passed on as a value: Qt reads the C++ QLocaleData::GroupSizes, which
        stays Python's own.
      """
      #  QLocaleData::GroupSizes::GroupSizes(const QLocaleData::GroupSizes
      #      &other)
      self._noteCreation(QLocaleData.GroupSizes, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData10GroupSizesC1ERKS0_',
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

  class NumericData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLocaleData::NumericData: a plain Python object
    standing in front of one C++ QLocaleData::NumericData.

    C++ hands a QLocaleData::NumericData around as a copy, so every C++
    QLocaleData::NumericData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QLocaleData::NumericData that has a ritual and
    that Python can call so far, 4 names in all: 'setZero', 'zeroWidth',
    'digitValue', 'fractionalIsGroup'. It can be made from Python, in 1 way;
    see '__init__'. The data members of Qt's QLocaleData::NumericData that
    Python can read are attributes, 13 in all: 'sysDecimal', 'sysGroup',
    'sysMinus', 'sysPlus', 'decimal', 'group', 'minus', 'plus', 'exponent',
    'zeroUcs', 'zeroLen', 'exponentCyrillic', 'isC'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'const GroupSizes &QLocaleData::NumericData::groupSizes() const':
      gives 'QLocaleData::GroupSizes', which stands beside this class inside
      'QLocaleData' and cannot be named from here.
    - Qt's 'bool QLocaleData::NumericData::isValid(NumberMode mode) const':
      names the enum 'QLocaleData::NumberMode', whose class cannot be named
      here.
    - Qt's 'QLocaleData::NumericData::~NumericData()': the destructor: Python
      removes its C++ QLocaleData::NumericData by it, and has no other use
      for it.
    - Qt's 'reads the data member const GroupSizes
      QLocaleData::NumericData::grouping': gives 'QLocaleData::GroupSizes',
      which stands beside this class inside 'QLocaleData' and cannot be named
      from here.

    What has no ritual
    ------------------

    1 of the 9 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QLocaleData::NumericData is created at the first use, not by
      'QLocaleData::NumericData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocaleData::NumericData back gives a copy the
      ritual made for Python, in a new cute QLocaleData::NumericData.
    - Each name of Qt's QLocaleData::NumericData that has no cute function
      yet, 'groupSizes', 'isValid', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocaleData::NumericData'

    #  Qt's '~QLocaleData::NumericData()'. Naming it makes this a value
    #  class: Python owns every C++ QLocaleData::NumericData behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QLocaleData11NumericDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLocaleData::NumericData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    sysDecimal = Field()
    sysGroup = Field()
    sysMinus = Field()
    sysPlus = Field()
    decimal = Field()
    group = Field()
    minus = Field()
    plus = Field()
    exponent = Field()
    zeroUcs = Field()
    zeroLen = Field()
    exponentCyrillic = Field()
    isC = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sysDecimal.GET
    def _getSysDecimal(self) -> str:
      """
      Reads Qt's data member 'QString QLocaleData::NumericData::sysDecimal'.
      """
      #  reads the data member QString QLocaleData::NumericData::sysDecimal
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData10sysDecimal',
      )

    @sysGroup.GET
    def _getSysGroup(self) -> str:
      """
      Reads Qt's data member 'QString QLocaleData::NumericData::sysGroup'.
      """
      #  reads the data member QString QLocaleData::NumericData::sysGroup
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData8sysGroup',
      )

    @sysMinus.GET
    def _getSysMinus(self) -> str:
      """
      Reads Qt's data member 'QString QLocaleData::NumericData::sysMinus'.
      """
      #  reads the data member QString QLocaleData::NumericData::sysMinus
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData8sysMinus',
      )

    @sysPlus.GET
    def _getSysPlus(self) -> str:
      """
      Reads Qt's data member 'QString QLocaleData::NumericData::sysPlus'.
      """
      #  reads the data member QString QLocaleData::NumericData::sysPlus
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData7sysPlus',
      )

    @decimal.GET
    def _getDecimal(self) -> str:
      """
      Reads Qt's data member 'QStringView QLocaleData::NumericData::decimal'.
      """
      #  reads the data member QStringView QLocaleData::NumericData::decimal
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData7decimal',
      )

    @group.GET
    def _getGroup(self) -> str:
      """
      Reads Qt's data member 'QStringView QLocaleData::NumericData::group'.
      """
      #  reads the data member QStringView QLocaleData::NumericData::group
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData5group',
      )

    @minus.GET
    def _getMinus(self) -> str:
      """
      Reads Qt's data member 'QStringView QLocaleData::NumericData::minus'.
      """
      #  reads the data member QStringView QLocaleData::NumericData::minus
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData5minus',
      )

    @plus.GET
    def _getPlus(self) -> str:
      """
      Reads Qt's data member 'QStringView QLocaleData::NumericData::plus'.
      """
      #  reads the data member QStringView QLocaleData::NumericData::plus
      return self.uglySide.call('ritual_get_11QLocaleData11NumericData4plus')

    @exponent.GET
    def _getExponent(self) -> str:
      """
      Reads Qt's data member 'QStringView
      QLocaleData::NumericData::exponent'.
      """
      #  reads the data member QStringView QLocaleData::NumericData::exponent
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData8exponent',
      )

    @zeroUcs.GET
    def _getZeroUcs(self) -> int:
      """
      Reads Qt's data member 'char32_t QLocaleData::NumericData::zeroUcs'.
      """
      #  reads the data member char32_t QLocaleData::NumericData::zeroUcs
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData7zeroUcs',
      )

    @zeroLen.GET
    def _getZeroLen(self) -> int:
      """
      Reads Qt's data member 'qint8 QLocaleData::NumericData::zeroLen'.
      """
      #  reads the data member qint8 QLocaleData::NumericData::zeroLen
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData7zeroLen',
      )

    @exponentCyrillic.GET
    def _getExponentCyrillic(self) -> bool:
      """
      Reads Qt's data member 'bool
      QLocaleData::NumericData::exponentCyrillic'.
      """
      #  reads the data member bool
      #      QLocaleData::NumericData::exponentCyrillic
      return self.uglySide.call(
          'ritual_get_11QLocaleData11NumericData16exponentCyrillic',
      )

    @isC.GET
    def _getIsC(self) -> bool:
      """
      Reads Qt's data member 'bool QLocaleData::NumericData::isC'.
      """
      #  reads the data member const bool QLocaleData::NumericData::isC
      return self.uglySide.call('ritual_get_11QLocaleData11NumericData3isC')

    def zeroWidth(self) -> int:
      """
      Calls Qt's 'qsizetype QLocaleData::NumericData::zeroWidth() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-numericdata.html#zeroWidth
      """
      #  qsizetype QLocaleData::NumericData::zeroWidth() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData11NumericData9zeroWidthEv',
      )

    @overload(int)
    def digitValue(self, digit: int) -> int:
      """
      Calls Qt's 'qint8 QLocaleData::NumericData::digitValue(char32_t digit)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-numericdata.html#digitValue

      Parameters
      ----------

      digit : int
        Passed on as it is.
      """
      #  qint8 QLocaleData::NumericData::digitValue(char32_t digit) const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData11NumericData10digitValueEDi', digit,
      )

    def fractionalIsGroup(self) -> bool:
      """
      Calls Qt's 'bool QLocaleData::NumericData::fractionalIsGroup() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-numericdata.html#fractionalIsGroup
      """
      #  bool QLocaleData::NumericData::fractionalIsGroup() const
      return self.uglySide.call(
          'ritual_ZNK11QLocaleData11NumericData17fractionalIsGroupEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @sysDecimal.SET
    def _setSysDecimal(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QLocaleData::NumericData::sysDecimal'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('sysDecimal', value, str)
      #  writes the data member QString QLocaleData::NumericData::sysDecimal
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData10sysDecimal', value,
      )

    @sysGroup.SET
    def _setSysGroup(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QLocaleData::NumericData::sysGroup'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('sysGroup', value, str)
      #  writes the data member QString QLocaleData::NumericData::sysGroup
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData8sysGroup', value,
      )

    @sysMinus.SET
    def _setSysMinus(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QLocaleData::NumericData::sysMinus'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('sysMinus', value, str)
      #  writes the data member QString QLocaleData::NumericData::sysMinus
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData8sysMinus', value,
      )

    @sysPlus.SET
    def _setSysPlus(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QLocaleData::NumericData::sysPlus'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('sysPlus', value, str)
      #  writes the data member QString QLocaleData::NumericData::sysPlus
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData7sysPlus', value,
      )

    @decimal.SET
    def _setDecimal(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView
      QLocaleData::NumericData::decimal'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('decimal', value, str)
      #  writes the data member QStringView QLocaleData::NumericData::decimal
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData7decimal', value,
      )

    @group.SET
    def _setGroup(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView QLocaleData::NumericData::group'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('group', value, str)
      #  writes the data member QStringView QLocaleData::NumericData::group
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData5group', value,
      )

    @minus.SET
    def _setMinus(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView QLocaleData::NumericData::minus'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('minus', value, str)
      #  writes the data member QStringView QLocaleData::NumericData::minus
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData5minus', value,
      )

    @plus.SET
    def _setPlus(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView QLocaleData::NumericData::plus'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('plus', value, str)
      #  writes the data member QStringView QLocaleData::NumericData::plus
      self.uglySide.call('ritual_set_11QLocaleData11NumericData4plus', value)

    @exponent.SET
    def _setExponent(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView
      QLocaleData::NumericData::exponent'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('exponent', value, str)
      #  writes the data member QStringView
      #      QLocaleData::NumericData::exponent
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData8exponent', value,
      )

    @zeroUcs.SET
    def _setZeroUcs(self, value: int) -> None:
      """
      Writes Qt's data member 'char32_t QLocaleData::NumericData::zeroUcs'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('zeroUcs', value, int)
      #  writes the data member char32_t QLocaleData::NumericData::zeroUcs
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData7zeroUcs', value,
      )

    @zeroLen.SET
    def _setZeroLen(self, value: int) -> None:
      """
      Writes Qt's data member 'qint8 QLocaleData::NumericData::zeroLen'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('zeroLen', value, int)
      #  writes the data member qint8 QLocaleData::NumericData::zeroLen
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData7zeroLen', value,
      )

    @exponentCyrillic.SET
    def _setExponentCyrillic(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QLocaleData::NumericData::exponentCyrillic'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('exponentCyrillic', value, bool)
      #  writes the data member bool
      #      QLocaleData::NumericData::exponentCyrillic
      self.uglySide.call(
          'ritual_set_11QLocaleData11NumericData16exponentCyrillic', value,
      )

    @overload(str)
    def setZero(self, zero: str) -> None:
      """
      Calls Qt's 'void QLocaleData::NumericData::setZero(QStringView zero)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-numericdata.html#setZero

      Parameters
      ----------

      zero : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QLocaleData::NumericData::setZero(QStringView zero)
      self.uglySide.call(
          'ritual_ZN11QLocaleData11NumericData7setZeroE11QStringView', zero,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NumericData:
      """
      Gives a new QLocaleData::NumericData made by Qt's copy constructor: a
      C++ QLocaleData::NumericData of its own, which Python owns, holding
      what this one holds.
      """
      return QLocaleData.NumericData(self)

    def __deepcopy__(self, memo: dict) -> NumericData:
      """As '__copy__': C++ copies a QLocaleData::NumericData whole."""
      return QLocaleData.NumericData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QLocaleData.NumericData) -> None:
      """
      Notes what was given, for Qt's
      'QLocaleData::NumericData::NumericData(const QLocaleData::NumericData
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-numericdata.html#NumericData

      Parameters
      ----------

      other : QLocaleData.NumericData
        Passed on as a value: Qt reads the C++ QLocaleData::NumericData,
        which stays Python's own.
      """
      #  QLocaleData::NumericData::NumericData(const QLocaleData::NumericData
      #      &other)
      self._noteCreation(QLocaleData.NumericData, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData11NumericDataC1ERKS0_',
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

    @staticmethod
    def groupSizes(*__, **_) -> Never:
      """
      Qt's 'const GroupSizes &QLocaleData::NumericData::groupSizes() const':
      gives 'QLocaleData::GroupSizes', which stands beside this class inside
      'QLocaleData' and cannot be named from here.
      """
      raise NotImplementedError(
          "'QLocaleData.NumericData.groupSizes' has no cute function yet. "
          "Qt's 'const GroupSizes &QLocaleData::NumericData::groupSizes() "
          "const': gives 'QLocaleData::GroupSizes', which stands beside "
          "this class inside 'QLocaleData' and cannot be named from here.")

    @staticmethod
    def isValid(*__, **_) -> Never:
      """
      Qt's 'bool QLocaleData::NumericData::isValid(NumberMode mode) const':
      names the enum 'QLocaleData::NumberMode', whose class cannot be named
      here.
      """
      raise NotImplementedError(
          "'QLocaleData.NumericData.isValid' has no cute function yet. Qt's "
          "'bool QLocaleData::NumericData::isValid(NumberMode mode) const': "
          "names the enum 'QLocaleData::NumberMode', whose class cannot be "
          "named here.")

  class ParsingResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLocaleData::ParsingResult: a plain Python object
    standing in front of one C++ QLocaleData::ParsingResult.

    C++ hands a QLocaleData::ParsingResult around as a copy, so every C++
    QLocaleData::ParsingResult behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QLocaleData::ParsingResult yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QLocaleData::ParsingResult that Python can read are attributes, 1 in all:
    'state'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLocaleData::ParsingResult::~ParsingResult()': the destructor:
      Python removes its C++ QLocaleData::ParsingResult by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QLocaleData::ParsingResult is created at the first use, not by
      'QLocaleData::ParsingResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLocaleData::ParsingResult back gives a copy the
      ritual made for Python, in a new cute QLocaleData::ParsingResult.
    """

    #  The enums Qt writes inside QLocaleData::ParsingResult, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class State(CuteNum):
      """
      The enum 'QLocaleData::ParsingResult::State' of Qt, with the 3 names Qt
      gives in it.
      """

      Invalid = Kee[int](0)
      Intermediate = Kee[int](1)
      Acceptable = Kee[int](2)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLocaleData::ParsingResult'

    #  Qt's '~QLocaleData::ParsingResult()'. Naming it makes this a value
    #  class: Python owns every C++ QLocaleData::ParsingResult behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QLocaleData13ParsingResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLocaleData::ParsingResult, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    state = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @state.GET
    def _getState(self) -> State:
      """
      Reads Qt's data member 'QLocaleData::ParsingResult::State
      QLocaleData::ParsingResult::state'.
      """
      #  reads the data member State QLocaleData::ParsingResult::state
      return QLocaleData.ParsingResult.State(self.uglySide.call(
          'ritual_get_11QLocaleData13ParsingResult5state',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @state.SET
    def _setState(self, value: State) -> None:
      """
      Writes Qt's data member 'QLocaleData::ParsingResult::State
      QLocaleData::ParsingResult::state'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QLocaleData.ParsingResult.State):
        raise TypeException('state', value, QLocaleData.ParsingResult.State)
      #  writes the data member State QLocaleData::ParsingResult::state
      self.uglySide.call(
          'ritual_set_11QLocaleData13ParsingResult5state', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParsingResult:
      """
      Gives a new QLocaleData::ParsingResult made by Qt's copy constructor: a
      C++ QLocaleData::ParsingResult of its own, which Python owns, holding
      what this one holds.
      """
      return QLocaleData.ParsingResult(self)

    def __deepcopy__(self, memo: dict) -> ParsingResult:
      """As '__copy__': C++ copies a QLocaleData::ParsingResult whole."""
      return QLocaleData.ParsingResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLocaleData::ParsingResult::ParsingResult()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-parsingresult.html#ParsingResult
      """
      #  QLocaleData::ParsingResult::ParsingResult()
      self._noteCreation(QLocaleData.ParsingResult, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData13ParsingResultC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QLocaleData.ParsingResult) -> None:
      """
      Notes what was given, for Qt's
      'QLocaleData::ParsingResult::ParsingResult(const
      QLocaleData::ParsingResult &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlocaledata-parsingresult.html#ParsingResult

      Parameters
      ----------

      other : QLocaleData.ParsingResult
        Passed on as a value: Qt reads the C++ QLocaleData::ParsingResult,
        which stays Python's own.
      """
      #  QLocaleData::ParsingResult::ParsingResult(const
      #      QLocaleData::ParsingResult &other)
      self._noteCreation(QLocaleData.ParsingResult, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN11QLocaleData13ParsingResultC1ERKS0_',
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

  @staticmethod
  @overload(float)
  def convertDoubleToFloat(d: float) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QLocaleData::convertDoubleToFloat(double d, bool *ok)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#convertDoubleToFloat

    Parameters
    ----------

    d : float
      Passed on as it is.

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QLocaleData::convertDoubleToFloat(double d, bool *ok)
    ok = ctypes.c_bool()
    given = Rituals.callFrom(
        'QtCore', 'ritual_ZN11QLocaleData20convertDoubleToFloatEdPb',
        d, ctypes.addressof(ok),
    )
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLocaleData'

  #  Qt's '~QLocaleData()'. Naming it makes this a value class: Python owns
  #  every C++ QLocaleData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QLocaleDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLocaleData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_language_id = Field()
  m_script_id = Field()
  m_territory_id = Field()
  m_startListPattern_idx = Field()
  m_midListPattern_idx = Field()
  m_endListPattern_idx = Field()
  m_pairListPattern_idx = Field()
  m_listDelimit_idx = Field()
  m_decimalSeparator_idx = Field()
  m_groupDelim_idx = Field()
  m_percent_idx = Field()
  m_zero_idx = Field()
  m_minus_idx = Field()
  m_plus_idx = Field()
  m_exponential_idx = Field()
  m_quoteStart_idx = Field()
  m_quoteEnd_idx = Field()
  m_quoteStartAlternate_idx = Field()
  m_quoteEndAlternate_idx = Field()
  m_longDateFormat_idx = Field()
  m_shortDateFormat_idx = Field()
  m_longTimeFormat_idx = Field()
  m_shortTimeFormat_idx = Field()
  m_longDayNamesStandalone_idx = Field()
  m_longDayNames_idx = Field()
  m_shortDayNamesStandalone_idx = Field()
  m_shortDayNames_idx = Field()
  m_narrowDayNamesStandalone_idx = Field()
  m_narrowDayNames_idx = Field()
  m_anteMeridiem_idx = Field()
  m_postMeridiem_idx = Field()
  m_byteCount_idx = Field()
  m_byteAmountSI_idx = Field()
  m_byteAmountIEC_idx = Field()
  m_currencySymbol_idx = Field()
  m_currencyDisplayName_idx = Field()
  m_currencyFormat_idx = Field()
  m_currencyFormatNegative_idx = Field()
  m_endonymLanguage_idx = Field()
  m_endonymTerritory_idx = Field()
  m_startListPattern_size = Field()
  m_midListPattern_size = Field()
  m_endListPattern_size = Field()
  m_pairListPattern_size = Field()
  m_listDelimit_size = Field()
  m_decimalSeparator_size = Field()
  m_groupDelim_size = Field()
  m_percent_size = Field()
  m_zero_size = Field()
  m_minus_size = Field()
  m_plus_size = Field()
  m_exponential_size = Field()
  m_quoteStart_size = Field()
  m_quoteEnd_size = Field()
  m_quoteStartAlternate_size = Field()
  m_quoteEndAlternate_size = Field()
  m_longDateFormat_size = Field()
  m_shortDateFormat_size = Field()
  m_longTimeFormat_size = Field()
  m_shortTimeFormat_size = Field()
  m_longDayNamesStandalone_size = Field()
  m_longDayNames_size = Field()
  m_shortDayNamesStandalone_size = Field()
  m_shortDayNames_size = Field()
  m_narrowDayNamesStandalone_size = Field()
  m_narrowDayNames_size = Field()
  m_anteMeridiem_size = Field()
  m_postMeridiem_size = Field()
  m_byteCount_size = Field()
  m_byteAmountSI_size = Field()
  m_byteAmountIEC_size = Field()
  m_currencySymbol_size = Field()
  m_currencyDisplayName_size = Field()
  m_currencyFormat_size = Field()
  m_currencyFormatNegative_size = Field()
  m_endonymLanguage_size = Field()
  m_endonymTerritory_size = Field()
  m_currency_digits = Field()
  m_currency_rounding = Field()
  m_first_day_of_week = Field()
  m_weekend_start = Field()
  m_weekend_end = Field()
  m_grouping_first = Field()
  m_grouping_higher = Field()
  m_grouping_least = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_language_id.GET
  def _getM_language_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_language_id'.
    """
    #  reads the data member quint16 QLocaleData::m_language_id
    return self.uglySide.call('ritual_get_11QLocaleData13m_language_id')

  @m_script_id.GET
  def _getM_script_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_script_id'.
    """
    #  reads the data member quint16 QLocaleData::m_script_id
    return self.uglySide.call('ritual_get_11QLocaleData11m_script_id')

  @m_territory_id.GET
  def _getM_territory_id(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_territory_id'.
    """
    #  reads the data member quint16 QLocaleData::m_territory_id
    return self.uglySide.call('ritual_get_11QLocaleData14m_territory_id')

  @m_startListPattern_idx.GET
  def _getM_startListPattern_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_startListPattern_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_startListPattern_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_startListPattern_idx',
    )

  @m_midListPattern_idx.GET
  def _getM_midListPattern_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_midListPattern_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_midListPattern_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_midListPattern_idx',
    )

  @m_endListPattern_idx.GET
  def _getM_endListPattern_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_endListPattern_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_endListPattern_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_endListPattern_idx',
    )

  @m_pairListPattern_idx.GET
  def _getM_pairListPattern_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_pairListPattern_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_pairListPattern_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_pairListPattern_idx',
    )

  @m_listDelimit_idx.GET
  def _getM_listDelimit_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_listDelimit_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_listDelimit_idx
    return self.uglySide.call('ritual_get_11QLocaleData17m_listDelimit_idx')

  @m_decimalSeparator_idx.GET
  def _getM_decimalSeparator_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_decimalSeparator_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_decimalSeparator_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_decimalSeparator_idx',
    )

  @m_groupDelim_idx.GET
  def _getM_groupDelim_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_groupDelim_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_groupDelim_idx
    return self.uglySide.call('ritual_get_11QLocaleData16m_groupDelim_idx')

  @m_percent_idx.GET
  def _getM_percent_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_percent_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_percent_idx
    return self.uglySide.call('ritual_get_11QLocaleData13m_percent_idx')

  @m_zero_idx.GET
  def _getM_zero_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_zero_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_zero_idx
    return self.uglySide.call('ritual_get_11QLocaleData10m_zero_idx')

  @m_minus_idx.GET
  def _getM_minus_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_minus_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_minus_idx
    return self.uglySide.call('ritual_get_11QLocaleData11m_minus_idx')

  @m_plus_idx.GET
  def _getM_plus_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_plus_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_plus_idx
    return self.uglySide.call('ritual_get_11QLocaleData10m_plus_idx')

  @m_exponential_idx.GET
  def _getM_exponential_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_exponential_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_exponential_idx
    return self.uglySide.call('ritual_get_11QLocaleData17m_exponential_idx')

  @m_quoteStart_idx.GET
  def _getM_quoteStart_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_quoteStart_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_quoteStart_idx
    return self.uglySide.call('ritual_get_11QLocaleData16m_quoteStart_idx')

  @m_quoteEnd_idx.GET
  def _getM_quoteEnd_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_quoteEnd_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_quoteEnd_idx
    return self.uglySide.call('ritual_get_11QLocaleData14m_quoteEnd_idx')

  @m_quoteStartAlternate_idx.GET
  def _getM_quoteStartAlternate_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_quoteStartAlternate_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_quoteStartAlternate_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData25m_quoteStartAlternate_idx',
    )

  @m_quoteEndAlternate_idx.GET
  def _getM_quoteEndAlternate_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_quoteEndAlternate_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_quoteEndAlternate_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData23m_quoteEndAlternate_idx',
    )

  @m_longDateFormat_idx.GET
  def _getM_longDateFormat_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_longDateFormat_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_longDateFormat_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_longDateFormat_idx',
    )

  @m_shortDateFormat_idx.GET
  def _getM_shortDateFormat_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_shortDateFormat_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_shortDateFormat_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_shortDateFormat_idx',
    )

  @m_longTimeFormat_idx.GET
  def _getM_longTimeFormat_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_longTimeFormat_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_longTimeFormat_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_longTimeFormat_idx',
    )

  @m_shortTimeFormat_idx.GET
  def _getM_shortTimeFormat_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_shortTimeFormat_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_shortTimeFormat_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_shortTimeFormat_idx',
    )

  @m_longDayNamesStandalone_idx.GET
  def _getM_longDayNamesStandalone_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QLocaleData::m_longDayNamesStandalone_idx'.
    """
    #  reads the data member quint16
    #      QLocaleData::m_longDayNamesStandalone_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData28m_longDayNamesStandalone_idx',
    )

  @m_longDayNames_idx.GET
  def _getM_longDayNames_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_longDayNames_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_longDayNames_idx
    return self.uglySide.call('ritual_get_11QLocaleData18m_longDayNames_idx')

  @m_shortDayNamesStandalone_idx.GET
  def _getM_shortDayNamesStandalone_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QLocaleData::m_shortDayNamesStandalone_idx'.
    """
    #  reads the data member quint16
    #      QLocaleData::m_shortDayNamesStandalone_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData29m_shortDayNamesStandalone_idx',
    )

  @m_shortDayNames_idx.GET
  def _getM_shortDayNames_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_shortDayNames_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_shortDayNames_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_shortDayNames_idx',
    )

  @m_narrowDayNamesStandalone_idx.GET
  def _getM_narrowDayNamesStandalone_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QLocaleData::m_narrowDayNamesStandalone_idx'.
    """
    #  reads the data member quint16
    #      QLocaleData::m_narrowDayNamesStandalone_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData30m_narrowDayNamesStandalone_idx',
    )

  @m_narrowDayNames_idx.GET
  def _getM_narrowDayNames_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_narrowDayNames_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_narrowDayNames_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_narrowDayNames_idx',
    )

  @m_anteMeridiem_idx.GET
  def _getM_anteMeridiem_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_anteMeridiem_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_anteMeridiem_idx
    return self.uglySide.call('ritual_get_11QLocaleData18m_anteMeridiem_idx')

  @m_postMeridiem_idx.GET
  def _getM_postMeridiem_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_postMeridiem_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_postMeridiem_idx
    return self.uglySide.call('ritual_get_11QLocaleData18m_postMeridiem_idx')

  @m_byteCount_idx.GET
  def _getM_byteCount_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_byteCount_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_byteCount_idx
    return self.uglySide.call('ritual_get_11QLocaleData15m_byteCount_idx')

  @m_byteAmountSI_idx.GET
  def _getM_byteAmountSI_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_byteAmountSI_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_byteAmountSI_idx
    return self.uglySide.call('ritual_get_11QLocaleData18m_byteAmountSI_idx')

  @m_byteAmountIEC_idx.GET
  def _getM_byteAmountIEC_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_byteAmountIEC_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_byteAmountIEC_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_byteAmountIEC_idx',
    )

  @m_currencySymbol_idx.GET
  def _getM_currencySymbol_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_currencySymbol_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_currencySymbol_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_currencySymbol_idx',
    )

  @m_currencyDisplayName_idx.GET
  def _getM_currencyDisplayName_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_currencyDisplayName_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_currencyDisplayName_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData25m_currencyDisplayName_idx',
    )

  @m_currencyFormat_idx.GET
  def _getM_currencyFormat_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_currencyFormat_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_currencyFormat_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_currencyFormat_idx',
    )

  @m_currencyFormatNegative_idx.GET
  def _getM_currencyFormatNegative_idx(self) -> int:
    """
    Reads Qt's data member 'quint16
    QLocaleData::m_currencyFormatNegative_idx'.
    """
    #  reads the data member quint16
    #      QLocaleData::m_currencyFormatNegative_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData28m_currencyFormatNegative_idx',
    )

  @m_endonymLanguage_idx.GET
  def _getM_endonymLanguage_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_endonymLanguage_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_endonymLanguage_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_endonymLanguage_idx',
    )

  @m_endonymTerritory_idx.GET
  def _getM_endonymTerritory_idx(self) -> int:
    """
    Reads Qt's data member 'quint16 QLocaleData::m_endonymTerritory_idx'.
    """
    #  reads the data member quint16 QLocaleData::m_endonymTerritory_idx
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_endonymTerritory_idx',
    )

  @m_startListPattern_size.GET
  def _getM_startListPattern_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_startListPattern_size'.
    """
    #  reads the data member quint8 QLocaleData::m_startListPattern_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData23m_startListPattern_size',
    )

  @m_midListPattern_size.GET
  def _getM_midListPattern_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_midListPattern_size'.
    """
    #  reads the data member quint8 QLocaleData::m_midListPattern_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_midListPattern_size',
    )

  @m_endListPattern_size.GET
  def _getM_endListPattern_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_endListPattern_size'.
    """
    #  reads the data member quint8 QLocaleData::m_endListPattern_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_endListPattern_size',
    )

  @m_pairListPattern_size.GET
  def _getM_pairListPattern_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_pairListPattern_size'.
    """
    #  reads the data member quint8 QLocaleData::m_pairListPattern_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_pairListPattern_size',
    )

  @m_listDelimit_size.GET
  def _getM_listDelimit_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_listDelimit_size'.
    """
    #  reads the data member quint8 QLocaleData::m_listDelimit_size
    return self.uglySide.call('ritual_get_11QLocaleData18m_listDelimit_size')

  @m_decimalSeparator_size.GET
  def _getM_decimalSeparator_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_decimalSeparator_size'.
    """
    #  reads the data member quint8 QLocaleData::m_decimalSeparator_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData23m_decimalSeparator_size',
    )

  @m_groupDelim_size.GET
  def _getM_groupDelim_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_groupDelim_size'.
    """
    #  reads the data member quint8 QLocaleData::m_groupDelim_size
    return self.uglySide.call('ritual_get_11QLocaleData17m_groupDelim_size')

  @m_percent_size.GET
  def _getM_percent_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_percent_size'.
    """
    #  reads the data member quint8 QLocaleData::m_percent_size
    return self.uglySide.call('ritual_get_11QLocaleData14m_percent_size')

  @m_zero_size.GET
  def _getM_zero_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_zero_size'.
    """
    #  reads the data member quint8 QLocaleData::m_zero_size
    return self.uglySide.call('ritual_get_11QLocaleData11m_zero_size')

  @m_minus_size.GET
  def _getM_minus_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_minus_size'.
    """
    #  reads the data member quint8 QLocaleData::m_minus_size
    return self.uglySide.call('ritual_get_11QLocaleData12m_minus_size')

  @m_plus_size.GET
  def _getM_plus_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_plus_size'.
    """
    #  reads the data member quint8 QLocaleData::m_plus_size
    return self.uglySide.call('ritual_get_11QLocaleData11m_plus_size')

  @m_exponential_size.GET
  def _getM_exponential_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_exponential_size'.
    """
    #  reads the data member quint8 QLocaleData::m_exponential_size
    return self.uglySide.call('ritual_get_11QLocaleData18m_exponential_size')

  @m_quoteStart_size.GET
  def _getM_quoteStart_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_quoteStart_size'.
    """
    #  reads the data member quint8 QLocaleData::m_quoteStart_size
    return self.uglySide.call('ritual_get_11QLocaleData17m_quoteStart_size')

  @m_quoteEnd_size.GET
  def _getM_quoteEnd_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_quoteEnd_size'.
    """
    #  reads the data member quint8 QLocaleData::m_quoteEnd_size
    return self.uglySide.call('ritual_get_11QLocaleData15m_quoteEnd_size')

  @m_quoteStartAlternate_size.GET
  def _getM_quoteStartAlternate_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_quoteStartAlternate_size'.
    """
    #  reads the data member quint8 QLocaleData::m_quoteStartAlternate_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData26m_quoteStartAlternate_size',
    )

  @m_quoteEndAlternate_size.GET
  def _getM_quoteEndAlternate_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_quoteEndAlternate_size'.
    """
    #  reads the data member quint8 QLocaleData::m_quoteEndAlternate_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData24m_quoteEndAlternate_size',
    )

  @m_longDateFormat_size.GET
  def _getM_longDateFormat_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_longDateFormat_size'.
    """
    #  reads the data member quint8 QLocaleData::m_longDateFormat_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_longDateFormat_size',
    )

  @m_shortDateFormat_size.GET
  def _getM_shortDateFormat_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_shortDateFormat_size'.
    """
    #  reads the data member quint8 QLocaleData::m_shortDateFormat_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_shortDateFormat_size',
    )

  @m_longTimeFormat_size.GET
  def _getM_longTimeFormat_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_longTimeFormat_size'.
    """
    #  reads the data member quint8 QLocaleData::m_longTimeFormat_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_longTimeFormat_size',
    )

  @m_shortTimeFormat_size.GET
  def _getM_shortTimeFormat_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_shortTimeFormat_size'.
    """
    #  reads the data member quint8 QLocaleData::m_shortTimeFormat_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_shortTimeFormat_size',
    )

  @m_longDayNamesStandalone_size.GET
  def _getM_longDayNamesStandalone_size(self) -> int:
    """
    Reads Qt's data member 'quint8
    QLocaleData::m_longDayNamesStandalone_size'.
    """
    #  reads the data member quint8
    #      QLocaleData::m_longDayNamesStandalone_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData29m_longDayNamesStandalone_size',
    )

  @m_longDayNames_size.GET
  def _getM_longDayNames_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_longDayNames_size'.
    """
    #  reads the data member quint8 QLocaleData::m_longDayNames_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_longDayNames_size',
    )

  @m_shortDayNamesStandalone_size.GET
  def _getM_shortDayNamesStandalone_size(self) -> int:
    """
    Reads Qt's data member 'quint8
    QLocaleData::m_shortDayNamesStandalone_size'.
    """
    #  reads the data member quint8
    #      QLocaleData::m_shortDayNamesStandalone_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData30m_shortDayNamesStandalone_size',
    )

  @m_shortDayNames_size.GET
  def _getM_shortDayNames_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_shortDayNames_size'.
    """
    #  reads the data member quint8 QLocaleData::m_shortDayNames_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_shortDayNames_size',
    )

  @m_narrowDayNamesStandalone_size.GET
  def _getM_narrowDayNamesStandalone_size(self) -> int:
    """
    Reads Qt's data member 'quint8
    QLocaleData::m_narrowDayNamesStandalone_size'.
    """
    #  reads the data member quint8
    #      QLocaleData::m_narrowDayNamesStandalone_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData31m_narrowDayNamesStandalone_size',
    )

  @m_narrowDayNames_size.GET
  def _getM_narrowDayNames_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_narrowDayNames_size'.
    """
    #  reads the data member quint8 QLocaleData::m_narrowDayNames_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_narrowDayNames_size',
    )

  @m_anteMeridiem_size.GET
  def _getM_anteMeridiem_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_anteMeridiem_size'.
    """
    #  reads the data member quint8 QLocaleData::m_anteMeridiem_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_anteMeridiem_size',
    )

  @m_postMeridiem_size.GET
  def _getM_postMeridiem_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_postMeridiem_size'.
    """
    #  reads the data member quint8 QLocaleData::m_postMeridiem_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_postMeridiem_size',
    )

  @m_byteCount_size.GET
  def _getM_byteCount_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_byteCount_size'.
    """
    #  reads the data member quint8 QLocaleData::m_byteCount_size
    return self.uglySide.call('ritual_get_11QLocaleData16m_byteCount_size')

  @m_byteAmountSI_size.GET
  def _getM_byteAmountSI_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_byteAmountSI_size'.
    """
    #  reads the data member quint8 QLocaleData::m_byteAmountSI_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_byteAmountSI_size',
    )

  @m_byteAmountIEC_size.GET
  def _getM_byteAmountIEC_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_byteAmountIEC_size'.
    """
    #  reads the data member quint8 QLocaleData::m_byteAmountIEC_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData20m_byteAmountIEC_size',
    )

  @m_currencySymbol_size.GET
  def _getM_currencySymbol_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_currencySymbol_size'.
    """
    #  reads the data member quint8 QLocaleData::m_currencySymbol_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_currencySymbol_size',
    )

  @m_currencyDisplayName_size.GET
  def _getM_currencyDisplayName_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_currencyDisplayName_size'.
    """
    #  reads the data member quint8 QLocaleData::m_currencyDisplayName_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData26m_currencyDisplayName_size',
    )

  @m_currencyFormat_size.GET
  def _getM_currencyFormat_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_currencyFormat_size'.
    """
    #  reads the data member quint8 QLocaleData::m_currencyFormat_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData21m_currencyFormat_size',
    )

  @m_currencyFormatNegative_size.GET
  def _getM_currencyFormatNegative_size(self) -> int:
    """
    Reads Qt's data member 'quint8
    QLocaleData::m_currencyFormatNegative_size'.
    """
    #  reads the data member quint8
    #      QLocaleData::m_currencyFormatNegative_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData29m_currencyFormatNegative_size',
    )

  @m_endonymLanguage_size.GET
  def _getM_endonymLanguage_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_endonymLanguage_size'.
    """
    #  reads the data member quint8 QLocaleData::m_endonymLanguage_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData22m_endonymLanguage_size',
    )

  @m_endonymTerritory_size.GET
  def _getM_endonymTerritory_size(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_endonymTerritory_size'.
    """
    #  reads the data member quint8 QLocaleData::m_endonymTerritory_size
    return self.uglySide.call(
        'ritual_get_11QLocaleData23m_endonymTerritory_size',
    )

  @m_currency_digits.GET
  def _getM_currency_digits(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_currency_digits'.
    """
    #  reads the data member quint8 QLocaleData::m_currency_digits
    return self.uglySide.call('ritual_get_11QLocaleData17m_currency_digits')

  @m_currency_rounding.GET
  def _getM_currency_rounding(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_currency_rounding'.
    """
    #  reads the data member quint8 QLocaleData::m_currency_rounding
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_currency_rounding',
    )

  @m_first_day_of_week.GET
  def _getM_first_day_of_week(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_first_day_of_week'.
    """
    #  reads the data member quint8 QLocaleData::m_first_day_of_week
    return self.uglySide.call(
        'ritual_get_11QLocaleData19m_first_day_of_week',
    )

  @m_weekend_start.GET
  def _getM_weekend_start(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_weekend_start'.
    """
    #  reads the data member quint8 QLocaleData::m_weekend_start
    return self.uglySide.call('ritual_get_11QLocaleData15m_weekend_start')

  @m_weekend_end.GET
  def _getM_weekend_end(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_weekend_end'.
    """
    #  reads the data member quint8 QLocaleData::m_weekend_end
    return self.uglySide.call('ritual_get_11QLocaleData13m_weekend_end')

  @m_grouping_first.GET
  def _getM_grouping_first(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_grouping_first'.
    """
    #  reads the data member quint8 QLocaleData::m_grouping_first
    return self.uglySide.call('ritual_get_11QLocaleData16m_grouping_first')

  @m_grouping_higher.GET
  def _getM_grouping_higher(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_grouping_higher'.
    """
    #  reads the data member quint8 QLocaleData::m_grouping_higher
    return self.uglySide.call('ritual_get_11QLocaleData17m_grouping_higher')

  @m_grouping_least.GET
  def _getM_grouping_least(self) -> int:
    """
    Reads Qt's data member 'quint8 QLocaleData::m_grouping_least'.
    """
    #  reads the data member quint8 QLocaleData::m_grouping_least
    return self.uglySide.call('ritual_get_11QLocaleData16m_grouping_least')

  @overload(str, NumberMode)
  @overload(str, NumberMode, int)
  @overload(str, NumberMode, int, QLocale.NumberOptions)
  def validateChars(
      self,
      str: str,
      numMode: NumberMode,
      decDigits: int = -1,
      number_options: QLocale.NumberOptions = (
          QLocale.NumberOptions.DefaultNumberOptions),
  ) -> ParsingResult:
    """
    Calls Qt's 'ParsingResult QLocaleData::validateChars(QStringView str,
    NumberMode numMode, int decDigits, QLocale::NumberOptions number_options)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#validateChars

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    numMode : NumberMode
      Passed on as its number.

    decDigits : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    number_options : QLocale.NumberOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QLocale.NumberOptions.DefaultNumberOptions.

    Returns
    -------

    ParsingResult
      A new cute QLocaleData::ParsingResult around the copy Qt gave back.
      Python owns it.
    """
    #  ParsingResult QLocaleData::validateChars(QStringView str, NumberMode
    #      numMode, int decDigits, QLocale::NumberOptions number_options)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData13validateCharsE11QStringViewNS_10NumberMod'
        'eEi6QFlagsIN7QLocale12NumberOptionEE',
        str, numMode.value, decDigits, number_options.value,
    )
    return QLocaleData.ParsingResult._cuteOwning(address)

  def id(self) -> QLocaleId:
    """
    Calls Qt's 'QLocaleId QLocaleData::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#id

    Returns
    -------

    QLocaleId
      A new cute QLocaleId around the copy Qt gave back. Python owns it.
    """
    #  QLocaleId QLocaleData::id() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData2idEv')
    from . import QLocaleId
    return QLocaleId._cuteOwning(address)

  def groupSizes(self) -> GroupSizes:
    """
    Calls Qt's 'GroupSizes QLocaleData::groupSizes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#groupSizes

    Returns
    -------

    GroupSizes
      A new cute QLocaleData::GroupSizes around the copy Qt gave back. Python
      owns it.
    """
    #  GroupSizes QLocaleData::groupSizes() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData10groupSizesEv')
    return QLocaleData.GroupSizes._cuteOwning(address)

  def startListPattern(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::startListPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#startListPattern

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::startListPattern() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData16startListPatternEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def midListPattern(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::midListPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#midListPattern

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::midListPattern() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14midListPatternEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def endListPattern(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::endListPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#endListPattern

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::endListPattern() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14endListPatternEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def pairListPattern(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::pairListPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#pairListPattern

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::pairListPattern() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData15pairListPatternEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def listDelimit(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::listDelimit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#listDelimit

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::listDelimit() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData11listDelimitEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def decimalSeparator(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::decimalSeparator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#decimalSeparator

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::decimalSeparator() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData16decimalSeparatorEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def groupDelim(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::groupDelim() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#groupDelim

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::groupDelim() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData10groupDelimEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def percent(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::percent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#percent

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::percent() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData7percentEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def zero(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::zero() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#zero

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::zero() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData4zeroEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def minus(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::minus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#minus

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::minus() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData5minusEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def plus(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::plus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#plus

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::plus() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData4plusEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def exponential(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::exponential() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#exponential

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::exponential() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData11exponentialEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def quoteStart(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::quoteStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#quoteStart

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::quoteStart() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData10quoteStartEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def quoteEnd(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::quoteEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#quoteEnd

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::quoteEnd() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData8quoteEndEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def quoteStartAlternate(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::quoteStartAlternate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#quoteStartAlternate

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::quoteStartAlternate() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData19quoteStartAlternateEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def quoteEndAlternate(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::quoteEndAlternate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#quoteEndAlternate

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::quoteEndAlternate() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData17quoteEndAlternateEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def longDateFormat(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::longDateFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#longDateFormat

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::longDateFormat() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14longDateFormatEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def shortDateFormat(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::shortDateFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#shortDateFormat

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::shortDateFormat() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData15shortDateFormatEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def longTimeFormat(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::longTimeFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#longTimeFormat

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::longTimeFormat() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14longTimeFormatEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def shortTimeFormat(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::shortTimeFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#shortTimeFormat

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::shortTimeFormat() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData15shortTimeFormatEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def longDayNamesStandalone(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::longDayNamesStandalone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#longDayNamesStandalone

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::longDayNamesStandalone() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData22longDayNamesStandaloneEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def longDayNames(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::longDayNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#longDayNames

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::longDayNames() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData12longDayNamesEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def shortDayNamesStandalone(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::shortDayNamesStandalone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#shortDayNamesStandalone

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::shortDayNamesStandalone() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData23shortDayNamesStandaloneEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def shortDayNames(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::shortDayNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#shortDayNames

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::shortDayNames() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData13shortDayNamesEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def narrowDayNamesStandalone(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::narrowDayNamesStandalone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#narrowDayNamesStandalone

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::narrowDayNamesStandalone() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData24narrowDayNamesStandaloneEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def narrowDayNames(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::narrowDayNames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#narrowDayNames

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::narrowDayNames() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14narrowDayNamesEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def anteMeridiem(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::anteMeridiem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#anteMeridiem

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::anteMeridiem() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData12anteMeridiemEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def postMeridiem(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::postMeridiem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#postMeridiem

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::postMeridiem() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData12postMeridiemEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def byteCount(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::byteCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#byteCount

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::byteCount() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData9byteCountEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def byteAmountSI(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::byteAmountSI() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#byteAmountSI

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::byteAmountSI() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData12byteAmountSIEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def byteAmountIEC(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::byteAmountIEC() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#byteAmountIEC

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::byteAmountIEC() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData13byteAmountIECEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def currencySymbol(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::currencySymbol() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#currencySymbol

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::currencySymbol() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14currencySymbolEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def currencyDisplayName(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::currencyDisplayName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#currencyDisplayName

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::currencyDisplayName() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData19currencyDisplayNameEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def currencyFormat(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::currencyFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#currencyFormat

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::currencyFormat() const
    address = self.uglySide.call('ritual_ZNK11QLocaleData14currencyFormatEv')
    return QLocaleData.DataRange._cuteOwning(address)

  def currencyFormatNegative(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::currencyFormatNegative() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlocaledata.html#currencyFormatNegative

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::currencyFormatNegative() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData22currencyFormatNegativeEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def endonymLanguage(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::endonymLanguage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#endonymLanguage

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::endonymLanguage() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData15endonymLanguageEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  def endonymTerritory(self) -> DataRange:
    """
    Calls Qt's 'DataRange QLocaleData::endonymTerritory() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#endonymTerritory

    Returns
    -------

    DataRange
      A new cute QLocaleData::DataRange around the copy Qt gave back. Python
      owns it.
    """
    #  DataRange QLocaleData::endonymTerritory() const
    address = self.uglySide.call(
        'ritual_ZNK11QLocaleData16endonymTerritoryEv',
    )
    return QLocaleData.DataRange._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_language_id.SET
  def _setM_language_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_language_id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_language_id', value, int)
    #  writes the data member quint16 QLocaleData::m_language_id
    self.uglySide.call('ritual_set_11QLocaleData13m_language_id', value)

  @m_script_id.SET
  def _setM_script_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_script_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_script_id', value, int)
    #  writes the data member quint16 QLocaleData::m_script_id
    self.uglySide.call('ritual_set_11QLocaleData11m_script_id', value)

  @m_territory_id.SET
  def _setM_territory_id(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_territory_id'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_territory_id', value, int)
    #  writes the data member quint16 QLocaleData::m_territory_id
    self.uglySide.call('ritual_set_11QLocaleData14m_territory_id', value)

  @m_startListPattern_idx.SET
  def _setM_startListPattern_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_startListPattern_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startListPattern_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_startListPattern_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_startListPattern_idx', value,
    )

  @m_midListPattern_idx.SET
  def _setM_midListPattern_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_midListPattern_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_midListPattern_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_midListPattern_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_midListPattern_idx', value,
    )

  @m_endListPattern_idx.SET
  def _setM_endListPattern_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_endListPattern_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endListPattern_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_endListPattern_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_endListPattern_idx', value,
    )

  @m_pairListPattern_idx.SET
  def _setM_pairListPattern_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_pairListPattern_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pairListPattern_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_pairListPattern_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_pairListPattern_idx', value,
    )

  @m_listDelimit_idx.SET
  def _setM_listDelimit_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_listDelimit_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_listDelimit_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_listDelimit_idx
    self.uglySide.call('ritual_set_11QLocaleData17m_listDelimit_idx', value)

  @m_decimalSeparator_idx.SET
  def _setM_decimalSeparator_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_decimalSeparator_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_decimalSeparator_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_decimalSeparator_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_decimalSeparator_idx', value,
    )

  @m_groupDelim_idx.SET
  def _setM_groupDelim_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_groupDelim_idx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_groupDelim_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_groupDelim_idx
    self.uglySide.call('ritual_set_11QLocaleData16m_groupDelim_idx', value)

  @m_percent_idx.SET
  def _setM_percent_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_percent_idx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_percent_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_percent_idx
    self.uglySide.call('ritual_set_11QLocaleData13m_percent_idx', value)

  @m_zero_idx.SET
  def _setM_zero_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_zero_idx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_zero_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_zero_idx
    self.uglySide.call('ritual_set_11QLocaleData10m_zero_idx', value)

  @m_minus_idx.SET
  def _setM_minus_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_minus_idx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minus_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_minus_idx
    self.uglySide.call('ritual_set_11QLocaleData11m_minus_idx', value)

  @m_plus_idx.SET
  def _setM_plus_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_plus_idx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_plus_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_plus_idx
    self.uglySide.call('ritual_set_11QLocaleData10m_plus_idx', value)

  @m_exponential_idx.SET
  def _setM_exponential_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_exponential_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_exponential_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_exponential_idx
    self.uglySide.call('ritual_set_11QLocaleData17m_exponential_idx', value)

  @m_quoteStart_idx.SET
  def _setM_quoteStart_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_quoteStart_idx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteStart_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_quoteStart_idx
    self.uglySide.call('ritual_set_11QLocaleData16m_quoteStart_idx', value)

  @m_quoteEnd_idx.SET
  def _setM_quoteEnd_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_quoteEnd_idx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteEnd_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_quoteEnd_idx
    self.uglySide.call('ritual_set_11QLocaleData14m_quoteEnd_idx', value)

  @m_quoteStartAlternate_idx.SET
  def _setM_quoteStartAlternate_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_quoteStartAlternate_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteStartAlternate_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_quoteStartAlternate_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData25m_quoteStartAlternate_idx', value,
    )

  @m_quoteEndAlternate_idx.SET
  def _setM_quoteEndAlternate_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_quoteEndAlternate_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteEndAlternate_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_quoteEndAlternate_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData23m_quoteEndAlternate_idx', value,
    )

  @m_longDateFormat_idx.SET
  def _setM_longDateFormat_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_longDateFormat_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longDateFormat_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_longDateFormat_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_longDateFormat_idx', value,
    )

  @m_shortDateFormat_idx.SET
  def _setM_shortDateFormat_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_shortDateFormat_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortDateFormat_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_shortDateFormat_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_shortDateFormat_idx', value,
    )

  @m_longTimeFormat_idx.SET
  def _setM_longTimeFormat_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_longTimeFormat_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longTimeFormat_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_longTimeFormat_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_longTimeFormat_idx', value,
    )

  @m_shortTimeFormat_idx.SET
  def _setM_shortTimeFormat_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_shortTimeFormat_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortTimeFormat_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_shortTimeFormat_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_shortTimeFormat_idx', value,
    )

  @m_longDayNamesStandalone_idx.SET
  def _setM_longDayNamesStandalone_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QLocaleData::m_longDayNamesStandalone_idx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longDayNamesStandalone_idx', value, int)
    #  writes the data member quint16
    #      QLocaleData::m_longDayNamesStandalone_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData28m_longDayNamesStandalone_idx', value,
    )

  @m_longDayNames_idx.SET
  def _setM_longDayNames_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_longDayNames_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longDayNames_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_longDayNames_idx
    self.uglySide.call('ritual_set_11QLocaleData18m_longDayNames_idx', value)

  @m_shortDayNamesStandalone_idx.SET
  def _setM_shortDayNamesStandalone_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QLocaleData::m_shortDayNamesStandalone_idx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortDayNamesStandalone_idx', value, int)
    #  writes the data member quint16
    #      QLocaleData::m_shortDayNamesStandalone_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData29m_shortDayNamesStandalone_idx', value,
    )

  @m_shortDayNames_idx.SET
  def _setM_shortDayNames_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_shortDayNames_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortDayNames_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_shortDayNames_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_shortDayNames_idx', value,
    )

  @m_narrowDayNamesStandalone_idx.SET
  def _setM_narrowDayNamesStandalone_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QLocaleData::m_narrowDayNamesStandalone_idx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowDayNamesStandalone_idx', value, int)
    #  writes the data member quint16
    #      QLocaleData::m_narrowDayNamesStandalone_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData30m_narrowDayNamesStandalone_idx', value,
    )

  @m_narrowDayNames_idx.SET
  def _setM_narrowDayNames_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_narrowDayNames_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowDayNames_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_narrowDayNames_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_narrowDayNames_idx', value,
    )

  @m_anteMeridiem_idx.SET
  def _setM_anteMeridiem_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_anteMeridiem_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_anteMeridiem_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_anteMeridiem_idx
    self.uglySide.call('ritual_set_11QLocaleData18m_anteMeridiem_idx', value)

  @m_postMeridiem_idx.SET
  def _setM_postMeridiem_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_postMeridiem_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_postMeridiem_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_postMeridiem_idx
    self.uglySide.call('ritual_set_11QLocaleData18m_postMeridiem_idx', value)

  @m_byteCount_idx.SET
  def _setM_byteCount_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_byteCount_idx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteCount_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_byteCount_idx
    self.uglySide.call('ritual_set_11QLocaleData15m_byteCount_idx', value)

  @m_byteAmountSI_idx.SET
  def _setM_byteAmountSI_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_byteAmountSI_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteAmountSI_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_byteAmountSI_idx
    self.uglySide.call('ritual_set_11QLocaleData18m_byteAmountSI_idx', value)

  @m_byteAmountIEC_idx.SET
  def _setM_byteAmountIEC_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_byteAmountIEC_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteAmountIEC_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_byteAmountIEC_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_byteAmountIEC_idx', value,
    )

  @m_currencySymbol_idx.SET
  def _setM_currencySymbol_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_currencySymbol_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencySymbol_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_currencySymbol_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_currencySymbol_idx', value,
    )

  @m_currencyDisplayName_idx.SET
  def _setM_currencyDisplayName_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_currencyDisplayName_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencyDisplayName_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_currencyDisplayName_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData25m_currencyDisplayName_idx', value,
    )

  @m_currencyFormat_idx.SET
  def _setM_currencyFormat_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_currencyFormat_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencyFormat_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_currencyFormat_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_currencyFormat_idx', value,
    )

  @m_currencyFormatNegative_idx.SET
  def _setM_currencyFormatNegative_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QLocaleData::m_currencyFormatNegative_idx'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencyFormatNegative_idx', value, int)
    #  writes the data member quint16
    #      QLocaleData::m_currencyFormatNegative_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData28m_currencyFormatNegative_idx', value,
    )

  @m_endonymLanguage_idx.SET
  def _setM_endonymLanguage_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_endonymLanguage_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endonymLanguage_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_endonymLanguage_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_endonymLanguage_idx', value,
    )

  @m_endonymTerritory_idx.SET
  def _setM_endonymTerritory_idx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QLocaleData::m_endonymTerritory_idx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endonymTerritory_idx', value, int)
    #  writes the data member quint16 QLocaleData::m_endonymTerritory_idx
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_endonymTerritory_idx', value,
    )

  @m_startListPattern_size.SET
  def _setM_startListPattern_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_startListPattern_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_startListPattern_size', value, int)
    #  writes the data member quint8 QLocaleData::m_startListPattern_size
    self.uglySide.call(
        'ritual_set_11QLocaleData23m_startListPattern_size', value,
    )

  @m_midListPattern_size.SET
  def _setM_midListPattern_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_midListPattern_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_midListPattern_size', value, int)
    #  writes the data member quint8 QLocaleData::m_midListPattern_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_midListPattern_size', value,
    )

  @m_endListPattern_size.SET
  def _setM_endListPattern_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_endListPattern_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endListPattern_size', value, int)
    #  writes the data member quint8 QLocaleData::m_endListPattern_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_endListPattern_size', value,
    )

  @m_pairListPattern_size.SET
  def _setM_pairListPattern_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_pairListPattern_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pairListPattern_size', value, int)
    #  writes the data member quint8 QLocaleData::m_pairListPattern_size
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_pairListPattern_size', value,
    )

  @m_listDelimit_size.SET
  def _setM_listDelimit_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_listDelimit_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_listDelimit_size', value, int)
    #  writes the data member quint8 QLocaleData::m_listDelimit_size
    self.uglySide.call('ritual_set_11QLocaleData18m_listDelimit_size', value)

  @m_decimalSeparator_size.SET
  def _setM_decimalSeparator_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_decimalSeparator_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_decimalSeparator_size', value, int)
    #  writes the data member quint8 QLocaleData::m_decimalSeparator_size
    self.uglySide.call(
        'ritual_set_11QLocaleData23m_decimalSeparator_size', value,
    )

  @m_groupDelim_size.SET
  def _setM_groupDelim_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_groupDelim_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_groupDelim_size', value, int)
    #  writes the data member quint8 QLocaleData::m_groupDelim_size
    self.uglySide.call('ritual_set_11QLocaleData17m_groupDelim_size', value)

  @m_percent_size.SET
  def _setM_percent_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_percent_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_percent_size', value, int)
    #  writes the data member quint8 QLocaleData::m_percent_size
    self.uglySide.call('ritual_set_11QLocaleData14m_percent_size', value)

  @m_zero_size.SET
  def _setM_zero_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_zero_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_zero_size', value, int)
    #  writes the data member quint8 QLocaleData::m_zero_size
    self.uglySide.call('ritual_set_11QLocaleData11m_zero_size', value)

  @m_minus_size.SET
  def _setM_minus_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_minus_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minus_size', value, int)
    #  writes the data member quint8 QLocaleData::m_minus_size
    self.uglySide.call('ritual_set_11QLocaleData12m_minus_size', value)

  @m_plus_size.SET
  def _setM_plus_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_plus_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_plus_size', value, int)
    #  writes the data member quint8 QLocaleData::m_plus_size
    self.uglySide.call('ritual_set_11QLocaleData11m_plus_size', value)

  @m_exponential_size.SET
  def _setM_exponential_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_exponential_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_exponential_size', value, int)
    #  writes the data member quint8 QLocaleData::m_exponential_size
    self.uglySide.call('ritual_set_11QLocaleData18m_exponential_size', value)

  @m_quoteStart_size.SET
  def _setM_quoteStart_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_quoteStart_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteStart_size', value, int)
    #  writes the data member quint8 QLocaleData::m_quoteStart_size
    self.uglySide.call('ritual_set_11QLocaleData17m_quoteStart_size', value)

  @m_quoteEnd_size.SET
  def _setM_quoteEnd_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_quoteEnd_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteEnd_size', value, int)
    #  writes the data member quint8 QLocaleData::m_quoteEnd_size
    self.uglySide.call('ritual_set_11QLocaleData15m_quoteEnd_size', value)

  @m_quoteStartAlternate_size.SET
  def _setM_quoteStartAlternate_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_quoteStartAlternate_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteStartAlternate_size', value, int)
    #  writes the data member quint8 QLocaleData::m_quoteStartAlternate_size
    self.uglySide.call(
        'ritual_set_11QLocaleData26m_quoteStartAlternate_size', value,
    )

  @m_quoteEndAlternate_size.SET
  def _setM_quoteEndAlternate_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_quoteEndAlternate_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_quoteEndAlternate_size', value, int)
    #  writes the data member quint8 QLocaleData::m_quoteEndAlternate_size
    self.uglySide.call(
        'ritual_set_11QLocaleData24m_quoteEndAlternate_size', value,
    )

  @m_longDateFormat_size.SET
  def _setM_longDateFormat_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_longDateFormat_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longDateFormat_size', value, int)
    #  writes the data member quint8 QLocaleData::m_longDateFormat_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_longDateFormat_size', value,
    )

  @m_shortDateFormat_size.SET
  def _setM_shortDateFormat_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_shortDateFormat_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortDateFormat_size', value, int)
    #  writes the data member quint8 QLocaleData::m_shortDateFormat_size
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_shortDateFormat_size', value,
    )

  @m_longTimeFormat_size.SET
  def _setM_longTimeFormat_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_longTimeFormat_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longTimeFormat_size', value, int)
    #  writes the data member quint8 QLocaleData::m_longTimeFormat_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_longTimeFormat_size', value,
    )

  @m_shortTimeFormat_size.SET
  def _setM_shortTimeFormat_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_shortTimeFormat_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortTimeFormat_size', value, int)
    #  writes the data member quint8 QLocaleData::m_shortTimeFormat_size
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_shortTimeFormat_size', value,
    )

  @m_longDayNamesStandalone_size.SET
  def _setM_longDayNamesStandalone_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QLocaleData::m_longDayNamesStandalone_size'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longDayNamesStandalone_size', value, int)
    #  writes the data member quint8
    #      QLocaleData::m_longDayNamesStandalone_size
    self.uglySide.call(
        'ritual_set_11QLocaleData29m_longDayNamesStandalone_size', value,
    )

  @m_longDayNames_size.SET
  def _setM_longDayNames_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_longDayNames_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_longDayNames_size', value, int)
    #  writes the data member quint8 QLocaleData::m_longDayNames_size
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_longDayNames_size', value,
    )

  @m_shortDayNamesStandalone_size.SET
  def _setM_shortDayNamesStandalone_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QLocaleData::m_shortDayNamesStandalone_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortDayNamesStandalone_size', value, int)
    #  writes the data member quint8
    #      QLocaleData::m_shortDayNamesStandalone_size
    self.uglySide.call(
        'ritual_set_11QLocaleData30m_shortDayNamesStandalone_size', value,
    )

  @m_shortDayNames_size.SET
  def _setM_shortDayNames_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_shortDayNames_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortDayNames_size', value, int)
    #  writes the data member quint8 QLocaleData::m_shortDayNames_size
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_shortDayNames_size', value,
    )

  @m_narrowDayNamesStandalone_size.SET
  def _setM_narrowDayNamesStandalone_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QLocaleData::m_narrowDayNamesStandalone_size'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowDayNamesStandalone_size', value, int)
    #  writes the data member quint8
    #      QLocaleData::m_narrowDayNamesStandalone_size
    self.uglySide.call(
        'ritual_set_11QLocaleData31m_narrowDayNamesStandalone_size', value,
    )

  @m_narrowDayNames_size.SET
  def _setM_narrowDayNames_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_narrowDayNames_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_narrowDayNames_size', value, int)
    #  writes the data member quint8 QLocaleData::m_narrowDayNames_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_narrowDayNames_size', value,
    )

  @m_anteMeridiem_size.SET
  def _setM_anteMeridiem_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_anteMeridiem_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_anteMeridiem_size', value, int)
    #  writes the data member quint8 QLocaleData::m_anteMeridiem_size
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_anteMeridiem_size', value,
    )

  @m_postMeridiem_size.SET
  def _setM_postMeridiem_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_postMeridiem_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_postMeridiem_size', value, int)
    #  writes the data member quint8 QLocaleData::m_postMeridiem_size
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_postMeridiem_size', value,
    )

  @m_byteCount_size.SET
  def _setM_byteCount_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_byteCount_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteCount_size', value, int)
    #  writes the data member quint8 QLocaleData::m_byteCount_size
    self.uglySide.call('ritual_set_11QLocaleData16m_byteCount_size', value)

  @m_byteAmountSI_size.SET
  def _setM_byteAmountSI_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_byteAmountSI_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteAmountSI_size', value, int)
    #  writes the data member quint8 QLocaleData::m_byteAmountSI_size
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_byteAmountSI_size', value,
    )

  @m_byteAmountIEC_size.SET
  def _setM_byteAmountIEC_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_byteAmountIEC_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteAmountIEC_size', value, int)
    #  writes the data member quint8 QLocaleData::m_byteAmountIEC_size
    self.uglySide.call(
        'ritual_set_11QLocaleData20m_byteAmountIEC_size', value,
    )

  @m_currencySymbol_size.SET
  def _setM_currencySymbol_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_currencySymbol_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencySymbol_size', value, int)
    #  writes the data member quint8 QLocaleData::m_currencySymbol_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_currencySymbol_size', value,
    )

  @m_currencyDisplayName_size.SET
  def _setM_currencyDisplayName_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_currencyDisplayName_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencyDisplayName_size', value, int)
    #  writes the data member quint8 QLocaleData::m_currencyDisplayName_size
    self.uglySide.call(
        'ritual_set_11QLocaleData26m_currencyDisplayName_size', value,
    )

  @m_currencyFormat_size.SET
  def _setM_currencyFormat_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_currencyFormat_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencyFormat_size', value, int)
    #  writes the data member quint8 QLocaleData::m_currencyFormat_size
    self.uglySide.call(
        'ritual_set_11QLocaleData21m_currencyFormat_size', value,
    )

  @m_currencyFormatNegative_size.SET
  def _setM_currencyFormatNegative_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QLocaleData::m_currencyFormatNegative_size'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currencyFormatNegative_size', value, int)
    #  writes the data member quint8
    #      QLocaleData::m_currencyFormatNegative_size
    self.uglySide.call(
        'ritual_set_11QLocaleData29m_currencyFormatNegative_size', value,
    )

  @m_endonymLanguage_size.SET
  def _setM_endonymLanguage_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_endonymLanguage_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endonymLanguage_size', value, int)
    #  writes the data member quint8 QLocaleData::m_endonymLanguage_size
    self.uglySide.call(
        'ritual_set_11QLocaleData22m_endonymLanguage_size', value,
    )

  @m_endonymTerritory_size.SET
  def _setM_endonymTerritory_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_endonymTerritory_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_endonymTerritory_size', value, int)
    #  writes the data member quint8 QLocaleData::m_endonymTerritory_size
    self.uglySide.call(
        'ritual_set_11QLocaleData23m_endonymTerritory_size', value,
    )

  @m_currency_digits.SET
  def _setM_currency_digits(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_currency_digits'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currency_digits', value, int)
    #  writes the data member quint8 QLocaleData::m_currency_digits
    self.uglySide.call('ritual_set_11QLocaleData17m_currency_digits', value)

  @m_currency_rounding.SET
  def _setM_currency_rounding(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_currency_rounding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currency_rounding', value, int)
    #  writes the data member quint8 QLocaleData::m_currency_rounding
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_currency_rounding', value,
    )

  @m_first_day_of_week.SET
  def _setM_first_day_of_week(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_first_day_of_week'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_first_day_of_week', value, int)
    #  writes the data member quint8 QLocaleData::m_first_day_of_week
    self.uglySide.call(
        'ritual_set_11QLocaleData19m_first_day_of_week', value,
    )

  @m_weekend_start.SET
  def _setM_weekend_start(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_weekend_start'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weekend_start', value, int)
    #  writes the data member quint8 QLocaleData::m_weekend_start
    self.uglySide.call('ritual_set_11QLocaleData15m_weekend_start', value)

  @m_weekend_end.SET
  def _setM_weekend_end(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_weekend_end'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_weekend_end', value, int)
    #  writes the data member quint8 QLocaleData::m_weekend_end
    self.uglySide.call('ritual_set_11QLocaleData13m_weekend_end', value)

  @m_grouping_first.SET
  def _setM_grouping_first(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_grouping_first'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_grouping_first', value, int)
    #  writes the data member quint8 QLocaleData::m_grouping_first
    self.uglySide.call('ritual_set_11QLocaleData16m_grouping_first', value)

  @m_grouping_higher.SET
  def _setM_grouping_higher(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_grouping_higher'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_grouping_higher', value, int)
    #  writes the data member quint8 QLocaleData::m_grouping_higher
    self.uglySide.call('ritual_set_11QLocaleData17m_grouping_higher', value)

  @m_grouping_least.SET
  def _setM_grouping_least(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QLocaleData::m_grouping_least'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_grouping_least', value, int)
    #  writes the data member quint8 QLocaleData::m_grouping_least
    self.uglySide.call('ritual_set_11QLocaleData16m_grouping_least', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLocaleData:
    """
    Gives a new QLocaleData made by Qt's copy constructor: a C++ QLocaleData
    of its own, which Python owns, holding what this one holds.
    """
    return QLocaleData(self)

  def __deepcopy__(self, memo: dict) -> QLocaleData:
    """As '__copy__': C++ copies a QLocaleData whole."""
    return QLocaleData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLocaleData::QLocaleData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#QLocaleData
    """
    #  QLocaleData::QLocaleData()
    self._noteCreation(QLocaleData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QLocaleDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLocaleData) -> None:
    """
    Notes what was given, for Qt's 'QLocaleData::QLocaleData(const
    QLocaleData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlocaledata.html#QLocaleData

    Parameters
    ----------

    other : QLocaleData
      Passed on as a value: Qt reads the C++ QLocaleData, which stays
      Python's own.
    """
    #  QLocaleData::QLocaleData(const QLocaleData &other)
    self._noteCreation(QLocaleData, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QLocaleDataC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def allLocaleDataRows(*__, **_) -> Never:
    """
    Qt's 'bool QLocaleData::allLocaleDataRows(bool (*)(qsizetype, const
    QLocaleData &) check)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'locale_data'.
    """
    raise NotImplementedError(
        "'QLocaleData.allLocaleDataRows' has no cute function yet. Qt's "
        "'bool QLocaleData::allLocaleDataRows(bool (*)(qsizetype, const "
        "QLocaleData &) check)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'locale_data'.")

  @staticmethod
  def applyIntegerFormatting(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::applyIntegerFormatting(QString &&numStr, bool
    negative, int precision, int base, int width, unsigned int flags) const':
    leans on 'QLocaleData::negativeSign() const', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.applyIntegerFormatting' has no cute function yet. "
        "Qt's 'QString QLocaleData::applyIntegerFormatting(QString "
        "&&numStr, bool negative, int precision, int base, int width, "
        "unsigned int flags) const': leans on 'QLocaleData::negativeSign() "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def bytearrayToLongLong(*__, **_) -> Never:
    """
    Qt's 'QSimpleParsedNumber<qint64>
    QLocaleData::bytearrayToLongLong(QByteArrayView num, int base)': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QLocaleData.bytearrayToLongLong' has no cute function yet. Qt's "
        "'QSimpleParsedNumber<qint64> "
        "QLocaleData::bytearrayToLongLong(QByteArrayView num, int base)': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def bytearrayToUnsLongLong(*__, **_) -> Never:
    """
    Qt's 'QSimpleParsedNumber<quint64>
    QLocaleData::bytearrayToUnsLongLong(QByteArrayView num, int base)': leans
    on 'qstrntoull(char const*, long long, int)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.bytearrayToUnsLongLong' has no cute function yet. "
        "Qt's 'QSimpleParsedNumber<quint64> "
        "QLocaleData::bytearrayToUnsLongLong(QByteArrayView num, int "
        "base)': leans on 'qstrntoull(char const*, long long, int)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def c(*__, **_) -> Never:
    """
    Qt's 'const QLocaleData *QLocaleData::c()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'locale_index'.
    """
    raise NotImplementedError(
        "'QLocaleData.c' has no cute function yet. Qt's 'const QLocaleData "
        "*QLocaleData::c()': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'locale_index'.")

  @staticmethod
  def dataForLocaleIndex(*__, **_) -> Never:
    """
    Qt's 'const QLocaleData *QLocaleData::dataForLocaleIndex(qsizetype
    index)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'locale_data'.
    """
    raise NotImplementedError(
        "'QLocaleData.dataForLocaleIndex' has no cute function yet. Qt's "
        "'const QLocaleData *QLocaleData::dataForLocaleIndex(qsizetype "
        "index)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'locale_data'.")

  @staticmethod
  def decimalForm(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::decimalForm(QString &&digits, int decpt, int
    precision, PrecisionMode pm, bool mustMarkDecimal, bool groupDigits)
    const': leans on 'QLocaleData::decimalPoint() const', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLocaleData.decimalForm' has no cute function yet. Qt's 'QString "
        "QLocaleData::decimalForm(QString &&digits, int decpt, int "
        "precision, PrecisionMode pm, bool mustMarkDecimal, bool "
        "groupDigits) const': leans on 'QLocaleData::decimalPoint() const', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def decimalPoint(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::decimalPoint() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'localeString'.
    """
    raise NotImplementedError(
        "'QLocaleData.decimalPoint' has no cute function yet. Qt's 'QString "
        "QLocaleData::decimalPoint() const': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'localeString'.")

  @staticmethod
  def digitSequence(*__, **_) -> Never:
    """
    Qt's 'DigitSequence QLocaleData::digitSequence(QStringView text,
    DigitSequence::Options flags, qsizetype from) const': leans on
    'QLocaleData::NumericData::NumericData(QLocaleData const*,
    QLocaleData::NumberMode)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.digitSequence' has no cute function yet. Qt's "
        "'DigitSequence QLocaleData::digitSequence(QStringView text, "
        "DigitSequence::Options flags, qsizetype from) const': leans on "
        "'QLocaleData::NumericData::NumericData(QLocaleData const*, "
        "QLocaleData::NumberMode)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def doubleToString(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::doubleToString(double d, int precision,
    DoubleForm form, int width, unsigned int flags) const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'isAsciiDigit'; did you mean
    'QtMiscUtils::isAsciiDigit'?.
    """
    raise NotImplementedError(
        "'QLocaleData.doubleToString' has no cute function yet. Qt's "
        "'QString QLocaleData::doubleToString(double d, int precision, "
        "DoubleForm form, int width, unsigned int flags) const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'isAsciiDigit'; did you mean 'QtMiscUtils::isAsciiDigit'?.")

  @staticmethod
  def exponentForm(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::exponentForm(QString &&digits, int decpt, int
    precision, PrecisionMode pm, bool mustMarkDecimal, int minExponentDigits)
    const': leans on 'QLocaleData::decimalPoint() const', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLocaleData.exponentForm' has no cute function yet. Qt's 'QString "
        "QLocaleData::exponentForm(QString &&digits, int decpt, int "
        "precision, PrecisionMode pm, bool mustMarkDecimal, int "
        "minExponentDigits) const': leans on 'QLocaleData::decimalPoint() "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def exponentSeparator(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::exponentSeparator() const': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'single_character_data'.
    """
    raise NotImplementedError(
        "'QLocaleData.exponentSeparator' has no cute function yet. Qt's "
        "'QString QLocaleData::exponentSeparator() const': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'single_character_data'.")

  @staticmethod
  def findLocaleIndex(*__, **_) -> Never:
    """
    Qt's 'qsizetype QLocaleData::findLocaleIndex(QLocaleId localeId)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'locale_index'.
    """
    raise NotImplementedError(
        "'QLocaleData.findLocaleIndex' has no cute function yet. Qt's "
        "'qsizetype QLocaleData::findLocaleIndex(QLocaleId localeId)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'locale_index'.")

  @staticmethod
  def groupSeparator(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::groupSeparator() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'localeString'.
    """
    raise NotImplementedError(
        "'QLocaleData.groupSeparator' has no cute function yet. Qt's "
        "'QString QLocaleData::groupSeparator() const': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'localeString'.")

  @staticmethod
  def listSeparator(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::listSeparator() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'single_character_data'.
    """
    raise NotImplementedError(
        "'QLocaleData.listSeparator' has no cute function yet. Qt's "
        "'QString QLocaleData::listSeparator() const': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'single_character_data'.")

  @staticmethod
  def longLongToString(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::longLongToString(qint64 l, int precision, int
    base, int width, unsigned int flags) const': leans on
    'QLocaleData::negativeSign() const', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.longLongToString' has no cute function yet. Qt's "
        "'QString QLocaleData::longLongToString(qint64 l, int precision, "
        "int base, int width, unsigned int flags) const': leans on "
        "'QLocaleData::negativeSign() const', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def negativeSign(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::negativeSign() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'localeString'.
    """
    raise NotImplementedError(
        "'QLocaleData.negativeSign' has no cute function yet. Qt's 'QString "
        "QLocaleData::negativeSign() const': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'localeString'.")

  @staticmethod
  def numberToCLocale(*__, **_) -> Never:
    """
    Qt's 'bool QLocaleData::numberToCLocale(QStringView s,
    QLocale::NumberOptions number_options, NumberMode mode, CharBuff *result)
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'isAsciiDigit'; did you mean 'QtMiscUtils::isAsciiDigit'?.
    """
    raise NotImplementedError(
        "'QLocaleData.numberToCLocale' has no cute function yet. Qt's 'bool "
        "QLocaleData::numberToCLocale(QStringView s, QLocale::NumberOptions "
        "number_options, NumberMode mode, CharBuff *result) const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'isAsciiDigit'; did you mean 'QtMiscUtils::isAsciiDigit'?.")

  @staticmethod
  def percentSign(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::percentSign() const': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'single_character_data'.
    """
    raise NotImplementedError(
        "'QLocaleData.percentSign' has no cute function yet. Qt's 'QString "
        "QLocaleData::percentSign() const': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'single_character_data'.")

  @staticmethod
  def positiveSign(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::positiveSign() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'localeString'.
    """
    raise NotImplementedError(
        "'QLocaleData.positiveSign' has no cute function yet. Qt's 'QString "
        "QLocaleData::positiveSign() const': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'localeString'.")

  @staticmethod
  def signPrefix(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::signPrefix(bool negative, unsigned int flags)
    const': leans on 'QLocaleData::negativeSign() const', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLocaleData.signPrefix' has no cute function yet. Qt's 'QString "
        "QLocaleData::signPrefix(bool negative, unsigned int flags) const': "
        "leans on 'QLocaleData::negativeSign() const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def stringToDouble(*__, **_) -> Never:
    """
    Qt's 'double QLocaleData::stringToDouble(QStringView str, bool *ok,
    QLocale::NumberOptions options) const': leans on 'qt_asciiToDouble(char
    const*, long long, StrayCharacterMode)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.stringToDouble' has no cute function yet. Qt's "
        "'double QLocaleData::stringToDouble(QStringView str, bool *ok, "
        "QLocale::NumberOptions options) const': leans on "
        "'qt_asciiToDouble(char const*, long long, StrayCharacterMode)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def stringToLongLong(*__, **_) -> Never:
    """
    Qt's 'QSimpleParsedNumber<qint64>
    QLocaleData::stringToLongLong(QStringView str, int base,
    QLocale::NumberOptions options) const': leans on
    'QLocaleData::numberToCLocale(QStringView, QFlags<QLocale::NumberOption>,
    QLocaleData::NumberMode, QVarLengthArray<char, 256ll>*) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.stringToLongLong' has no cute function yet. Qt's "
        "'QSimpleParsedNumber<qint64> "
        "QLocaleData::stringToLongLong(QStringView str, int base, "
        "QLocale::NumberOptions options) const': leans on "
        "'QLocaleData::numberToCLocale(QStringView, "
        "QFlags<QLocale::NumberOption>, QLocaleData::NumberMode, "
        "QVarLengthArray<char, 256ll>*) const', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def stringToUnsLongLong(*__, **_) -> Never:
    """
    Qt's 'QSimpleParsedNumber<quint64>
    QLocaleData::stringToUnsLongLong(QStringView str, int base,
    QLocale::NumberOptions options) const': leans on 'qstrntoull(char const*,
    long long, int)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.stringToUnsLongLong' has no cute function yet. Qt's "
        "'QSimpleParsedNumber<quint64> "
        "QLocaleData::stringToUnsLongLong(QStringView str, int base, "
        "QLocale::NumberOptions options) const': leans on 'qstrntoull(char "
        "const*, long long, int)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def unsLongLongToString(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::unsLongLongToString(quint64 l, int precision,
    int base, int width, unsigned int flags) const': leans on
    'QLocaleData::negativeSign() const', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLocaleData.unsLongLongToString' has no cute function yet. Qt's "
        "'QString QLocaleData::unsLongLongToString(quint64 l, int "
        "precision, int base, int width, unsigned int flags) const': leans "
        "on 'QLocaleData::negativeSign() const', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def zeroDigit(*__, **_) -> Never:
    """
    Qt's 'QString QLocaleData::zeroDigit() const': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'localeString'.
    """
    raise NotImplementedError(
        "'QLocaleData.zeroDigit' has no cute function yet. Qt's 'QString "
        "QLocaleData::zeroDigit() const': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'localeString'.")

  @staticmethod
  def zeroUcs(*__, **_) -> Never:
    """
    Qt's 'char32_t QLocaleData::zeroUcs() const': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'systemLocaleData'.
    """
    raise NotImplementedError(
        "'QLocaleData.zeroUcs' has no cute function yet. Qt's 'char32_t "
        "QLocaleData::zeroUcs() const': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'systemLocaleData'.")
