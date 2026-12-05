"""
QDateTimeParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qdatetimeparser_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDateTimeParser to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QMetaType, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QCalendar, QDate, QDateTime, QLocale, QString, QTime
  from . import QTimeZone
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCalendar = WAIT['QCalendar']
  QDate = WAIT['QDate']
  QDateTime = WAIT['QDateTime']
  QLocale = WAIT['QLocale']
  QString = WAIT['QString']
  QTime = WAIT['QTime']
  QTimeZone = WAIT['QTimeZone']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDateTimeParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDateTimeParser: a plain Python object standing in
  front of one C++ QDateTimeParser.

  C++ hands a QDateTimeParser around as a copy, so every C++ QDateTimeParser
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDateTimeParser that has a ritual and that Python
  can call so far, 34 names in all: 'parse', 'fromString', 'parseFormat',
  'fieldInfo', 'setDefaultLocale', 'displayText', 'setCalendar',
  'sectionMaxSize', 'sectionText', 'scanString', 'parseSection', 'findMonth',
  'findDay', 'findUtcOffset', 'findTimeZoneName', 'findTimeZone', 'findAmPm',
  'potentialValue', 'getAmPmText', 'baseDate', 'sectionSize', 'sectionPos',
  'sectionNode', 'sectionType', 'getDigit', 'setDigit', 'absoluteMax',
  'absoluteMin', 'skipToNextSection', 'stateName', 'getMinimum',
  'getMaximum', 'cursorPosition', 'locale'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDateTimeParser that Python
  can read are attributes, 13 in all: 'currentSectionIndex',
  'defaultCenturyStart', 'display', 'cachedDay', 'm_text', 'sectionNodes',
  'separators', 'displayFormat', 'defaultLocale', 'parserType', 'fixday',
  'context', 'calendar'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDateTimeParser::~QDateTimeParser()': the destructor: Python
    removes its C++ QDateTimeParser by it, and has no other use for it.
  - Qt's 'bool QDateTimeParser::potentialValue(const QString &str, int min,
    int max, int index, const QDateTime &currentValue, int insert) const':
    takes in Python what 'bool QDateTimeParser::potentialValue(QStringView
    str, int min, int max, int index, const QDateTime &currentValue, int
    insert) const' takes.
  - Qt's 'bool QDateTimeParser::skipToNextSection(int section, const
    QDateTime &current, const QString &sectionText) const': takes in Python
    what 'bool QDateTimeParser::skipToNextSection(int section, const
    QDateTime &current, QStringView sectionText) const' takes.

  What to expect
  --------------

  - The C++ QDateTimeParser is created at the first use, not by
    'QDateTimeParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDateTimeParser back gives a copy the ritual made for
    Python, in a new cute QDateTimeParser.
  """

  #  The enums Qt writes inside QDateTimeParser, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AmPm(CuteNum):
    """
    The enum 'QDateTimeParser::AmPm' of Qt, with the 2 names Qt gives in it.
    """

    AmText = Kee[int](0)
    PmText = Kee[int](1)

  class AmPmFinder(CuteNum):
    """
    The enum 'QDateTimeParser::AmPmFinder' of Qt, with the 6 names Qt gives
    in it.
    """

    Neither = Kee[int](-1)
    AM = Kee[int](0)
    PM = Kee[int](1)
    PossibleAM = Kee[int](2)
    PossiblePM = Kee[int](3)
    PossibleBoth = Kee[int](4)

  class Case(CuteNum):
    """
    The enum 'QDateTimeParser::Case' of Qt, with the 3 names Qt gives in it.
    """

    NativeCase = Kee[int](0)
    LowerCase = Kee[int](1)
    UpperCase = Kee[int](2)

  class Context(CuteNum):
    """
    The enum 'QDateTimeParser::Context' of Qt, with the 2 names Qt gives in
    it.
    """

    FromString = Kee[int](0)
    DateTimeEdit = Kee[int](1)

  class FieldInfoFlag(CuteFlags):
    """
    The flags enum 'QDateTimeParser::FieldInfoFlag' of Qt, with the 4 names
    Qt gives in it. Qt names the type of its combinations
    'QDateTimeParser::FieldInfo'.
    """

    Numeric = 0x1
    FixedWidth = 0x2
    AllowPartial = 0x4
    Fraction = 0x8

  FieldInfo = FieldInfoFlag

  class Section(CuteFlags):
    """
    The flags enum 'QDateTimeParser::Section' of Qt, with the 24 names Qt
    gives in it. Qt names the type of its combinations
    'QDateTimeParser::Sections'.
    """

    NoSection = 0x0
    AmPmSection = 0x1
    MSecSection = 0x2
    SecondSection = 0x4
    MinuteSection = 0x8
    Hour12Section = 0x10
    Hour24Section = 0x20
    TimeZoneSection = 0x40
    HourSectionMask = 0x30
    TimeSectionMask = 0x7f
    DaySection = 0x100
    MonthSection = 0x200
    YearSection = 0x400
    YearSection2Digits = 0x800
    YearSectionMask = 0xc00
    DayOfWeekSectionShort = 0x1000
    DayOfWeekSectionLong = 0x2000
    DayOfWeekSectionMask = 0x3000
    DaySectionMask = 0x3100
    DateSectionMask = 0x3f00
    Internal = 0x10000
    FirstSection = 0x30000
    LastSection = 0x50000
    CalendarPopupSection = 0x90000

  Sections = Section

  class State(CuteNum):
    """
    The enum 'QDateTimeParser::State' of Qt, with the 3 names Qt gives in it.
    """

    Invalid = Kee[int](0)
    Intermediate = Kee[int](1)
    Acceptable = Kee[int](2)

  #  The classes Qt writes inside QDateTimeParser, each a class in here as in
  #  C++.

  class ParsedSection(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDateTimeParser::ParsedSection: a plain Python
    object standing in front of one C++ QDateTimeParser::ParsedSection.

    C++ hands a QDateTimeParser::ParsedSection around as a copy, so every C++
    QDateTimeParser::ParsedSection behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QDateTimeParser::ParsedSection yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QDateTimeParser::ParsedSection that Python can read are attributes, 3 in
    all: 'value', 'used', 'zeroes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDateTimeParser::ParsedSection::ParsedSection(State ok, int val,
      int read, int zs)': names the enum 'QDateTimeParser::State', whose
      class cannot be named here.
    - Qt's 'QDateTimeParser::ParsedSection::~ParsedSection()': the
      destructor: Python removes its C++ QDateTimeParser::ParsedSection by
      it, and has no other use for it.
    - Qt's 'reads the data member State
      QDateTimeParser::ParsedSection::state': gives the enum
      'QDateTimeParser::State', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QDateTimeParser::ParsedSection is created at the first use, not
      by 'QDateTimeParser::ParsedSection(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDateTimeParser::ParsedSection back gives a copy
      the ritual made for Python, in a new cute
      QDateTimeParser::ParsedSection.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDateTimeParser::ParsedSection'

    #  Qt's '~QDateTimeParser::ParsedSection()'. Naming it makes this a value
    #  class: Python owns every C++ QDateTimeParser::ParsedSection behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QDateTimeParser13ParsedSectionD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDateTimeParser::ParsedSection, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    value = Field()
    used = Field()
    zeroes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::ParsedSection::value'.
      """
      #  reads the data member int QDateTimeParser::ParsedSection::value
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser13ParsedSection5value',
      )

    @used.GET
    def _getUsed(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::ParsedSection::used'.
      """
      #  reads the data member int QDateTimeParser::ParsedSection::used
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser13ParsedSection4used',
      )

    @zeroes.GET
    def _getZeroes(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::ParsedSection::zeroes'.
      """
      #  reads the data member int QDateTimeParser::ParsedSection::zeroes
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser13ParsedSection6zeroes',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimeParser::ParsedSection::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('value', value, int)
      #  writes the data member int QDateTimeParser::ParsedSection::value
      self.uglySide.call(
          'ritual_set_15QDateTimeParser13ParsedSection5value', value,
      )

    @used.SET
    def _setUsed(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimeParser::ParsedSection::used'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('used', value, int)
      #  writes the data member int QDateTimeParser::ParsedSection::used
      self.uglySide.call(
          'ritual_set_15QDateTimeParser13ParsedSection4used', value,
      )

    @zeroes.SET
    def _setZeroes(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimeParser::ParsedSection::zeroes'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('zeroes', value, int)
      #  writes the data member int QDateTimeParser::ParsedSection::zeroes
      self.uglySide.call(
          'ritual_set_15QDateTimeParser13ParsedSection6zeroes', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParsedSection:
      """
      Gives a new QDateTimeParser::ParsedSection made by Qt's copy
      constructor: a C++ QDateTimeParser::ParsedSection of its own, which
      Python owns, holding what this one holds.
      """
      return QDateTimeParser.ParsedSection(self)

    def __deepcopy__(self, memo: dict) -> ParsedSection:
      """As '__copy__': C++ copies a QDateTimeParser::ParsedSection whole."""
      return QDateTimeParser.ParsedSection(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QDateTimeParser.ParsedSection) -> None:
      """
      Notes what was given, for Qt's
      'QDateTimeParser::ParsedSection::ParsedSection(const
      QDateTimeParser::ParsedSection &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-parsedsection.html#ParsedSection

      Parameters
      ----------

      other : QDateTimeParser.ParsedSection
        Passed on as a value: Qt reads the C++
        QDateTimeParser::ParsedSection, which stays Python's own.
      """
      #  QDateTimeParser::ParsedSection::ParsedSection(const
      #      QDateTimeParser::ParsedSection &other)
      self._noteCreation(
          QDateTimeParser.ParsedSection, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QDateTimeParser13ParsedSectionC1ERKS0_',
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

  class SectionNode(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDateTimeParser::SectionNode: a plain Python object
    standing in front of one C++ QDateTimeParser::SectionNode.

    C++ hands a QDateTimeParser::SectionNode around as a copy, so every C++
    QDateTimeParser::SectionNode behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QDateTimeParser::SectionNode that has a ritual and
    that Python can call so far, 3 names in all: 'name', 'format',
    'maxChange'. It can be made from Python, in 1 way; see '__init__'. The
    data members of Qt's QDateTimeParser::SectionNode that Python can read
    are attributes, 3 in all: 'pos', 'count', 'zeroesAdded'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDateTimeParser::SectionNode::SectionNode(Section tp, int ps, int
      ct, int zs)': names the enum 'QDateTimeParser::Section', whose class
      cannot be named here.
    - Qt's 'QString QDateTimeParser::SectionNode::name(Section s)': names the
      enum 'QDateTimeParser::Section', whose class cannot be named here.
    - Qt's 'QDateTimeParser::SectionNode::~SectionNode()': the destructor:
      Python removes its C++ QDateTimeParser::SectionNode by it, and has no
      other use for it.
    - Qt's 'reads the data member Section
      QDateTimeParser::SectionNode::type': gives the enum
      'QDateTimeParser::Section', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QDateTimeParser::SectionNode is created at the first use, not
      by 'QDateTimeParser::SectionNode(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDateTimeParser::SectionNode back gives a copy the
      ritual made for Python, in a new cute QDateTimeParser::SectionNode.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDateTimeParser::SectionNode'

    #  Qt's '~QDateTimeParser::SectionNode()'. Naming it makes this a value
    #  class: Python owns every C++ QDateTimeParser::SectionNode behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QDateTimeParser11SectionNodeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDateTimeParser::SectionNode, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pos = Field()
    count = Field()
    zeroesAdded = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.GET
    def _getPos(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::SectionNode::pos'.
      """
      #  reads the data member int QDateTimeParser::SectionNode::pos
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser11SectionNode3pos',
      )

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::SectionNode::count'.
      """
      #  reads the data member int QDateTimeParser::SectionNode::count
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser11SectionNode5count',
      )

    @zeroesAdded.GET
    def _getZeroesAdded(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::SectionNode::zeroesAdded'.
      """
      #  reads the data member int QDateTimeParser::SectionNode::zeroesAdded
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser11SectionNode11zeroesAdded',
      )

    def name(self) -> str:
      """
      Calls Qt's 'QString QDateTimeParser::SectionNode::name() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-sectionnode.html#name

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDateTimeParser::SectionNode::name() const
      return self.uglySide.call(
          'ritual_ZNK15QDateTimeParser11SectionNode4nameEv',
      )

    def format(self) -> str:
      """
      Calls Qt's 'QString QDateTimeParser::SectionNode::format() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-sectionnode.html#format

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDateTimeParser::SectionNode::format() const
      return self.uglySide.call(
          'ritual_ZNK15QDateTimeParser11SectionNode6formatEv',
      )

    def maxChange(self) -> int:
      """
      Calls Qt's 'int QDateTimeParser::SectionNode::maxChange() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-sectionnode.html#maxChange
      """
      #  int QDateTimeParser::SectionNode::maxChange() const
      return self.uglySide.call(
          'ritual_ZNK15QDateTimeParser11SectionNode9maxChangeEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.SET
    def _setPos(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimeParser::SectionNode::pos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pos', value, int)
      #  writes the data member int QDateTimeParser::SectionNode::pos
      self.uglySide.call(
          'ritual_set_15QDateTimeParser11SectionNode3pos', value,
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimeParser::SectionNode::count'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int QDateTimeParser::SectionNode::count
      self.uglySide.call(
          'ritual_set_15QDateTimeParser11SectionNode5count', value,
      )

    @zeroesAdded.SET
    def _setZeroesAdded(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QDateTimeParser::SectionNode::zeroesAdded'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('zeroesAdded', value, int)
      #  writes the data member int QDateTimeParser::SectionNode::zeroesAdded
      self.uglySide.call(
          'ritual_set_15QDateTimeParser11SectionNode11zeroesAdded', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SectionNode:
      """
      Gives a new QDateTimeParser::SectionNode made by Qt's copy constructor:
      a C++ QDateTimeParser::SectionNode of its own, which Python owns,
      holding what this one holds.
      """
      return QDateTimeParser.SectionNode(self)

    def __deepcopy__(self, memo: dict) -> SectionNode:
      """As '__copy__': C++ copies a QDateTimeParser::SectionNode whole."""
      return QDateTimeParser.SectionNode(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QDateTimeParser.SectionNode) -> None:
      """
      Notes what was given, for Qt's
      'QDateTimeParser::SectionNode::SectionNode(const
      QDateTimeParser::SectionNode &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-sectionnode.html#SectionNode

      Parameters
      ----------

      other : QDateTimeParser.SectionNode
        Passed on as a value: Qt reads the C++ QDateTimeParser::SectionNode,
        which stays Python's own.
      """
      #  QDateTimeParser::SectionNode::SectionNode(const
      #      QDateTimeParser::SectionNode &other)
      self._noteCreation(
          QDateTimeParser.SectionNode, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN15QDateTimeParser11SectionNodeC1ERKS0_',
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

  #  Qt's 'QList<QDateTimeParser::SectionNode>': the list of
  #  QDateTimeParser::SectionNode, which 'QList[SectionNode]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QDateTimeParser::SectionNode.
  QList.createSpecialization(
      SectionNode, 'value',
      make='ritual_list_make_QDateTimeParser__SectionNode',
      add='ritual_list_add_QDateTimeParser__SectionNode',
      size='ritual_list_size_QDateTimeParser__SectionNode',
      at='ritual_list_at_QDateTimeParser__SectionNode',
      drop='ritual_list_drop_QDateTimeParser__SectionNode',
  )

  class StateNode(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDateTimeParser::StateNode: a plain Python object
    standing in front of one C++ QDateTimeParser::StateNode.

    C++ hands a QDateTimeParser::StateNode around as a copy, so every C++
    QDateTimeParser::StateNode behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QDateTimeParser::StateNode yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDateTimeParser::StateNode that Python can read are attributes, 3 in all:
    'value', 'padded', 'conflicts'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDateTimeParser::StateNode::StateNode(const QDateTime &val, State
      ok, int pad, bool bad)': names the enum 'QDateTimeParser::State', whose
      class cannot be named here.
    - Qt's 'QDateTimeParser::StateNode::~StateNode()': the destructor: Python
      removes its C++ QDateTimeParser::StateNode by it, and has no other use
      for it.
    - Qt's 'reads the data member State QDateTimeParser::StateNode::state':
      gives the enum 'QDateTimeParser::State', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QDateTimeParser::StateNode is created at the first use, not by
      'QDateTimeParser::StateNode(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDateTimeParser::StateNode back gives a copy the
      ritual made for Python, in a new cute QDateTimeParser::StateNode.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDateTimeParser::StateNode'

    #  Qt's '~QDateTimeParser::StateNode()'. Naming it makes this a value
    #  class: Python owns every C++ QDateTimeParser::StateNode behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QDateTimeParser9StateNodeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDateTimeParser::StateNode, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    value = Field()
    padded = Field()
    conflicts = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> QDateTime:
      """
      Reads Qt's data member 'QDateTime QDateTimeParser::StateNode::value' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QDateTimeParser::StateNode. It keeps this
      object alive while it is held.
      """
      #  reads the data member QDateTime QDateTimeParser::StateNode::value
      address = self.uglySide.call(
          'ritual_get_15QDateTimeParser9StateNode5value',
      )
      from . import QDateTime
      return QDateTime._cuteInside(address, self)

    @padded.GET
    def _getPadded(self) -> int:
      """
      Reads Qt's data member 'int QDateTimeParser::StateNode::padded'.
      """
      #  reads the data member int QDateTimeParser::StateNode::padded
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser9StateNode6padded',
      )

    @conflicts.GET
    def _getConflicts(self) -> bool:
      """
      Reads Qt's data member 'bool QDateTimeParser::StateNode::conflicts'.
      """
      #  reads the data member bool QDateTimeParser::StateNode::conflicts
      return self.uglySide.call(
          'ritual_get_15QDateTimeParser9StateNode9conflicts',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: QDateTime) -> None:
      """
      Writes Qt's data member 'QDateTime QDateTimeParser::StateNode::value'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QDateTime
      if not isinstance(value, QDateTime):
        raise TypeException('value', value, QDateTime)
      #  writes the data member QDateTime QDateTimeParser::StateNode::value
      self.uglySide.call(
          'ritual_set_15QDateTimeParser9StateNode5value',
          self._valueOf(value),
      )

    @padded.SET
    def _setPadded(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDateTimeParser::StateNode::padded'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('padded', value, int)
      #  writes the data member int QDateTimeParser::StateNode::padded
      self.uglySide.call(
          'ritual_set_15QDateTimeParser9StateNode6padded', value,
      )

    @conflicts.SET
    def _setConflicts(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QDateTimeParser::StateNode::conflicts'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('conflicts', value, bool)
      #  writes the data member bool QDateTimeParser::StateNode::conflicts
      self.uglySide.call(
          'ritual_set_15QDateTimeParser9StateNode9conflicts', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StateNode:
      """
      Gives a new QDateTimeParser::StateNode made by Qt's copy constructor: a
      C++ QDateTimeParser::StateNode of its own, which Python owns, holding
      what this one holds.
      """
      return QDateTimeParser.StateNode(self)

    def __deepcopy__(self, memo: dict) -> StateNode:
      """As '__copy__': C++ copies a QDateTimeParser::StateNode whole."""
      return QDateTimeParser.StateNode(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QDateTimeParser::StateNode::StateNode()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-statenode.html#StateNode
      """
      #  QDateTimeParser::StateNode::StateNode()
      self._noteCreation(QDateTimeParser.StateNode, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN15QDateTimeParser9StateNodeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDateTimeParser.StateNode) -> None:
      """
      Notes what was given, for Qt's
      'QDateTimeParser::StateNode::StateNode(const QDateTimeParser::StateNode
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdatetimeparser-statenode.html#StateNode

      Parameters
      ----------

      other : QDateTimeParser.StateNode
        Passed on as a value: Qt reads the C++ QDateTimeParser::StateNode,
        which stays Python's own.
      """
      #  QDateTimeParser::StateNode::StateNode(const
      #      QDateTimeParser::StateNode &other)
      self._noteCreation(QDateTimeParser.StateNode, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN15QDateTimeParser9StateNodeC1ERKS0_',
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
  __qt_class__ = 'QDateTimeParser'

  #  A C++ QDateTimeParser Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDateTimeParser'

  #  The functions Qt calls itself that QDateTimeParser is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'displayText': (
          ('_ZNK15QDateTimeParser11displayTextEv',
           ('address', 'text', ''),
           ()),
      ),
      'getMinimum': (
          ('_ZNK15QDateTimeParser10getMinimumERK9QTimeZone',
           ('address', 'value', 'QtCore:QDateTime'),
           (
               ('address', 'value', 'QtCore:QTimeZone'),
           )),
      ),
      'getMaximum': (
          ('_ZNK15QDateTimeParser10getMaximumERK9QTimeZone',
           ('address', 'value', 'QtCore:QDateTime'),
           (
               ('address', 'value', 'QtCore:QTimeZone'),
           )),
      ),
      'cursorPosition': (
          ('_ZNK15QDateTimeParser14cursorPositionEv',
           ('int', 'number', ''),
           ()),
      ),
      'locale': (
          ('_ZNK15QDateTimeParser6localeEv',
           ('address', 'value', 'QtCore:QLocale'),
           ()),
      ),
  }

  #  Qt's '~QDateTimeParser()'. Naming it makes this a value class: Python
  #  owns every C++ QDateTimeParser behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDateTimeParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDateTimeParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentSectionIndex = Field()
  defaultCenturyStart = Field()
  display = Field()
  cachedDay = Field()
  m_text = Field()
  sectionNodes = Field()
  separators = Field()
  displayFormat = Field()
  defaultLocale = Field()
  parserType = Field()
  fixday = Field()
  context = Field()
  calendar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentSectionIndex.GET
  def _getCurrentSectionIndex(self) -> int:
    """
    Reads Qt's data member 'int QDateTimeParser::currentSectionIndex'.
    """
    #  reads the data member int QDateTimeParser::currentSectionIndex
    return self._callAs(
        'QDateTimeParser',
        'ritual_get_15QDateTimeParser19currentSectionIndex',
    )

  @defaultCenturyStart.GET
  def _getDefaultCenturyStart(self) -> int:
    """
    Reads Qt's data member 'int QDateTimeParser::defaultCenturyStart'.
    """
    #  reads the data member int QDateTimeParser::defaultCenturyStart
    return self._callAs(
        'QDateTimeParser',
        'ritual_get_15QDateTimeParser19defaultCenturyStart',
    )

  @display.GET
  def _getDisplay(self) -> Sections:
    """
    Reads Qt's data member 'QDateTimeParser::Sections
    QDateTimeParser::display'.
    """
    #  reads the data member Sections QDateTimeParser::display
    return QDateTimeParser.Sections(self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser7display',
    ))

  @cachedDay.GET
  def _getCachedDay(self) -> int:
    """
    Reads Qt's data member 'int QDateTimeParser::cachedDay'.
    """
    #  reads the data member int QDateTimeParser::cachedDay
    return self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser9cachedDay',
    )

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QDateTimeParser::m_text'.
    """
    #  reads the data member QString QDateTimeParser::m_text
    return self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser6m_text',
    )

  @sectionNodes.GET
  def _getSectionNodes(self) -> QList[SectionNode]:
    """
    Reads Qt's data member 'QList<QDateTimeParser::SectionNode>
    QDateTimeParser::sectionNodes' in place: what it gives stands for the
    member itself, and a change made through it changes this QDateTimeParser.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<SectionNode> QDateTimeParser::sectionNodes
    address = self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser12sectionNodes',
    )
    return QList[QDateTimeParser.SectionNode]._cuteInside(address, self)

  @separators.GET
  def _getSeparators(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QDateTimeParser::separators' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDateTimeParser. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList QDateTimeParser::separators
    address = self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser10separators',
    )
    return QStringList._cuteInside(address, self)

  @displayFormat.GET
  def _getDisplayFormat(self) -> str:
    """
    Reads Qt's data member 'QString QDateTimeParser::displayFormat'.
    """
    #  reads the data member QString QDateTimeParser::displayFormat
    return self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser13displayFormat',
    )

  @defaultLocale.GET
  def _getDefaultLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QDateTimeParser::defaultLocale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDateTimeParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale QDateTimeParser::defaultLocale
    address = self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser13defaultLocale',
    )
    from . import QLocale
    return QLocale._cuteInside(address, self)

  @parserType.GET
  def _getParserType(self) -> QMetaType.Type:
    """
    Reads Qt's data member 'QMetaType::Type QDateTimeParser::parserType'.
    """
    #  reads the data member QMetaType::Type QDateTimeParser::parserType
    return QMetaType.Type(self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser10parserType',
    ))

  @fixday.GET
  def _getFixday(self) -> bool:
    """
    Reads Qt's data member 'bool QDateTimeParser::fixday'.
    """
    #  reads the data member bool QDateTimeParser::fixday
    return self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser6fixday',
    )

  @context.GET
  def _getContext(self) -> Context:
    """
    Reads Qt's data member 'QDateTimeParser::Context
    QDateTimeParser::context'.
    """
    #  reads the data member Context QDateTimeParser::context
    return QDateTimeParser.Context(self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser7context',
    ))

  @calendar.GET
  def _getCalendar(self) -> QCalendar:
    """
    Reads Qt's data member 'QCalendar QDateTimeParser::calendar' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDateTimeParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QCalendar QDateTimeParser::calendar
    address = self._callAs(
        'QDateTimeParser', 'ritual_get_15QDateTimeParser8calendar',
    )
    from . import QCalendar
    return QCalendar._cuteInside(address, self)

  @overload(str, int, QDateTime, bool)
  def parse(
      self,
      input: str,
      position: int,
      defaultValue: QDateTime,
      fixup: bool,
  ) -> StateNode:
    """
    Calls Qt's 'StateNode QDateTimeParser::parse(const QString &input, int
    position, const QDateTime &defaultValue, bool fixup) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#parse

    Parameters
    ----------

    input : str
      Passed on as it is: a QString is made of it for the call.

    position : int
      Passed on as it is.

    defaultValue : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    fixup : bool
      Passed on as it is.

    Returns
    -------

    StateNode
      A new cute QDateTimeParser::StateNode around the copy Qt gave back.
      Python owns it.
    """
    #  StateNode QDateTimeParser::parse(const QString &input, int position,
    #      const QDateTime &defaultValue, bool fixup) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser5parseERK7QStringiRK9QDateTimeb',
        input, position, self._valueOf(defaultValue), fixup,
    )
    return QDateTimeParser.StateNode._cuteOwning(address)

  @overload(str, QDate, QTime)
  @overload(str, QDate, NoneType)
  @overload(str, NoneType, QTime)
  @overload(str, NoneType, NoneType)
  @overload(str, QDate, QTime, int)
  @overload(str, QDate, NoneType, int)
  @overload(str, NoneType, QTime, int)
  @overload(str, NoneType, NoneType, int)
  def fromString(
      self,
      text: str,
      date: Optional[QDate],
      time: Optional[QTime],
      baseYear: int = 1900,
  ) -> bool:
    """
    Calls Qt's 'bool QDateTimeParser::fromString(const QString &text, QDate
    *date, QTime *time, int baseYear) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#fromString

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    date : Optional[QDate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    time : Optional[QTime]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    baseYear : int
      Passed on as it is. May be left out, as in Qt: it is then 1900.
    """
    #  bool QDateTimeParser::fromString(const QString &text, QDate *date,
    #      QTime *time, int baseYear) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser10fromStringERK7QStringP5QDateP5QTimei',
        text, self._addressOf(date), self._addressOf(time), baseYear,
    )

  @overload(str, QDateTime, int)
  @overload(str, NoneType, int)
  def fromString(
      self,
      text: str,
      datetime: Optional[QDateTime],
      baseYear: int,
  ) -> bool:
    """
    Calls Qt's 'bool QDateTimeParser::fromString(const QString &text,
    QDateTime *datetime, int baseYear) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#fromString

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    datetime : Optional[QDateTime]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    baseYear : int
      Passed on as it is.
    """
    #  bool QDateTimeParser::fromString(const QString &text, QDateTime
    #      *datetime, int baseYear) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser10fromStringERK7QStringP9QDateTimei',
        text, self._addressOf(datetime), baseYear,
    )

  @overload(int)
  def fieldInfo(self, index: int) -> FieldInfo:
    """
    Calls Qt's 'FieldInfo QDateTimeParser::fieldInfo(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#fieldInfo

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    FieldInfo
      The value standing for the combination Qt gave back.
    """
    #  FieldInfo QDateTimeParser::fieldInfo(int index) const
    return QDateTimeParser.FieldInfo(self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser9fieldInfoEi', index,
    ))

  def displayText(self) -> str:
    """
    Calls Qt's 'QString QDateTimeParser::displayText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#displayText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTimeParser::displayText() const
    ritual = 'ritual_ZNK15QDateTimeParser11displayTextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDateTimeParser11displayTextEv'
    return self._callAs('QDateTimeParser', ritual)

  @overload(Section, int)
  def sectionMaxSize(self, s: Section, count: int) -> int:
    """
    Calls Qt's 'int QDateTimeParser::sectionMaxSize(Section s, int count)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#sectionMaxSize

    Parameters
    ----------

    s : Section
      Passed on as its number.

    count : int
      Passed on as it is.
    """
    #  int QDateTimeParser::sectionMaxSize(Section s, int count) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser14sectionMaxSizeENS_7SectionEi',
        s.value, count,
    )

  @overload(int)
  def sectionMaxSize(self, index: int) -> int:
    """
    Calls Qt's 'int QDateTimeParser::sectionMaxSize(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#sectionMaxSize

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QDateTimeParser::sectionMaxSize(int index) const
    return self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser14sectionMaxSizeEi',
        index,
    )

  @overload(str, int, int)
  def sectionText(self, text: str, sectionIndex: int, index: int) -> str:
    """
    Calls Qt's 'QString QDateTimeParser::sectionText(const QString &text, int
    sectionIndex, int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    sectionIndex : int
      Passed on as it is.

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTimeParser::sectionText(const QString &text, int
    #      sectionIndex, int index) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser11sectionTextERK7QStringii',
        text, sectionIndex, index,
    )

  @overload(int)
  def sectionText(self, sectionIndex: int) -> str:
    """
    Calls Qt's 'QString QDateTimeParser::sectionText(int sectionIndex)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionText

    Parameters
    ----------

    sectionIndex : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTimeParser::sectionText(int sectionIndex) const
    return self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser11sectionTextEi',
        sectionIndex,
    )

  @overload(QDateTime, bool)
  def scanString(self, defaultValue: QDateTime, fixup: bool) -> StateNode:
    """
    Calls Qt's 'StateNode QDateTimeParser::scanString(const QDateTime
    &defaultValue, bool fixup) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#scanString

    Parameters
    ----------

    defaultValue : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    fixup : bool
      Passed on as it is.

    Returns
    -------

    StateNode
      A new cute QDateTimeParser::StateNode around the copy Qt gave back.
      Python owns it.
    """
    #  StateNode QDateTimeParser::scanString(const QDateTime &defaultValue,
    #      bool fixup) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser10scanStringERK9QDateTimeb',
        self._valueOf(defaultValue), fixup,
    )
    return QDateTimeParser.StateNode._cuteOwning(address)

  @overload(QDateTime, int, int)
  def parseSection(
      self,
      currentValue: QDateTime,
      sectionIndex: int,
      offset: int,
  ) -> ParsedSection:
    """
    Calls Qt's 'ParsedSection QDateTimeParser::parseSection(const QDateTime
    &currentValue, int sectionIndex, int offset) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#parseSection

    Parameters
    ----------

    currentValue : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    sectionIndex : int
      Passed on as it is.

    offset : int
      Passed on as it is.

    Returns
    -------

    ParsedSection
      A new cute QDateTimeParser::ParsedSection around the copy Qt gave back.
      Python owns it.
    """
    #  ParsedSection QDateTimeParser::parseSection(const QDateTime
    #      &currentValue, int sectionIndex, int offset) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser12parseSectionERK9QDateTimeii',
        self._valueOf(currentValue), sectionIndex, offset,
    )
    return QDateTimeParser.ParsedSection._cuteOwning(address)

  @overload(str, int, int, int)
  @overload(str, int, int, int, QString)
  @overload(str, int, int, int, NoneType)
  def findMonth(
      self,
      str: str,
      monthstart: int,
      sectionIndex: int,
      year: int,
      monthName: Optional[QString] = None,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'int QDateTimeParser::findMonth(QStringView str, int
    monthstart, int sectionIndex, int year, QString *monthName, int *used)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#findMonth

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    monthstart : int
      Passed on as it is.

    sectionIndex : int
      Passed on as it is.

    year : int
      Passed on as it is.

    monthName : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'used'.
    """
    #  int QDateTimeParser::findMonth(QStringView str, int monthstart, int
    #      sectionIndex, int year, QString *monthName, int *used) const
    used = ctypes.c_int()
    given = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser9findMonthE11QStringViewiiiP7QStringPi',
        str, monthstart, sectionIndex, year, self._addressOf(monthName),
        ctypes.addressof(used),
    )
    return given, used.value

  @overload(str, int, int)
  @overload(str, int, int, QString)
  @overload(str, int, int, NoneType)
  def findDay(
      self,
      str: str,
      intDaystart: int,
      sectionIndex: int,
      dayName: Optional[QString] = None,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'int QDateTimeParser::findDay(QStringView str, int
    intDaystart, int sectionIndex, QString *dayName, int *used) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#findDay

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    intDaystart : int
      Passed on as it is.

    sectionIndex : int
      Passed on as it is.

    dayName : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Tuple[int, int]
      What Qt gave back. Then what Qt left in 'used'.
    """
    #  int QDateTimeParser::findDay(QStringView str, int intDaystart, int
    #      sectionIndex, QString *dayName, int *used) const
    used = ctypes.c_int()
    given = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser7findDayE11QStringViewiiP7QStringPi',
        str, intDaystart, sectionIndex, self._addressOf(dayName),
        ctypes.addressof(used),
    )
    return given, used.value

  @overload(str, int)
  def findUtcOffset(self, str: str, mode: int) -> ParsedSection:
    """
    Calls Qt's 'ParsedSection QDateTimeParser::findUtcOffset(QStringView str,
    int mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#findUtcOffset

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    mode : int
      Passed on as it is.

    Returns
    -------

    ParsedSection
      A new cute QDateTimeParser::ParsedSection around the copy Qt gave back.
      Python owns it.
    """
    #  ParsedSection QDateTimeParser::findUtcOffset(QStringView str, int
    #      mode) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser13findUtcOffsetE11QStringViewi',
        str, mode,
    )
    return QDateTimeParser.ParsedSection._cuteOwning(address)

  @overload(str, QDateTime)
  def findTimeZoneName(self, str: str, when: QDateTime) -> ParsedSection:
    """
    Calls Qt's 'ParsedSection QDateTimeParser::findTimeZoneName(QStringView
    str, const QDateTime &when) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#findTimeZoneName

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    when : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    ParsedSection
      A new cute QDateTimeParser::ParsedSection around the copy Qt gave back.
      Python owns it.
    """
    #  ParsedSection QDateTimeParser::findTimeZoneName(QStringView str, const
    #      QDateTime &when) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser16findTimeZoneNameE11QStringViewRK9QDat'
        'eTime',
        str, self._valueOf(when),
    )
    return QDateTimeParser.ParsedSection._cuteOwning(address)

  @overload(str, QDateTime, int, int, int)
  def findTimeZone(
      self,
      str: str,
      when: QDateTime,
      maxVal: int,
      minVal: int,
      mode: int,
  ) -> ParsedSection:
    """
    Calls Qt's 'ParsedSection QDateTimeParser::findTimeZone(QStringView str,
    const QDateTime &when, int maxVal, int minVal, int mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#findTimeZone

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    when : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    maxVal : int
      Passed on as it is.

    minVal : int
      Passed on as it is.

    mode : int
      Passed on as it is.

    Returns
    -------

    ParsedSection
      A new cute QDateTimeParser::ParsedSection around the copy Qt gave back.
      Python owns it.
    """
    #  ParsedSection QDateTimeParser::findTimeZone(QStringView str, const
    #      QDateTime &when, int maxVal, int minVal, int mode) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser12findTimeZoneE11QStringViewRK9QDateTim'
        'eiii',
        str, self._valueOf(when), maxVal, minVal, mode,
    )
    return QDateTimeParser.ParsedSection._cuteOwning(address)

  @overload(str, int)
  def findAmPm(self, str: str, index: int) -> Tuple[AmPmFinder, str, int]:
    """
    Calls Qt's 'AmPmFinder QDateTimeParser::findAmPm(QString &str, int index,
    int *used) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#findAmPm

    Parameters
    ----------

    str : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[AmPmFinder, str, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'AmPmFinder(number)'
      gives. Then what Qt left in 'str' and 'used'.
    """
    #  AmPmFinder QDateTimeParser::findAmPm(QString &str, int index, int
    #      *used) const
    str = Rituals.holdText(str)
    used = ctypes.c_int()
    given = QDateTimeParser.AmPmFinder(self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser8findAmPmER7QStringiPi',
        str, index, ctypes.addressof(used),
    ))
    return given, Rituals.releaseText(str), used.value

  @overload(str, int, int, int, QDateTime, int)
  def potentialValue(
      self,
      str: str,
      min: int,
      max: int,
      index: int,
      currentValue: QDateTime,
      insert: int,
  ) -> bool:
    """
    Calls Qt's 'bool QDateTimeParser::potentialValue(QStringView str, int
    min, int max, int index, const QDateTime &currentValue, int insert)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#potentialValue

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.

    min : int
      Passed on as it is.

    max : int
      Passed on as it is.

    index : int
      Passed on as it is.

    currentValue : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    insert : int
      Passed on as it is.
    """
    #  bool QDateTimeParser::potentialValue(QStringView str, int min, int
    #      max, int index, const QDateTime &currentValue, int insert) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser14potentialValueE11QStringViewiiiRK9QDa'
        'teTimei',
        str, min, max, index, self._valueOf(currentValue), insert,
    )

  @overload(AmPm, Case)
  def getAmPmText(self, ap: AmPm, cs: Case) -> str:
    """
    Calls Qt's 'QString QDateTimeParser::getAmPmText(AmPm ap, Case cs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#getAmPmText

    Parameters
    ----------

    ap : AmPm
      Passed on as its number.

    cs : Case
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTimeParser::getAmPmText(AmPm ap, Case cs) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser11getAmPmTextENS_4AmPmENS_4CaseE',
        ap.value, cs.value,
    )

  @overload(QTimeZone)
  def baseDate(self, zone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTimeParser::baseDate(const QTimeZone &zone)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#baseDate

    Parameters
    ----------

    zone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTimeParser::baseDate(const QTimeZone &zone) const
    address = self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser8baseDateERK9QTimeZone',
        self._valueOf(zone),
    )
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(int)
  def sectionSize(self, index: int) -> int:
    """
    Calls Qt's 'int QDateTimeParser::sectionSize(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionSize

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QDateTimeParser::sectionSize(int index) const
    return self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser11sectionSizeEi',
        index,
    )

  @overload(int)
  def sectionPos(self, index: int) -> int:
    """
    Calls Qt's 'int QDateTimeParser::sectionPos(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionPos

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QDateTimeParser::sectionPos(int index) const
    return self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser10sectionPosEi',
        index,
    )

  @overload(SectionNode)
  def sectionPos(self, sn: SectionNode) -> int:
    """
    Calls Qt's 'int QDateTimeParser::sectionPos(SectionNode sn) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionPos

    Parameters
    ----------

    sn : SectionNode
      Passed on as a value: Qt reads the C++ QDateTimeParser::SectionNode,
      which stays Python's own.
    """
    #  int QDateTimeParser::sectionPos(SectionNode sn) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser10sectionPosENS_11SectionNodeE',
        self._valueOf(sn),
    )

  @overload(int)
  def sectionNode(self, index: int) -> SectionNode:
    """
    Calls Qt's 'const SectionNode &QDateTimeParser::sectionNode(int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionNode

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    SectionNode
      A new cute QDateTimeParser::SectionNode around the copy Qt gave back.
      Python owns it.
    """
    #  const SectionNode &QDateTimeParser::sectionNode(int index) const
    address = self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser11sectionNodeEi',
        index,
    )
    return QDateTimeParser.SectionNode._cuteOwning(address)

  @overload(int)
  def sectionType(self, index: int) -> Section:
    """
    Calls Qt's 'Section QDateTimeParser::sectionType(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#sectionType

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Section
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Section(number)' gives.
    """
    #  Section QDateTimeParser::sectionType(int index) const
    return QDateTimeParser.Section(self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser11sectionTypeEi',
        index,
    ))

  @overload(QDateTime, int)
  def getDigit(self, dt: QDateTime, index: int) -> int:
    """
    Calls Qt's 'int QDateTimeParser::getDigit(const QDateTime &dt, int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#getDigit

    Parameters
    ----------

    dt : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    index : int
      Passed on as it is.
    """
    #  int QDateTimeParser::getDigit(const QDateTime &dt, int index) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser8getDigitERK9QDateTimei',
        self._valueOf(dt), index,
    )

  @overload(int)
  @overload(int, QDateTime)
  def absoluteMax(
      self,
      index: int,
      value: Optional[QDateTime] = None,
  ) -> int:
    """
    Calls Qt's 'int QDateTimeParser::absoluteMax(int index, const QDateTime
    &value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#absoluteMax

    Parameters
    ----------

    index : int
      Passed on as it is.

    value : Optional[QDateTime]
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own. May be left out, as in Qt: a new 'QDateTime()' is then passed on.
    """
    #  int QDateTimeParser::absoluteMax(int index, const QDateTime &value)
    #      const
    if value is None:
      from . import QDateTime
      value = QDateTime()
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser11absoluteMaxEiRK9QDateTime',
        index, self._valueOf(value),
    )

  @overload(int)
  def absoluteMin(self, index: int) -> int:
    """
    Calls Qt's 'int QDateTimeParser::absoluteMin(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#absoluteMin

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QDateTimeParser::absoluteMin(int index) const
    return self._callAs(
        'QDateTimeParser', 'ritual_ZNK15QDateTimeParser11absoluteMinEi',
        index,
    )

  @overload(int, QDateTime, str)
  def skipToNextSection(
      self,
      section: int,
      current: QDateTime,
      sectionText: str,
  ) -> bool:
    """
    Calls Qt's 'bool QDateTimeParser::skipToNextSection(int section, const
    QDateTime &current, QStringView sectionText) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#skipToNextSection

    Parameters
    ----------

    section : int
      Passed on as it is.

    current : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    sectionText : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDateTimeParser::skipToNextSection(int section, const QDateTime
    #      &current, QStringView sectionText) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser17skipToNextSectionEiRK9QDateTime11QStr'
        'ingView',
        section, self._valueOf(current), sectionText,
    )

  @overload(State)
  def stateName(self, s: State) -> str:
    """
    Calls Qt's 'QString QDateTimeParser::stateName(State s) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#stateName

    Parameters
    ----------

    s : State
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDateTimeParser::stateName(State s) const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser9stateNameENS_5StateE',
        s.value,
    )

  @overload(QTimeZone)
  def getMinimum(self, zone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTimeParser::getMinimum(const QTimeZone &zone)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#getMinimum

    Parameters
    ----------

    zone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTimeParser::getMinimum(const QTimeZone &zone) const
    ritual = 'ritual_ZNK15QDateTimeParser10getMinimumERK9QTimeZone'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDateTimeParser10getMinimumERK9QTimeZone'
    address = self._callAs('QDateTimeParser', ritual, self._valueOf(zone))
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  @overload(QTimeZone)
  def getMaximum(self, zone: QTimeZone) -> QDateTime:
    """
    Calls Qt's 'QDateTime QDateTimeParser::getMaximum(const QTimeZone &zone)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#getMaximum

    Parameters
    ----------

    zone : QTimeZone
      Passed on as a value: Qt reads the C++ QTimeZone, which stays Python's
      own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QDateTimeParser::getMaximum(const QTimeZone &zone) const
    ritual = 'ritual_ZNK15QDateTimeParser10getMaximumERK9QTimeZone'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDateTimeParser10getMaximumERK9QTimeZone'
    address = self._callAs('QDateTimeParser', ritual, self._valueOf(zone))
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  def cursorPosition(self) -> int:
    """
    Calls Qt's 'int QDateTimeParser::cursorPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#cursorPosition
    """
    #  int QDateTimeParser::cursorPosition() const
    ritual = 'ritual_ZNK15QDateTimeParser14cursorPositionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDateTimeParser14cursorPositionEv'
    return self._callAs('QDateTimeParser', ritual)

  def locale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QDateTimeParser::locale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#locale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QDateTimeParser::locale() const
    ritual = 'ritual_ZNK15QDateTimeParser6localeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDateTimeParser6localeEv'
    address = self._callAs('QDateTimeParser', ritual)
    from . import QLocale
    return QLocale._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentSectionIndex.SET
  def _setCurrentSectionIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDateTimeParser::currentSectionIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentSectionIndex', value, int)
    #  writes the data member int QDateTimeParser::currentSectionIndex
    self._callAs(
        'QDateTimeParser',
        'ritual_set_15QDateTimeParser19currentSectionIndex',
        value,
    )

  @defaultCenturyStart.SET
  def _setDefaultCenturyStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDateTimeParser::defaultCenturyStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('defaultCenturyStart', value, int)
    #  writes the data member int QDateTimeParser::defaultCenturyStart
    self._callAs(
        'QDateTimeParser',
        'ritual_set_15QDateTimeParser19defaultCenturyStart',
        value,
    )

  @display.SET
  def _setDisplay(self, value: Sections) -> None:
    """
    Writes Qt's data member 'QDateTimeParser::Sections
    QDateTimeParser::display'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QDateTimeParser.Sections):
      raise TypeException('display', value, QDateTimeParser.Sections)
    #  writes the data member Sections QDateTimeParser::display
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser7display',
        value.value,
    )

  @cachedDay.SET
  def _setCachedDay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDateTimeParser::cachedDay'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cachedDay', value, int)
    #  writes the data member int QDateTimeParser::cachedDay
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser9cachedDay', value,
    )

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDateTimeParser::m_text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QDateTimeParser::m_text
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser6m_text', value,
    )

  @sectionNodes.SET
  def _setSectionNodes(self, value: QList[SectionNode]) -> None:
    """
    Writes Qt's data member 'QList<QDateTimeParser::SectionNode>
    QDateTimeParser::sectionNodes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QDateTimeParser.SectionNode](value)
    if not isinstance(value, QList[QDateTimeParser.SectionNode]):
      raise TypeException(
          'sectionNodes', value, QList[QDateTimeParser.SectionNode])
    #  writes the data member QList<SectionNode>
    #      QDateTimeParser::sectionNodes
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser12sectionNodes',
        self._valueOf(value),
    )

  @separators.SET
  def _setSeparators(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QDateTimeParser::separators'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('separators', value, QStringList)
    #  writes the data member QStringList QDateTimeParser::separators
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser10separators',
        self._valueOf(value),
    )

  @displayFormat.SET
  def _setDisplayFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDateTimeParser::displayFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('displayFormat', value, str)
    #  writes the data member QString QDateTimeParser::displayFormat
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser13displayFormat',
        value,
    )

  @defaultLocale.SET
  def _setDefaultLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QDateTimeParser::defaultLocale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('defaultLocale', value, QLocale)
    #  writes the data member QLocale QDateTimeParser::defaultLocale
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser13defaultLocale',
        self._valueOf(value),
    )

  @parserType.SET
  def _setParserType(self, value: QMetaType.Type) -> None:
    """
    Writes Qt's data member 'QMetaType::Type QDateTimeParser::parserType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaType.Type):
      raise TypeException('parserType', value, QMetaType.Type)
    #  writes the data member QMetaType::Type QDateTimeParser::parserType
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser10parserType',
        value.value,
    )

  @fixday.SET
  def _setFixday(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDateTimeParser::fixday'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fixday', value, bool)
    #  writes the data member bool QDateTimeParser::fixday
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser6fixday', value,
    )

  @context.SET
  def _setContext(self, value: Context) -> None:
    """
    Writes Qt's data member 'QDateTimeParser::Context
    QDateTimeParser::context'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QDateTimeParser.Context):
      raise TypeException('context', value, QDateTimeParser.Context)
    #  writes the data member Context QDateTimeParser::context
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser7context',
        value.value,
    )

  @calendar.SET
  def _setCalendar(self, value: QCalendar) -> None:
    """
    Writes Qt's data member 'QCalendar QDateTimeParser::calendar'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QCalendar
    if not isinstance(value, QCalendar):
      raise TypeException('calendar', value, QCalendar)
    #  writes the data member QCalendar QDateTimeParser::calendar
    self._callAs(
        'QDateTimeParser', 'ritual_set_15QDateTimeParser8calendar',
        self._valueOf(value),
    )

  @overload(QLocale)
  def setDefaultLocale(self, loc: QLocale) -> None:
    """
    Calls Qt's 'void QDateTimeParser::setDefaultLocale(const QLocale &loc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#setDefaultLocale

    Parameters
    ----------

    loc : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  void QDateTimeParser::setDefaultLocale(const QLocale &loc)
    self._callAs(
        'QDateTimeParser',
        'ritual_ZN15QDateTimeParser16setDefaultLocaleERK7QLocale',
        self._valueOf(loc),
    )

  @overload(QCalendar)
  def setCalendar(self, calendar: QCalendar) -> None:
    """
    Calls Qt's 'void QDateTimeParser::setCalendar(QCalendar calendar)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#setCalendar

    Parameters
    ----------

    calendar : QCalendar
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own.
    """
    #  void QDateTimeParser::setCalendar(QCalendar calendar)
    self._callAs(
        'QDateTimeParser',
        'ritual_ZN15QDateTimeParser11setCalendarE9QCalendar',
        self._valueOf(calendar),
    )

  @overload(QDateTime, int, int)
  def setDigit(self, t: QDateTime, index: int, newval: int) -> bool:
    """
    Calls Qt's 'bool QDateTimeParser::setDigit(QDateTime &t, int index, int
    newval) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#setDigit

    Parameters
    ----------

    t : QDateTime
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    index : int
      Passed on as it is.

    newval : int
      Passed on as it is.
    """
    #  bool QDateTimeParser::setDigit(QDateTime &t, int index, int newval)
    #      const
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZNK15QDateTimeParser8setDigitER9QDateTimeii',
        self._addressOf(t), index, newval,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDateTimeParser:
    """
    Gives a new QDateTimeParser made by Qt's copy constructor: a C++
    QDateTimeParser of its own, which Python owns, holding what this one
    holds.
    """
    return QDateTimeParser(self)

  def __deepcopy__(self, memo: dict) -> QDateTimeParser:
    """As '__copy__': C++ copies a QDateTimeParser whole."""
    return QDateTimeParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMetaType.Type, Context)
  @overload(QMetaType.Type, Context, QCalendar)
  def __init__(
      self,
      t: QMetaType.Type,
      ctx: Context,
      cal: Optional[QCalendar] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDateTimeParser::QDateTimeParser(QMetaType::Type t, Context ctx,
    QCalendar cal)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#QDateTimeParser

    Parameters
    ----------

    t : QMetaType.Type
      Passed on as its number.

    ctx : Context
      Passed on as its number.

    cal : Optional[QCalendar]
      Passed on as a value: Qt reads the C++ QCalendar, which stays Python's
      own. May be left out, as in Qt: a new 'QCalendar()' is then passed on.
    """
    #  QDateTimeParser::QDateTimeParser(QMetaType::Type t, Context ctx,
    #      QCalendar cal)
    if cal is None:
      from . import QCalendar
      cal = QCalendar()
    self._noteCreation(QDateTimeParser, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN15QDateTimeParserC1EN9QMetaType4TypeENS_7ContextE9QCalend'
        'ar',
        t.value, ctx.value, self._valueOf(cal),
    ))

  @overload(THIS)
  def __init__(self, other: QDateTimeParser) -> None:
    """
    Notes what was given, for Qt's 'QDateTimeParser::QDateTimeParser(const
    QDateTimeParser &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdatetimeparser.html#QDateTimeParser

    Parameters
    ----------

    other : QDateTimeParser
      Passed on as a value: Qt reads the C++ QDateTimeParser, which stays
      Python's own.
    """
    #  QDateTimeParser::QDateTimeParser(const QDateTimeParser &other)
    self._noteCreation(QDateTimeParser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QDateTimeParserC1ERKS_',
        self._valueOf(other, 'QDateTimeParser'),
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

  @overload(str)
  def parseFormat(self, format: str) -> bool:
    """
    Calls Qt's 'bool QDateTimeParser::parseFormat(QStringView format)'.

    Qt's own words: https://doc.qt.io/qt-6/qdatetimeparser.html#parseFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QDateTimeParser::parseFormat(QStringView format)
    return self._callAs(
        'QDateTimeParser',
        'ritual_ZN15QDateTimeParser11parseFormatE11QStringView',
        format,
    )
