"""
QBlittable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qblittable_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QBlittable to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from . import QFontEngine, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QSize
  from . import QColor, QFixedPoint, QImage, QPaintEngineState, QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QFixedPoint = WAIT['QFixedPoint']
  QPaintEngineState = WAIT['QPaintEngineState']
  QPixmap = WAIT['QPixmap']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBlittable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBlittable: a plain Python object standing in front
  of one C++ QBlittable.

  What exists
  -----------

  Every function of Qt's QBlittable that has a ritual and that Python can
  call so far, 13 names in all: 'd_func', 'capabilities', 'size', 'fillRect',
  'drawPixmap', 'alphaFillRect', 'drawPixmapOpacity', 'drawCachedGlyphs',
  'lock', 'unlock', 'isLocked', 'doLock', 'doUnlock'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QBlittable that
  Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBlittablePrivate *QBlittable::d_func() const': takes in
    Python what 'QBlittablePrivate *QBlittable::d_func()' takes.
  - Qt's 'QBlittable::~QBlittable()': the destructor: Python never removes a
    C++ QBlittable.
  - Qt's 'writes the data member QBlittablePrivate * QBlittable::d_ptr': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QBlittable is created at the first use, not by 'QBlittable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QBlittable.
  - A class of a program built on QBlittable writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QBlittable, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Capability(CuteFlags):
    """
    The flags enum 'QBlittable::Capability' of Qt, with the 10 names Qt gives
    in it. Qt names the type of its combinations 'QBlittable::Capabilities'.
    """

    SolidRectCapability = 0x1
    SourcePixmapCapability = 0x2
    SourceOverPixmapCapability = 0x4
    SourceOverScaledPixmapCapability = 0x8
    AlphaFillRectCapability = 0x10
    OpacityPixmapCapability = 0x20
    DrawScaledCachedGlyphsCapability = 0x40
    SubPixelGlyphsCapability = 0x80
    ComplexClipCapability = 0x100
    OutlineCapability = 0x1000

  Capabilities = Capability

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBlittable'

  #  A C++ QBlittable Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBlittable'

  #  The functions Qt calls itself that QBlittable is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'fillRect': (
          ('_ZN10QBlittable8fillRectERK6QRectFRK6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'drawPixmap': (
          ('_ZN10QBlittable10drawPixmapERK6QRectFRK7QPixmapS2_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QPixmap'),
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'alphaFillRect': (
          ('_ZN10QBlittable13alphaFillRectERK6QRectFRK6QColorN8QPainter15Co'
           'mpositionModeE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QColor'),
               ('int', 'enum', 'QtGui:QPainter.CompositionMode'),
           )),
      ),
      'drawPixmapOpacity': (
          ('_ZN10QBlittable17drawPixmapOpacityERK6QRectFRK7QPixmapS2_N8QPai'
           'nter15CompositionModeEd',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRectF'),
               ('address', 'value', 'QtGui:QPixmap'),
               ('address', 'value', 'QtCore:QRectF'),
               ('int', 'enum', 'QtGui:QPainter.CompositionMode'),
               ('double', 'number', ''),
           )),
      ),
      'drawCachedGlyphs': (
          ('_ZN10QBlittable16drawCachedGlyphsEPK17QPaintEngineStateN11QFont'
           'Engine11GlyphFormatEiPKjPK11QFixedPointPS3_',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QPaintEngineState'),
               ('int', 'enum', 'QtGui:QFontEngine.GlyphFormat'),
               ('int', 'number', ''),
               ('address', 'memory', ''),
               ('address', 'address', 'QtGui:QFixedPoint'),
               ('address', 'address', 'QtGui:QFontEngine'),
           )),
      ),
      'doLock': (
          ('_ZN10QBlittable6doLockEv',
           ('address', 'address', 'QtGui:QImage'),
           ()),
      ),
      'doUnlock': (
          ('_ZN10QBlittable8doUnlockEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBlittable, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QBlittablePrivate * QBlittable::d_ptr'.
    """
    #  reads the data member QBlittablePrivate * QBlittable::d_ptr
    return self.uglySide.call('ritual_get_10QBlittable5d_ptr')

  def capabilities(self) -> Capabilities:
    """
    Calls Qt's 'Capabilities QBlittable::capabilities() const'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#capabilities

    Returns
    -------

    Capabilities
      The value standing for the combination Qt gave back.
    """
    #  Capabilities QBlittable::capabilities() const
    return QBlittable.Capabilities(self.uglySide.call(
        'ritual_ZNK10QBlittable12capabilitiesEv',
    ))

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QBlittable::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QBlittable::size() const
    address = self.uglySide.call('ritual_ZNK10QBlittable4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def isLocked(self) -> bool:
    """
    Calls Qt's 'bool QBlittable::isLocked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#isLocked
    """
    #  bool QBlittable::isLocked() const
    return self.uglySide.call('ritual_ZNK10QBlittable8isLockedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize, Capabilities)
  def __init__(self, size: QSize, caps: Capabilities) -> None:
    """
    Notes what was given, for Qt's 'QBlittable::QBlittable(const QSize &size,
    Capabilities caps)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#QBlittable

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    caps : Capabilities
      Passed on as its number.
    """
    #  QBlittable::QBlittable(const QSize &size, Capabilities caps)
    self._noteCreation(QBlittable, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QBlittableC1ERK5QSize6QFlagsINS_10CapabilityEE',
        self._valueOf(size), caps.value,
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QBlittablePrivate *QBlittable::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QBlittablePrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QBlittablePrivate *QBlittable::d_func()
    return self.uglySide.call('ritual_ZN10QBlittable6d_funcEv')

  @overload(QRectF, QColor)
  @abstract
  def fillRect(self, rect: QRectF, color: QColor) -> None:
    """
    Qt's 'void QBlittable::fillRect(const QRectF &rect, const QColor
    &color)', an abstract method: a class built on QBlittable writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#fillRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """

  @overload(QRectF, QPixmap, QRectF)
  @abstract
  def drawPixmap(
      self,
      rect: QRectF,
      pixmap: QPixmap,
      subrect: QRectF,
  ) -> None:
    """
    Qt's 'void QBlittable::drawPixmap(const QRectF &rect, const QPixmap
    &pixmap, const QRectF &subrect)', an abstract method: a class built on
    QBlittable writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#drawPixmap

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    subrect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """

  @overload(QRectF, QColor, QPainter.CompositionMode)
  def alphaFillRect(
      self,
      rect: QRectF,
      color: QColor,
      cmode: QPainter.CompositionMode,
  ) -> None:
    """
    Calls Qt's 'void QBlittable::alphaFillRect(const QRectF &rect, const
    QColor &color, QPainter::CompositionMode cmode)'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#alphaFillRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    cmode : QPainter.CompositionMode
      Passed on as its number.
    """
    #  void QBlittable::alphaFillRect(const QRectF &rect, const QColor
    #      &color, QPainter::CompositionMode cmode)
    ritual = (
        'ritual_ZN10QBlittable13alphaFillRectERK6QRectFRK6QColorN8QPainter1'
        '5CompositionModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QBlittable13alphaFillRectERK6QRectFRK6QColorN8QPa'
          'inter15CompositionModeE')
    self.uglySide.call(
        ritual, self._valueOf(rect), self._valueOf(color), cmode.value,
    )

  @overload(QRectF, QPixmap, QRectF, QPainter.CompositionMode, float)
  def drawPixmapOpacity(
      self,
      rect: QRectF,
      pixmap: QPixmap,
      subrect: QRectF,
      cmode: QPainter.CompositionMode,
      opacity: float,
  ) -> None:
    """
    Calls Qt's 'void QBlittable::drawPixmapOpacity(const QRectF &rect, const
    QPixmap &pixmap, const QRectF &subrect, QPainter::CompositionMode cmode,
    qreal opacity)'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#drawPixmapOpacity

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    subrect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    cmode : QPainter.CompositionMode
      Passed on as its number.

    opacity : float
      Passed on as it is.
    """
    #  void QBlittable::drawPixmapOpacity(const QRectF &rect, const QPixmap
    #      &pixmap, const QRectF &subrect, QPainter::CompositionMode cmode,
    #      qreal opacity)
    ritual = (
        'ritual_ZN10QBlittable17drawPixmapOpacityERK6QRectFRK7QPixmapS2_N8Q'
        'Painter15CompositionModeEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QBlittable17drawPixmapOpacityERK6QRectFRK7QPixmap'
          'S2_N8QPainter15CompositionModeEd')
    self.uglySide.call(
        ritual,
        self._valueOf(rect), self._valueOf(pixmap), self._valueOf(subrect),
        cmode.value, opacity,
    )

  @overload(
      QPaintEngineState, QFontEngine.GlyphFormat, int, object, QFixedPoint,
      QFontEngine,
  )
  @overload(
      QPaintEngineState, QFontEngine.GlyphFormat, int, object, QFixedPoint,
      NoneType,
  )
  @overload(
      QPaintEngineState, QFontEngine.GlyphFormat, int, object, NoneType,
      QFontEngine,
  )
  @overload(
      QPaintEngineState, QFontEngine.GlyphFormat, int, object, NoneType,
      NoneType,
  )
  @overload(
      NoneType, QFontEngine.GlyphFormat, int, object, QFixedPoint,
      QFontEngine,
  )
  @overload(
      NoneType, QFontEngine.GlyphFormat, int, object, QFixedPoint, NoneType,
  )
  @overload(
      NoneType, QFontEngine.GlyphFormat, int, object, NoneType, QFontEngine,
  )
  @overload(
      NoneType, QFontEngine.GlyphFormat, int, object, NoneType, NoneType,
  )
  def drawCachedGlyphs(
      self,
      state: Optional[QPaintEngineState],
      glyphFormat: QFontEngine.GlyphFormat,
      numGlyphs: int,
      glyphs: object,
      positions: Optional[QFixedPoint],
      fontEngine: Optional[QFontEngine],
  ) -> bool:
    """
    Calls Qt's 'bool QBlittable::drawCachedGlyphs(const QPaintEngineState
    *state, QFontEngine::GlyphFormat glyphFormat, int numGlyphs, const
    glyph_t *glyphs, const QFixedPoint *positions, QFontEngine *fontEngine)'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#drawCachedGlyphs

    Parameters
    ----------

    state : Optional[QPaintEngineState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    glyphFormat : QFontEngine.GlyphFormat
      Passed on as its number.

    numGlyphs : int
      Passed on as it is.

    glyphs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    positions : Optional[QFixedPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fontEngine : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QBlittable::drawCachedGlyphs(const QPaintEngineState *state,
    #      QFontEngine::GlyphFormat glyphFormat, int numGlyphs, const glyph_t
    #      *glyphs, const QFixedPoint *positions, QFontEngine *fontEngine)
    glyphs = self._memoryOf(glyphs, ctypes.c_uint, False)
    ritual = (
        'ritual_ZN10QBlittable16drawCachedGlyphsEPK17QPaintEngineStateN11QF'
        'ontEngine11GlyphFormatEiPKjPK11QFixedPointPS3_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QBlittable16drawCachedGlyphsEPK17QPaintEngineStat'
          'eN11QFontEngine11GlyphFormatEiPKjPK11QFixedPointPS3_')
    return self.uglySide.call(
        ritual,
        self._addressOf(state), glyphFormat.value, numGlyphs, glyphs[0],
        self._addressOf(positions), self._addressOf(fontEngine),
    )

  def lock(self) -> Optional[QImage]:
    """
    Calls Qt's 'QImage *QBlittable::lock()'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#lock

    Returns
    -------

    Optional[QImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QImage *QBlittable::lock()
    address = self.uglySide.call('ritual_ZN10QBlittable4lockEv')
    from . import QImage
    return QImage._cuteAt(address)

  def unlock(self) -> None:
    """
    Calls Qt's 'void QBlittable::unlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#unlock
    """
    #  void QBlittable::unlock()
    self.uglySide.call('ritual_ZN10QBlittable6unlockEv')

  @abstract
  def doLock(self) -> Optional[QImage]:
    """
    Qt's 'QImage *QBlittable::doLock()', an abstract method: a class built on
    QBlittable writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#doLock

    Returns
    -------

    Optional[QImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def doUnlock(self) -> None:
    """
    Qt's 'void QBlittable::doUnlock()', an abstract method: a class built on
    QBlittable writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qblittable.html#doUnlock
    """
