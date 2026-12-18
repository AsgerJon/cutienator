"""
QFontMetrics binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qfontmetrics.h, Qt 6.12.0. Changes made here are lost, save
#  'boundingRect', 'size', written by hand on 2026-12-18 and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QChar, QRect, QSize
  from . import QFont, QPaintDevice, QTextOption
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QFont = WAIT['QFont']
  QPaintDevice = WAIT['QPaintDevice']
  QRect = WAIT['QRect']
  QTextOption = WAIT['QTextOption']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontMetrics(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontMetrics: a plain Python object standing in front
  of one C++ QFontMetrics.

  C++ hands a QFontMetrics around as a copy, so every C++ QFontMetrics behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFontMetrics that has a ritual and that Python can
  call so far, 28 names in all: 'swap', 'ascent', 'capHeight', 'descent',
  'height', 'leading', 'lineSpacing', 'minLeftBearing', 'minRightBearing',
  'maxWidth', 'xHeight', 'averageCharWidth', 'inFont', 'inFontUcs4',
  'leftBearing', 'rightBearing', 'horizontalAdvance', 'boundingRect', 'size',
  'tightBoundingRect', 'elidedText', 'underlinePos', 'overlinePos',
  'strikeOutPos', 'lineWidth', 'fontDpi', '__eq__', '__ne__'. It can be made
  from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontMetrics::QFontMetrics(QFontMetrics &&a0)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QFontMetrics::~QFontMetrics()': the destructor: Python removes its
    C++ QFontMetrics by it, and has no other use for it.
  - Qt's 'QFontMetrics &QFontMetrics::operator=(const QFontMetrics &a0)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QFontMetrics &QFontMetrics::operator=(QFontMetrics &&other)':
    assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QFontMetrics is created by 'QFontMetrics(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontMetrics back gives a copy the ritual made for
    Python, in a new cute QFontMetrics.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontMetrics'

  #  Qt's '~QFontMetrics()'. Naming it makes this a value class: Python owns
  #  every C++ QFontMetrics behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QFontMetricsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def ascent(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::ascent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#ascent
    """
    #  int QFontMetrics::ascent() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics6ascentEv')

  def capHeight(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::capHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#capHeight
    """
    #  int QFontMetrics::capHeight() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics9capHeightEv')

  def descent(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::descent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#descent
    """
    #  int QFontMetrics::descent() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics7descentEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#height
    """
    #  int QFontMetrics::height() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics6heightEv')

  def leading(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::leading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#leading
    """
    #  int QFontMetrics::leading() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics7leadingEv')

  def lineSpacing(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::lineSpacing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#lineSpacing
    """
    #  int QFontMetrics::lineSpacing() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics11lineSpacingEv')

  def minLeftBearing(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::minLeftBearing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#minLeftBearing
    """
    #  int QFontMetrics::minLeftBearing() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics14minLeftBearingEv')

  def minRightBearing(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::minRightBearing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#minRightBearing
    """
    #  int QFontMetrics::minRightBearing() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics15minRightBearingEv')

  def maxWidth(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::maxWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#maxWidth
    """
    #  int QFontMetrics::maxWidth() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics8maxWidthEv')

  def xHeight(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::xHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#xHeight
    """
    #  int QFontMetrics::xHeight() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics7xHeightEv')

  def averageCharWidth(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::averageCharWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#averageCharWidth
    """
    #  int QFontMetrics::averageCharWidth() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics16averageCharWidthEv')

  @overload(QChar)
  def inFont(self, ch: QChar) -> bool:
    """
    Calls Qt's 'bool QFontMetrics::inFont(QChar a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#inFont

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QFontMetrics::inFont(QChar a0) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics6inFontE5QChar', self._valueOf(ch),
    )

  @overload(int)
  def inFontUcs4(self, ucs4: int) -> bool:
    """
    Calls Qt's 'bool QFontMetrics::inFontUcs4(uint ucs4) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#inFontUcs4

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """
    #  bool QFontMetrics::inFontUcs4(uint ucs4) const
    return self.uglySide.call('ritual_ZNK12QFontMetrics10inFontUcs4Ej', ucs4)

  @overload(QChar)
  def leftBearing(self, ch: QChar) -> int:
    """
    Calls Qt's 'int QFontMetrics::leftBearing(QChar a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#leftBearing

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  int QFontMetrics::leftBearing(QChar a0) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics11leftBearingE5QChar', self._valueOf(ch),
    )

  @overload(QChar)
  def rightBearing(self, ch: QChar) -> int:
    """
    Calls Qt's 'int QFontMetrics::rightBearing(QChar a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#rightBearing

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  int QFontMetrics::rightBearing(QChar a0) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics12rightBearingE5QChar', self._valueOf(ch),
    )

  @overload(str)
  @overload(str, int)
  def horizontalAdvance(self, text: str, len: int = -1) -> int:
    """
    Calls Qt's 'int QFontMetrics::horizontalAdvance(const QString &a0, int
    len) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontmetrics.html#horizontalAdvance

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    len : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QFontMetrics::horizontalAdvance(const QString &a0, int len) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics17horizontalAdvanceERK7QStringi', text, len,
    )

  @overload(str, QTextOption)
  def horizontalAdvance(self, text: str, textOption: QTextOption) -> int:
    """
    Calls Qt's 'int QFontMetrics::horizontalAdvance(const QString &a0, const
    QTextOption &textOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontmetrics.html#horizontalAdvance

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    textOption : QTextOption
      Passed on as a value: Qt reads the C++ QTextOption, which stays
      Python's own.
    """
    #  int QFontMetrics::horizontalAdvance(const QString &a0, const
    #      QTextOption &textOption) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics17horizontalAdvanceERK7QStringRK11QTextOpt'
        'ion',
        text, self._valueOf(textOption),
    )

  @overload(QChar)
  def horizontalAdvance(self, ch: QChar) -> int:
    """
    Calls Qt's 'int QFontMetrics::horizontalAdvance(QChar a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontmetrics.html#horizontalAdvance

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  int QFontMetrics::horizontalAdvance(QChar a0) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics17horizontalAdvanceE5QChar',
        self._valueOf(ch),
    )

  @overload(QChar)
  def boundingRect(self, a0: QChar) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::boundingRect(QChar a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#boundingRect

    Parameters
    ----------

    a0 : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QFontMetrics::boundingRect(QChar a0) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics12boundingRectE5QChar', self._valueOf(a0),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(str)
  def boundingRect(self, text: str) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::boundingRect(const QString &text) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#boundingRect

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QFontMetrics::boundingRect(const QString &text) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics12boundingRectERK7QString', text,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(str, QTextOption)
  def boundingRect(self, text: str, textOption: QTextOption) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::boundingRect(const QString &text, const
    QTextOption &textOption) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#boundingRect

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    textOption : QTextOption
      Passed on as a value: Qt reads the C++ QTextOption, which stays
      Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QFontMetrics::boundingRect(const QString &text, const
    #      QTextOption &textOption) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics12boundingRectERK7QStringRK11QTextOption',
        text, self._valueOf(textOption),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRect, int, str)
  @overload(QRect, int, str, int)
  @overload(QRect, int, str, int, object)
  def boundingRect(
      self,
      r: QRect,
      flags: int,
      text: str,
      tabstops: int = 0,
      tabarray: object = None,
  ) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::boundingRect(const QRect &r, int flags,
    const QString &text, int tabstops, int *tabarray) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#boundingRect

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    flags : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.

    tabstops : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    tabarray : object
      Memory Qt reads: any object with the buffer protocol, as a bytearray or
      an array.array of numbers of four bytes, the places of the tabs, ending
      in a 0: Qt reads up to the 0 without a look, and memory with none is
      refused. A list or tuple of numbers is made into numbers as C has them
      for the call; put the 0 at its end. An int is taken as an address and
      passed on as it is, as in C++, and None as no tabs.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The memory of 'tabarray' holds no zero, which Qt reads its numbers
      until.
    """
    #  QRect QFontMetrics::boundingRect(const QRect &r, int flags, const
    #      QString &text, int tabstops, int *tabarray) const
    tabarray = self._memoryOf(tabarray, ctypes.c_int, True)
    self._zeroWithin(tabarray, 4, 'QFontMetrics::boundingRect')
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics12boundingRectERK5QRectiRK7QStringiPi',
        self._valueOf(r), flags, text, tabstops, tabarray[0],
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int, int, int, int, int, str)
  @overload(int, int, int, int, int, str, int)
  @overload(int, int, int, int, int, str, int, object)
  def boundingRect(
      self,
      x: int,
      y: int,
      w: int,
      h: int,
      flags: int,
      text: str,
      tabstops: int = 0,
      tabarray: object = None,
  ) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::boundingRect(int x, int y, int w, int h,
    int flags, const QString &text, int tabstops, int *tabarray) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#boundingRect

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    flags : int
      Passed on as it is.

    text : str
      Passed on as it is: a QString is made of it for the call.

    tabstops : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    tabarray : object
      Memory Qt reads: any object with the buffer protocol, as a bytearray or
      an array.array of numbers of four bytes, the places of the tabs, ending
      in a 0: Qt reads up to the 0 without a look, and memory with none is
      refused. A list or tuple of numbers is made into numbers as C has them
      for the call; put the 0 at its end. An int is taken as an address and
      passed on as it is, as in C++, and None as no tabs.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The memory of 'tabarray' holds no zero, which Qt reads its numbers
      until.
    """
    #  QRect QFontMetrics::boundingRect(int x, int y, int w, int h, int
    #      flags, const QString &text, int tabstops, int *tabarray) const
    tabarray = self._memoryOf(tabarray, ctypes.c_int, True)
    self._zeroWithin(tabarray, 4, 'QFontMetrics::boundingRect')
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics12boundingRectEiiiiiRK7QStringiPi',
        x, y, w, h, flags, text, tabstops, tabarray[0],
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int, str)
  @overload(int, str, int)
  @overload(int, str, int, object)
  def size(
      self,
      flags: int,
      str: str,
      tabstops: int = 0,
      tabarray: object = None,
  ) -> QSize:
    """
    Calls Qt's 'QSize QFontMetrics::size(int flags, const QString &str, int
    tabstops, int *tabarray) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#size

    Parameters
    ----------

    flags : int
      Passed on as it is.

    str : str
      Passed on as it is: a QString is made of it for the call.

    tabstops : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    tabarray : object
      Memory Qt reads: any object with the buffer protocol, as a bytearray or
      an array.array of numbers of four bytes, the places of the tabs, ending
      in a 0: Qt reads up to the 0 without a look, and memory with none is
      refused. A list or tuple of numbers is made into numbers as C has them
      for the call; put the 0 at its end. An int is taken as an address and
      passed on as it is, as in C++, and None as no tabs.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The memory of 'tabarray' holds no zero, which Qt reads its numbers
      until.
    """
    #  QSize QFontMetrics::size(int flags, const QString &str, int tabstops,
    #      int *tabarray) const
    tabarray = self._memoryOf(tabarray, ctypes.c_int, True)
    self._zeroWithin(tabarray, 4, 'QFontMetrics::size')
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics4sizeEiRK7QStringiPi',
        flags, str, tabstops, tabarray[0],
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(str)
  def tightBoundingRect(self, text: str) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::tightBoundingRect(const QString &text)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontmetrics.html#tightBoundingRect

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QFontMetrics::tightBoundingRect(const QString &text) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics17tightBoundingRectERK7QString', text,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(str, QTextOption)
  def tightBoundingRect(self, text: str, textOption: QTextOption) -> QRect:
    """
    Calls Qt's 'QRect QFontMetrics::tightBoundingRect(const QString &text,
    const QTextOption &textOption) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontmetrics.html#tightBoundingRect

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    textOption : QTextOption
      Passed on as a value: Qt reads the C++ QTextOption, which stays
      Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QFontMetrics::tightBoundingRect(const QString &text, const
    #      QTextOption &textOption) const
    address = self.uglySide.call(
        'ritual_ZNK12QFontMetrics17tightBoundingRectERK7QStringRK11QTextOpt'
        'ion',
        text, self._valueOf(textOption),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(str, Qt.TextElideMode, int)
  @overload(str, Qt.TextElideMode, int, int)
  def elidedText(
      self,
      text: str,
      mode: Qt.TextElideMode,
      width: int,
      flags: int = 0,
  ) -> str:
    """
    Calls Qt's 'QString QFontMetrics::elidedText(const QString &text,
    Qt::TextElideMode mode, int width, int flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#elidedText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    mode : Qt.TextElideMode
      Passed on as its number.

    width : int
      Passed on as it is.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontMetrics::elidedText(const QString &text,
    #      Qt::TextElideMode mode, int width, int flags) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetrics10elidedTextERK7QStringN2Qt13TextElideMode'
        'Eii',
        text, mode.value, width, flags,
    )

  def underlinePos(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::underlinePos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#underlinePos
    """
    #  int QFontMetrics::underlinePos() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics12underlinePosEv')

  def overlinePos(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::overlinePos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#overlinePos
    """
    #  int QFontMetrics::overlinePos() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics11overlinePosEv')

  def strikeOutPos(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::strikeOutPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#strikeOutPos
    """
    #  int QFontMetrics::strikeOutPos() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics12strikeOutPosEv')

  def lineWidth(self) -> int:
    """
    Calls Qt's 'int QFontMetrics::lineWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#lineWidth
    """
    #  int QFontMetrics::lineWidth() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics9lineWidthEv')

  def fontDpi(self) -> float:
    """
    Calls Qt's 'qreal QFontMetrics::fontDpi() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#fontDpi
    """
    #  qreal QFontMetrics::fontDpi() const
    return self.uglySide.call('ritual_ZNK12QFontMetrics7fontDpiEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFontMetrics:
    """
    Gives a new QFontMetrics made by Qt's copy constructor: a C++
    QFontMetrics of its own, which Python owns, holding what this one holds.
    """
    return QFontMetrics(self)

  def __deepcopy__(self, memo: dict) -> QFontMetrics:
    """As '__copy__': C++ copies a QFontMetrics whole."""
    return QFontMetrics(self)

  @overload(THIS)
  def __eq__(self, other: QFontMetrics) -> bool:
    """
    Calls Qt's 'bool QFontMetrics::operator==(const QFontMetrics &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#operator==

    Parameters
    ----------

    other : QFontMetrics
      Passed on as a value: Qt reads the C++ QFontMetrics, which stays
      Python's own.
    """
    #  bool QFontMetrics::operator==(const QFontMetrics &other) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetricseqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QFontMetrics) -> bool:
    """
    Calls Qt's 'bool QFontMetrics::operator!=(const QFontMetrics &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#operator!=

    Parameters
    ----------

    other : QFontMetrics
      Passed on as a value: Qt reads the C++ QFontMetrics, which stays
      Python's own.
    """
    #  bool QFontMetrics::operator!=(const QFontMetrics &other) const
    return self.uglySide.call(
        'ritual_ZNK12QFontMetricsneERKS_', self._valueOf(other),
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

  @overload(QFont)
  def __init__(self, a0: QFont) -> None:
    """
    Calls Qt's 'QFontMetrics::QFontMetrics(const QFont &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#QFontMetrics

    Parameters
    ----------

    a0 : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  QFontMetrics::QFontMetrics(const QFont &a0)
    self._noteCreation(QFontMetrics, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontMetricsC1ERK5QFont', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QFont, QPaintDevice)
  @overload(QFont, NoneType)
  def __init__(self, font: QFont, pd: Optional[QPaintDevice]) -> None:
    """
    Calls Qt's 'QFontMetrics::QFontMetrics(const QFont &font, const
    QPaintDevice *pd)' at once, as C++ does: Qt reads what it is handed as it
    is now.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#QFontMetrics

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    pd : Optional[QPaintDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QFontMetrics::QFontMetrics(const QFont &font, const QPaintDevice *pd)
    self._noteCreation(QFontMetrics, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontMetricsC1ERK5QFontPK12QPaintDevice',
        self._valueOf(font), self._addressOf(pd, 'QPaintDevice'),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, a0: QFontMetrics) -> None:
    """
    Calls Qt's 'QFontMetrics::QFontMetrics(const QFontMetrics &a0)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#QFontMetrics

    Parameters
    ----------

    a0 : QFontMetrics
      Passed on as a value: Qt reads the C++ QFontMetrics, which stays
      Python's own.
    """
    #  QFontMetrics::QFontMetrics(const QFontMetrics &a0)
    self._noteCreation(QFontMetrics, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QFontMetricsC1ERKS_', self._valueOf(a0),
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
  def swap(self, other: QFontMetrics) -> None:
    """
    Calls Qt's 'void QFontMetrics::swap(QFontMetrics &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qfontmetrics.html#swap

    Parameters
    ----------

    other : QFontMetrics
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QFontMetrics::swap(QFontMetrics &other)
    self.uglySide.call(
        'ritual_ZN12QFontMetrics4swapERS_', self._addressOf(other),
    )
