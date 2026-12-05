"""
QClipData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QClipData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from . import QRegion
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QRegion = WAIT['QRegion']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QClipData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QClipData: a plain Python object standing in front of
  one C++ QClipData.

  C++ hands a QClipData around as a copy, so every C++ QClipData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QClipData that has a ritual and that Python can call
  so far, 8 names in all: 'initialize', 'clipLines', 'spans', 'appendSpan',
  'appendSpans', 'setClipRect', 'setClipRegion', 'fixup'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QClipData that
  Python can read are attributes, 14 in all: 'clipSpanHeight', 'm_clipLines',
  'allocated', 'count', 'm_spans', 'xmin', 'xmax', 'ymin', 'ymax',
  'clipRect', 'clipRegion', 'enabled', 'hasRectClip', 'hasRegionClip'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QClipData::~QClipData()': the destructor: Python removes its C++
    QClipData by it, and has no other use for it.
  - Qt's 'writes the data member struct ClipLine * QClipData::m_clipLines': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QT_FT_Span * QClipData::m_spans': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QClipData is created at the first use, not by 'QClipData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QClipData back gives a copy the ritual made for
    Python, in a new cute QClipData.
  """

  #  The classes Qt writes inside QClipData, each a class in here as in C++.

  class ClipLine(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QClipData::ClipLine: a plain Python object standing
    in front of one C++ QClipData::ClipLine.

    C++ hands a QClipData::ClipLine around as a copy, so every C++
    QClipData::ClipLine behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QClipData::ClipLine yet. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QClipData::ClipLine
    that Python can read are attributes, 2 in all: 'count', 'spans'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QClipData::ClipLine::~ClipLine()': the destructor: Python removes
      its C++ QClipData::ClipLine by it, and has no other use for it.
    - Qt's 'writes the data member QT_FT_Span * QClipData::ClipLine::spans':
      a data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QClipData::ClipLine is created at the first use, not by
      'QClipData::ClipLine(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QClipData::ClipLine back gives a copy the ritual
      made for Python, in a new cute QClipData::ClipLine.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QClipData::ClipLine'

    #  Qt's '~QClipData::ClipLine()'. Naming it makes this a value class:
    #  Python owns every C++ QClipData::ClipLine behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QClipData8ClipLineD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QClipData::ClipLine, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    count = Field()
    spans = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.GET
    def _getCount(self) -> int:
      """
      Reads Qt's data member 'int QClipData::ClipLine::count'.
      """
      #  reads the data member int QClipData::ClipLine::count
      return self.uglySide.call('ritual_get_9QClipData8ClipLine5count')

    @spans.GET
    def _getSpans(self) -> Optional[int]:
      """
      Reads Qt's data member 'QT_FT_Span * QClipData::ClipLine::spans'.
      """
      #  reads the data member QT_FT_Span * QClipData::ClipLine::spans
      return self.uglySide.call('ritual_get_9QClipData8ClipLine5spans')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @count.SET
    def _setCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QClipData::ClipLine::count'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('count', value, int)
      #  writes the data member int QClipData::ClipLine::count
      self.uglySide.call('ritual_set_9QClipData8ClipLine5count', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ClipLine:
      """
      Gives a new QClipData::ClipLine made by Qt's copy constructor: a C++
      QClipData::ClipLine of its own, which Python owns, holding what this
      one holds.
      """
      return QClipData.ClipLine(self)

    def __deepcopy__(self, memo: dict) -> ClipLine:
      """As '__copy__': C++ copies a QClipData::ClipLine whole."""
      return QClipData.ClipLine(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QClipData::ClipLine::ClipLine()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qclipdata-clipline.html#ClipLine
      """
      #  QClipData::ClipLine::ClipLine()
      self._noteCreation(QClipData.ClipLine, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QClipData8ClipLineC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QClipData.ClipLine) -> None:
      """
      Notes what was given, for Qt's 'QClipData::ClipLine::ClipLine(const
      QClipData::ClipLine &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qclipdata-clipline.html#ClipLine

      Parameters
      ----------

      other : QClipData.ClipLine
        Passed on as a value: Qt reads the C++ QClipData::ClipLine, which
        stays Python's own.
      """
      #  QClipData::ClipLine::ClipLine(const QClipData::ClipLine &other)
      self._noteCreation(QClipData.ClipLine, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QClipData8ClipLineC1ERKS0_',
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
  __qt_class__ = 'QClipData'

  #  What C++ makes a QClipData of, unasked, where a QClipData is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QClipData is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QClipData()'. Naming it makes this a value class: Python owns
  #  every C++ QClipData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QClipDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QClipData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  clipSpanHeight = Field()
  m_clipLines = Field()
  allocated = Field()
  count = Field()
  m_spans = Field()
  xmin = Field()
  xmax = Field()
  ymin = Field()
  ymax = Field()
  clipRect = Field()
  clipRegion = Field()
  enabled = Field()
  hasRectClip = Field()
  hasRegionClip = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipSpanHeight.GET
  def _getClipSpanHeight(self) -> int:
    """
    Reads Qt's data member 'int QClipData::clipSpanHeight'.
    """
    #  reads the data member int QClipData::clipSpanHeight
    return self.uglySide.call('ritual_get_9QClipData14clipSpanHeight')

  @m_clipLines.GET
  def _getM_clipLines(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct QClipData::ClipLine *
    QClipData::m_clipLines'.
    """
    #  reads the data member struct ClipLine * QClipData::m_clipLines
    return self.uglySide.call('ritual_get_9QClipData11m_clipLines')

  @allocated.GET
  def _getAllocated(self) -> int:
    """
    Reads Qt's data member 'int QClipData::allocated'.
    """
    #  reads the data member int QClipData::allocated
    return self.uglySide.call('ritual_get_9QClipData9allocated')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QClipData::count'.
    """
    #  reads the data member int QClipData::count
    return self.uglySide.call('ritual_get_9QClipData5count')

  @m_spans.GET
  def _getM_spans(self) -> Optional[int]:
    """
    Reads Qt's data member 'QT_FT_Span * QClipData::m_spans'.
    """
    #  reads the data member QT_FT_Span * QClipData::m_spans
    return self.uglySide.call('ritual_get_9QClipData7m_spans')

  @xmin.GET
  def _getXmin(self) -> int:
    """
    Reads Qt's data member 'int QClipData::xmin'.
    """
    #  reads the data member int QClipData::xmin
    return self.uglySide.call('ritual_get_9QClipData4xmin')

  @xmax.GET
  def _getXmax(self) -> int:
    """
    Reads Qt's data member 'int QClipData::xmax'.
    """
    #  reads the data member int QClipData::xmax
    return self.uglySide.call('ritual_get_9QClipData4xmax')

  @ymin.GET
  def _getYmin(self) -> int:
    """
    Reads Qt's data member 'int QClipData::ymin'.
    """
    #  reads the data member int QClipData::ymin
    return self.uglySide.call('ritual_get_9QClipData4ymin')

  @ymax.GET
  def _getYmax(self) -> int:
    """
    Reads Qt's data member 'int QClipData::ymax'.
    """
    #  reads the data member int QClipData::ymax
    return self.uglySide.call('ritual_get_9QClipData4ymax')

  @clipRect.GET
  def _getClipRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QClipData::clipRect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QClipData. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QClipData::clipRect
    address = self.uglySide.call('ritual_get_9QClipData8clipRect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @clipRegion.GET
  def _getClipRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QClipData::clipRegion' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QClipData. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion QClipData::clipRegion
    address = self.uglySide.call('ritual_get_9QClipData10clipRegion')
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @enabled.GET
  def _getEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QClipData::enabled'.
    """
    #  reads the data member uint QClipData::enabled
    return self.uglySide.call('ritual_get_9QClipData7enabled')

  @hasRectClip.GET
  def _getHasRectClip(self) -> int:
    """
    Reads Qt's data member 'uint QClipData::hasRectClip'.
    """
    #  reads the data member uint QClipData::hasRectClip
    return self.uglySide.call('ritual_get_9QClipData11hasRectClip')

  @hasRegionClip.GET
  def _getHasRegionClip(self) -> int:
    """
    Reads Qt's data member 'uint QClipData::hasRegionClip'.
    """
    #  reads the data member uint QClipData::hasRegionClip
    return self.uglySide.call('ritual_get_9QClipData13hasRegionClip')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipSpanHeight.SET
  def _setClipSpanHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::clipSpanHeight'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clipSpanHeight', value, int)
    #  writes the data member int QClipData::clipSpanHeight
    self.uglySide.call('ritual_set_9QClipData14clipSpanHeight', value)

  @allocated.SET
  def _setAllocated(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::allocated'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allocated', value, int)
    #  writes the data member int QClipData::allocated
    self.uglySide.call('ritual_set_9QClipData9allocated', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::count'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QClipData::count
    self.uglySide.call('ritual_set_9QClipData5count', value)

  @xmin.SET
  def _setXmin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::xmin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('xmin', value, int)
    #  writes the data member int QClipData::xmin
    self.uglySide.call('ritual_set_9QClipData4xmin', value)

  @xmax.SET
  def _setXmax(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::xmax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('xmax', value, int)
    #  writes the data member int QClipData::xmax
    self.uglySide.call('ritual_set_9QClipData4xmax', value)

  @ymin.SET
  def _setYmin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::ymin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ymin', value, int)
    #  writes the data member int QClipData::ymin
    self.uglySide.call('ritual_set_9QClipData4ymin', value)

  @ymax.SET
  def _setYmax(self, value: int) -> None:
    """
    Writes Qt's data member 'int QClipData::ymax'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ymax', value, int)
    #  writes the data member int QClipData::ymax
    self.uglySide.call('ritual_set_9QClipData4ymax', value)

  @clipRect.SET
  def _setClipRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QClipData::clipRect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('clipRect', value, QRect)
    #  writes the data member QRect QClipData::clipRect
    self.uglySide.call(
        'ritual_set_9QClipData8clipRect', self._valueOf(value),
    )

  @clipRegion.SET
  def _setClipRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QClipData::clipRegion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('clipRegion', value, QRegion)
    #  writes the data member QRegion QClipData::clipRegion
    self.uglySide.call(
        'ritual_set_9QClipData10clipRegion', self._valueOf(value),
    )

  @enabled.SET
  def _setEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QClipData::enabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enabled', value, int)
    #  writes the data member uint QClipData::enabled
    self.uglySide.call('ritual_set_9QClipData7enabled', value)

  @hasRectClip.SET
  def _setHasRectClip(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QClipData::hasRectClip'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasRectClip', value, int)
    #  writes the data member uint QClipData::hasRectClip
    self.uglySide.call('ritual_set_9QClipData11hasRectClip', value)

  @hasRegionClip.SET
  def _setHasRegionClip(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QClipData::hasRegionClip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasRegionClip', value, int)
    #  writes the data member uint QClipData::hasRegionClip
    self.uglySide.call('ritual_set_9QClipData13hasRegionClip', value)

  @overload(QRect)
  def setClipRect(self, rect: QRect) -> None:
    """
    Calls Qt's 'void QClipData::setClipRect(const QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#setClipRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QClipData::setClipRect(const QRect &rect)
    self.uglySide.call(
        'ritual_ZN9QClipData11setClipRectERK5QRect', self._valueOf(rect),
    )

  @overload(QRegion)
  def setClipRegion(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QClipData::setClipRegion(const QRegion &region)'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#setClipRegion

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QClipData::setClipRegion(const QRegion &region)
    self.uglySide.call(
        'ritual_ZN9QClipData13setClipRegionERK7QRegion',
        self._valueOf(region),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QClipData:
    """
    Gives a new QClipData made by Qt's copy constructor: a C++ QClipData of
    its own, which Python owns, holding what this one holds.
    """
    return QClipData(self)

  def __deepcopy__(self, memo: dict) -> QClipData:
    """As '__copy__': C++ copies a QClipData whole."""
    return QClipData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, height: int) -> None:
    """
    Notes what was given, for Qt's 'QClipData::QClipData(int height)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#QClipData

    Parameters
    ----------

    height : int
      Passed on as it is.
    """
    #  QClipData::QClipData(int height)
    self._noteCreation(QClipData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QClipDataC1Ei', height,
    ))

  @overload(THIS)
  def __init__(self, other: QClipData) -> None:
    """
    Notes what was given, for Qt's 'QClipData::QClipData(const QClipData
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#QClipData

    Parameters
    ----------

    other : QClipData
      Passed on as a value: Qt reads the C++ QClipData, which stays Python's
      own.
    """
    #  QClipData::QClipData(const QClipData &other)
    self._noteCreation(QClipData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QClipDataC1ERKS_', self._valueOf(other),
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

  def initialize(self) -> None:
    """
    Calls Qt's 'void QClipData::initialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#initialize
    """
    #  void QClipData::initialize()
    self.uglySide.call('ritual_ZN9QClipData10initializeEv')

  def clipLines(self) -> Optional[ClipLine]:
    """
    Calls Qt's 'ClipLine *QClipData::clipLines()'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#clipLines

    Returns
    -------

    Optional[ClipLine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ClipLine *QClipData::clipLines()
    address = self.uglySide.call('ritual_ZN9QClipData9clipLinesEv')
    return QClipData.ClipLine._cuteAt(address)

  def spans(self) -> Optional[int]:
    """
    Calls Qt's 'QT_FT_Span *QClipData::spans()'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#spans

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QT_FT_Span *', as a number; None when Qt
      gave back no address.
    """
    #  QT_FT_Span *QClipData::spans()
    return self.uglySide.call('ritual_ZN9QClipData5spansEv')

  @overload(int, int, int, int)
  def appendSpan(self, x: int, length: int, y: int, coverage: int) -> None:
    """
    Calls Qt's 'void QClipData::appendSpan(int x, int length, int y, int
    coverage)'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#appendSpan

    Parameters
    ----------

    x : int
      Passed on as it is.

    length : int
      Passed on as it is.

    y : int
      Passed on as it is.

    coverage : int
      Passed on as it is.
    """
    #  void QClipData::appendSpan(int x, int length, int y, int coverage)
    self.uglySide.call(
        'ritual_ZN9QClipData10appendSpanEiiii', x, length, y, coverage,
    )

  @overload(int, int)
  @overload(NoneType, int)
  def appendSpans(self, s: Optional[int], num: int) -> None:
    """
    Calls Qt's 'void QClipData::appendSpans(const QT_FT_Span *s, int num)'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#appendSpans

    Parameters
    ----------

    s : Optional[int]
      The address of a 'QT_FT_Span', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    num : int
      Passed on as it is.
    """
    #  void QClipData::appendSpans(const QT_FT_Span *s, int num)
    self.uglySide.call(
        'ritual_ZN9QClipData11appendSpansEPK11QT_FT_Span_i', s, num,
    )

  def fixup(self) -> None:
    """
    Calls Qt's 'void QClipData::fixup()'.

    Qt's own words: https://doc.qt.io/qt-6/qclipdata.html#fixup
    """
    #  void QClipData::fixup()
    self.uglySide.call('ritual_ZN9QClipData5fixupEv')
