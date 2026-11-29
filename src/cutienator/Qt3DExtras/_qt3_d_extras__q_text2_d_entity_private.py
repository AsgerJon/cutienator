"""
Qt3DExtras::QText2DEntityPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtext2dentity_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::QText2DEntityPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QText2DEntityPrivate(Qt3DCore.QEntityPrivate):
  """
  The cute side of Qt's Qt3DExtras::QText2DEntityPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QText2DEntityPrivate.

  It is built on the cute 'Qt3DCore::QEntityPrivate', as Qt's
  Qt3DExtras::QText2DEntityPrivate is built on Qt's Qt3DCore::QEntityPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QText2DEntityPrivate that has a ritual
  and that Python can call so far, 3 names in all: 'q_func', 'setScene',
  'computeActualScale'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  Qt3DExtras::QText2DEntityPrivate that Python can read are attributes, 10 in
  all: 'm_currentGlyphRuns', 'm_glyphCache', 'm_font', 'm_scaledFont',
  'm_color', 'm_text', 'm_width', 'm_height', 'm_alignment', 'm_renderers';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::QText2DEntityPrivate::~QText2DEntityPrivate()': the
    destructor: Python never removes a C++ Qt3DExtras::QText2DEntityPrivate.
  - Qt's 'const QText2DEntity *Qt3DExtras::QText2DEntityPrivate::q_func()
    const': takes in Python what 'QText2DEntity
    *Qt3DExtras::QText2DEntityPrivate::q_func()' takes.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 3 leans on 'Qt3DExtras; 1 Qt's library
  has no name for it, and its code in Qt's source does not compile apart from
  its file.

  What to expect
  --------------

  - The C++ Qt3DExtras::QText2DEntityPrivate is created at the first use, not
    by 'Qt3DExtras::QText2DEntityPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QText2DEntityPrivate.
  - Each name of Qt's Qt3DExtras::QText2DEntityPrivate that has no cute
    function yet, '__init__', 'clearCurrentGlyphRuns', 'setCurrentGlyphRuns',
    'updateGlyphs', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside Qt3DExtras::QText2DEntityPrivate, each a
  #  class in here as in C++.

  class CacheEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DExtras::QText2DEntityPrivate::CacheEntry: a
    plain Python object standing in front of one C++
    Qt3DExtras::QText2DEntityPrivate::CacheEntry.

    C++ hands a Qt3DExtras::QText2DEntityPrivate::CacheEntry around as a
    copy, so every C++ Qt3DExtras::QText2DEntityPrivate::CacheEntry behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DExtras::QText2DEntityPrivate::CacheEntry yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's Qt3DExtras::QText2DEntityPrivate::CacheEntry that Python can read
    are attributes, 2 in all: 'glyphCache', 'count'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DExtras::QText2DEntityPrivate::CacheEntry::~CacheEntry()': the
      destructor: Python removes its C++
      Qt3DExtras::QText2DEntityPrivate::CacheEntry by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DExtras::QText2DEntityPrivate::CacheEntry is created at the
      first use, not by 'Qt3DExtras::QText2DEntityPrivate::CacheEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DExtras::QText2DEntityPrivate::CacheEntry back
      gives a copy the ritual made for Python, in a new cute
      Qt3DExtras::QText2DEntityPrivate::CacheEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DExtras::QText2DEntityPrivate::CacheEntry'

    #  Qt's '~Qt3DExtras::QText2DEntityPrivate::CacheEntry()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DExtras::QText2DEntityPrivate::CacheEntry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DExtras20QText2DEntityPrivate10CacheEntryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DExtras::QText2DEntityPrivate::CacheEntry,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    glyphCache = Field()
    count = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyphCache.GET
    def _getGlyphCache(
        self,
    ) -> Optional[Qt3DExtras.QDistanceFieldGlyphCache]:
      """
      Reads Qt's data member 'Qt3DExtras::QDistanceFieldGlyphCache *
      Qt3DExtras::QText2DEntityPrivate::CacheEntry::glyphCache'.
      """
      #  reads the data member QDistanceFieldGlyphCache *
      #      Qt3DExtras::QText2DEntityPrivate::CacheEntry::glyphCache
      address = self.uglySide.call(
          'ritual_get_10Qt3DExtras20QText2DEntityPrivate10CacheEntry10glyph'
          'Cache',
      )
      return Qt3DExtras.QDistanceFieldGlyphCache._cuteAt(address)

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int
      Qt3DExtras::QText2DEntityPrivate::CacheEntry::count'.
      """
      #  reads the data member int
      #      Qt3DExtras::QText2DEntityPrivate::CacheEntry::count
      return self.uglySide.call(
          'ritual_get_10Qt3DExtras20QText2DEntityPrivate10CacheEntry5count',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @glyphCache.SET
    def _setGlyphCache(
        self,
        value: Qt3DExtras.QDistanceFieldGlyphCache,
    ) -> None:
      """
      Writes Qt's data member 'Qt3DExtras::QDistanceFieldGlyphCache *
      Qt3DExtras::QText2DEntityPrivate::CacheEntry::glyphCache'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (Qt3DExtras.QDistanceFieldGlyphCache, NoneType)):
        raise TypeException(
            'glyphCache', value, Qt3DExtras.QDistanceFieldGlyphCache, NoneType)
      #  writes the data member QDistanceFieldGlyphCache *
      #      Qt3DExtras::QText2DEntityPrivate::CacheEntry::glyphCache
      self.uglySide.call(
          'ritual_set_10Qt3DExtras20QText2DEntityPrivate10CacheEntry10glyph'
          'Cache',
          self._addressOf(value),
      )

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      Qt3DExtras::QText2DEntityPrivate::CacheEntry::count'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int
      #      Qt3DExtras::QText2DEntityPrivate::CacheEntry::count
      self.uglySide.call(
          'ritual_set_10Qt3DExtras20QText2DEntityPrivate10CacheEntry5count',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CacheEntry:
      """
      Gives a new Qt3DExtras::QText2DEntityPrivate::CacheEntry made by Qt's
      copy constructor: a C++ Qt3DExtras::QText2DEntityPrivate::CacheEntry of
      its own, which Python owns, holding what this one holds.
      """
      return QText2DEntityPrivate.CacheEntry(self)

    def __deepcopy__(self, memo: dict) -> CacheEntry:
      """As '__copy__': C++ copies a Qt3DExtras::QText2DEntityPrivate::CacheEntry whole."""
      return QText2DEntityPrivate.CacheEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QText2DEntityPrivate::CacheEntry::CacheEntry()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qtext2dentityprivate-cacheentry.html
      """
      #  Qt3DExtras::QText2DEntityPrivate::CacheEntry::CacheEntry()
      self._noteCreation(
          QText2DEntityPrivate.CacheEntry, lambda: Rituals.call(
              'ritual_ZN10Qt3DExtras20QText2DEntityPrivate10CacheEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QText2DEntityPrivate.CacheEntry) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DExtras::QText2DEntityPrivate::CacheEntry::CacheEntry(const
      Qt3DExtras::QText2DEntityPrivate::CacheEntry &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dextras-qtext2dentityprivate-cacheentry.html

      Parameters
      ----------

      other : QText2DEntityPrivate.CacheEntry
        Passed on as a value: Qt reads the C++
        Qt3DExtras::QText2DEntityPrivate::CacheEntry, which stays Python's
        own.
      """
      #  Qt3DExtras::QText2DEntityPrivate::CacheEntry::CacheEntry(const
      #      Qt3DExtras::QText2DEntityPrivate::CacheEntry &other)
      self._noteCreation(
          QText2DEntityPrivate.CacheEntry, lambda: Rituals.call(
              'ritual_ZN10Qt3DExtras20QText2DEntityPrivate10CacheEntryC1ERK'
              'S1_',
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
  __qt_class__ = 'Qt3DExtras::QText2DEntityPrivate'

  #  A C++ Qt3DExtras::QText2DEntityPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QText2DEntityPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QText2DEntityPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_currentGlyphRuns = Field()
  m_glyphCache = Field()
  m_font = Field()
  m_scaledFont = Field()
  m_color = Field()
  m_text = Field()
  m_width = Field()
  m_height = Field()
  m_alignment = Field()
  m_renderers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentGlyphRuns.GET
  def _getM_currentGlyphRuns(self) -> QList[QGlyphRun]:
    """
    Reads Qt's data member 'QList<QGlyphRun>
    Qt3DExtras::QText2DEntityPrivate::m_currentGlyphRuns' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::QText2DEntityPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QGlyphRun>
    #      Qt3DExtras::QText2DEntityPrivate::m_currentGlyphRuns
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate18m_currentGlyphRuns',
    )
    from ..QtGui import QGlyphRun
    return QList[QGlyphRun]._cuteInside(address, self)

  @m_glyphCache.GET
  def _getM_glyphCache(
      self,
  ) -> Optional[Qt3DExtras.QDistanceFieldGlyphCache]:
    """
    Reads Qt's data member 'Qt3DExtras::QDistanceFieldGlyphCache *
    Qt3DExtras::QText2DEntityPrivate::m_glyphCache'.
    """
    #  reads the data member QDistanceFieldGlyphCache *
    #      Qt3DExtras::QText2DEntityPrivate::m_glyphCache
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate12m_glyphCache',
    )
    return Qt3DExtras.QDistanceFieldGlyphCache._cuteAt(address)

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont Qt3DExtras::QText2DEntityPrivate::m_font'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DExtras::QText2DEntityPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QFont Qt3DExtras::QText2DEntityPrivate::m_font
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate6m_font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_scaledFont.GET
  def _getM_scaledFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont
    Qt3DExtras::QText2DEntityPrivate::m_scaledFont' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QText2DEntityPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont
    #      Qt3DExtras::QText2DEntityPrivate::m_scaledFont
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate12m_scaledFont',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor Qt3DExtras::QText2DEntityPrivate::m_color'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DExtras::QText2DEntityPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QColor Qt3DExtras::QText2DEntityPrivate::m_color
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DExtras::QText2DEntityPrivate::m_text'.
    """
    #  reads the data member QString Qt3DExtras::QText2DEntityPrivate::m_text
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate6m_text',
    )

  @m_width.GET
  def _getM_width(self) -> float:
    """
    Reads Qt's data member 'float Qt3DExtras::QText2DEntityPrivate::m_width'.
    """
    #  reads the data member float Qt3DExtras::QText2DEntityPrivate::m_width
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate7m_width',
    )

  @m_height.GET
  def _getM_height(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QText2DEntityPrivate::m_height'.
    """
    #  reads the data member float Qt3DExtras::QText2DEntityPrivate::m_height
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate8m_height',
    )

  @m_alignment.GET
  def _getM_alignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment
    Qt3DExtras::QText2DEntityPrivate::m_alignment'.
    """
    #  reads the data member Qt::Alignment
    #      Qt3DExtras::QText2DEntityPrivate::m_alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate11m_alignment',
    ))

  @m_renderers.GET
  def _getM_renderers(self) -> QList[Qt3DExtras.DistanceFieldTextRenderer]:
    """
    Reads Qt's data member 'QList<Qt3DExtras::DistanceFieldTextRenderer *>
    Qt3DExtras::QText2DEntityPrivate::m_renderers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QText2DEntityPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<DistanceFieldTextRenderer *>
    #      Qt3DExtras::QText2DEntityPrivate::m_renderers
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QText2DEntityPrivate11m_renderers',
    )
    return QList[Qt3DExtras.DistanceFieldTextRenderer]._cuteInside(address, self)

  def computeActualScale(self) -> float:
    """
    Calls Qt's 'qreal Qt3DExtras::QText2DEntityPrivate::computeActualScale()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtext2dentityprivate.html
    """
    #  qreal Qt3DExtras::QText2DEntityPrivate::computeActualScale() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras20QText2DEntityPrivate18computeActualScaleEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentGlyphRuns.SET
  def _setM_currentGlyphRuns(self, value: QList[QGlyphRun]) -> None:
    """
    Writes Qt's data member 'QList<QGlyphRun>
    Qt3DExtras::QText2DEntityPrivate::m_currentGlyphRuns'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QGlyphRun
    if isinstance(value, (list, tuple)):
      value = QList[QGlyphRun](value)
    if not isinstance(value, QList[QGlyphRun]):
      raise TypeException('m_currentGlyphRuns', value, QList[QGlyphRun])
    #  writes the data member QList<QGlyphRun>
    #      Qt3DExtras::QText2DEntityPrivate::m_currentGlyphRuns
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate18m_currentGlyphRuns',
        self._valueOf(value),
    )

  @m_glyphCache.SET
  def _setM_glyphCache(
      self,
      value: Qt3DExtras.QDistanceFieldGlyphCache,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DExtras::QDistanceFieldGlyphCache *
    Qt3DExtras::QText2DEntityPrivate::m_glyphCache'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DExtras.QDistanceFieldGlyphCache, NoneType)):
      raise TypeException(
          'm_glyphCache', value, Qt3DExtras.QDistanceFieldGlyphCache, NoneType)
    #  writes the data member QDistanceFieldGlyphCache *
    #      Qt3DExtras::QText2DEntityPrivate::m_glyphCache
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate12m_glyphCache',
        self._addressOf(value),
    )

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont Qt3DExtras::QText2DEntityPrivate::m_font'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont Qt3DExtras::QText2DEntityPrivate::m_font
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate6m_font',
        self._valueOf(value),
    )

  @m_scaledFont.SET
  def _setM_scaledFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont
    Qt3DExtras::QText2DEntityPrivate::m_scaledFont'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_scaledFont', value, QFont)
    #  writes the data member QFont
    #      Qt3DExtras::QText2DEntityPrivate::m_scaledFont
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate12m_scaledFont',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    Qt3DExtras::QText2DEntityPrivate::m_color'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor
    #      Qt3DExtras::QText2DEntityPrivate::m_color
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate7m_color',
        self._valueOf(value),
    )

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DExtras::QText2DEntityPrivate::m_text'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString
    #      Qt3DExtras::QText2DEntityPrivate::m_text
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate6m_text', value,
    )

  @m_width.SET
  def _setM_width(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QText2DEntityPrivate::m_width'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_width', value, int, float)
    #  writes the data member float Qt3DExtras::QText2DEntityPrivate::m_width
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate7m_width', value,
    )

  @m_height.SET
  def _setM_height(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QText2DEntityPrivate::m_height'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_height', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QText2DEntityPrivate::m_height
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate8m_height', value,
    )

  @m_alignment.SET
  def _setM_alignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment
    Qt3DExtras::QText2DEntityPrivate::m_alignment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('m_alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment
    #      Qt3DExtras::QText2DEntityPrivate::m_alignment
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate11m_alignment',
        value.value,
    )

  @m_renderers.SET
  def _setM_renderers(
      self,
      value: QList[Qt3DExtras.DistanceFieldTextRenderer],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DExtras::DistanceFieldTextRenderer *>
    Qt3DExtras::QText2DEntityPrivate::m_renderers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DExtras.DistanceFieldTextRenderer](value)
    if not isinstance(value, QList[Qt3DExtras.DistanceFieldTextRenderer]):
      raise TypeException(
          'm_renderers', value, QList[Qt3DExtras.DistanceFieldTextRenderer])
    #  writes the data member QList<DistanceFieldTextRenderer *>
    #      Qt3DExtras::QText2DEntityPrivate::m_renderers
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QText2DEntityPrivate11m_renderers',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DCore.QScene'])
  @overload(NoneType)
  def setScene(self, scene: Optional[Qt3DCore.QScene]) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QText2DEntityPrivate::setScene(Qt3DCore::QScene *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtext2dentityprivate.html#setScene

    Parameters
    ----------

    scene : Optional[Qt3DCore.QScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DExtras::QText2DEntityPrivate::setScene(Qt3DCore::QScene
    #      *scene)
    self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QText2DEntityPrivate8setSceneEPN8Qt3DCore6Q'
        'SceneE',
        self._addressOf(scene),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'Qt3DExtras::QText2DEntityPrivate::QText2DEntityPrivate()': leans on
    'Qt3DExtras::QText2DEntityPrivate::m_glyphCacheInstances', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QText2DEntityPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'Qt3DExtras::QText2DEntityPrivate::QText2DEntityPrivate()': leans "
        "on 'Qt3DExtras::QText2DEntityPrivate::m_glyphCacheInstances', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def q_func(self) -> Optional[Qt3DExtras.QText2DEntity]:
    """
    Calls Qt's 'QText2DEntity *Qt3DExtras::QText2DEntityPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtext2dentityprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QText2DEntity]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QText2DEntity *Qt3DExtras::QText2DEntityPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QText2DEntityPrivate6q_funcEv',
    )
    return Qt3DExtras.QText2DEntity._cuteAt(address)

  @staticmethod
  def clearCurrentGlyphRuns(*__, **_) -> Never:
    """
    Qt's 'void Qt3DExtras::QText2DEntityPrivate::clearCurrentGlyphRuns()':
    leans on 'Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(QGlyphRun
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QText2DEntityPrivate.clearCurrentGlyphRuns' has no "
        "cute function yet. Qt's 'void "
        "Qt3DExtras::QText2DEntityPrivate::clearCurrentGlyphRuns()': leans "
        "on 'Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(QGlyphRun "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def setCurrentGlyphRuns(*__, **_) -> Never:
    """
    Qt's 'void Qt3DExtras::QText2DEntityPrivate::setCurrentGlyphRuns(const
    QList<QGlyphRun> &runs)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: use of undeclared
    identifier 'RenderData'; did you mean 'renderData'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QText2DEntityPrivate.setCurrentGlyphRuns' has no cute "
        "function yet. Qt's 'void "
        "Qt3DExtras::QText2DEntityPrivate::setCurrentGlyphRuns(const "
        "QList<QGlyphRun> &runs)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'RenderData'; did you mean 'renderData'?.")

  @staticmethod
  def updateGlyphs(*__, **_) -> Never:
    """
    Qt's 'void Qt3DExtras::QText2DEntityPrivate::updateGlyphs()': leans on
    'Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(QGlyphRun const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QText2DEntityPrivate.updateGlyphs' has no cute "
        "function yet. Qt's 'void "
        "Qt3DExtras::QText2DEntityPrivate::updateGlyphs()': leans on "
        "'Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(QGlyphRun "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
