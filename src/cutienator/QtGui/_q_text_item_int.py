"""
QTextItemInt binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextItemInt to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QTextCharFormat, QTextItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QChar
  from . import QFont, QFontEngine, QGlyphLayout, QScriptItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QFont = WAIT['QFont']
  QFontEngine = WAIT['QFontEngine']
  QGlyphLayout = WAIT['QGlyphLayout']
  QScriptItem = WAIT['QScriptItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextItemInt(QTextItem):
  """
  The cute side of Qt's QTextItemInt: a plain Python object standing in front
  of one C++ QTextItemInt.

  It is built on the cute 'QTextItem', as Qt's QTextItemInt is built on Qt's
  QTextItem, and has everything that class has.

  C++ hands a QTextItemInt around as a copy, so every C++ QTextItemInt behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextItemInt that has a ritual and that Python can
  call so far, 2 names in all: 'midItem', 'initWithScriptItem'. It can be
  made from Python, in 4 ways; see '__init__'. The data members of Qt's
  QTextItemInt that Python can read are attributes, 13 in all: 'descent',
  'ascent', 'width', 'flags', 'justified', 'underlineStyle', 'charFormat',
  'num_chars', 'chars', 'logClusters', 'f', 'glyphs', 'fontEngine'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextItemInt::~QTextItemInt()': the destructor: Python removes its
    C++ QTextItemInt by it, and has no other use for it.
  - Qt's 'writes the data member const unsigned short *
    QTextItemInt::logClusters': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QTextItemInt is created at the first use, not by
    'QTextItemInt(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextItemInt back gives a copy the ritual made for
    Python, in a new cute QTextItemInt.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextItemInt'

  #  Qt's '~QTextItemInt()'. Naming it makes this a value class: Python owns
  #  every C++ QTextItemInt behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QTextItemIntD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextItemInt, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  descent = Field()
  ascent = Field()
  width = Field()
  flags = Field()
  justified = Field()
  underlineStyle = Field()
  charFormat = Field()
  num_chars = Field()
  chars = Field()
  logClusters = Field()
  f = Field()
  glyphs = Field()
  fontEngine = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @descent.GET
  def _getDescent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextItemInt::descent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextItemInt. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QTextItemInt::descent
    address = self.uglySide.call('ritual_get_12QTextItemInt7descent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @ascent.GET
  def _getAscent(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextItemInt::ascent' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextItemInt. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QTextItemInt::ascent
    address = self.uglySide.call('ritual_get_12QTextItemInt6ascent')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextItemInt::width' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QTextItemInt. It keeps this object alive while it is held.
    """
    #  reads the data member QFixed QTextItemInt::width
    address = self.uglySide.call('ritual_get_12QTextItemInt5width')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @flags.GET
  def _getFlags(self) -> QTextItem.RenderFlags:
    """
    Reads Qt's data member 'QTextItem::RenderFlags QTextItemInt::flags'.
    """
    #  reads the data member RenderFlags QTextItemInt::flags
    return QTextItem.RenderFlags(self.uglySide.call(
        'ritual_get_12QTextItemInt5flags',
    ))

  @justified.GET
  def _getJustified(self) -> bool:
    """
    Reads Qt's data member 'bool QTextItemInt::justified'.
    """
    #  reads the data member bool QTextItemInt::justified
    return self.uglySide.call('ritual_get_12QTextItemInt9justified')

  @underlineStyle.GET
  def _getUnderlineStyle(self) -> QTextCharFormat.UnderlineStyle:
    """
    Reads Qt's data member 'QTextCharFormat::UnderlineStyle
    QTextItemInt::underlineStyle'.
    """
    #  reads the data member QTextCharFormat::UnderlineStyle
    #      QTextItemInt::underlineStyle
    return QTextCharFormat.UnderlineStyle(self.uglySide.call(
        'ritual_get_12QTextItemInt14underlineStyle',
    ))

  @charFormat.GET
  def _getCharFormat(self) -> QTextCharFormat:
    """
    Reads Qt's data member 'QTextCharFormat QTextItemInt::charFormat'.
    """
    #  reads the data member const QTextCharFormat QTextItemInt::charFormat
    address = self.uglySide.call('ritual_get_12QTextItemInt10charFormat')
    return QTextCharFormat._cuteOwning(address)

  @num_chars.GET
  def _getNum_chars(self) -> int:
    """
    Reads Qt's data member 'int QTextItemInt::num_chars'.
    """
    #  reads the data member int QTextItemInt::num_chars
    return self.uglySide.call('ritual_get_12QTextItemInt9num_chars')

  @chars.GET
  def _getChars(self) -> Optional[QChar]:
    """
    Reads Qt's data member 'const QChar * QTextItemInt::chars'.
    """
    #  reads the data member const QChar * QTextItemInt::chars
    address = self.uglySide.call('ritual_get_12QTextItemInt5chars')
    from ..QtCore import QChar
    return QChar._cuteAt(address)

  @logClusters.GET
  def _getLogClusters(self) -> Optional[int]:
    """
    Reads Qt's data member 'const unsigned short *
    QTextItemInt::logClusters'.
    """
    #  reads the data member const unsigned short * QTextItemInt::logClusters
    return self.uglySide.call('ritual_get_12QTextItemInt11logClusters')

  @f.GET
  def _getF(self) -> Optional[QFont]:
    """
    Reads Qt's data member 'const QFont * QTextItemInt::f'.
    """
    #  reads the data member const QFont * QTextItemInt::f
    address = self.uglySide.call('ritual_get_12QTextItemInt1f')
    from . import QFont
    return QFont._cuteAt(address)

  @glyphs.GET
  def _getGlyphs(self) -> QGlyphLayout:
    """
    Reads Qt's data member 'QGlyphLayout QTextItemInt::glyphs' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTextItemInt. It keeps this object alive while it is held.
    """
    #  reads the data member QGlyphLayout QTextItemInt::glyphs
    address = self.uglySide.call('ritual_get_12QTextItemInt6glyphs')
    from . import QGlyphLayout
    return QGlyphLayout._cuteInside(address, self)

  @fontEngine.GET
  def _getFontEngine(self) -> Optional[QFontEngine]:
    """
    Reads Qt's data member 'QFontEngine * QTextItemInt::fontEngine'.
    """
    #  reads the data member QFontEngine * QTextItemInt::fontEngine
    address = self.uglySide.call('ritual_get_12QTextItemInt10fontEngine')
    from . import QFontEngine
    return QFontEngine._cuteAt(address)

  @overload(QFontEngine, int, int)
  @overload(NoneType, int, int)
  def midItem(
      self,
      fontEngine: Optional[QFontEngine],
      firstGlyphIndex: int,
      numGlyphs: int,
  ) -> QTextItemInt:
    """
    Calls Qt's 'QTextItemInt QTextItemInt::midItem(QFontEngine *fontEngine,
    int firstGlyphIndex, int numGlyphs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextitemint.html#midItem

    Parameters
    ----------

    fontEngine : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstGlyphIndex : int
      Passed on as it is.

    numGlyphs : int
      Passed on as it is.

    Returns
    -------

    QTextItemInt
      A new cute QTextItemInt around the copy Qt gave back. Python owns it.
    """
    #  QTextItemInt QTextItemInt::midItem(QFontEngine *fontEngine, int
    #      firstGlyphIndex, int numGlyphs) const
    address = self.uglySide.call(
        'ritual_ZNK12QTextItemInt7midItemEP11QFontEngineii',
        self._addressOf(fontEngine), firstGlyphIndex, numGlyphs,
    )
    return QTextItemInt._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @descent.SET
  def _setDescent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextItemInt::descent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('descent', value, QFixed)
    #  writes the data member QFixed QTextItemInt::descent
    self.uglySide.call(
        'ritual_set_12QTextItemInt7descent', self._valueOf(value),
    )

  @ascent.SET
  def _setAscent(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextItemInt::ascent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('ascent', value, QFixed)
    #  writes the data member QFixed QTextItemInt::ascent
    self.uglySide.call(
        'ritual_set_12QTextItemInt6ascent', self._valueOf(value),
    )

  @width.SET
  def _setWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextItemInt::width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('width', value, QFixed)
    #  writes the data member QFixed QTextItemInt::width
    self.uglySide.call(
        'ritual_set_12QTextItemInt5width', self._valueOf(value),
    )

  @flags.SET
  def _setFlags(self, value: QTextItem.RenderFlags) -> None:
    """
    Writes Qt's data member 'QTextItem::RenderFlags QTextItemInt::flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextItem.RenderFlags):
      raise TypeException('flags', value, QTextItem.RenderFlags)
    #  writes the data member RenderFlags QTextItemInt::flags
    self.uglySide.call('ritual_set_12QTextItemInt5flags', value.value)

  @justified.SET
  def _setJustified(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextItemInt::justified'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('justified', value, bool)
    #  writes the data member bool QTextItemInt::justified
    self.uglySide.call('ritual_set_12QTextItemInt9justified', value)

  @underlineStyle.SET
  def _setUnderlineStyle(
      self,
      value: QTextCharFormat.UnderlineStyle,
  ) -> None:
    """
    Writes Qt's data member 'QTextCharFormat::UnderlineStyle
    QTextItemInt::underlineStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextCharFormat.UnderlineStyle):
      raise TypeException(
          'underlineStyle', value, QTextCharFormat.UnderlineStyle)
    #  writes the data member QTextCharFormat::UnderlineStyle
    #      QTextItemInt::underlineStyle
    self.uglySide.call(
        'ritual_set_12QTextItemInt14underlineStyle', value.value,
    )

  @num_chars.SET
  def _setNum_chars(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextItemInt::num_chars'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('num_chars', value, int)
    #  writes the data member int QTextItemInt::num_chars
    self.uglySide.call('ritual_set_12QTextItemInt9num_chars', value)

  @chars.SET
  def _setChars(self, value: QChar) -> None:
    """
    Writes Qt's data member 'const QChar * QTextItemInt::chars'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, (QChar, NoneType)):
      raise TypeException('chars', value, QChar, NoneType)
    #  writes the data member const QChar * QTextItemInt::chars
    self.uglySide.call(
        'ritual_set_12QTextItemInt5chars', self._addressOf(value),
    )

  @f.SET
  def _setF(self, value: QFont) -> None:
    """
    Writes Qt's data member 'const QFont * QTextItemInt::f'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, (QFont, NoneType)):
      raise TypeException('f', value, QFont, NoneType)
    #  writes the data member const QFont * QTextItemInt::f
    self.uglySide.call('ritual_set_12QTextItemInt1f', self._addressOf(value))

  @glyphs.SET
  def _setGlyphs(self, value: QGlyphLayout) -> None:
    """
    Writes Qt's data member 'QGlyphLayout QTextItemInt::glyphs'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QGlyphLayout
    if not isinstance(value, QGlyphLayout):
      raise TypeException('glyphs', value, QGlyphLayout)
    #  writes the data member QGlyphLayout QTextItemInt::glyphs
    self.uglySide.call(
        'ritual_set_12QTextItemInt6glyphs',
        self._valueOf(value, 'QGlyphLayout'),
    )

  @fontEngine.SET
  def _setFontEngine(self, value: QFontEngine) -> None:
    """
    Writes Qt's data member 'QFontEngine * QTextItemInt::fontEngine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFontEngine
    if not isinstance(value, (QFontEngine, NoneType)):
      raise TypeException('fontEngine', value, QFontEngine, NoneType)
    #  writes the data member QFontEngine * QTextItemInt::fontEngine
    self.uglySide.call(
        'ritual_set_12QTextItemInt10fontEngine', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextItemInt:
    """
    Gives a new QTextItemInt made by Qt's copy constructor: a C++
    QTextItemInt of its own, which Python owns, holding what this one holds.
    """
    return QTextItemInt(self)

  def __deepcopy__(self, memo: dict) -> QTextItemInt:
    """As '__copy__': C++ copies a QTextItemInt whole."""
    return QTextItemInt(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextItemInt::QTextItemInt()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextitemint.html#QTextItemInt
    """
    #  QTextItemInt::QTextItemInt()
    self._noteCreation(QTextItemInt, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTextItemIntC1Ev',
    ))

  @overload(QScriptItem, QFont)
  @overload(QScriptItem, NoneType)
  @overload(QScriptItem, QFont, QTextCharFormat)
  @overload(QScriptItem, NoneType, QTextCharFormat)
  def __init__(
      self,
      si: QScriptItem,
      font: Optional[QFont],
      format: Optional[QTextCharFormat] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTextItemInt::QTextItemInt(const
    QScriptItem &si, QFont *font, const QTextCharFormat &format)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextitemint.html#QTextItemInt

    Parameters
    ----------

    si : QScriptItem
      Passed on as a value: Qt reads the C++ QScriptItem, which stays
      Python's own.

    font : Optional[QFont]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    format : Optional[QTextCharFormat]
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own. May be left out, as in Qt: a new 'QTextCharFormat()' is
      then passed on.
    """
    #  QTextItemInt::QTextItemInt(const QScriptItem &si, QFont *font, const
    #      QTextCharFormat &format)
    if format is None:
      format = QTextCharFormat()
    self._noteCreation(QTextItemInt, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QTextItemIntC1ERK11QScriptItemP5QFontRK15QTextCharForma'
        't',
        self._valueOf(si), self._addressOf(font), self._valueOf(format),
    ))

  @overload(QGlyphLayout, QFont, QChar, int, QFontEngine)
  @overload(QGlyphLayout, QFont, QChar, int, NoneType)
  @overload(QGlyphLayout, QFont, NoneType, int, QFontEngine)
  @overload(QGlyphLayout, QFont, NoneType, int, NoneType)
  @overload(QGlyphLayout, NoneType, QChar, int, QFontEngine)
  @overload(QGlyphLayout, NoneType, QChar, int, NoneType)
  @overload(QGlyphLayout, NoneType, NoneType, int, QFontEngine)
  @overload(QGlyphLayout, NoneType, NoneType, int, NoneType)
  @overload(QGlyphLayout, QFont, QChar, int, QFontEngine, QTextCharFormat)
  @overload(QGlyphLayout, QFont, QChar, int, NoneType, QTextCharFormat)
  @overload(QGlyphLayout, QFont, NoneType, int, QFontEngine, QTextCharFormat)
  @overload(QGlyphLayout, QFont, NoneType, int, NoneType, QTextCharFormat)
  @overload(QGlyphLayout, NoneType, QChar, int, QFontEngine, QTextCharFormat)
  @overload(QGlyphLayout, NoneType, QChar, int, NoneType, QTextCharFormat)
  @overload(
      QGlyphLayout, NoneType, NoneType, int, QFontEngine, QTextCharFormat,
  )
  @overload(QGlyphLayout, NoneType, NoneType, int, NoneType, QTextCharFormat)
  def __init__(
      self,
      g: QGlyphLayout,
      font: Optional[QFont],
      chars: Optional[QChar],
      numChars: int,
      fe: Optional[QFontEngine],
      format: Optional[QTextCharFormat] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTextItemInt::QTextItemInt(const
    QGlyphLayout &g, QFont *font, const QChar *chars, int numChars,
    QFontEngine *fe, const QTextCharFormat &format)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextitemint.html#QTextItemInt

    Parameters
    ----------

    g : QGlyphLayout
      Passed on as a value: Qt reads the C++ QGlyphLayout, which stays
      Python's own.

    font : Optional[QFont]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    chars : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    numChars : int
      Passed on as it is.

    fe : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    format : Optional[QTextCharFormat]
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own. May be left out, as in Qt: a new 'QTextCharFormat()' is
      then passed on.
    """
    #  QTextItemInt::QTextItemInt(const QGlyphLayout &g, QFont *font, const
    #      QChar *chars, int numChars, QFontEngine *fe, const QTextCharFormat
    #      &format)
    if format is None:
      format = QTextCharFormat()
    self._noteCreation(QTextItemInt, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QTextItemIntC1ERK12QGlyphLayoutP5QFontPK5QChariP11QFont'
        'EngineRK15QTextCharFormat',
        self._valueOf(g, 'QGlyphLayout'), self._addressOf(font),
        self._addressOf(chars), numChars, self._addressOf(fe),
        self._valueOf(format),
    ))

  @overload(THIS)
  def __init__(self, other: QTextItemInt) -> None:
    """
    Notes what was given, for Qt's 'QTextItemInt::QTextItemInt(const
    QTextItemInt &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextitemint.html#QTextItemInt

    Parameters
    ----------

    other : QTextItemInt
      Passed on as a value: Qt reads the C++ QTextItemInt, which stays
      Python's own.
    """
    #  QTextItemInt::QTextItemInt(const QTextItemInt &other)
    self._noteCreation(QTextItemInt, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QTextItemIntC1ERKS_', self._valueOf(other),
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

  @overload(QScriptItem)
  def initWithScriptItem(self, si: QScriptItem) -> None:
    """
    Calls Qt's 'void QTextItemInt::initWithScriptItem(const QScriptItem
    &si)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextitemint.html#initWithScriptItem

    Parameters
    ----------

    si : QScriptItem
      Passed on as a value: Qt reads the C++ QScriptItem, which stays
      Python's own.
    """
    #  void QTextItemInt::initWithScriptItem(const QScriptItem &si)
    self.uglySide.call(
        'ritual_ZN12QTextItemInt18initWithScriptItemERK11QScriptItem',
        self._valueOf(si),
    )
