"""
QRawFont binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qrawfont.h, Qt 6.12.0. Changes made here are lost, save
#  'glyphIndexesForChars', written by hand on 2026-12-17, and
#  'advancesForGlyphIndexes', written by hand on 2026-12-18, and 'fromFont',
#  written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QFont, QFontDatabase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QChar, QPointF, QRectF
  from . import QImage, QPainterPath, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']
  QPointF = WAIT['QPointF']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRawFont(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRawFont: a plain Python object standing in front of
  one C++ QRawFont.

  C++ hands a QRawFont around as a copy, so every C++ QRawFont behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRawFont that has a ritual and that Python can call
  so far, 35 names in all: 'swap', 'isValid', '__eq__', '__ne__',
  'glyphCount', 'familyName', 'styleName', 'style', 'weight',
  'glyphIndexesForString', 'advancesForGlyphIndexes', 'glyphIndexesForChars',
  'alphaMapForGlyph', 'pathForGlyph', 'boundingRect', 'setPixelSize',
  'pixelSize', 'hintingPreference', 'ascent', 'capHeight', 'descent',
  'leading', 'xHeight', 'averageCharWidth', 'maxCharWidth', 'lineThickness',
  'underlinePosition', 'unitsPerEm', 'glyphName', 'loadFromFile',
  'loadFromData', 'supportsCharacter', 'supportedWritingSystems',
  'fontTable', 'fromFont'. It can be made from Python, in 4 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRawFont &QRawFont::operator=(QRawFont &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QRawFont &QRawFont::operator=(const QRawFont &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QRawFont::~QRawFont()': the destructor: Python removes its C++
    QRawFont by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRawFont is created by 'QRawFont(...)' at once where it is handed
    a cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QRawFont back gives a copy the ritual made for
    Python, in a new cute QRawFont.
  """

  #  The enums Qt writes inside QRawFont, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class AntialiasingType(CuteNum):
    """
    The enum 'QRawFont::AntialiasingType' of Qt, with the 2 names Qt gives in
    it.
    """

    PixelAntialiasing = Kee[int](0)
    SubPixelAntialiasing = Kee[int](1)

  class LayoutFlag(CuteFlags):
    """
    The flags enum 'QRawFont::LayoutFlag' of Qt, with the 3 names Qt gives in
    it. Qt names the type of its combinations 'QRawFont::LayoutFlags'.
    """

    SeparateAdvances = 0x0
    KernedAdvances = 0x1
    UseDesignMetrics = 0x2

  LayoutFlags = LayoutFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QFont)
  @overload(QFont, QFontDatabase.WritingSystem)
  def fromFont(
      font: QFont,
      writingSystem: QFontDatabase.WritingSystem = (
          QFontDatabase.WritingSystem.Any),
  ) -> QRawFont:
    """
    Calls Qt's 'QRawFont QRawFont::fromFont(const QFont &font,
    QFontDatabase::WritingSystem writingSystem)'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#fromFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.

    writingSystem : QFontDatabase.WritingSystem
      Passed on as its number. May be left out, as in Qt: it is then
      QFontDatabase.WritingSystem.Any.

    Returns
    -------

    QRawFont
      A new cute QRawFont around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'writingSystem' is 'WritingSystemsCount', which says how many there
      are.
    """
    #  QRawFont QRawFont::fromFont(const QFont &font,
    #      QFontDatabase::WritingSystem writingSystem)
    QFontDatabase._refuseCount(writingSystem)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN8QRawFont8fromFontERK5QFontN13QFontDatabase13WritingSyste'
        'mE',
        CuteMixin._valueOf(font), writingSystem.value,
    )
    return QRawFont._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRawFont'

  #  Qt's '~QRawFont()'. Naming it makes this a value class: Python owns
  #  every C++ QRawFont behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QRawFontD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QRawFont::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#isValid
    """
    #  bool QRawFont::isValid() const
    return self.uglySide.call('ritual_ZNK8QRawFont7isValidEv')

  def glyphCount(self) -> int:
    """
    Calls Qt's 'quint32 QRawFont::glyphCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#glyphCount
    """
    #  quint32 QRawFont::glyphCount() const
    return self.uglySide.call('ritual_ZNK8QRawFont10glyphCountEv')

  def familyName(self) -> str:
    """
    Calls Qt's 'QString QRawFont::familyName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#familyName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRawFont::familyName() const
    return self.uglySide.call('ritual_ZNK8QRawFont10familyNameEv')

  def styleName(self) -> str:
    """
    Calls Qt's 'QString QRawFont::styleName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#styleName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRawFont::styleName() const
    return self.uglySide.call('ritual_ZNK8QRawFont9styleNameEv')

  def style(self) -> QFont.Style:
    """
    Calls Qt's 'QFont::Style QRawFont::style() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#style

    Returns
    -------

    QFont.Style
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QFont.Style(number)'
      gives.
    """
    #  QFont::Style QRawFont::style() const
    return QFont.Style(self.uglySide.call('ritual_ZNK8QRawFont5styleEv'))

  def weight(self) -> int:
    """
    Calls Qt's 'int QRawFont::weight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#weight
    """
    #  int QRawFont::weight() const
    return self.uglySide.call('ritual_ZNK8QRawFont6weightEv')

  @overload(str)
  def glyphIndexesForString(self, text: str) -> QList['quint32']:
    """
    Calls Qt's 'QList<quint32> QRawFont::glyphIndexesForString(const QString
    &text) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrawfont.html#glyphIndexesForString

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<quint32> QRawFont::glyphIndexesForString(const QString &text)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont21glyphIndexesForStringERK7QString', text,
    )
    return QList['quint32']._cuteOwning(address)

  @overload(QList['quint32'])
  def advancesForGlyphIndexes(
      self,
      glyphIndexes: QList['quint32'],
  ) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> QRawFont::advancesForGlyphIndexes(const
    QList<quint32> &glyphIndexes) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrawfont.html#advancesForGlyphIndexes

    Parameters
    ----------

    glyphIndexes : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> QRawFont::advancesForGlyphIndexes(const QList<quint32>
    #      &glyphIndexes) const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont23advancesForGlyphIndexesERK5QListIjE',
        self._valueOf(glyphIndexes),
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  @overload(QList['quint32'], LayoutFlags)
  def advancesForGlyphIndexes(
      self,
      glyphIndexes: QList['quint32'],
      layoutFlags: LayoutFlags,
  ) -> QList[QPointF]:
    """
    Calls Qt's 'QList<QPointF> QRawFont::advancesForGlyphIndexes(const
    QList<quint32> &glyphIndexes, LayoutFlags layoutFlags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrawfont.html#advancesForGlyphIndexes

    Parameters
    ----------

    glyphIndexes : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    layoutFlags : LayoutFlags
      Passed on as its number.

    Returns
    -------

    QList[QPointF]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QPointF> QRawFont::advancesForGlyphIndexes(const QList<quint32>
    #      &glyphIndexes, LayoutFlags layoutFlags) const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont23advancesForGlyphIndexesERK5QListIjE6QFlagsINS'
        '_10LayoutFlagEE',
        self._valueOf(glyphIndexes), layoutFlags.value,
    )
    from ..QtCore import QPointF
    return QList[QPointF]._cuteOwning(address)

  @overload(object, QPointF, int)
  @overload(object, NoneType, int)
  def advancesForGlyphIndexes(
      self,
      glyphIndexes: object,
      advances: Optional[QPointF],
      numGlyphs: int,
  ) -> bool:
    """
    Calls Qt's 'bool QRawFont::advancesForGlyphIndexes(const quint32
    *glyphIndexes, QPointF *advances, int numGlyphs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrawfont.html#advancesForGlyphIndexes

    Parameters
    ----------

    glyphIndexes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'numGlyphs'
      numbers of four bytes: Qt reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused.

    advances : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    numGlyphs : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer numbers than 'numGlyphs', which Qt reads, or
      'numGlyphs' is above 1 where 'advances' is one QPointF a program made,
      which Qt writes so many from, or None is given for either.
    """
    #  bool QRawFont::advancesForGlyphIndexes(const quint32 *glyphIndexes,
    #      QPointF *advances, int numGlyphs) const
    glyphIndexes = self._memoryOf(glyphIndexes, ctypes.c_uint, False)
    self._memoryHolds(
        glyphIndexes, numGlyphs, 4, 'QRawFont::advancesForGlyphIndexes')
    self._oneThere(
        advances, numGlyphs, 'QRawFont::advancesForGlyphIndexes')
    return self.uglySide.call(
        'ritual_ZNK8QRawFont23advancesForGlyphIndexesEPKjP7QPointFi',
        glyphIndexes[0], self._addressOf(advances), numGlyphs,
    )

  @overload(object, QPointF, int, LayoutFlags)
  @overload(object, NoneType, int, LayoutFlags)
  def advancesForGlyphIndexes(
      self,
      glyphIndexes: object,
      advances: Optional[QPointF],
      numGlyphs: int,
      layoutFlags: LayoutFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QRawFont::advancesForGlyphIndexes(const quint32
    *glyphIndexes, QPointF *advances, int numGlyphs, LayoutFlags layoutFlags)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrawfont.html#advancesForGlyphIndexes

    Parameters
    ----------

    glyphIndexes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'numGlyphs'
      numbers of four bytes: Qt reads so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is refused.

    advances : Optional[QPointF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    numGlyphs : int
      Passed on as it is.

    layoutFlags : LayoutFlags
      Passed on as its number.

    Raises
    ------

    ValueError
      The memory holds fewer numbers than 'numGlyphs', which Qt reads, or
      'numGlyphs' is above 1 where 'advances' is one QPointF a program made,
      which Qt writes so many from, or None is given for either.
    """
    #  bool QRawFont::advancesForGlyphIndexes(const quint32 *glyphIndexes,
    #      QPointF *advances, int numGlyphs, LayoutFlags layoutFlags) const
    glyphIndexes = self._memoryOf(glyphIndexes, ctypes.c_uint, False)
    self._memoryHolds(
        glyphIndexes, numGlyphs, 4, 'QRawFont::advancesForGlyphIndexes')
    self._oneThere(
        advances, numGlyphs, 'QRawFont::advancesForGlyphIndexes')
    return self.uglySide.call(
        'ritual_ZNK8QRawFont23advancesForGlyphIndexesEPKjP7QPointFi6QFlagsI'
        'NS_10LayoutFlagEE',
        glyphIndexes[0], self._addressOf(advances), numGlyphs,
        layoutFlags.value,
    )

  @overload(QChar, int, object)
  @overload(NoneType, int, object)
  def glyphIndexesForChars(
      self,
      chars: Optional[QChar],
      numChars: int,
      glyphIndexes: object,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QRawFont::glyphIndexesForChars(const QChar *chars, int
    numChars, quint32 *glyphIndexes, int *numGlyphs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#glyphIndexesForChars

    Parameters
    ----------

    chars : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    numChars : int
      Passed on as it is.

    glyphIndexes : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'numChars' numbers of four bytes: Qt writes up to so many there without
      a look, and a smaller one is refused. Qt is handed where it begins. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused where 'numChars' is above 0. Qt is told that so many fit, and
      writes one for each letter, or for each pair of surrogates.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'numGlyphs'.

    Raises
    ------

    ValueError
      The memory holds fewer than 'numChars' numbers, which Qt is told fit
      there and writes up to, or None is given with 'numChars' above 0.
    """
    #  bool QRawFont::glyphIndexesForChars(const QChar *chars, int numChars,
    #      quint32 *glyphIndexes, int *numGlyphs) const
    glyphIndexes = self._memoryOf(glyphIndexes, ctypes.c_uint, True)
    self._memoryHolds(
        glyphIndexes, numChars, 4, 'QRawFont::glyphIndexesForChars')
    numGlyphs = ctypes.c_int(max(numChars, 0))
    from ..QtCore import QChar as letters
    given = self.uglySide.call(
        'ritual_ZNK8QRawFont20glyphIndexesForCharsEPK5QChariPjPi',
        letters._oneAt(chars, numChars), numChars, glyphIndexes[0],
        ctypes.addressof(numGlyphs),
    )
    return given, numGlyphs.value

  @overload(int)
  @overload(int, AntialiasingType)
  @overload(int, AntialiasingType, QTransform)
  def alphaMapForGlyph(
      self,
      glyphIndex: int,
      antialiasingType: AntialiasingType = (
          AntialiasingType.SubPixelAntialiasing),
      transform: Optional[QTransform] = None,
  ) -> QImage:
    """
    Calls Qt's 'QImage QRawFont::alphaMapForGlyph(quint32 glyphIndex,
    AntialiasingType antialiasingType, const QTransform &transform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#alphaMapForGlyph

    Parameters
    ----------

    glyphIndex : int
      Passed on as it is.

    antialiasingType : AntialiasingType
      Passed on as its number. May be left out, as in Qt: it is then
      AntialiasingType.SubPixelAntialiasing.

    transform : Optional[QTransform]
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own. May be left out, as in Qt: a new 'QTransform()' is then passed on.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QRawFont::alphaMapForGlyph(quint32 glyphIndex, AntialiasingType
    #      antialiasingType, const QTransform &transform) const
    if transform is None:
      from . import QTransform
      transform = QTransform()
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont16alphaMapForGlyphEjNS_16AntialiasingTypeERK10Q'
        'Transform',
        glyphIndex, antialiasingType.value, self._valueOf(transform),
    )
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(int)
  def pathForGlyph(self, glyphIndex: int) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QRawFont::pathForGlyph(quint32 glyphIndex)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#pathForGlyph

    Parameters
    ----------

    glyphIndex : int
      Passed on as it is.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QRawFont::pathForGlyph(quint32 glyphIndex) const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont12pathForGlyphEj', glyphIndex,
    )
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  @overload(int)
  def boundingRect(self, glyphIndex: int) -> QRectF:
    """
    Calls Qt's 'QRectF QRawFont::boundingRect(quint32 glyphIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#boundingRect

    Parameters
    ----------

    glyphIndex : int
      Passed on as it is.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QRawFont::boundingRect(quint32 glyphIndex) const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont12boundingRectEj', glyphIndex,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def pixelSize(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::pixelSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#pixelSize
    """
    #  qreal QRawFont::pixelSize() const
    return self.uglySide.call('ritual_ZNK8QRawFont9pixelSizeEv')

  def hintingPreference(self) -> QFont.HintingPreference:
    """
    Calls Qt's 'QFont::HintingPreference QRawFont::hintingPreference()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#hintingPreference

    Returns
    -------

    QFont.HintingPreference
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QFont.HintingPreference(number)' gives.
    """
    #  QFont::HintingPreference QRawFont::hintingPreference() const
    return QFont.HintingPreference(self.uglySide.call(
        'ritual_ZNK8QRawFont17hintingPreferenceEv',
    ))

  def ascent(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::ascent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#ascent
    """
    #  qreal QRawFont::ascent() const
    return self.uglySide.call('ritual_ZNK8QRawFont6ascentEv')

  def capHeight(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::capHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#capHeight
    """
    #  qreal QRawFont::capHeight() const
    return self.uglySide.call('ritual_ZNK8QRawFont9capHeightEv')

  def descent(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::descent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#descent
    """
    #  qreal QRawFont::descent() const
    return self.uglySide.call('ritual_ZNK8QRawFont7descentEv')

  def leading(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::leading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#leading
    """
    #  qreal QRawFont::leading() const
    return self.uglySide.call('ritual_ZNK8QRawFont7leadingEv')

  def xHeight(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::xHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#xHeight
    """
    #  qreal QRawFont::xHeight() const
    return self.uglySide.call('ritual_ZNK8QRawFont7xHeightEv')

  def averageCharWidth(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::averageCharWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#averageCharWidth
    """
    #  qreal QRawFont::averageCharWidth() const
    return self.uglySide.call('ritual_ZNK8QRawFont16averageCharWidthEv')

  def maxCharWidth(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::maxCharWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#maxCharWidth
    """
    #  qreal QRawFont::maxCharWidth() const
    return self.uglySide.call('ritual_ZNK8QRawFont12maxCharWidthEv')

  def lineThickness(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::lineThickness() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#lineThickness
    """
    #  qreal QRawFont::lineThickness() const
    return self.uglySide.call('ritual_ZNK8QRawFont13lineThicknessEv')

  def underlinePosition(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::underlinePosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#underlinePosition
    """
    #  qreal QRawFont::underlinePosition() const
    return self.uglySide.call('ritual_ZNK8QRawFont17underlinePositionEv')

  def unitsPerEm(self) -> float:
    """
    Calls Qt's 'qreal QRawFont::unitsPerEm() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#unitsPerEm
    """
    #  qreal QRawFont::unitsPerEm() const
    return self.uglySide.call('ritual_ZNK8QRawFont10unitsPerEmEv')

  @overload(int)
  def glyphName(self, glyphIndex: int) -> str:
    """
    Calls Qt's 'QString QRawFont::glyphName(quint32 glyphIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#glyphName

    Parameters
    ----------

    glyphIndex : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QRawFont::glyphName(quint32 glyphIndex) const
    return self.uglySide.call('ritual_ZNK8QRawFont9glyphNameEj', glyphIndex)

  @overload(int)
  def supportsCharacter(self, ucs4: int) -> bool:
    """
    Calls Qt's 'bool QRawFont::supportsCharacter(uint ucs4) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#supportsCharacter

    Parameters
    ----------

    ucs4 : int
      Passed on as it is.
    """
    #  bool QRawFont::supportsCharacter(uint ucs4) const
    return self.uglySide.call(
        'ritual_ZNK8QRawFont17supportsCharacterEj', ucs4,
    )

  @overload(QChar)
  def supportsCharacter(self, character: QChar) -> bool:
    """
    Calls Qt's 'bool QRawFont::supportsCharacter(QChar character) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#supportsCharacter

    Parameters
    ----------

    character : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  bool QRawFont::supportsCharacter(QChar character) const
    return self.uglySide.call(
        'ritual_ZNK8QRawFont17supportsCharacterE5QChar',
        self._valueOf(character),
    )

  def supportedWritingSystems(self) -> QList[QFontDatabase.WritingSystem]:
    """
    Calls Qt's 'QList<QFontDatabase::WritingSystem>
    QRawFont::supportedWritingSystems() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrawfont.html#supportedWritingSystems

    Returns
    -------

    QList[QFontDatabase.WritingSystem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QFontDatabase::WritingSystem>
    #      QRawFont::supportedWritingSystems() const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont23supportedWritingSystemsEv',
    )
    return QList[QFontDatabase.WritingSystem]._cuteOwning(address)

  @overload(str)
  @overload(NoneType)
  def fontTable(self, tagName: Optional[str]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRawFont::fontTable(const char *tagName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#fontTable

    Parameters
    ----------

    tagName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRawFont::fontTable(const char *tagName) const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont9fontTableEPKc', self._bytesOf(tagName),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QFont.Tag)
  def fontTable(self, tag: QFont.Tag) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRawFont::fontTable(QFont::Tag tag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#fontTable

    Parameters
    ----------

    tag : QFont.Tag
      Passed on as a value: Qt reads the C++ QFont::Tag, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRawFont::fontTable(QFont::Tag tag) const
    address = self.uglySide.call(
        'ritual_ZNK8QRawFont9fontTableEN5QFont3TagE', self._valueOf(tag),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setPixelSize(self, pixelSize: float) -> None:
    """
    Calls Qt's 'void QRawFont::setPixelSize(qreal pixelSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#setPixelSize

    Parameters
    ----------

    pixelSize : float
      Passed on as it is.
    """
    #  void QRawFont::setPixelSize(qreal pixelSize)
    self.uglySide.call('ritual_ZN8QRawFont12setPixelSizeEd', pixelSize)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRawFont:
    """
    Gives a new QRawFont made by Qt's copy constructor: a C++ QRawFont of its
    own, which Python owns, holding what this one holds.
    """
    return QRawFont(self)

  def __deepcopy__(self, memo: dict) -> QRawFont:
    """As '__copy__': C++ copies a QRawFont whole."""
    return QRawFont(self)

  @overload(THIS)
  def __eq__(self, other: QRawFont) -> bool:
    """
    Calls Qt's 'bool QRawFont::operator==(const QRawFont &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#operator==

    Parameters
    ----------

    other : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  bool QRawFont::operator==(const QRawFont &other) const
    return self.uglySide.call(
        'ritual_ZNK8QRawFonteqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QRawFont) -> bool:
    """
    Calls Qt's 'bool QRawFont::operator!=(const QRawFont &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#operator!=

    Parameters
    ----------

    other : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  bool QRawFont::operator!=(const QRawFont &other) const
    return self.uglySide.call(
        'ritual_ZNK8QRawFontneERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's 'QRawFont::QRawFont()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#QRawFont
    """
    #  QRawFont::QRawFont()
    self._noteCreation(QRawFont, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QRawFontC1Ev',
    ))

  @overload(str, float)
  @overload(str, float, QFont.HintingPreference)
  def __init__(
      self,
      fileName: str,
      pixelSize: float,
      hintingPreference: QFont.HintingPreference = (
          QFont.HintingPreference.PreferDefaultHinting),
  ) -> None:
    """
    Notes what was given, for Qt's 'QRawFont::QRawFont(const QString
    &fileName, qreal pixelSize, QFont::HintingPreference hintingPreference)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#QRawFont

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    pixelSize : float
      Passed on as it is.

    hintingPreference : QFont.HintingPreference
      Passed on as its number. May be left out, as in Qt: it is then
      QFont.HintingPreference.PreferDefaultHinting.
    """
    #  QRawFont::QRawFont(const QString &fileName, qreal pixelSize,
    #      QFont::HintingPreference hintingPreference)
    self._noteCreation(QRawFont, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN8QRawFontC1ERK7QStringdN5QFont17HintingPreferenceE',
        fileName, pixelSize, hintingPreference.value,
    ))

  @overload(QByteArray, float)
  @overload(QByteArray, float, QFont.HintingPreference)
  def __init__(
      self,
      fontData: QByteArray,
      pixelSize: float,
      hintingPreference: QFont.HintingPreference = (
          QFont.HintingPreference.PreferDefaultHinting),
  ) -> None:
    """
    Calls Qt's 'QRawFont::QRawFont(const QByteArray &fontData, qreal
    pixelSize, QFont::HintingPreference hintingPreference)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#QRawFont

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    pixelSize : float
      Passed on as it is.

    hintingPreference : QFont.HintingPreference
      Passed on as its number. May be left out, as in Qt: it is then
      QFont.HintingPreference.PreferDefaultHinting.
    """
    #  QRawFont::QRawFont(const QByteArray &fontData, qreal pixelSize,
    #      QFont::HintingPreference hintingPreference)
    self._noteCreation(QRawFont, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN8QRawFontC1ERK10QByteArraydN5QFont17HintingPreferenceE',
        self._valueOf(fontData), pixelSize, hintingPreference.value,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRawFont) -> None:
    """
    Calls Qt's 'QRawFont::QRawFont(const QRawFont &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#QRawFont

    Parameters
    ----------

    other : QRawFont
      Passed on as a value: Qt reads the C++ QRawFont, which stays Python's
      own.
    """
    #  QRawFont::QRawFont(const QRawFont &other)
    self._noteCreation(QRawFont, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN8QRawFontC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QRawFont) -> None:
    """
    Calls Qt's 'void QRawFont::swap(QRawFont &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#swap

    Parameters
    ----------

    other : QRawFont
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QRawFont::swap(QRawFont &other)
    self.uglySide.call('ritual_ZN8QRawFont4swapERS_', self._valueOf(other))

  @overload(str, float, QFont.HintingPreference)
  def loadFromFile(
      self,
      fileName: str,
      pixelSize: float,
      hintingPreference: QFont.HintingPreference,
  ) -> None:
    """
    Calls Qt's 'void QRawFont::loadFromFile(const QString &fileName, qreal
    pixelSize, QFont::HintingPreference hintingPreference)'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#loadFromFile

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    pixelSize : float
      Passed on as it is.

    hintingPreference : QFont.HintingPreference
      Passed on as its number.
    """
    #  void QRawFont::loadFromFile(const QString &fileName, qreal pixelSize,
    #      QFont::HintingPreference hintingPreference)
    self.uglySide.call(
        'ritual_ZN8QRawFont12loadFromFileERK7QStringdN5QFont17HintingPrefer'
        'enceE',
        fileName, pixelSize, hintingPreference.value,
    )

  @overload(QByteArray, float, QFont.HintingPreference)
  def loadFromData(
      self,
      fontData: QByteArray,
      pixelSize: float,
      hintingPreference: QFont.HintingPreference,
  ) -> None:
    """
    Calls Qt's 'void QRawFont::loadFromData(const QByteArray &fontData, qreal
    pixelSize, QFont::HintingPreference hintingPreference)'.

    Qt's own words: https://doc.qt.io/qt-6/qrawfont.html#loadFromData

    Parameters
    ----------

    fontData : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    pixelSize : float
      Passed on as it is.

    hintingPreference : QFont.HintingPreference
      Passed on as its number.
    """
    #  void QRawFont::loadFromData(const QByteArray &fontData, qreal
    #      pixelSize, QFont::HintingPreference hintingPreference)
    self.uglySide.call(
        'ritual_ZN8QRawFont12loadFromDataERK10QByteArraydN5QFont17HintingPr'
        'eferenceE',
        self._valueOf(fontData), pixelSize, hintingPreference.value,
    )
