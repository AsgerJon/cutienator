"""
QTextLineItemIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextLineItemIterator to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QTextLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QFixed, QScriptItem, QTextEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFixed = WAIT['QFixed']
  QPointF = WAIT['QPointF']
  QTextEngine = WAIT['QTextEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextLineItemIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextLineItemIterator: a plain Python object standing
  in front of one C++ QTextLineItemIterator.

  C++ hands a QTextLineItemIterator around as a copy, so every C++
  QTextLineItemIterator behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextLineItemIterator that has a ritual and that
  Python can call so far, 5 names in all: 'atEnd', 'atBeginning', 'next',
  'getSelectionBounds', 'isOutsideSelection'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QTextLineItemIterator that
  Python can read are attributes, 18 in all: 'eng', 'x', 'line', 'si',
  'lineNum', 'lineEnd', 'firstItem', 'lastItem', 'nItems', 'logicalItem',
  'item', 'itemLength', 'glyphsStart', 'glyphsEnd', 'itemStart', 'itemEnd',
  'itemWidth', 'selection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextLineItemIterator::~QTextLineItemIterator()': the destructor:
    Python removes its C++ QTextLineItemIterator by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QTextLineItemIterator is created at the first use, not by
    'QTextLineItemIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextLineItemIterator back gives a copy the ritual
    made for Python, in a new cute QTextLineItemIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextLineItemIterator'

  #  Qt's '~QTextLineItemIterator()'. Naming it makes this a value class:
  #  Python owns every C++ QTextLineItemIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QTextLineItemIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextLineItemIterator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  eng = Field()
  x = Field()
  line = Field()
  si = Field()
  lineNum = Field()
  lineEnd = Field()
  firstItem = Field()
  lastItem = Field()
  nItems = Field()
  logicalItem = Field()
  item = Field()
  itemLength = Field()
  glyphsStart = Field()
  glyphsEnd = Field()
  itemStart = Field()
  itemEnd = Field()
  itemWidth = Field()
  selection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @eng.GET
  def _getEng(self) -> Optional[QTextEngine]:
    """
    Reads Qt's data member 'QTextEngine * QTextLineItemIterator::eng'.
    """
    #  reads the data member QTextEngine * QTextLineItemIterator::eng
    address = self.uglySide.call('ritual_get_21QTextLineItemIterator3eng')
    from . import QTextEngine
    return QTextEngine._cuteAt(address)

  @x.GET
  def _getX(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextLineItemIterator::x' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QTextLineItemIterator. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFixed QTextLineItemIterator::x
    address = self.uglySide.call('ritual_get_21QTextLineItemIterator1x')
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @line.GET
  def _getLine(self) -> QScriptLine:
    """
    Reads Qt's data member 'const QScriptLine & QTextLineItemIterator::line'.
    """
    #  reads the data member const QScriptLine & QTextLineItemIterator::line
    address = self.uglySide.call('ritual_get_21QTextLineItemIterator4line')
    from . import QScriptLine
    return QScriptLine._cuteOwning(address)

  @si.GET
  def _getSi(self) -> Optional[QScriptItem]:
    """
    Reads Qt's data member 'QScriptItem * QTextLineItemIterator::si'.
    """
    #  reads the data member QScriptItem * QTextLineItemIterator::si
    address = self.uglySide.call('ritual_get_21QTextLineItemIterator2si')
    from . import QScriptItem
    return QScriptItem._cuteAt(address)

  @lineNum.GET
  def _getLineNum(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::lineNum'.
    """
    #  reads the data member const int QTextLineItemIterator::lineNum
    return self.uglySide.call('ritual_get_21QTextLineItemIterator7lineNum')

  @lineEnd.GET
  def _getLineEnd(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::lineEnd'.
    """
    #  reads the data member const int QTextLineItemIterator::lineEnd
    return self.uglySide.call('ritual_get_21QTextLineItemIterator7lineEnd')

  @firstItem.GET
  def _getFirstItem(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::firstItem'.
    """
    #  reads the data member const int QTextLineItemIterator::firstItem
    return self.uglySide.call('ritual_get_21QTextLineItemIterator9firstItem')

  @lastItem.GET
  def _getLastItem(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::lastItem'.
    """
    #  reads the data member const int QTextLineItemIterator::lastItem
    return self.uglySide.call('ritual_get_21QTextLineItemIterator8lastItem')

  @nItems.GET
  def _getNItems(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::nItems'.
    """
    #  reads the data member const int QTextLineItemIterator::nItems
    return self.uglySide.call('ritual_get_21QTextLineItemIterator6nItems')

  @logicalItem.GET
  def _getLogicalItem(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::logicalItem'.
    """
    #  reads the data member int QTextLineItemIterator::logicalItem
    return self.uglySide.call(
        'ritual_get_21QTextLineItemIterator11logicalItem',
    )

  @item.GET
  def _getItem(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::item'.
    """
    #  reads the data member int QTextLineItemIterator::item
    return self.uglySide.call('ritual_get_21QTextLineItemIterator4item')

  @itemLength.GET
  def _getItemLength(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::itemLength'.
    """
    #  reads the data member int QTextLineItemIterator::itemLength
    return self.uglySide.call(
        'ritual_get_21QTextLineItemIterator10itemLength',
    )

  @glyphsStart.GET
  def _getGlyphsStart(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::glyphsStart'.
    """
    #  reads the data member int QTextLineItemIterator::glyphsStart
    return self.uglySide.call(
        'ritual_get_21QTextLineItemIterator11glyphsStart',
    )

  @glyphsEnd.GET
  def _getGlyphsEnd(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::glyphsEnd'.
    """
    #  reads the data member int QTextLineItemIterator::glyphsEnd
    return self.uglySide.call('ritual_get_21QTextLineItemIterator9glyphsEnd')

  @itemStart.GET
  def _getItemStart(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::itemStart'.
    """
    #  reads the data member int QTextLineItemIterator::itemStart
    return self.uglySide.call('ritual_get_21QTextLineItemIterator9itemStart')

  @itemEnd.GET
  def _getItemEnd(self) -> int:
    """
    Reads Qt's data member 'int QTextLineItemIterator::itemEnd'.
    """
    #  reads the data member int QTextLineItemIterator::itemEnd
    return self.uglySide.call('ritual_get_21QTextLineItemIterator7itemEnd')

  @itemWidth.GET
  def _getItemWidth(self) -> QFixed:
    """
    Reads Qt's data member 'QFixed QTextLineItemIterator::itemWidth' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextLineItemIterator. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFixed QTextLineItemIterator::itemWidth
    address = self.uglySide.call(
        'ritual_get_21QTextLineItemIterator9itemWidth',
    )
    from . import QFixed
    return QFixed._cuteInside(address, self)

  @selection.GET
  def _getSelection(self) -> Optional[QTextLayout.FormatRange]:
    """
    Reads Qt's data member 'const QTextLayout::FormatRange *
    QTextLineItemIterator::selection'.
    """
    #  reads the data member const QTextLayout::FormatRange *
    #      QTextLineItemIterator::selection
    address = self.uglySide.call(
        'ritual_get_21QTextLineItemIterator9selection',
    )
    return QTextLayout.FormatRange._cuteAt(address)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QTextLineItemIterator::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlineitemiterator.html#atEnd
    """
    #  bool QTextLineItemIterator::atEnd() const
    return self.uglySide.call('ritual_ZNK21QTextLineItemIterator5atEndEv')

  def atBeginning(self) -> bool:
    """
    Calls Qt's 'bool QTextLineItemIterator::atBeginning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlineitemiterator.html#atBeginning
    """
    #  bool QTextLineItemIterator::atBeginning() const
    return self.uglySide.call(
        'ritual_ZNK21QTextLineItemIterator11atBeginningEv',
    )

  @overload(QFixed, QFixed)
  @overload(QFixed, NoneType)
  @overload(NoneType, QFixed)
  @overload(NoneType, NoneType)
  def getSelectionBounds(
      self,
      selectionX: Optional[QFixed],
      selectionWidth: Optional[QFixed],
  ) -> bool:
    """
    Calls Qt's 'bool QTextLineItemIterator::getSelectionBounds(QFixed
    *selectionX, QFixed *selectionWidth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlineitemiterator.html#getSelectionBounds

    Parameters
    ----------

    selectionX : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    selectionWidth : Optional[QFixed]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTextLineItemIterator::getSelectionBounds(QFixed *selectionX,
    #      QFixed *selectionWidth) const
    return self.uglySide.call(
        'ritual_ZNK21QTextLineItemIterator18getSelectionBoundsEP6QFixedS1_',
        self._addressOf(selectionX), self._addressOf(selectionWidth),
    )

  def isOutsideSelection(self) -> bool:
    """
    Calls Qt's 'bool QTextLineItemIterator::isOutsideSelection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlineitemiterator.html#isOutsideSelection
    """
    #  bool QTextLineItemIterator::isOutsideSelection() const
    return self.uglySide.call(
        'ritual_ZNK21QTextLineItemIterator18isOutsideSelectionEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @eng.SET
  def _setEng(self, value: QTextEngine) -> None:
    """
    Writes Qt's data member 'QTextEngine * QTextLineItemIterator::eng'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextEngine
    if not isinstance(value, (QTextEngine, NoneType)):
      raise TypeException('eng', value, QTextEngine, NoneType)
    #  writes the data member QTextEngine * QTextLineItemIterator::eng
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator3eng', self._addressOf(value),
    )

  @x.SET
  def _setX(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextLineItemIterator::x'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('x', value, QFixed)
    #  writes the data member QFixed QTextLineItemIterator::x
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator1x', self._valueOf(value),
    )

  @si.SET
  def _setSi(self, value: QScriptItem) -> None:
    """
    Writes Qt's data member 'QScriptItem * QTextLineItemIterator::si'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QScriptItem
    if not isinstance(value, (QScriptItem, NoneType)):
      raise TypeException('si', value, QScriptItem, NoneType)
    #  writes the data member QScriptItem * QTextLineItemIterator::si
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator2si', self._addressOf(value),
    )

  @logicalItem.SET
  def _setLogicalItem(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::logicalItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('logicalItem', value, int)
    #  writes the data member int QTextLineItemIterator::logicalItem
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator11logicalItem', value,
    )

  @item.SET
  def _setItem(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::item'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('item', value, int)
    #  writes the data member int QTextLineItemIterator::item
    self.uglySide.call('ritual_set_21QTextLineItemIterator4item', value)

  @itemLength.SET
  def _setItemLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::itemLength'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemLength', value, int)
    #  writes the data member int QTextLineItemIterator::itemLength
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator10itemLength', value,
    )

  @glyphsStart.SET
  def _setGlyphsStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::glyphsStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glyphsStart', value, int)
    #  writes the data member int QTextLineItemIterator::glyphsStart
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator11glyphsStart', value,
    )

  @glyphsEnd.SET
  def _setGlyphsEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::glyphsEnd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('glyphsEnd', value, int)
    #  writes the data member int QTextLineItemIterator::glyphsEnd
    self.uglySide.call('ritual_set_21QTextLineItemIterator9glyphsEnd', value)

  @itemStart.SET
  def _setItemStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::itemStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemStart', value, int)
    #  writes the data member int QTextLineItemIterator::itemStart
    self.uglySide.call('ritual_set_21QTextLineItemIterator9itemStart', value)

  @itemEnd.SET
  def _setItemEnd(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextLineItemIterator::itemEnd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemEnd', value, int)
    #  writes the data member int QTextLineItemIterator::itemEnd
    self.uglySide.call('ritual_set_21QTextLineItemIterator7itemEnd', value)

  @itemWidth.SET
  def _setItemWidth(self, value: QFixed) -> None:
    """
    Writes Qt's data member 'QFixed QTextLineItemIterator::itemWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFixed
    if not isinstance(value, QFixed):
      raise TypeException('itemWidth', value, QFixed)
    #  writes the data member QFixed QTextLineItemIterator::itemWidth
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator9itemWidth', self._valueOf(value),
    )

  @selection.SET
  def _setSelection(self, value: QTextLayout.FormatRange) -> None:
    """
    Writes Qt's data member 'const QTextLayout::FormatRange *
    QTextLineItemIterator::selection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QTextLayout.FormatRange, NoneType)):
      raise TypeException(
          'selection', value, QTextLayout.FormatRange, NoneType)
    #  writes the data member const QTextLayout::FormatRange *
    #      QTextLineItemIterator::selection
    self.uglySide.call(
        'ritual_set_21QTextLineItemIterator9selection',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextLineItemIterator:
    """
    Gives a new QTextLineItemIterator made by Qt's copy constructor: a C++
    QTextLineItemIterator of its own, which Python owns, holding what this
    one holds.
    """
    return QTextLineItemIterator(self)

  def __deepcopy__(self, memo: dict) -> QTextLineItemIterator:
    """As '__copy__': C++ copies a QTextLineItemIterator whole."""
    return QTextLineItemIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextEngine, int)
  @overload(NoneType, int)
  @overload(QTextEngine, int, QPointF)
  @overload(NoneType, int, QPointF)
  @overload(QTextEngine, int, QPointF, QTextLayout.FormatRange)
  @overload(QTextEngine, int, QPointF, NoneType)
  @overload(NoneType, int, QPointF, QTextLayout.FormatRange)
  @overload(NoneType, int, QPointF, NoneType)
  def __init__(
      self,
      eng: Optional[QTextEngine],
      lineNum: int,
      pos: Optional[QPointF] = None,
      _selection: Optional[QTextLayout.FormatRange] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTextLineItemIterator::QTextLineItemIterator(QTextEngine *eng, int
    lineNum, const QPointF &pos, const QTextLayout::FormatRange
    *_selection)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlineitemiterator.html#QTextLineItemIterator

    Parameters
    ----------

    eng : Optional[QTextEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    lineNum : int
      Passed on as it is.

    pos : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. May be left out, as in Qt: a new 'QPointF()' is then passed on.

    _selection : Optional[QTextLayout.FormatRange]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTextLineItemIterator::QTextLineItemIterator(QTextEngine *eng, int
    #      lineNum, const QPointF &pos, const QTextLayout::FormatRange
    #      *_selection)
    if pos is None:
      from ..QtCore import QPointF
      pos = QPointF()
    self._noteCreation(QTextLineItemIterator, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QTextLineItemIteratorC1EP11QTextEngineiRK7QPointFPKN11Q'
        'TextLayout11FormatRangeE',
        self._addressOf(eng), lineNum, self._valueOf(pos, 'QPointF'),
        self._addressOf(_selection),
    ))

  @overload(THIS)
  def __init__(self, other: QTextLineItemIterator) -> None:
    """
    Notes what was given, for Qt's
    'QTextLineItemIterator::QTextLineItemIterator(const QTextLineItemIterator
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextlineitemiterator.html#QTextLineItemIterator

    Parameters
    ----------

    other : QTextLineItemIterator
      Passed on as a value: Qt reads the C++ QTextLineItemIterator, which
      stays Python's own.
    """
    #  QTextLineItemIterator::QTextLineItemIterator(const
    #      QTextLineItemIterator &other)
    self._noteCreation(QTextLineItemIterator, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QTextLineItemIteratorC1ERKS_',
        self._valueOf(other),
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

  def next(self) -> Optional[QScriptItem]:
    """
    Calls Qt's 'QScriptItem &QTextLineItemIterator::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextlineitemiterator.html#next

    Returns
    -------

    Optional[QScriptItem]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QScriptItem &QTextLineItemIterator::next()
    address = self.uglySide.call('ritual_ZN21QTextLineItemIterator4nextEv')
    from . import QScriptItem
    return QScriptItem._cuteAt(address)
