"""
QPageRanges binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpageranges.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QPageRanges(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPageRanges: a plain Python object standing in front
  of one C++ QPageRanges.

  C++ hands a QPageRanges around as a copy, so every C++ QPageRanges behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPageRanges that has a ritual and that Python can
  call so far, 15 names in all: 'swap', '__eq__', '__ne__', 'addPage',
  'addRange', 'toRangeList', 'clear', 'toString', 'fromString', 'contains',
  'isEmpty', 'firstPage', 'lastPage', 'detach', 'isEqual'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPageRanges::~QPageRanges()': the destructor: Python removes its
    C++ QPageRanges by it, and has no other use for it.
  - Qt's 'QPageRanges &QPageRanges::operator=(const QPageRanges &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QPageRanges::QPageRanges(QPageRanges &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QPageRanges &QPageRanges::operator=(QPageRanges &&other)':
    assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QPageRanges is created at the first use, not by
    'QPageRanges(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPageRanges back gives a copy the ritual made for
    Python, in a new cute QPageRanges.
  """

  #  The classes Qt writes inside QPageRanges, each a class in here as in
  #  C++.

  class Range(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPageRanges::Range: a plain Python object standing
    in front of one C++ QPageRanges::Range.

    C++ hands a QPageRanges::Range around as a copy, so every C++
    QPageRanges::Range behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QPageRanges::Range that has a ritual and that
    Python can call so far, 4 names in all: 'contains', '__eq__', '__ne__',
    '__lt__'. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QPageRanges::Range that Python can read are attributes, 2
    in all: 'from_', 'to'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPageRanges::Range::~Range()': the destructor: Python removes its
      C++ QPageRanges::Range by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QPageRanges::Range is created at the first use, not by
      'QPageRanges::Range(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPageRanges::Range back gives a copy the ritual
      made for Python, in a new cute QPageRanges::Range.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPageRanges::Range'

    #  Qt's '~QPageRanges::Range()'. Naming it makes this a value class:
    #  Python owns every C++ QPageRanges::Range behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QPageRanges5RangeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPageRanges::Range, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    from_ = Field()
    to = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @from_.GET
    def _getFrom_(self) -> int:
      """
      Reads Qt's data member 'int QPageRanges::Range::from'.
      """
      #  reads the data member int QPageRanges::Range::from
      return self.uglySide.call('ritual_get_11QPageRanges5Range4from')

    @to.GET
    def _getTo(self) -> int:
      """
      Reads Qt's data member 'int QPageRanges::Range::to'.
      """
      #  reads the data member int QPageRanges::Range::to
      return self.uglySide.call('ritual_get_11QPageRanges5Range2to')

    @overload(int)
    def contains(self, pageNumber: int) -> bool:
      """
      Calls Qt's 'bool QPageRanges::Range::contains(int pageNumber) const'.

      Qt's own words: https://doc.qt.io/qt-6/qpageranges-range.html#contains

      Parameters
      ----------

      pageNumber : int
        Passed on as it is.
      """
      #  bool QPageRanges::Range::contains(int pageNumber) const
      return self.uglySide.call(
          'ritual_ZNK11QPageRanges5Range8containsEi', pageNumber,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @from_.SET
    def _setFrom_(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPageRanges::Range::from'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('from_', value, int)
      #  writes the data member int QPageRanges::Range::from
      self.uglySide.call('ritual_set_11QPageRanges5Range4from', value)

    @to.SET
    def _setTo(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPageRanges::Range::to'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('to', value, int)
      #  writes the data member int QPageRanges::Range::to
      self.uglySide.call('ritual_set_11QPageRanges5Range2to', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Range:
      """
      Gives a new QPageRanges::Range made by Qt's copy constructor: a C++
      QPageRanges::Range of its own, which Python owns, holding what this one
      holds.
      """
      return QPageRanges.Range(self)

    def __deepcopy__(self, memo: dict) -> Range:
      """As '__copy__': C++ copies a QPageRanges::Range whole."""
      return QPageRanges.Range(self)

    @overload(THIS)
    def __eq__(self, rhs: QPageRanges.Range) -> bool:
      """
      Calls Qt's 'bool operator==(Range lhs, Range rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpageranges-range.html#operator==

      Parameters
      ----------

      rhs : QPageRanges.Range
        Passed on as a value: Qt reads the C++ QPageRanges::Range, which
        stays Python's own.
      """
      #  bool operator==(Range lhs, Range rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZeqN11QPageRanges5RangeES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: QPageRanges.Range) -> bool:
      """
      Calls Qt's 'bool operator!=(Range lhs, Range rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qpageranges-range.html#operator!=

      Parameters
      ----------

      rhs : QPageRanges.Range
        Passed on as a value: Qt reads the C++ QPageRanges::Range, which
        stays Python's own.
      """
      #  bool operator!=(Range lhs, Range rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZneN11QPageRanges5RangeES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __lt__(self, rhs: QPageRanges.Range) -> bool:
      """
      Calls Qt's 'bool operator<(Range lhs, Range rhs)'.

      Qt's own words: https://doc.qt.io/qt-6/qpageranges-range.html#operator<

      Parameters
      ----------

      rhs : QPageRanges.Range
        Passed on as a value: Qt reads the C++ QPageRanges::Range, which
        stays Python's own.
      """
      #  bool operator<(Range lhs, Range rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZltN11QPageRanges5RangeES0_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
      Notes what was given, for Qt's 'QPageRanges::Range::Range()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qpageranges-range.html#Range
      """
      #  QPageRanges::Range::Range()
      self._noteCreation(QPageRanges.Range, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QPageRanges5RangeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QPageRanges.Range) -> None:
      """
      Notes what was given, for Qt's 'QPageRanges::Range::Range(const
      QPageRanges::Range &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qpageranges-range.html#Range

      Parameters
      ----------

      other : QPageRanges.Range
        Passed on as a value: Qt reads the C++ QPageRanges::Range, which
        stays Python's own.
      """
      #  QPageRanges::Range::Range(const QPageRanges::Range &other)
      self._noteCreation(QPageRanges.Range, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QPageRanges5RangeC1ERKS0_',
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

  #  Qt's 'QList<QPageRanges::Range>': the list of QPageRanges::Range, which
  #  'QList[Range]' gives. It is made here, so that there is one as soon as
  #  there can be a QPageRanges::Range.
  QList.createSpecialization(
      Range, 'value',
      make='ritual_list_make_QPageRanges__Range',
      add='ritual_list_add_QPageRanges__Range',
      size='ritual_list_size_QPageRanges__Range',
      at='ritual_list_at_QPageRanges__Range',
      drop='ritual_list_drop_QPageRanges__Range',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def fromString(ranges: str) -> QPageRanges:
    """
    Calls Qt's 'QPageRanges QPageRanges::fromString(const QString &ranges)'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#fromString

    Parameters
    ----------

    ranges : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QPageRanges
      A new cute QPageRanges around the copy Qt gave back. Python owns it.
    """
    #  QPageRanges QPageRanges::fromString(const QString &ranges)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPageRanges10fromStringERK7QString', ranges,
    )
    return QPageRanges._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPageRanges'

  #  Qt's '~QPageRanges()'. Naming it makes this a value class: Python owns
  #  every C++ QPageRanges behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QPageRangesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toRangeList(self) -> QList[Range]:
    """
    Calls Qt's 'QList<Range> QPageRanges::toRangeList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#toRangeList

    Returns
    -------

    QList[Range]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Range> QPageRanges::toRangeList() const
    address = self.uglySide.call('ritual_ZNK11QPageRanges11toRangeListEv')
    return QList[QPageRanges.Range]._cuteOwning(address)

  def toString(self) -> str:
    """
    Calls Qt's 'QString QPageRanges::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPageRanges::toString() const
    return self.uglySide.call('ritual_ZNK11QPageRanges8toStringEv')

  @overload(int)
  def contains(self, pageNumber: int) -> bool:
    """
    Calls Qt's 'bool QPageRanges::contains(int pageNumber) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#contains

    Parameters
    ----------

    pageNumber : int
      Passed on as it is.
    """
    #  bool QPageRanges::contains(int pageNumber) const
    return self.uglySide.call(
        'ritual_ZNK11QPageRanges8containsEi', pageNumber,
    )

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPageRanges::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#isEmpty
    """
    #  bool QPageRanges::isEmpty() const
    return self.uglySide.call('ritual_ZNK11QPageRanges7isEmptyEv')

  def firstPage(self) -> int:
    """
    Calls Qt's 'int QPageRanges::firstPage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#firstPage
    """
    #  int QPageRanges::firstPage() const
    return self.uglySide.call('ritual_ZNK11QPageRanges9firstPageEv')

  def lastPage(self) -> int:
    """
    Calls Qt's 'int QPageRanges::lastPage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#lastPage
    """
    #  int QPageRanges::lastPage() const
    return self.uglySide.call('ritual_ZNK11QPageRanges8lastPageEv')

  @overload(THIS)
  def isEqual(self, other: QPageRanges) -> bool:
    """
    Calls Qt's 'bool QPageRanges::isEqual(const QPageRanges &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#isEqual

    Parameters
    ----------

    other : QPageRanges
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own.
    """
    #  bool QPageRanges::isEqual(const QPageRanges &other) const
    return self.uglySide.call(
        'ritual_ZNK11QPageRanges7isEqualERKS_', self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPageRanges:
    """
    Gives a new QPageRanges made by Qt's copy constructor: a C++ QPageRanges
    of its own, which Python owns, holding what this one holds.
    """
    return QPageRanges(self)

  def __deepcopy__(self, memo: dict) -> QPageRanges:
    """As '__copy__': C++ copies a QPageRanges whole."""
    return QPageRanges(self)

  @overload(THIS)
  def __eq__(self, rhs: QPageRanges) -> bool:
    """
    Calls Qt's 'bool operator==(const QPageRanges &lhs, const QPageRanges
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#operator==

    Parameters
    ----------

    rhs : QPageRanges
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own.
    """
    #  bool operator==(const QPageRanges &lhs, const QPageRanges &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZeqRK11QPageRangesS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QPageRanges) -> bool:
    """
    Calls Qt's 'bool operator!=(const QPageRanges &lhs, const QPageRanges
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#operator!=

    Parameters
    ----------

    rhs : QPageRanges
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own.
    """
    #  bool operator!=(const QPageRanges &lhs, const QPageRanges &rhs)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZneRK11QPageRangesS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPageRanges::QPageRanges()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#QPageRanges
    """
    #  QPageRanges::QPageRanges()
    self._noteCreation(QPageRanges, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPageRangesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPageRanges) -> None:
    """
    Notes what was given, for Qt's 'QPageRanges::QPageRanges(const
    QPageRanges &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#QPageRanges

    Parameters
    ----------

    other : QPageRanges
      Passed on as a value: Qt reads the C++ QPageRanges, which stays
      Python's own.
    """
    #  QPageRanges::QPageRanges(const QPageRanges &other)
    self._noteCreation(QPageRanges, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QPageRangesC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QPageRanges) -> None:
    """
    Calls Qt's 'void QPageRanges::swap(QPageRanges &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#swap

    Parameters
    ----------

    other : QPageRanges
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QPageRanges::swap(QPageRanges &other)
    self.uglySide.call(
        'ritual_ZN11QPageRanges4swapERS_', self._addressOf(other),
    )

  @overload(int)
  def addPage(self, pageNumber: int) -> None:
    """
    Calls Qt's 'void QPageRanges::addPage(int pageNumber)'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#addPage

    Parameters
    ----------

    pageNumber : int
      Passed on as it is.
    """
    #  void QPageRanges::addPage(int pageNumber)
    self.uglySide.call('ritual_ZN11QPageRanges7addPageEi', pageNumber)

  @overload(int, int)
  def addRange(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QPageRanges::addRange(int from, int to)'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#addRange

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QPageRanges::addRange(int from, int to)
    self.uglySide.call('ritual_ZN11QPageRanges8addRangeEii', from_, to)

  def clear(self) -> None:
    """
    Calls Qt's 'void QPageRanges::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#clear
    """
    #  void QPageRanges::clear()
    self.uglySide.call('ritual_ZN11QPageRanges5clearEv')

  def detach(self) -> None:
    """
    Calls Qt's 'void QPageRanges::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qpageranges.html#detach
    """
    #  void QPageRanges::detach()
    self.uglySide.call('ritual_ZN11QPageRanges6detachEv')
