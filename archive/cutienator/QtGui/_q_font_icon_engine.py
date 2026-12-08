"""
QFontIconEngine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfonticonengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFontIconEngine to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QIcon, QIconEngine

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QSize
  from . import QFont, QPainter, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFont = WAIT['QFont']
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFontIconEngine(QIconEngine):
  """
  The cute side of Qt's QFontIconEngine: a plain Python object standing in
  front of one C++ QFontIconEngine.

  It is built on the cute 'QIconEngine', as Qt's QFontIconEngine is built on
  Qt's QIconEngine, and has everything that class has.

  C++ hands a QFontIconEngine around as a copy, so every C++ QFontIconEngine
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QFontIconEngine that has a ritual and that Python
  can call so far, 12 names in all: 'iconName', 'isNull', 'key', 'clone',
  'availableSizes', 'actualSize', 'pixmap', 'scaledPixmap', 'paint',
  'string', 'glyph', 'calculateCacheKey'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QFontIconEngine that Python
  can read are attributes, 5 in all: 'm_iconName', 'm_iconFont', 'm_pixmap',
  'm_pixmapCacheKey', 'm_glyph'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFontIconEngine::~QFontIconEngine()': the destructor: Python
    removes its C++ QFontIconEngine by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QFontIconEngine is created at the first use, not by
    'QFontIconEngine(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontIconEngine back gives a copy the ritual made for
    Python, in a new cute QFontIconEngine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QIcon.Mode, QIcon.State)
  def calculateCacheKey(mode: QIcon.Mode, state: QIcon.State) -> int:
    """
    Calls Qt's 'quint64 QFontIconEngine::calculateCacheKey(QIcon::Mode mode,
    QIcon::State state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfonticonengine.html#calculateCacheKey

    Parameters
    ----------

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.
    """
    #  quint64 QFontIconEngine::calculateCacheKey(QIcon::Mode mode,
    #      QIcon::State state)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QFontIconEngine17calculateCacheKeyEN5QIcon4ModeENS0_5St'
        'ateE',
        mode.value, state.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontIconEngine'

  #  A C++ QFontIconEngine Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFontIconEngine'

  #  The functions Qt calls itself that QFontIconEngine is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'string': (
          ('_ZNK15QFontIconEngine6stringEv',
           ('address', 'text', ''),
           ()),
      ),
      'glyph': (
          ('_ZNK15QFontIconEngine5glyphEv',
           ('unsigned int', 'number', ''),
           ()),
      ),
  }

  #  Qt's '~QFontIconEngine()'. Naming it makes this a value class: Python
  #  owns every C++ QFontIconEngine behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QFontIconEngineD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFontIconEngine, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_iconName = Field()
  m_iconFont = Field()
  m_pixmap = Field()
  m_pixmapCacheKey = Field()
  m_glyph = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_iconName.GET
  def _getM_iconName(self) -> str:
    """
    Reads Qt's data member 'QString QFontIconEngine::m_iconName'.
    """
    #  reads the data member const QString QFontIconEngine::m_iconName
    return self.uglySide.call('ritual_get_15QFontIconEngine10m_iconName')

  @m_iconFont.GET
  def _getM_iconFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QFontIconEngine::m_iconFont'.
    """
    #  reads the data member const QFont QFontIconEngine::m_iconFont
    address = self.uglySide.call('ritual_get_15QFontIconEngine10m_iconFont')
    from . import QFont
    return QFont._cuteOwning(address)

  @m_pixmap.GET
  def _getM_pixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap QFontIconEngine::m_pixmap' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QFontIconEngine. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPixmap QFontIconEngine::m_pixmap
    address = self.uglySide.call('ritual_get_15QFontIconEngine8m_pixmap')
    from . import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_pixmapCacheKey.GET
  def _getM_pixmapCacheKey(self) -> int:
    """
    Reads Qt's data member 'quint64 QFontIconEngine::m_pixmapCacheKey'.
    """
    #  reads the data member quint64 QFontIconEngine::m_pixmapCacheKey
    return self.uglySide.call(
        'ritual_get_15QFontIconEngine16m_pixmapCacheKey',
    )

  @m_glyph.GET
  def _getM_glyph(self) -> int:
    """
    Reads Qt's data member 'glyph_t QFontIconEngine::m_glyph'.
    """
    #  reads the data member glyph_t QFontIconEngine::m_glyph
    return self.uglySide.call('ritual_get_15QFontIconEngine7m_glyph')

  def key(self) -> str:
    """
    Calls Qt's 'QString QFontIconEngine::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#key

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontIconEngine::key() const
    ritual = 'ritual_ZNK15QFontIconEngine3keyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QFontIconEngine3keyEv'
    return self.uglySide.call(ritual)

  def clone(self) -> Optional[QIconEngine]:
    """
    Calls Qt's 'QIconEngine *QFontIconEngine::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#clone

    Returns
    -------

    Optional[QIconEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIconEngine *QFontIconEngine::clone() const
    ritual = 'ritual_ZNK15QFontIconEngine5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QFontIconEngine5cloneEv'
    address = self.uglySide.call(ritual)
    return QIconEngine._cuteAt(address)

  def string(self) -> str:
    """
    Calls Qt's 'QString QFontIconEngine::string() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#string

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontIconEngine::string() const
    ritual = 'ritual_ZNK15QFontIconEngine6stringEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QFontIconEngine6stringEv'
    return self.uglySide.call(ritual)

  def glyph(self) -> int:
    """
    Calls Qt's 'glyph_t QFontIconEngine::glyph() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#glyph
    """
    #  glyph_t QFontIconEngine::glyph() const
    ritual = 'ritual_ZNK15QFontIconEngine5glyphEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QFontIconEngine5glyphEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pixmap.SET
  def _setM_pixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap QFontIconEngine::m_pixmap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_pixmap', value, QPixmap)
    #  writes the data member QPixmap QFontIconEngine::m_pixmap
    self.uglySide.call(
        'ritual_set_15QFontIconEngine8m_pixmap', self._valueOf(value),
    )

  @m_pixmapCacheKey.SET
  def _setM_pixmapCacheKey(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QFontIconEngine::m_pixmapCacheKey'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pixmapCacheKey', value, int)
    #  writes the data member quint64 QFontIconEngine::m_pixmapCacheKey
    self.uglySide.call(
        'ritual_set_15QFontIconEngine16m_pixmapCacheKey', value,
    )

  @m_glyph.SET
  def _setM_glyph(self, value: int) -> None:
    """
    Writes Qt's data member 'glyph_t QFontIconEngine::m_glyph'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_glyph', value, int)
    #  writes the data member glyph_t QFontIconEngine::m_glyph
    self.uglySide.call('ritual_set_15QFontIconEngine7m_glyph', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QFontIconEngine:
    """
    Gives a new QFontIconEngine made by Qt's copy constructor: a C++
    QFontIconEngine of its own, which Python owns, holding what this one
    holds.
    """
    return QFontIconEngine(self)

  def __deepcopy__(self, memo: dict) -> QFontIconEngine:
    """As '__copy__': C++ copies a QFontIconEngine whole."""
    return QFontIconEngine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, QFont)
  def __init__(self, iconName: str, font: QFont) -> None:
    """
    Notes what was given, for Qt's 'QFontIconEngine::QFontIconEngine(const
    QString &iconName, const QFont &font)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfonticonengine.html#QFontIconEngine

    Parameters
    ----------

    iconName : str
      Passed on as it is: a QString is made of it for the call.

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  QFontIconEngine::QFontIconEngine(const QString &iconName, const QFont
    #      &font)
    self._noteCreation(QFontIconEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QFontIconEngineC1ERK7QStringRK5QFont',
        iconName, self._valueOf(font),
    ))

  @overload(THIS)
  def __init__(self, other: QFontIconEngine) -> None:
    """
    Notes what was given, for Qt's 'QFontIconEngine::QFontIconEngine(const
    QFontIconEngine &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfonticonengine.html#QFontIconEngine

    Parameters
    ----------

    other : QFontIconEngine
      Passed on as a value: Qt reads the C++ QFontIconEngine, which stays
      Python's own.
    """
    #  QFontIconEngine::QFontIconEngine(const QFontIconEngine &other)
    self._noteCreation(QFontIconEngine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QFontIconEngineC1ERKS_', self._valueOf(other),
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

  def iconName(self) -> str:
    """
    Calls Qt's 'QString QFontIconEngine::iconName()'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#iconName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFontIconEngine::iconName()
    ritual = 'ritual_ZN15QFontIconEngine8iconNameEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QFontIconEngine8iconNameEv'
    return self.uglySide.call(ritual)

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QFontIconEngine::isNull()'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#isNull
    """
    #  bool QFontIconEngine::isNull()
    ritual = 'ritual_ZN15QFontIconEngine6isNullEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QFontIconEngine6isNullEv'
    return self.uglySide.call(ritual)

  @overload(QIcon.Mode, QIcon.State)
  def availableSizes(
      self,
      Mode: QIcon.Mode,
      State: QIcon.State,
  ) -> QList[QSize]:
    """
    Calls Qt's 'QList<QSize> QFontIconEngine::availableSizes(QIcon::Mode a0,
    QIcon::State a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfonticonengine.html#availableSizes

    Parameters
    ----------

    Mode : QIcon.Mode
      Passed on as its number.

    State : QIcon.State
      Passed on as its number.

    Returns
    -------

    QList[QSize]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSize> QFontIconEngine::availableSizes(QIcon::Mode a0,
    #      QIcon::State a1)
    ritual = (
        'ritual_ZN15QFontIconEngine14availableSizesEN5QIcon4ModeENS0_5State'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QFontIconEngine14availableSizesEN5QIcon4ModeENS0_'
          '5StateE')
    address = self.uglySide.call(ritual, Mode.value, State.value)
    from ..QtCore import QSize
    return QList[QSize]._cuteOwning(address)

  @overload(QSize, QIcon.Mode, QIcon.State)
  def actualSize(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> QSize:
    """
    Calls Qt's 'QSize QFontIconEngine::actualSize(const QSize &size,
    QIcon::Mode mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#actualSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QFontIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
    #      QIcon::State state)
    ritual = (
        'ritual_ZN15QFontIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5S'
        'tateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QFontIconEngine10actualSizeERK5QSizeN5QIcon4ModeE'
          'NS3_5StateE')
    address = self.uglySide.call(
        ritual, self._valueOf(size), mode.value, state.value,
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QSize, QIcon.Mode, QIcon.State)
  def pixmap(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QFontIconEngine::pixmap(const QSize &size,
    QIcon::Mode mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#pixmap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QFontIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
    #      QIcon::State state)
    ritual = (
        'ritual_ZN15QFontIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QFontIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5'
          'StateE')
    address = self.uglySide.call(
        ritual, self._valueOf(size), mode.value, state.value,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QSize, QIcon.Mode, QIcon.State, float)
  def scaledPixmap(
      self,
      size: QSize,
      mode: QIcon.Mode,
      state: QIcon.State,
      scale: float,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QFontIconEngine::scaledPixmap(const QSize &size,
    QIcon::Mode mode, QIcon::State state, qreal scale)'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#scaledPixmap

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.

    scale : float
      Passed on as it is.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QFontIconEngine::scaledPixmap(const QSize &size, QIcon::Mode
    #      mode, QIcon::State state, qreal scale)
    ritual = (
        'ritual_ZN15QFontIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_'
        '5StateEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QFontIconEngine12scaledPixmapERK5QSizeN5QIcon4Mod'
          'eENS3_5StateEd')
    address = self.uglySide.call(
        ritual, self._valueOf(size), mode.value, state.value, scale,
    )
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(QPainter, QRect, QIcon.Mode, QIcon.State)
  @overload(NoneType, QRect, QIcon.Mode, QIcon.State)
  def paint(
      self,
      painter: Optional[QPainter],
      rect: QRect,
      mode: QIcon.Mode,
      state: QIcon.State,
  ) -> None:
    """
    Calls Qt's 'void QFontIconEngine::paint(QPainter *painter, const QRect
    &rect, QIcon::Mode mode, QIcon::State state)'.

    Qt's own words: https://doc.qt.io/qt-6/qfonticonengine.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    mode : QIcon.Mode
      Passed on as its number.

    state : QIcon.State
      Passed on as its number.
    """
    #  void QFontIconEngine::paint(QPainter *painter, const QRect &rect,
    #      QIcon::Mode mode, QIcon::State state)
    ritual = (
        'ritual_ZN15QFontIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS'
        '5_5StateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QFontIconEngine5paintEP8QPainterRK5QRectN5QIcon4M'
          'odeENS5_5StateE')
    self.uglySide.call(
        ritual,
        self._addressOf(painter), self._valueOf(rect), mode.value,
        state.value,
    )
