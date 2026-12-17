"""
QTextBlockFormat binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextformat.h, Qt 6.12.0. Changes made here are lost, save
#  '__rlshift__', written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QTextFormat, QTextOption

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class QTextBlockFormat(QTextFormat):
  """
  The cute side of Qt's QTextBlockFormat: a plain Python object standing in
  front of one C++ QTextBlockFormat.

  It is built on the cute 'QTextFormat', as Qt's QTextBlockFormat is built on
  Qt's QTextFormat, and has everything that class has.

  C++ hands a QTextBlockFormat around as a copy, so every C++
  QTextBlockFormat behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextBlockFormat that has a ritual and that Python
  can call so far, 29 names in all: 'isValid', 'setAlignment', 'alignment',
  'setTopMargin', 'topMargin', 'setBottomMargin', 'bottomMargin',
  'setLeftMargin', 'leftMargin', 'setRightMargin', 'rightMargin',
  'setTextIndent', 'textIndent', 'setIndent', 'indent', 'setHeadingLevel',
  'headingLevel', 'setLineHeight', 'lineHeight', 'lineHeightType',
  'setNonBreakableLines', 'nonBreakableLines', 'setPageBreakPolicy',
  'pageBreakPolicy', 'setTabPositions', 'tabPositions', 'setMarker',
  'marker', '__rlshift__'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDataStream &operator>>(QDataStream &a0, QTextBlockFormat &a1)': an
    operator between other classes, written inside this one.
  - Qt's 'QTextBlockFormat::~QTextBlockFormat()': the destructor: Python
    removes its C++ QTextBlockFormat by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextBlockFormat is created by 'QTextBlockFormat(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextBlockFormat back gives a copy the ritual made
    for Python, in a new cute QTextBlockFormat.
  """

  #  The enums Qt writes inside QTextBlockFormat, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class LineHeightTypes(CuteNum):
    """
    The enum 'QTextBlockFormat::LineHeightTypes' of Qt, with the 5 names Qt
    gives in it.
    """

    SingleHeight = Kee[int](0)
    ProportionalHeight = Kee[int](1)
    FixedHeight = Kee[int](2)
    MinimumHeight = Kee[int](3)
    LineDistanceHeight = Kee[int](4)

  class MarkerType(CuteNum, scoped=True):
    """
    The enum 'QTextBlockFormat::MarkerType' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NoMarker = Kee[int](0)
    Unchecked = Kee[int](1)
    Checked = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextBlockFormat'

  #  Qt's '~QTextBlockFormat()'. Naming it makes this a value class: Python
  #  owns every C++ QTextBlockFormat behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QTextBlockFormatD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTextBlockFormat::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#isValid
    """
    #  bool QTextBlockFormat::isValid() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat7isValidEv')

  def alignment(self) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QTextBlockFormat::alignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#alignment

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QTextBlockFormat::alignment() const
    return Qt.Alignment(self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat9alignmentEv',
    ))

  def topMargin(self) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::topMargin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#topMargin
    """
    #  qreal QTextBlockFormat::topMargin() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat9topMarginEv')

  def bottomMargin(self) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::bottomMargin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#bottomMargin
    """
    #  qreal QTextBlockFormat::bottomMargin() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat12bottomMarginEv')

  def leftMargin(self) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::leftMargin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#leftMargin
    """
    #  qreal QTextBlockFormat::leftMargin() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat10leftMarginEv')

  def rightMargin(self) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::rightMargin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#rightMargin
    """
    #  qreal QTextBlockFormat::rightMargin() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat11rightMarginEv')

  def textIndent(self) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::textIndent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#textIndent
    """
    #  qreal QTextBlockFormat::textIndent() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat10textIndentEv')

  def indent(self) -> int:
    """
    Calls Qt's 'int QTextBlockFormat::indent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#indent
    """
    #  int QTextBlockFormat::indent() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat6indentEv')

  def headingLevel(self) -> int:
    """
    Calls Qt's 'int QTextBlockFormat::headingLevel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#headingLevel
    """
    #  int QTextBlockFormat::headingLevel() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat12headingLevelEv')

  @overload(float, float)
  def lineHeight(self, scriptLineHeight: float, scaling: float) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::lineHeight(qreal scriptLineHeight,
    qreal scaling) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#lineHeight

    Parameters
    ----------

    scriptLineHeight : float
      Passed on as it is.

    scaling : float
      Passed on as it is.
    """
    #  qreal QTextBlockFormat::lineHeight(qreal scriptLineHeight, qreal
    #      scaling) const
    return self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat10lineHeightEdd',
        scriptLineHeight, scaling,
    )

  @overload()
  def lineHeight(self) -> float:
    """
    Calls Qt's 'qreal QTextBlockFormat::lineHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#lineHeight
    """
    #  qreal QTextBlockFormat::lineHeight() const
    return self.uglySide.call('ritual_ZNK16QTextBlockFormat10lineHeightEv')

  def lineHeightType(self) -> int:
    """
    Calls Qt's 'int QTextBlockFormat::lineHeightType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#lineHeightType
    """
    #  int QTextBlockFormat::lineHeightType() const
    return self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat14lineHeightTypeEv',
    )

  def nonBreakableLines(self) -> bool:
    """
    Calls Qt's 'bool QTextBlockFormat::nonBreakableLines() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#nonBreakableLines
    """
    #  bool QTextBlockFormat::nonBreakableLines() const
    return self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat17nonBreakableLinesEv',
    )

  def pageBreakPolicy(self) -> QTextFormat.PageBreakFlags:
    """
    Calls Qt's 'PageBreakFlags QTextBlockFormat::pageBreakPolicy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#pageBreakPolicy

    Returns
    -------

    QTextFormat.PageBreakFlags
      The value standing for the combination Qt gave back.
    """
    #  PageBreakFlags QTextBlockFormat::pageBreakPolicy() const
    return QTextFormat.PageBreakFlags(self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat15pageBreakPolicyEv',
    ))

  def tabPositions(self) -> QList[QTextOption.Tab]:
    """
    Calls Qt's 'QList<QTextOption::Tab> QTextBlockFormat::tabPositions()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#tabPositions

    Returns
    -------

    QList[QTextOption.Tab]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QTextOption::Tab> QTextBlockFormat::tabPositions() const
    address = self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat12tabPositionsEv',
    )
    return QList[QTextOption.Tab]._cuteOwning(address)

  def marker(self) -> MarkerType:
    """
    Calls Qt's 'MarkerType QTextBlockFormat::marker() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#marker

    Returns
    -------

    MarkerType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MarkerType(number)'
      gives.
    """
    #  MarkerType QTextBlockFormat::marker() const
    return QTextBlockFormat.MarkerType(self.uglySide.call(
        'ritual_ZNK16QTextBlockFormat6markerEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.Alignment)
  def setAlignment(self, alignment: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setAlignment(Qt::Alignment
    alignment)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#setAlignment

    Parameters
    ----------

    alignment : Qt.Alignment
      Passed on as its number.
    """
    #  void QTextBlockFormat::setAlignment(Qt::Alignment alignment)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat12setAlignmentE6QFlagsIN2Qt13AlignmentF'
        'lagEE',
        alignment.value,
    )

  @overload(float)
  def setTopMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setTopMargin(qreal margin)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#setTopMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QTextBlockFormat::setTopMargin(qreal margin)
    self.uglySide.call('ritual_ZN16QTextBlockFormat12setTopMarginEd', margin)

  @overload(float)
  def setBottomMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setBottomMargin(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setBottomMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QTextBlockFormat::setBottomMargin(qreal margin)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat15setBottomMarginEd', margin,
    )

  @overload(float)
  def setLeftMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setLeftMargin(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setLeftMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QTextBlockFormat::setLeftMargin(qreal margin)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat13setLeftMarginEd', margin,
    )

  @overload(float)
  def setRightMargin(self, margin: float) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setRightMargin(qreal margin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setRightMargin

    Parameters
    ----------

    margin : float
      Passed on as it is.
    """
    #  void QTextBlockFormat::setRightMargin(qreal margin)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat14setRightMarginEd', margin,
    )

  @overload(float)
  def setTextIndent(self, aindent: float) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setTextIndent(qreal aindent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setTextIndent

    Parameters
    ----------

    aindent : float
      Passed on as it is.
    """
    #  void QTextBlockFormat::setTextIndent(qreal aindent)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat13setTextIndentEd', aindent,
    )

  @overload(int)
  def setIndent(self, indent: int) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setIndent(int indent)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#setIndent

    Parameters
    ----------

    indent : int
      Passed on as it is.
    """
    #  void QTextBlockFormat::setIndent(int indent)
    self.uglySide.call('ritual_ZN16QTextBlockFormat9setIndentEi', indent)

  @overload(int)
  def setHeadingLevel(self, alevel: int) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setHeadingLevel(int alevel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setHeadingLevel

    Parameters
    ----------

    alevel : int
      Passed on as it is.
    """
    #  void QTextBlockFormat::setHeadingLevel(int alevel)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat15setHeadingLevelEi', alevel,
    )

  @overload(float, int)
  def setLineHeight(self, height: float, heightType: int) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setLineHeight(qreal height, int
    heightType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setLineHeight

    Parameters
    ----------

    height : float
      Passed on as it is.

    heightType : int
      Passed on as it is.
    """
    #  void QTextBlockFormat::setLineHeight(qreal height, int heightType)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat13setLineHeightEdi', height, heightType,
    )

  @overload(bool)
  def setNonBreakableLines(self, b: bool) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setNonBreakableLines(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setNonBreakableLines

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QTextBlockFormat::setNonBreakableLines(bool b)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat20setNonBreakableLinesEb', b,
    )

  @overload(QTextFormat.PageBreakFlags)
  def setPageBreakPolicy(self, flags: QTextFormat.PageBreakFlags) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setPageBreakPolicy(PageBreakFlags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setPageBreakPolicy

    Parameters
    ----------

    flags : QTextFormat.PageBreakFlags
      Passed on as its number.
    """
    #  void QTextBlockFormat::setPageBreakPolicy(PageBreakFlags flags)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat18setPageBreakPolicyE6QFlagsIN11QTextFo'
        'rmat13PageBreakFlagEE',
        flags.value,
    )

  @overload(QList[QTextOption.Tab])
  def setTabPositions(self, tabs: QList[QTextOption.Tab]) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setTabPositions(const
    QList<QTextOption::Tab> &tabs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#setTabPositions

    Parameters
    ----------

    tabs : QList[QTextOption.Tab]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextBlockFormat::setTabPositions(const QList<QTextOption::Tab>
    #      &tabs)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat15setTabPositionsERK5QListIN11QTextOpti'
        'on3TabEE',
        self._valueOf(tabs),
    )

  @overload(MarkerType)
  def setMarker(self, marker: MarkerType) -> None:
    """
    Calls Qt's 'void QTextBlockFormat::setMarker(MarkerType marker)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#setMarker

    Parameters
    ----------

    marker : MarkerType
      Passed on as its number.
    """
    #  void QTextBlockFormat::setMarker(MarkerType marker)
    self.uglySide.call(
        'ritual_ZN16QTextBlockFormat9setMarkerENS_10MarkerTypeE',
        marker.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextBlockFormat:
    """
    Gives a new QTextBlockFormat made by Qt's copy constructor: a C++
    QTextBlockFormat of its own, which Python owns, holding what this one
    holds.
    """
    return QTextBlockFormat(self)

  def __deepcopy__(self, memo: dict) -> QTextBlockFormat:
    """As '__copy__': C++ copies a QTextBlockFormat whole."""
    return QTextBlockFormat(self)

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const
    QTextBlockFormat &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblockformat.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QTextBlockFormat &a1)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZlsR11QDataStreamRK16QTextBlockFormat',
        self._addressOf(a0), self._valueOf(self),
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QTextBlockFormat::QTextBlockFormat()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#QTextBlockFormat
    """
    #  QTextBlockFormat::QTextBlockFormat()
    self._noteCreation(QTextBlockFormat, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextBlockFormatC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextBlockFormat) -> None:
    """
    Calls Qt's 'QTextBlockFormat::QTextBlockFormat(const QTextBlockFormat
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#QTextBlockFormat

    Parameters
    ----------

    other : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.
    """
    #  QTextBlockFormat::QTextBlockFormat(const QTextBlockFormat &other)
    self._noteCreation(QTextBlockFormat, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextBlockFormatC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QTextFormat)
  def __init__(self, fmt: QTextFormat) -> None:
    """
    Calls Qt's 'QTextBlockFormat::QTextBlockFormat(const QTextFormat &fmt)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblockformat.html#QTextBlockFormat

    Parameters
    ----------

    fmt : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.
    """
    #  QTextBlockFormat::QTextBlockFormat(const QTextFormat &fmt)
    self._noteCreation(QTextBlockFormat, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN16QTextBlockFormatC1ERK11QTextFormat',
        self._valueOf(fmt),
    ))
    self._getUglySide()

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
