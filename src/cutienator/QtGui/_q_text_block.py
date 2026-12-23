"""
QTextBlock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost, save
#  'iterator.__iter__', 'iterator.__next__', 'iterator.__doc__', '__iter__',
#  '__reversed__', '__contains__', '__doc__', written by hand on 2026-12-12,
#  and 'Iterator', written by hand on 2026-12-17, and '__doc__',
#  'iterator.fragment', 'iterator.__init__', 'layout', 'begin', 'end',
#  'next', 'previous', '__init__', '_cuteOwning', '_getHolders',
#  '_standAlone', written by hand on 2026-12-17, and '__doc__',
#  'iterator.fragment', 'iterator._findPlace', 'iterator._sayGone',
#  'iterator._fragmentOf', 'iterator.__eq__', '__eq__', 'iterator.__ne__',
#  '__ne__', 'isValid', 'begin', 'end', 'next', 'previous', '_findPlace',
#  '_iteratorAt', '_standAlone', '__init__', written by hand on 2026-12-17,
#  and 'textDirection', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QTextLayout
from ._text_part import TextPart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, List, Optional, Tuple

  from . import QTextBlockFormat, QTextBlockUserData, QTextCharFormat
  from . import QTextDocument, QTextFragment, QTextList
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextBlockUserData = WAIT['QTextBlockUserData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextBlock(TextPart, metaclass=MetaCute):
  """
  The cute side of Qt's QTextBlock: a plain Python object standing in front
  of one C++ QTextBlock.

  C++ hands a QTextBlock around as a copy, so every C++ QTextBlock behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextBlock that has a ritual and that Python can
  call so far, 38 names in all: 'isValid', '__eq__', '__ne__', '__lt__',
  'position', 'length', 'contains', 'layout', 'clearLayout', 'blockFormat',
  'blockFormatIndex', 'charFormat', 'charFormatIndex', 'textDirection',
  'text', 'textFormats', 'document', 'textList', 'userData', 'setUserData',
  'userState', 'setUserState', 'revision', 'setRevision', 'isVisible',
  'setVisible', 'blockNumber', 'firstLineNumber', 'setLineCount',
  'lineCount', 'begin', 'end', 'next', 'previous', 'fragmentIndex',
  '__iter__', '__reversed__', '__contains__'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextBlock &QTextBlock::operator=(const QTextBlock &o)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTextBlock::~QTextBlock()': the destructor: Python removes its C++
    QTextBlock by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 40 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QTextBlock is created at the first use, not by 'QTextBlock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextBlock back gives a copy the ritual made for
    Python, in a new cute QTextBlock.
  - 'for fragment in block' and 'reversed(block)' go through the fragments
    of the block, from the first and from the last, by Qt's own iterator
    and its operators '++' and '--': '__iter__' and '__reversed__', written
    by hand; see 'iterator.__next__'.
  - 'position in block' is Qt's 'contains', written by hand as
    '__contains__': whether the block holds the place in the document.
  - It goes with its document, which it holds; see 'TextPart'. Where Qt
    removes the document all the same, each use raises 'RuntimeError', and
    nothing reaches C++. Written by hand on 2026-12-17.
  - A block a change of the text took out of its document is noticed:
    'isValid()' says False then, and every other use but '==' and a copy
    raises 'RuntimeError', where Qt would read memory that is gone. A block
    that only moved goes on. Where the whole text is replaced, a block held
    may stand for one of the new text, as in C++: Qt gives its number to a
    new one.
  """

  #  The classes Qt writes inside QTextBlock, each a class in here as in C++.

  class iterator(TextPart, metaclass=MetaCute):
    """
    The cute side of Qt's QTextBlock::iterator: a plain Python object
    standing in front of one C++ QTextBlock::iterator.

    C++ hands a QTextBlock::iterator around as a copy, so every C++
    QTextBlock::iterator behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QTextBlock::iterator that has a ritual and that
    Python can call so far, 6 names in all: 'fragment', 'atEnd', '__eq__',
    '__ne__', '__iter__', '__next__'. It can be made from Python, in 2 ways;
    see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'iterator QTextBlock::iterator::operator++(int a0)': the step of
      'operator++()', which '__next__' takes, giving a copy of the iterator
      from before it, which Python has no use for.
    - Qt's 'iterator QTextBlock::iterator::operator--(int a0)': the step of
      'operator--()', which 'QTextBlock.__reversed__' takes, giving a copy
      of the iterator from before it, which Python has no use for.
    - Qt's 'QTextBlock::iterator::~iterator()': the destructor: Python
      removes its C++ QTextBlock::iterator by it, and has no other use for
      it.

    What has no ritual
    ------------------

    1 of the 12 functions Qt declares: 1 not a gap.

    What to expect
    --------------

    - The C++ QTextBlock::iterator is created at the first use, not by
      'QTextBlock::iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextBlock::iterator back gives a copy the ritual
      made for Python, in a new cute QTextBlock::iterator.
    - The iterator is an iterator of Python, written by hand: 'next(it)'
      gives the fragment it stands at and steps it on by Qt's
      'operator++()', and raises 'StopIteration' at the end of the block;
      'QTextBlock.__reversed__' steps back by Qt's 'operator--()'. Python
      has no operator of its own for either step.
    - Where a change of the text has taken out the piece it stands at, or
      joined it with the one before, each use but '==' and a copy raises
      'RuntimeError'; see 'TextPart'. 'for fragment in block' steps on
      before the body of the loop runs, and may change each fragment there.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextBlock::iterator'

    #  Qt's '~QTextBlock::iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QTextBlock::iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QTextBlock8iteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def fragment(self) -> QTextFragment:
      """
      Calls Qt's 'QTextFragment QTextBlock::iterator::fragment() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextblock-iterator.html#fragment

      Returns
      -------

      QTextFragment
        A new cute QTextFragment around the copy Qt gave back. Python owns
        it.

      Raises
      ------

      RuntimeError
        The iterator stands at the end of its block: Qt would read on into
        the next ones there, or nowhere.
      """
      #  QTextFragment QTextBlock::iterator::fragment() const
      ugly = self.uglySide
      if ugly.call('ritual_ZNK10QTextBlock8iterator5atEndEv'):
        raise RuntimeError("The iterator stands at the end of its block, "
                           "where there is no fragment.")
      return self._fragmentOf(ugly)

    def atEnd(self) -> bool:
      """
      Calls Qt's 'bool QTextBlock::iterator::atEnd() const'.

      Qt's own words: https://doc.qt.io/qt-6/qtextblock-iterator.html#atEnd
      """
      #  bool QTextBlock::iterator::atEnd() const
      return self.uglySide.call('ritual_ZNK10QTextBlock8iterator5atEndEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> iterator:
      """
      Gives a new QTextBlock::iterator made by Qt's copy constructor: a C++
      QTextBlock::iterator of its own, which Python owns, holding what this
      one holds.
      """
      return QTextBlock.iterator(self)

    def __deepcopy__(self, memo: dict) -> iterator:
      """As '__copy__': C++ copies a QTextBlock::iterator whole."""
      return QTextBlock.iterator(self)

    def __iter__(self) -> QTextBlock.iterator:
      """
      Gives the iterator itself, as every iterator of Python does, so that
      'for fragment in block.begin(): ...' goes through the fragments from
      where it stands. Written by hand.
      """
      return self

    def __next__(self) -> QTextFragment:
      """
      Gives the fragment the iterator stands at, and steps it on to the
      next by Qt's 'iterator &QTextBlock::iterator::operator++()', as C++
      reads 'it.fragment()' and then writes '++it'. At the end of the
      block, where 'atEnd()' is true, it raises 'StopIteration' and does
      not step: Qt's operator steps past the end to no fragment at all.
      Written by hand, on the ritual RitualGenerator writes of Qt's
      operator. Qt's 'operator++(int)' is the same step, giving a copy of
      the iterator from before it, which Python has no use for: what
      'next(it)' gives is the fragment of that place.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextblock-iterator.html#operator++

      Returns
      -------

      QTextFragment
        A new cute QTextFragment around the copy Qt gave back. Python owns
        it.

      Raises
      ------

      StopIteration
        The iterator stands at the end of its block.
      """
      ugly = self.uglySide
      if ugly.call('ritual_ZNK10QTextBlock8iterator5atEndEv'):
        raise StopIteration
      fragment = self._fragmentOf(ugly)
      #  iterator &QTextBlock::iterator::operator++(), which gives the
      #  address of this very iterator back.
      ugly.call('ritual_ZN10QTextBlock8iteratorppEv')
      return fragment

    def _findPlace(self, ugly: Any) -> bool:
      """
      Looks for the piece of text the iterator stands at, and for the end of
      its block, as 'TextPart._findPlace'. Written by hand on 2026-12-17.
      """
      ends = self.__place_ends__
      if ends is None:
        return True
      return self._notePlace(ugly.call(
          'ritual_cute_text_iterator_find', ends[0], ends[1],
          self.__place_found__,
      ))

    def _sayGone(self) -> str:
      """Gives the words of 'TextPart', and what to do. Written by hand on
      2026-12-17."""
      return ("%s Step it on before the text is changed, as 'for fragment "
              "in block' does." % super()._sayGone())

    def _fragmentOf(self, ugly: Any) -> QTextFragment:
      """
      Gives the fragment the iterator stands at, which is there, and notes
      between which two places of the text it lies: Qt's QTextFragment tells
      neither. Written by hand on 2026-12-17.

      Parameters
      ----------

      ugly : Any
        The Ugly of the iterator, looked for already.

      Returns
      -------

      QTextFragment
        A new cute QTextFragment around the copy Qt gave back.
      """
      address = ugly.call('ritual_ZNK10QTextBlock8iterator8fragmentEv')
      from . import QTextFragment
      fragment = QTextFragment._cutePart(address, *self.__goes_with__)
      ends = fragment.__place_ends__ = fragment._createEnds()
      ugly.call('ritual_cute_text_iterator_ends_to', ends[1])
      fragment.__place_found__ = self.__place_found__
      return fragment

    @overload(THIS)
    def __eq__(self, o: QTextBlock.iterator) -> bool:
      """
      Calls Qt's 'bool QTextBlock::iterator::operator==(const iterator &o)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextblock-iterator.html#operator==

      Parameters
      ----------

      o : QTextBlock.iterator
        Passed on as a value: Qt reads the C++ QTextBlock::iterator, which
        stays Python's own.
      """
      #  bool QTextBlock::iterator::operator==(const iterator &o) const
      return self._compareBare(
          'ritual_ZNK10QTextBlock8iteratoreqERKS0_', o)

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, o: QTextBlock.iterator) -> bool:
      """
      Calls Qt's 'bool QTextBlock::iterator::operator!=(const iterator &o)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextblock-iterator.html#operator!=

      Parameters
      ----------

      o : QTextBlock.iterator
        Passed on as a value: Qt reads the C++ QTextBlock::iterator, which
        stays Python's own.
      """
      #  bool QTextBlock::iterator::operator!=(const iterator &o) const
      return self._compareBare(
          'ritual_ZNK10QTextBlock8iteratorneERKS0_', o)

    @overload.fallback
    def __ne__(self, *args: object) -> object:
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
      Notes what was given, for Qt's 'QTextBlock::iterator::iterator()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextblock-iterator.html#iterator
      """
      #  QTextBlock::iterator::iterator()
      self._noteCreation(QTextBlock.iterator, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QTextBlock8iteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextBlock.iterator) -> None:
      """
      Calls Qt's 'QTextBlock::iterator::iterator(const QTextBlock::iterator
      &other)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextblock-iterator.html#iterator

      Parameters
      ----------

      other : QTextBlock.iterator
        Passed on as a value: Qt reads the C++ QTextBlock::iterator, which
        stays Python's own.
      """
      self._copyPlace(other)
      #  QTextBlock::iterator::iterator(const QTextBlock::iterator &other)
      self._noteCreation(QTextBlock.iterator, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QTextBlock8iteratorC1ERKS0_',
          other._getBareSide().getAddress(),
      ))
      self._getBareSide()

  #  Qt's other name for it: 'typedef iterator Iterator;'.
  Iterator = iterator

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
  __qt_class__ = 'QTextBlock'

  #  Qt's '~QTextBlock()'. Naming it makes this a value class: Python owns
  #  every C++ QTextBlock behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QTextBlockD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTextBlock::isValid() const', once the block was found
    in its document; False where a change of the text took it out, which Qt
    alone does not notice.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#isValid
    """
    #  bool QTextBlock::isValid() const
    return self._isThere() and self._getBareSide().call(
        'ritual_ZNK10QTextBlock7isValidEv')

  def position(self) -> int:
    """
    Calls Qt's 'int QTextBlock::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#position
    """
    #  int QTextBlock::position() const
    return self.uglySide.call('ritual_ZNK10QTextBlock8positionEv')

  def length(self) -> int:
    """
    Calls Qt's 'int QTextBlock::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#length
    """
    #  int QTextBlock::length() const
    return self.uglySide.call('ritual_ZNK10QTextBlock6lengthEv')

  @overload(int)
  def contains(self, position: int) -> bool:
    """
    Calls Qt's 'bool QTextBlock::contains(int position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#contains

    Parameters
    ----------

    position : int
      Passed on as it is.
    """
    #  bool QTextBlock::contains(int position) const
    return self.uglySide.call('ritual_ZNK10QTextBlock8containsEi', position)

  def layout(self) -> Optional[QTextLayout]:
    """
    Calls Qt's 'QTextLayout *QTextBlock::layout() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#layout

    Returns
    -------

    Optional[QTextLayout]
      The cute object standing for what Qt gave back, the same one as long
      as a program holds it. None when Qt gave back no object. Qt removes the
      layout with the block, as when the document gets another text: each use
      raises 'RuntimeError' then.
    """
    #  QTextLayout *QTextBlock::layout() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock6layoutEv')
    if address is None:
      return None
    return QTextLayout._cuteOf(address, self)

  def blockFormat(self) -> QTextBlockFormat:
    """
    Calls Qt's 'QTextBlockFormat QTextBlock::blockFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#blockFormat

    Returns
    -------

    QTextBlockFormat
      A new cute QTextBlockFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextBlockFormat QTextBlock::blockFormat() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock11blockFormatEv')
    from . import QTextBlockFormat
    return QTextBlockFormat._cuteOwning(address)

  def blockFormatIndex(self) -> int:
    """
    Calls Qt's 'int QTextBlock::blockFormatIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#blockFormatIndex
    """
    #  int QTextBlock::blockFormatIndex() const
    return self.uglySide.call('ritual_ZNK10QTextBlock16blockFormatIndexEv')

  def charFormat(self) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat QTextBlock::charFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#charFormat

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QTextBlock::charFormat() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock10charFormatEv')
    from . import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)

  def charFormatIndex(self) -> int:
    """
    Calls Qt's 'int QTextBlock::charFormatIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#charFormatIndex
    """
    #  int QTextBlock::charFormatIndex() const
    return self.uglySide.call('ritual_ZNK10QTextBlock15charFormatIndexEv')

  def textDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QTextBlock::textDirection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#textDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    if not QTextBlock.isValid(self):
      #  As for a text with no letters: Qt reads the text without a look.
      return Qt.LayoutDirection.LeftToRight
    #  Qt::LayoutDirection QTextBlock::textDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK10QTextBlock13textDirectionEv',
    ))

  def text(self) -> str:
    """
    Calls Qt's 'QString QTextBlock::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextBlock::text() const
    return self.uglySide.call('ritual_ZNK10QTextBlock4textEv')

  def textFormats(self) -> QList[QTextLayout.FormatRange]:
    """
    Calls Qt's 'QList<QTextLayout::FormatRange> QTextBlock::textFormats()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#textFormats

    Returns
    -------

    QList[QTextLayout.FormatRange]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QTextLayout::FormatRange> QTextBlock::textFormats() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock11textFormatsEv')
    return QList[QTextLayout.FormatRange]._cuteOwning(address)

  def document(self) -> Optional[QTextDocument]:
    """
    Calls Qt's 'const QTextDocument *QTextBlock::document() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#document

    Returns
    -------

    Optional[QTextDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QTextDocument *QTextBlock::document() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock8documentEv')
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  def textList(self) -> Optional[QTextList]:
    """
    Calls Qt's 'QTextList *QTextBlock::textList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#textList

    Returns
    -------

    Optional[QTextList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextList *QTextBlock::textList() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock8textListEv')
    from . import QTextList
    return QTextList._cuteAt(address)

  def userData(self) -> Optional[QTextBlockUserData]:
    """
    Calls Qt's 'QTextBlockUserData *QTextBlock::userData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#userData

    Returns
    -------

    Optional[QTextBlockUserData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextBlockUserData *QTextBlock::userData() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock8userDataEv')
    from . import QTextBlockUserData
    return QTextBlockUserData._cuteAt(address)

  def userState(self) -> int:
    """
    Calls Qt's 'int QTextBlock::userState() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#userState
    """
    #  int QTextBlock::userState() const
    return self.uglySide.call('ritual_ZNK10QTextBlock9userStateEv')

  def revision(self) -> int:
    """
    Calls Qt's 'int QTextBlock::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#revision
    """
    #  int QTextBlock::revision() const
    return self.uglySide.call('ritual_ZNK10QTextBlock8revisionEv')

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool QTextBlock::isVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#isVisible
    """
    #  bool QTextBlock::isVisible() const
    return self.uglySide.call('ritual_ZNK10QTextBlock9isVisibleEv')

  def blockNumber(self) -> int:
    """
    Calls Qt's 'int QTextBlock::blockNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#blockNumber
    """
    #  int QTextBlock::blockNumber() const
    return self.uglySide.call('ritual_ZNK10QTextBlock11blockNumberEv')

  def firstLineNumber(self) -> int:
    """
    Calls Qt's 'int QTextBlock::firstLineNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#firstLineNumber
    """
    #  int QTextBlock::firstLineNumber() const
    return self.uglySide.call('ritual_ZNK10QTextBlock15firstLineNumberEv')

  def lineCount(self) -> int:
    """
    Calls Qt's 'int QTextBlock::lineCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#lineCount
    """
    #  int QTextBlock::lineCount() const
    return self.uglySide.call('ritual_ZNK10QTextBlock9lineCountEv')

  def begin(self) -> iterator:
    """
    Calls Qt's 'iterator QTextBlock::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#begin

    Returns
    -------

    iterator
      A new cute QTextBlock::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QTextBlock::begin() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock5beginEv')
    return self._iteratorAt(address)

  def end(self) -> iterator:
    """
    Calls Qt's 'iterator QTextBlock::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#end

    Returns
    -------

    iterator
      A new cute QTextBlock::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QTextBlock::end() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock3endEv')
    return self._iteratorAt(address)

  def next(self) -> QTextBlock:
    """
    Calls Qt's 'QTextBlock QTextBlock::next() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#next

    Returns
    -------

    QTextBlock
      A new cute QTextBlock around the copy Qt gave back. Python owns it.
    """
    #  QTextBlock QTextBlock::next() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock4nextEv')
    other = QTextBlock._cutePart(address, *self._getHolders())
    if self.__place_found__ is not None:
      other.__place_found__ = max(self.__place_found__ + 1, 0)
    return other

  def previous(self) -> QTextBlock:
    """
    Calls Qt's 'QTextBlock QTextBlock::previous() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#previous

    Returns
    -------

    QTextBlock
      A new cute QTextBlock around the copy Qt gave back. Python owns it.
    """
    #  QTextBlock QTextBlock::previous() const
    address = self.uglySide.call('ritual_ZNK10QTextBlock8previousEv')
    other = QTextBlock._cutePart(address, *self._getHolders())
    if self.__place_found__ is not None:
      other.__place_found__ = max(self.__place_found__ - 1, 0)
    return other

  def fragmentIndex(self) -> int:
    """
    Calls Qt's 'int QTextBlock::fragmentIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#fragmentIndex
    """
    #  int QTextBlock::fragmentIndex() const
    return self.uglySide.call('ritual_ZNK10QTextBlock13fragmentIndexEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextBlockUserData)
  @overload(NoneType)
  def setUserData(self, data: Optional[QTextBlockUserData]) -> None:
    """
    Calls Qt's 'void QTextBlock::setUserData(QTextBlockUserData *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#setUserData

    Parameters
    ----------

    data : Optional[QTextBlockUserData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextBlock::setUserData(QTextBlockUserData *data)
    self.uglySide.call(
        'ritual_ZN10QTextBlock11setUserDataEP18QTextBlockUserData',
        self._addressOf(data),
    )

  @overload(int)
  def setUserState(self, state: int) -> None:
    """
    Calls Qt's 'void QTextBlock::setUserState(int state)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#setUserState

    Parameters
    ----------

    state : int
      Passed on as it is.
    """
    #  void QTextBlock::setUserState(int state)
    self.uglySide.call('ritual_ZN10QTextBlock12setUserStateEi', state)

  @overload(int)
  def setRevision(self, rev: int) -> None:
    """
    Calls Qt's 'void QTextBlock::setRevision(int rev)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#setRevision

    Parameters
    ----------

    rev : int
      Passed on as it is.
    """
    #  void QTextBlock::setRevision(int rev)
    self.uglySide.call('ritual_ZN10QTextBlock11setRevisionEi', rev)

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QTextBlock::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QTextBlock::setVisible(bool visible)
    self.uglySide.call('ritual_ZN10QTextBlock10setVisibleEb', visible)

  @overload(int)
  def setLineCount(self, count: int) -> None:
    """
    Calls Qt's 'void QTextBlock::setLineCount(int count)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#setLineCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QTextBlock::setLineCount(int count)
    self.uglySide.call('ritual_ZN10QTextBlock12setLineCountEi', count)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOwning(cls, address: int) -> QTextBlock:
    """
    Gives a new cute object around a copy a ritual has just made for Python,
    as 'CuteMixin._cuteOwning', which every function giving a block ends
    with. It holds the document of the block, which Qt tells; see 'TextPart'.
    Written by hand on 2026-12-17.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    Returns
    -------

    QTextBlock
      The cute object.
    """
    cuteSide = super()._cuteOwning(address)
    cuteSide._getHolders()
    return cuteSide

  def _getHolders(self) -> Tuple[Any, ...]:
    """
    Gives what the block goes with: its document, or nothing for one of no
    document. Qt is asked where nobody noted it, as for a block Qt lends a
    function of Python for a call, and where in it the block is: from then on
    it is looked for before each use. Written by hand on 2026-12-17.
    """
    if not self.__goes_with__:
      ugly = self._getBareSide()
      #  const QTextDocument *QTextBlock::document() const
      address = ugly.call('ritual_ZNK10QTextBlock8documentEv')
      if address is not None:
        from . import QTextDocument
        self.__goes_with__ = (QTextDocument._cuteAt(address),)
        if self.__place_found__ is None:
          #  int QTextBlock::blockNumber() const, which is -1 for none.
          self.__place_found__ = max(
              ugly.call('ritual_ZNK10QTextBlock11blockNumberEv'), 0)
    return self.__goes_with__

  def _findPlace(self, ugly: Any) -> bool:
    """
    Looks for the block in its document, as 'TextPart._findPlace'. Written by
    hand on 2026-12-17.
    """
    number = self.__place_found__
    if number is None:
      return True
    return self._notePlace(ugly.call('ritual_cute_text_block_find', number))

  def _iteratorAt(self, address: int) -> iterator:
    """
    Gives the cute iterator around one Qt has just given of this block, and
    notes where the block ends, which no iterator of Qt tells. Written by
    hand on 2026-12-17.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    Returns
    -------

    iterator
      The cute object, which goes with the document of the block.
    """
    out = QTextBlock.iterator._cutePart(address, *self._getHolders())
    if out.__goes_with__:
      ends = out._createEnds()
      if self._getBareSide().call('ritual_cute_text_block_end_to', ends[1]):
        out.__place_ends__ = ends
        out.__place_found__ = self.__place_found__
    return out

  def _standAlone(self, name: str) -> None:
    """
    Has a block Qt lent for a call, which the program kept, stand for a copy
    of its own, as 'CuteMixin._standAlone', and hold its document. Written by
    hand on 2026-12-17.

    Parameters
    ----------

    name : str
      The name of the function Qt called, for the message.
    """
    #  Looked for from the first block on: the text may have been changed
    #  within the call, and 'blockNumber' reads a block without a look.
    self.__place_found__ = self.__place_found__ or 0
    self._getHolders()
    if self._isThere():
      super()._standAlone(name)
      return
    #  It went within the call. A copy of it reads nothing of the text, and
    #  'isValid()' says of that what there is to say.
    ugly = QTextBlock(self)._getBareSide()
    ugly.setCuteSide(self)
    self.__ugly_side__ = ugly

  def __copy__(self) -> QTextBlock:
    """
    Gives a new QTextBlock made by Qt's copy constructor: a C++ QTextBlock of
    its own, which Python owns, holding what this one holds.
    """
    return QTextBlock(self)

  def __deepcopy__(self, memo: dict) -> QTextBlock:
    """As '__copy__': C++ copies a QTextBlock whole."""
    return QTextBlock(self)

  def __iter__(self) -> QTextBlock.iterator:
    """
    Gives an iterator standing at the first fragment of the block, as Qt's
    'begin()' gives it: 'for fragment in block: ...' goes through the
    fragments in their order, as C++ goes from 'begin()' while '!atEnd()',
    reading 'fragment()' and writing '++it'; see 'iterator.__next__'. No
    fragment for a block that is not valid. Written by hand.
    """
    return self.begin()

  def __reversed__(self) -> Iterator[QTextFragment]:
    """
    Gives the fragments of the block from the last to the first, as C++
    goes from 'end()' back to 'begin()' by Qt's 'iterator
    &QTextBlock::iterator::operator--()', reading 'fragment()' after each
    step. The whole way back is gone at the call, each fragment a new cute
    QTextFragment around a copy Python owns, so a change of the document
    after it changes none of them. Qt's 'operator--(int)' is the same step,
    giving a copy of the iterator from before it, which Python has no use
    for. No fragment for a block that is not valid. Written by hand, on the
    ritual RitualGenerator writes of Qt's operator.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextblock-iterator.html#operator--
    """
    first, at = self.begin(), self.end()
    fragments = []  # type: List[QTextFragment]
    while at != first:
      #  iterator &QTextBlock::iterator::operator--(), which gives the
      #  address of the very iterator back.
      at.uglySide.call('ritual_ZN10QTextBlock8iteratormmEv')
      fragments.append(at.fragment())
    return iter(fragments)

  def __contains__(self, position: int) -> bool:
    """
    Tells what Qt's 'contains' tells, as 'position in block': whether the
    place 'position' in the document lies in the block. Not whether a
    fragment is one of those 'iter(block)' gives: anything but an 'int'
    is refused with 'DispatchException', as 'contains' refuses it.
    Written by hand, so that 'in' never answers otherwise than
    'contains'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#contains
    """
    return self.contains(position)

  @overload(THIS)
  def __eq__(self, o: QTextBlock) -> bool:
    """
    Calls Qt's 'bool QTextBlock::operator==(const QTextBlock &o) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#operator==

    Parameters
    ----------

    o : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  bool QTextBlock::operator==(const QTextBlock &o) const
    return self._compareBare('ritual_ZNK10QTextBlockeqERKS_', o)

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, o: QTextBlock) -> bool:
    """
    Calls Qt's 'bool QTextBlock::operator!=(const QTextBlock &o) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#operator!=

    Parameters
    ----------

    o : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  bool QTextBlock::operator!=(const QTextBlock &o) const
    return self._compareBare('ritual_ZNK10QTextBlockneERKS_', o)

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, o: QTextBlock) -> bool:
    """
    Calls Qt's 'bool QTextBlock::operator<(const QTextBlock &o) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#operator<

    Parameters
    ----------

    o : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    #  bool QTextBlock::operator<(const QTextBlock &o) const
    return self.uglySide.call(
        'ritual_ZNK10QTextBlockltERKS_', self._valueOf(o),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QTextBlock::QTextBlock()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#QTextBlock
    """
    #  QTextBlock::QTextBlock()
    self._noteCreation(QTextBlock, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTextBlockC1Ev',
    ))

  @overload(THIS)
  def __init__(self, o: QTextBlock) -> None:
    """
    Calls Qt's 'QTextBlock::QTextBlock(const QTextBlock &o)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#QTextBlock

    Parameters
    ----------

    o : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.
    """
    o._getHolders()
    self._copyPlace(o)
    #  QTextBlock::QTextBlock(const QTextBlock &o)
    self._noteCreation(QTextBlock, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTextBlockC1ERKS_',
        o._getBareSide().getAddress(),
    ))
    self._getBareSide()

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

  def clearLayout(self) -> None:
    """
    Calls Qt's 'void QTextBlock::clearLayout()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextblock.html#clearLayout
    """
    #  void QTextBlock::clearLayout()
    self.uglySide.call('ritual_ZN10QTextBlock11clearLayoutEv')


#  Qt's 'QList<QTextBlock>': the list of QTextBlock, which
#  'QList[QTextBlock]' gives. It is made here, so that there is one as soon
#  as there can be a QTextBlock.
QList.createSpecialization(
    QTextBlock, 'value',
    make='ritual_list_make_QTextBlock',
    add='ritual_list_add_QTextBlock',
    size='ritual_list_size_QTextBlock',
    at='ritual_list_at_QTextBlock',
    drop='ritual_list_drop_QTextBlock',
)
