"""
QGlyphRun binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qglyphrun.h, Qt 6.12.0. Changes made here are lost, save
#  'setRawData', written by hand on 2026-12-15, and 'setRawData', written by
#  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRectF
  from . import QRawFont
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRawFont = WAIT['QRawFont']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGlyphRun(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGlyphRun: a plain Python object standing in front of
  one C++ QGlyphRun.

  C++ hands a QGlyphRun around as a copy, so every C++ QGlyphRun behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGlyphRun that has a ritual and that Python can call
  so far, 29 names in all: 'swap', 'rawFont', 'setRawFont', 'setRawData',
  'glyphIndexes', 'setGlyphIndexes', 'positions', 'setPositions', 'clear',
  '__eq__', '__ne__', 'setOverline', 'overline', 'setUnderline', 'underline',
  'setStrikeOut', 'strikeOut', 'setRightToLeft', 'isRightToLeft', 'setFlag',
  'setFlags', 'flags', 'setBoundingRect', 'boundingRect', 'stringIndexes',
  'setStringIndexes', 'setSourceString', 'sourceString', 'isEmpty'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGlyphRun &QGlyphRun::operator=(QGlyphRun &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QGlyphRun &QGlyphRun::operator=(const QGlyphRun &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QGlyphRun::~QGlyphRun()': the destructor: Python removes its C++
    QGlyphRun by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 37 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QGlyphRun is created by 'QGlyphRun(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QGlyphRun back gives a copy the ritual made for
    Python, in a new cute QGlyphRun.
  """

  #  The enums Qt writes inside QGlyphRun, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class GlyphRunFlag(CuteFlags):
    """
    The flags enum 'QGlyphRun::GlyphRunFlag' of Qt, with the 5 names Qt gives
    in it. Qt names the type of its combinations 'QGlyphRun::GlyphRunFlags'.
    """

    Overline = 0x1
    Underline = 0x2
    StrikeOut = 0x4
    RightToLeft = 0x8
    SplitLigature = 0x10

  GlyphRunFlags = GlyphRunFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGlyphRun'

  #  Qt's '~QGlyphRun()'. Naming it makes this a value class: Python owns
  #  every C++ QGlyphRun behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QGlyphRunD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def rawFont(self) -> QRawFont:
    """
    Calls Qt's 'QRawFont QGlyphRun::rawFont() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#rawFont

    Returns
    -------

    QRawFont
      A new cute QRawFont around the copy Qt gave back. Python owns it.
    """
    #  QRawFont QGlyphRun::rawFont() const
    address = self.uglySide.call('ritual_ZNK9QGlyphRun7rawFontEv')
    from . import QRawFont
    return QRawFont._cuteOwning(address)

  def glyphIndexes(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> QGlyphRun::glyphIndexes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#glyphIndexes

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint32> QGlyphRun::glyphIndexes() const
    address = self.uglySide.call('ritual_ZNK9QGlyphRun12glyphIndexesEv')
    return QList['quint32']._cuteOwning(address)

  def positions(self) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> QGlyphRun::positions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#positions

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> QGlyphRun::positions() const
    address = self.uglySide.call('ritual_ZNK9QGlyphRun9positionsEv')
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  def overline(self) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::overline() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#overline
    """
    #  bool QGlyphRun::overline() const
    return self.uglySide.call('ritual_ZNK9QGlyphRun8overlineEv')

  def underline(self) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::underline() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#underline
    """
    #  bool QGlyphRun::underline() const
    return self.uglySide.call('ritual_ZNK9QGlyphRun9underlineEv')

  def strikeOut(self) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::strikeOut() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#strikeOut
    """
    #  bool QGlyphRun::strikeOut() const
    return self.uglySide.call('ritual_ZNK9QGlyphRun9strikeOutEv')

  def isRightToLeft(self) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::isRightToLeft() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#isRightToLeft
    """
    #  bool QGlyphRun::isRightToLeft() const
    return self.uglySide.call('ritual_ZNK9QGlyphRun13isRightToLeftEv')

  def flags(self) -> GlyphRunFlags:
    """
    Calls Qt's 'GlyphRunFlags QGlyphRun::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#flags

    Returns
    -------

    GlyphRunFlags
      The value standing for the combination Qt gave back.
    """
    #  GlyphRunFlags QGlyphRun::flags() const
    return QGlyphRun.GlyphRunFlags(self.uglySide.call(
        'ritual_ZNK9QGlyphRun5flagsEv',
    ))

  def boundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGlyphRun::boundingRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#boundingRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGlyphRun::boundingRect() const
    address = self.uglySide.call('ritual_ZNK9QGlyphRun12boundingRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def stringIndexes(self) -> QList['qsizetype']:
    """
    Calls Qt's 'QList<qsizetype> QGlyphRun::stringIndexes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#stringIndexes

    Returns
    -------

    QList['qsizetype']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qsizetype> QGlyphRun::stringIndexes() const
    address = self.uglySide.call('ritual_ZNK9QGlyphRun13stringIndexesEv')
    return QList['qsizetype']._cuteOwning(address)

  def sourceString(self) -> str:
    """
    Calls Qt's 'QString QGlyphRun::sourceString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#sourceString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGlyphRun::sourceString() const
    return self.uglySide.call('ritual_ZNK9QGlyphRun12sourceStringEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#isEmpty
    """
    #  bool QGlyphRun::isEmpty() const
    return self.uglySide.call('ritual_ZNK9QGlyphRun7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRawFont)
  def setRawFont(self, rawFont: QRawFont) -> None:
    """
    Calls Qt's 'void QGlyphRun::setRawFont(const QRawFont &rawFont)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setRawFont

    Parameters
    ----------

    rawFont : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  void QGlyphRun::setRawFont(const QRawFont &rawFont)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun10setRawFontERK8QRawFont',
        self._valueOf(rawFont),
    )

  @overload(object, QPointF, int)
  @overload(object, NoneType, int)
  def setRawData(
      self,
      glyphIndexArray: object,
      glyphPositionArray: Optional[QPointF],
      size: int,
  ) -> None:
    """
    Calls Qt's 'void QGlyphRun::setRawData(const quint32 *glyphIndexArray,
    const QPointF *glyphPositionArray, int size)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setRawData

    Parameters
    ----------

    glyphIndexArray : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address. Qt goes on
      reading what it is handed, in every copy of the QGlyphRun too, so what
      is in memory of Python is copied for it, the positions with it, as
      'setGlyphIndexes' and 'setPositions' do: the program needs to keep
      nothing.

    glyphPositionArray : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : int
      How many glyphs there are. Passed on as it is.

    Raises
    ------

    ValueError
      'size' is below 0, or more than the memory of Python has numbers of 4
      bytes, or more than 1 with the one position a program made: Qt reads
      as many from there on.
    """
    #  void QGlyphRun::setRawData(const quint32 *glyphIndexArray, const
    #      QPointF *glyphPositionArray, int size)
    if size < 0:
      raise ValueError('A QGlyphRun was to have %d glyphs.' % size)
    self._oneThere(glyphPositionArray, size, 'QGlyphRun::setRawData', True)
    address, memory = self._memoryOf(glyphIndexArray, ctypes.c_uint, False)
    if memory is None:
      self._memoryHolds((address, None), size, 4, 'QGlyphRun::setRawData')
      self._oneThere(glyphPositionArray, size, 'QGlyphRun::setRawData')
      self.uglySide.call(
          'ritual_ZN9QGlyphRun10setRawDataEPKjPK7QPointFi',
          address, self._addressOf(glyphPositionArray), size,
      )
      return
    held = len(memory)
    if not isinstance(memory, bytes):
      held = ctypes.sizeof(memory)
    if not 0 <= size <= held // 4:
      infoSpec = """A QGlyphRun was to have %d glyphs, and the memory handed
      over holds the indexes of %d."""
      raise ValueError(' '.join((infoSpec % (size, held // 4)).split()))
    self.uglySide.call(
        'ritual_cute_glyph_run_set_data',
        address, self._lentAddressOf(glyphPositionArray), size,
    )

  @overload(QList['quint32'])
  def setGlyphIndexes(self, glyphIndexes: QList['quint32']) -> None:
    """
    Calls Qt's 'void QGlyphRun::setGlyphIndexes(const QList<quint32>
    &glyphIndexes)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setGlyphIndexes

    Parameters
    ----------

    glyphIndexes : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGlyphRun::setGlyphIndexes(const QList<quint32> &glyphIndexes)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun15setGlyphIndexesERK5QListIjE',
        self._valueOf(glyphIndexes),
    )

  @overload(QList[QPointF])
  def setPositions(self, positions: QList[QPointF]) -> None:
    """
    Calls Qt's 'void QGlyphRun::setPositions(const QList<QPointF>
    &positions)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setPositions

    Parameters
    ----------

    positions : QList[QPointF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGlyphRun::setPositions(const QList<QPointF> &positions)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun12setPositionsERK5QListI7QPointFE',
        self._valueOf(positions),
    )

  @overload(bool)
  def setOverline(self, overline: bool) -> None:
    """
    Calls Qt's 'void QGlyphRun::setOverline(bool overline)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setOverline

    Parameters
    ----------

    overline : bool
      Passed on as it is.
    """
    #  void QGlyphRun::setOverline(bool overline)
    self.uglySide.call('ritual_ZN9QGlyphRun11setOverlineEb', overline)

  @overload(bool)
  def setUnderline(self, underline: bool) -> None:
    """
    Calls Qt's 'void QGlyphRun::setUnderline(bool underline)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setUnderline

    Parameters
    ----------

    underline : bool
      Passed on as it is.
    """
    #  void QGlyphRun::setUnderline(bool underline)
    self.uglySide.call('ritual_ZN9QGlyphRun12setUnderlineEb', underline)

  @overload(bool)
  def setStrikeOut(self, strikeOut: bool) -> None:
    """
    Calls Qt's 'void QGlyphRun::setStrikeOut(bool strikeOut)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setStrikeOut

    Parameters
    ----------

    strikeOut : bool
      Passed on as it is.
    """
    #  void QGlyphRun::setStrikeOut(bool strikeOut)
    self.uglySide.call('ritual_ZN9QGlyphRun12setStrikeOutEb', strikeOut)

  @overload(bool)
  def setRightToLeft(self, on: bool) -> None:
    """
    Calls Qt's 'void QGlyphRun::setRightToLeft(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setRightToLeft

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QGlyphRun::setRightToLeft(bool on)
    self.uglySide.call('ritual_ZN9QGlyphRun14setRightToLeftEb', on)

  @overload(GlyphRunFlag)
  @overload(GlyphRunFlag, bool)
  def setFlag(self, flag: GlyphRunFlag, enabled: bool = True) -> None:
    """
    Calls Qt's 'void QGlyphRun::setFlag(GlyphRunFlag flag, bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setFlag

    Parameters
    ----------

    flag : GlyphRunFlag
      Passed on as its number.

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QGlyphRun::setFlag(GlyphRunFlag flag, bool enabled)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun7setFlagENS_12GlyphRunFlagEb',
        flag.value, enabled,
    )

  @overload(GlyphRunFlags)
  def setFlags(self, flags: GlyphRunFlags) -> None:
    """
    Calls Qt's 'void QGlyphRun::setFlags(GlyphRunFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setFlags

    Parameters
    ----------

    flags : GlyphRunFlags
      Passed on as its number.
    """
    #  void QGlyphRun::setFlags(GlyphRunFlags flags)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun8setFlagsE6QFlagsINS_12GlyphRunFlagEE',
        flags.value,
    )

  @overload(QRectF)
  def setBoundingRect(self, boundingRect: QRectF) -> None:
    """
    Calls Qt's 'void QGlyphRun::setBoundingRect(const QRectF &boundingRect)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setBoundingRect

    Parameters
    ----------

    boundingRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGlyphRun::setBoundingRect(const QRectF &boundingRect)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun15setBoundingRectERK6QRectF',
        self._valueOf(boundingRect),
    )

  @overload(QList['qsizetype'])
  def setStringIndexes(self, stringIndexes: QList['qsizetype']) -> None:
    """
    Calls Qt's 'void QGlyphRun::setStringIndexes(const QList<qsizetype>
    &stringIndexes)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setStringIndexes

    Parameters
    ----------

    stringIndexes : QList['qsizetype']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGlyphRun::setStringIndexes(const QList<qsizetype>
    #      &stringIndexes)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun16setStringIndexesERK5QListIxE',
        self._valueOf(stringIndexes),
    )

  @overload(str)
  def setSourceString(self, sourceString: str) -> None:
    """
    Calls Qt's 'void QGlyphRun::setSourceString(const QString
    &sourceString)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#setSourceString

    Parameters
    ----------

    sourceString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QGlyphRun::setSourceString(const QString &sourceString)
    self.uglySide.call(
        'ritual_ZN9QGlyphRun15setSourceStringERK7QString', sourceString,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGlyphRun:
    """
    Gives a new QGlyphRun made by Qt's copy constructor: a C++ QGlyphRun of
    its own, which Python owns, holding what this one holds.
    """
    return QGlyphRun(self)

  def __deepcopy__(self, memo: dict) -> QGlyphRun:
    """As '__copy__': C++ copies a QGlyphRun whole."""
    return QGlyphRun(self)

  @overload(THIS)
  def __eq__(self, other: QGlyphRun) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::operator==(const QGlyphRun &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#operator==

    Parameters
    ----------

    other : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  bool QGlyphRun::operator==(const QGlyphRun &other) const
    return self.uglySide.call(
        'ritual_ZNK9QGlyphRuneqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QGlyphRun) -> bool:
    """
    Calls Qt's 'bool QGlyphRun::operator!=(const QGlyphRun &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#operator!=

    Parameters
    ----------

    other : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  bool QGlyphRun::operator!=(const QGlyphRun &other) const
    return self.uglySide.call(
        'ritual_ZNK9QGlyphRunneERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's 'QGlyphRun::QGlyphRun()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#QGlyphRun
    """
    #  QGlyphRun::QGlyphRun()
    self._noteCreation(QGlyphRun, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QGlyphRunC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGlyphRun) -> None:
    """
    Calls Qt's 'QGlyphRun::QGlyphRun(const QGlyphRun &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#QGlyphRun

    Parameters
    ----------

    other : QGlyphRun
      Passed on as a value: Qt reads the C++ QGlyphRun, which stays Python's
      own.
    """
    #  QGlyphRun::QGlyphRun(const QGlyphRun &other)
    self._noteCreation(QGlyphRun, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QGlyphRunC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QGlyphRun) -> None:
    """
    Calls Qt's 'void QGlyphRun::swap(QGlyphRun &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#swap

    Parameters
    ----------

    other : QGlyphRun
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QGlyphRun::swap(QGlyphRun &other)
    self.uglySide.call('ritual_ZN9QGlyphRun4swapERS_', self._valueOf(other))

  def clear(self) -> None:
    """
    Calls Qt's 'void QGlyphRun::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qglyphrun.html#clear
    """
    #  void QGlyphRun::clear()
    self.uglySide.call('ritual_ZN9QGlyphRun5clearEv')


#  Qt's 'QList<QGlyphRun>': the list of QGlyphRun, which 'QList[QGlyphRun]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QGlyphRun.
QList.createSpecialization(
    QGlyphRun, 'value',
    make='ritual_list_make_QGlyphRun',
    add='ritual_list_add_QGlyphRun',
    size='ritual_list_size_QGlyphRun',
    at='ritual_list_at_QGlyphRun',
    drop='ritual_list_drop_QGlyphRun',
)
