"""
QTextFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost, save
#  'iterator.__iter__', 'iterator.__next__', 'iterator.__doc__', '__iter__',
#  '__reversed__', '__doc__', written by hand on 2026-12-12, and 'Iterator',
#  written by hand on 2026-12-17, and 'begin', 'end', 'iterator.__init__',
#  written by hand on 2026-12-17, and 'iterator.__end_index__',
#  'iterator.__of_cell__', 'iterator._cuteIn', 'iterator._cellAddress',
#  'iterator._findPlace', 'iterator.__eq__', 'iterator.__ne__', written by
#  hand on 2026-12-17, and '__init__', written by hand on 2026-12-22, and
#  'setFrameFormat', written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QTextObject
from ._text_part import TextPart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Iterator, List, Optional, Union

  from ..QtCore import QMetaObject
  from . import QTextBlock, QTextCursor, QTextDocument, QTextFrameFormat
  from . import QTextFrameLayoutData, QTextTableCell
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextDocument = WAIT['QTextDocument']
  QTextFrameFormat = WAIT['QTextFrameFormat']
  QTextFrameLayoutData = WAIT['QTextFrameLayoutData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextFrame(QTextObject):
  """
  The cute side of Qt's QTextFrame: a plain Python object standing in front
  of one C++ QTextFrame.

  It is built on the cute 'QTextObject', as Qt's QTextFrame is built on Qt's
  QTextObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTextFrame that has a ritual and that Python can
  call so far, 16 names in all: 'metaObject', 'tr', 'setFrameFormat',
  'frameFormat', 'firstCursorPosition', 'lastCursorPosition',
  'firstPosition', 'lastPosition', 'layoutData', 'setLayoutData',
  'childFrames', 'parentFrame', 'begin', 'end', '__iter__', '__reversed__'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTextFrame::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QTextFrame::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QTextFrame::~QTextFrame()': the destructor: Python never removes a
    C++ QTextFrame.

  What has no ritual
  ------------------

  7 of the 25 functions Qt declares: 5 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QTextFrame is created at the first use, not by 'QTextFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextFrame.
  - Qt tells when it has removed the C++ QTextFrame. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - 'for child in frame' and 'reversed(frame)' go through the frames inside
    the frame and its blocks, from the first and from the last, by Qt's own
    iterator and its operators '++' and '--': '__iter__' and
    '__reversed__', written by hand; see 'iterator.__next__'.
  """

  #  The classes Qt writes inside QTextFrame, each a class in here as in C++.

  class iterator(TextPart, metaclass=MetaCute):
    """
    The cute side of Qt's QTextFrame::iterator: a plain Python object
    standing in front of one C++ QTextFrame::iterator.

    C++ hands a QTextFrame::iterator around as a copy, so every C++
    QTextFrame::iterator behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QTextFrame::iterator that has a ritual and that
    Python can call so far, 8 names in all: 'parentFrame', 'currentFrame',
    'currentBlock', 'atEnd', '__eq__', '__ne__', '__iter__', '__next__'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'iterator QTextFrame::iterator::operator++(int a0)': the step of
      'operator++()', which '__next__' takes, giving a copy of the iterator
      from before it, which Python has no use for.
    - Qt's 'iterator QTextFrame::iterator::operator--(int a0)': the step of
      'operator--()', which 'QTextFrame.__reversed__' takes, giving a copy
      of the iterator from before it, which Python has no use for.
    - Qt's 'QTextFrame::iterator::~iterator()': the destructor: Python
      removes its C++ QTextFrame::iterator by it, and has no other use for
      it.

    What has no ritual
    ------------------

    1 of the 14 functions Qt declares: 1 not a gap.

    What to expect
    --------------

    - The C++ QTextFrame::iterator is created at the first use, not by
      'QTextFrame::iterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextFrame::iterator back gives a copy the ritual
      made for Python, in a new cute QTextFrame::iterator.
    - The iterator is an iterator of Python, written by hand: 'next(it)'
      gives the child frame or the block it stands at and steps it on by
      Qt's 'operator++()', and raises 'StopIteration' at the end of the
      frame; 'QTextFrame.__reversed__' steps back by Qt's 'operator--()'.
      Python has no operator of its own for either step.
    - Where a change of the text has taken out the block or the frame it
      stands at, each use but '==' and a copy raises 'RuntimeError'; see
      'TextPart'. 'for block in frame' steps on before the body of the loop
      runs, and may change the text of each block there.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextFrame::iterator'

    #  Qt's '~QTextFrame::iterator()'. Naming it makes this a value class:
    #  Python owns every C++ QTextFrame::iterator behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QTextFrame8iteratorD1Ev'

    #  Fallback Variables

    #  Private Variables
    #  The index of the block the iterator ends before, as Qt counts; None
    #  for one of no frame, which is not looked for. Written by hand on
    #  2026-12-17.
    __end_index__ = None

    #  The cute cell the iterator goes through, None for that of a frame.
    __of_cell__ = None

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def parentFrame(self) -> Optional[QTextFrame]:
      """
      Calls Qt's 'QTextFrame *QTextFrame::iterator::parentFrame() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#parentFrame

      Returns
      -------

      Optional[QTextFrame]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QTextFrame *QTextFrame::iterator::parentFrame() const
      address = self.uglySide.call(
          'ritual_ZNK10QTextFrame8iterator11parentFrameEv',
      )
      return QTextFrame._cuteAt(address)

    def currentFrame(self) -> Optional[QTextFrame]:
      """
      Calls Qt's 'QTextFrame *QTextFrame::iterator::currentFrame() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#currentFrame

      Returns
      -------

      Optional[QTextFrame]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QTextFrame *QTextFrame::iterator::currentFrame() const
      address = self.uglySide.call(
          'ritual_ZNK10QTextFrame8iterator12currentFrameEv',
      )
      return QTextFrame._cuteAt(address)

    def currentBlock(self) -> QTextBlock:
      """
      Calls Qt's 'QTextBlock QTextFrame::iterator::currentBlock() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#currentBlock

      Returns
      -------

      QTextBlock
        A new cute QTextBlock around the copy Qt gave back. Python owns it.
      """
      #  QTextBlock QTextFrame::iterator::currentBlock() const
      address = self.uglySide.call(
          'ritual_ZNK10QTextFrame8iterator12currentBlockEv',
      )
      from . import QTextBlock
      return QTextBlock._cuteOwning(address)

    def atEnd(self) -> bool:
      """
      Calls Qt's 'bool QTextFrame::iterator::atEnd() const'.

      Qt's own words: https://doc.qt.io/qt-6/qtextframe-iterator.html#atEnd
      """
      #  bool QTextFrame::iterator::atEnd() const
      return self.uglySide.call('ritual_ZNK10QTextFrame8iterator5atEndEv')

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
      Gives a new QTextFrame::iterator made by Qt's copy constructor: a C++
      QTextFrame::iterator of its own, which Python owns, holding what this
      one holds.
      """
      return QTextFrame.iterator(self)

    def __deepcopy__(self, memo: dict) -> iterator:
      """As '__copy__': C++ copies a QTextFrame::iterator whole."""
      return QTextFrame.iterator(self)

    def __iter__(self) -> QTextFrame.iterator:
      """
      Gives the iterator itself, as every iterator of Python does, so that
      'for child in frame.begin(): ...' goes through what the frame holds
      from where it stands. Written by hand.
      """
      return self

    def __next__(self) -> Union[QTextFrame, QTextBlock]:
      """
      Gives what the iterator stands at, a frame inside the frame or a
      block of it, and steps it on to the next by Qt's 'iterator
      &QTextFrame::iterator::operator++()', as C++ reads 'currentFrame()'
      and 'currentBlock()' and then writes '++it'. A child frame is given
      as the cute QTextFrame of it, where 'currentFrame()' gives one, and
      the step goes past the whole of it; else the block, as
      'currentBlock()' gives it. At the end of the frame, where 'atEnd()'
      is true, it raises 'StopIteration' and does not step: Qt's operator
      steps past the end to nothing at all. Written by hand, on the ritual
      RitualGenerator writes of Qt's operator. Qt's 'operator++(int)' is
      the same step, giving a copy of the iterator from before it, which
      Python has no use for: what 'next(it)' gives is what stood at that
      place.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#operator++

      Returns
      -------

      Union[QTextFrame, QTextBlock]
        The cute object standing for the child frame, which Qt keeps
        owning; else a new cute QTextBlock around the copy Qt gave back,
        which Python owns.

      Raises
      ------

      StopIteration
        The iterator stands at the end of its frame.
      """
      ugly = self.uglySide
      if ugly.call('ritual_ZNK10QTextFrame8iterator5atEndEv'):
        raise StopIteration
      address = ugly.call('ritual_ZNK10QTextFrame8iterator12currentFrameEv')
      if address is None:
        from . import QTextBlock
        child = QTextBlock._cuteOwning(ugly.call(
            'ritual_ZNK10QTextFrame8iterator12currentBlockEv'))
      else:
        child = QTextFrame._cuteAt(address)
      #  iterator &QTextFrame::iterator::operator++(), which gives the
      #  address of this very iterator back.
      ugly.call('ritual_ZN10QTextFrame8iteratorppEv')
      return child

    @classmethod
    def _cuteIn(
        cls,
        address: int,
        *holders: Any,
        cell: Optional[QTextTableCell] = None,
    ) -> iterator:
      """
      Gives the cute iterator around one Qt has just given of a frame or a
      cell, as '_cutePart', and notes where it stands and ends, which no
      iterator of Qt tells. Written by hand on 2026-12-17.

      Parameters
      ----------

      address : int
        What the ritual gave back: where the copy is.

      *holders : Any
        The cute document, and the cute frame or table.

      cell : Optional[QTextTableCell]
        The cell it goes through, or None for a whole frame.

      Returns
      -------

      iterator
        The cute object, which holds them all.
      """
      out = cls._cutePart(address, *holders)
      out.__of_cell__ = cell
      place = out._getBareSide().call(
          'ritual_cute_text_frame_iterator_place', out._cellAddress())
      out.__end_index__ = place >> 32
      out.__place_found__ = place & 0xffffffff
      return out

    def _cellAddress(self) -> Optional[int]:
      """Where the C++ cell is the iterator goes through, None for that of
      a frame. Written by hand on 2026-12-17."""
      if self.__of_cell__ is None:
        return None
      return self.__of_cell__._getBareSide().getAddress()

    def _findPlace(self, ugly: Any) -> bool:
      """
      Looks for what the iterator stands at, and for the block it ends
      before, as 'TextPart._findPlace'. Written by hand on 2026-12-17.
      """
      if self.__end_index__ is None:
        return True
      if self.__of_cell__ is not None and not self.__of_cell__._isThere():
        return False
      return self._notePlace(ugly.call(
          'ritual_cute_text_frame_iterator_find', self._cellAddress(),
          self.__end_index__, self.__place_found__,
      ))

    @overload(THIS)
    def __eq__(self, o: QTextFrame.iterator) -> bool:
      """
      Calls Qt's 'bool QTextFrame::iterator::operator==(const iterator &o)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#operator==

      Parameters
      ----------

      o : QTextFrame.iterator
        Passed on as a value: Qt reads the C++ QTextFrame::iterator, which
        stays Python's own.
      """
      #  bool QTextFrame::iterator::operator==(const iterator &o) const
      return self._compareBare(
          'ritual_ZNK10QTextFrame8iteratoreqERKS0_', o)

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, o: QTextFrame.iterator) -> bool:
      """
      Calls Qt's 'bool QTextFrame::iterator::operator!=(const iterator &o)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#operator!=

      Parameters
      ----------

      o : QTextFrame.iterator
        Passed on as a value: Qt reads the C++ QTextFrame::iterator, which
        stays Python's own.
      """
      #  bool QTextFrame::iterator::operator!=(const iterator &o) const
      return self._compareBare(
          'ritual_ZNK10QTextFrame8iteratorneERKS0_', o)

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
      Notes what was given, for Qt's 'QTextFrame::iterator::iterator()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#iterator
      """
      #  QTextFrame::iterator::iterator()
      self._noteCreation(QTextFrame.iterator, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QTextFrame8iteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextFrame.iterator) -> None:
      """
      Calls Qt's 'QTextFrame::iterator::iterator(const QTextFrame::iterator
      &other)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextframe-iterator.html#iterator

      Parameters
      ----------

      other : QTextFrame.iterator
        Passed on as a value: Qt reads the C++ QTextFrame::iterator, which
        stays Python's own.
      """
      self._copyPlace(other)
      self.__end_index__ = other.__end_index__
      self.__of_cell__ = other.__of_cell__
      #  QTextFrame::iterator::iterator(const QTextFrame::iterator &other)
      self._noteCreation(QTextFrame.iterator, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QTextFrame8iteratorC1ERKS0_',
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

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QTextFrame::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextFrame::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTextFrame2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextFrame'

  #  A C++ QTextFrame Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTextFrame'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTextFrame::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTextFrame::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def frameFormat(self) -> QTextFrameFormat:
    """
    Calls Qt's 'QTextFrameFormat QTextFrame::frameFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#frameFormat

    Returns
    -------

    QTextFrameFormat
      A new cute QTextFrameFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextFrameFormat QTextFrame::frameFormat() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame11frameFormatEv')
    from . import QTextFrameFormat
    return QTextFrameFormat._cuteOwning(address)

  def firstCursorPosition(self) -> QTextCursor:
    """
    Calls Qt's 'QTextCursor QTextFrame::firstCursorPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextframe.html#firstCursorPosition

    Returns
    -------

    QTextCursor
      A new cute QTextCursor around the copy Qt gave back. Python owns it.
    """
    #  QTextCursor QTextFrame::firstCursorPosition() const
    address = self.uglySide.call(
        'ritual_ZNK10QTextFrame19firstCursorPositionEv',
    )
    from . import QTextCursor
    return QTextCursor._cuteOwning(address)

  def lastCursorPosition(self) -> QTextCursor:
    """
    Calls Qt's 'QTextCursor QTextFrame::lastCursorPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#lastCursorPosition

    Returns
    -------

    QTextCursor
      A new cute QTextCursor around the copy Qt gave back. Python owns it.
    """
    #  QTextCursor QTextFrame::lastCursorPosition() const
    address = self.uglySide.call(
        'ritual_ZNK10QTextFrame18lastCursorPositionEv',
    )
    from . import QTextCursor
    return QTextCursor._cuteOwning(address)

  def firstPosition(self) -> int:
    """
    Calls Qt's 'int QTextFrame::firstPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#firstPosition
    """
    #  int QTextFrame::firstPosition() const
    return self.uglySide.call('ritual_ZNK10QTextFrame13firstPositionEv')

  def lastPosition(self) -> int:
    """
    Calls Qt's 'int QTextFrame::lastPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#lastPosition
    """
    #  int QTextFrame::lastPosition() const
    return self.uglySide.call('ritual_ZNK10QTextFrame12lastPositionEv')

  def layoutData(self) -> Optional[QTextFrameLayoutData]:
    """
    Calls Qt's 'QTextFrameLayoutData *QTextFrame::layoutData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#layoutData

    Returns
    -------

    Optional[QTextFrameLayoutData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextFrameLayoutData *QTextFrame::layoutData() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame10layoutDataEv')
    from . import QTextFrameLayoutData
    return QTextFrameLayoutData._cuteAt(address)

  def childFrames(self) -> QList[QTextFrame]:
    """
    Calls Qt's 'QList<QTextFrame *> QTextFrame::childFrames() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#childFrames

    Returns
    -------

    QList[QTextFrame]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QTextFrame *> QTextFrame::childFrames() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame11childFramesEv')
    return QList[QTextFrame]._cuteOwning(address)

  def parentFrame(self) -> Optional[QTextFrame]:
    """
    Calls Qt's 'QTextFrame *QTextFrame::parentFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#parentFrame

    Returns
    -------

    Optional[QTextFrame]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextFrame *QTextFrame::parentFrame() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame11parentFrameEv')
    return QTextFrame._cuteAt(address)

  def begin(self) -> iterator:
    """
    Calls Qt's 'iterator QTextFrame::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#begin

    Returns
    -------

    iterator
      A new cute QTextFrame::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QTextFrame::begin() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame5beginEv')
    return QTextFrame.iterator._cuteIn(address, QTextFrame.document(self),
        self)

  def end(self) -> iterator:
    """
    Calls Qt's 'iterator QTextFrame::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#end

    Returns
    -------

    iterator
      A new cute QTextFrame::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QTextFrame::end() const
    address = self.uglySide.call('ritual_ZNK10QTextFrame3endEv')
    return QTextFrame.iterator._cuteIn(address, QTextFrame.document(self),
        self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextFrameFormat)
  def setFrameFormat(self, format: QTextFrameFormat) -> None:
    """
    Calls Qt's 'void QTextFrame::setFrameFormat(const QTextFrameFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#setFrameFormat

    Parameters
    ----------

    format : QTextFrameFormat
      Passed on as a value: Qt reads the C++ QTextFrameFormat, which stays
      Python's own.

    Raises
    ------

    RuntimeError
      It is in no document; see 'QTextObject._needDocument'.
    """
    #  void QTextFrame::setFrameFormat(const QTextFrameFormat &format)
    self._needDocument()
    self.uglySide.call(
        'ritual_ZN10QTextFrame14setFrameFormatERK16QTextFrameFormat',
        self._valueOf(format),
    )

  @overload(QTextFrameLayoutData)
  @overload(NoneType)
  def setLayoutData(self, data: Optional[QTextFrameLayoutData]) -> None:
    """
    Calls Qt's 'void QTextFrame::setLayoutData(QTextFrameLayoutData *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#setLayoutData

    Parameters
    ----------

    data : Optional[QTextFrameLayoutData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextFrame::setLayoutData(QTextFrameLayoutData *data)
    self.uglySide.call(
        'ritual_ZN10QTextFrame13setLayoutDataEP20QTextFrameLayoutData',
        self._addressOf(data),
    )

  def __iter__(self) -> QTextFrame.iterator:
    """
    Gives an iterator standing at the first of what the frame holds, as
    Qt's 'begin()' gives it: 'for child in frame: ...' goes through the
    frames inside it and its blocks in their order, each child frame as a
    whole, as C++ goes from 'begin()' while '!atEnd()', reading
    'currentFrame()' and 'currentBlock()' and writing '++it'; see
    'iterator.__next__'. Written by hand.
    """
    return QTextFrame.begin(self)

  def __reversed__(self) -> Iterator[Union[QTextFrame, QTextBlock]]:
    """
    Gives what the frame holds from the last to the first, each child
    frame as a whole, as C++ goes from 'end()' back to 'begin()' by Qt's
    'iterator &QTextFrame::iterator::operator--()', reading
    'currentFrame()' and 'currentBlock()' after each step: the cute
    QTextFrame of a child frame, else a new cute QTextBlock around a copy
    Python owns. The whole way back is gone at the call, so a change of
    the document after it changes none of the blocks. Qt's
    'operator--(int)' is the same step, giving a copy of the iterator from
    before it, which Python has no use for. Written by hand, on the ritual
    RitualGenerator writes of Qt's operator.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextframe-iterator.html#operator--
    """
    first, at = QTextFrame.begin(self), QTextFrame.end(self)
    children = []  # type: List[Union[QTextFrame, QTextBlock]]
    while at != first:
      #  iterator &QTextFrame::iterator::operator--(), which gives the
      #  address of the very iterator back.
      at.uglySide.call('ritual_ZN10QTextFrame8iteratormmEv')
      child = at.currentFrame()
      children.append(at.currentBlock() if child is None else child)
    return iter(children)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextDocument)
  def __init__(self, doc: QTextDocument) -> None:
    """
    Calls Qt's 'QTextFrame::QTextFrame(QTextDocument *doc)' at once: Qt
    watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qtextframe.html#QTextFrame

    Parameters
    ----------

    doc : QTextDocument
      Passed on as the address of its C++ object. None is refused: Qt
      reads the document without a look.
    """
    #  QTextFrame::QTextFrame(QTextDocument *doc)
    self._noteCreation(QTextFrame, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QTextFrameC1EP13QTextDocument',
        self._addressOf(doc),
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


#  Qt's 'QList<QTextFrame *>': the list of QTextFrame, which
#  'QList[QTextFrame]' gives. It is made here, so that there is one as soon
#  as there can be a QTextFrame.
QList.createSpecialization(
    QTextFrame, 'address',
    make='ritual_list_make_QTextFrame_ptr',
    add='ritual_list_add_QTextFrame_ptr',
    size='ritual_list_size_QTextFrame_ptr',
    at='ritual_list_at_QTextFrame_ptr',
    drop='ritual_list_drop_QTextFrame_ptr',
)
