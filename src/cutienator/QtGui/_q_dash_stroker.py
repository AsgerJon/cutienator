"""
QDashStroker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qstroker_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDashStroker to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from . import QStrokerOps

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QStroker
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QStroker = WAIT['QStroker']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDashStroker(QStrokerOps):
  """
  The cute side of Qt's QDashStroker: a plain Python object standing in front
  of one C++ QDashStroker.

  It is built on the cute 'QStrokerOps', as Qt's QDashStroker is built on
  Qt's QStrokerOps, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDashStroker that has a ritual and that Python can
  call so far, 12 names in all: 'stroker', 'patternForStyle',
  'repetitionLimit', 'setDashPattern', 'dashPattern', 'setDashOffset',
  'dashOffset', 'begin', 'end', 'setStrokeWidth', 'setMiterLimit',
  'processCurrentSubpath'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QDashStroker that Python can read are
  attributes, 5 in all: 'm_stroker', 'm_dashPattern', 'm_dashOffset',
  'm_stroke_width', 'm_miter_limit'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDashStroker::~QDashStroker()': the destructor: Python never
    removes a C++ QDashStroker.

  What to expect
  --------------

  - The C++ QDashStroker is created at the first use, not by
    'QDashStroker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDashStroker.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(Qt.PenStyle)
  def patternForStyle(style: Qt.PenStyle) -> QList[float]:
    """
    Calls Qt's 'QList<qfixed> QDashStroker::patternForStyle(Qt::PenStyle
    style)'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#patternForStyle

    Parameters
    ----------

    style : Qt.PenStyle
      Passed on as its number.

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qfixed> QDashStroker::patternForStyle(Qt::PenStyle style)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QDashStroker15patternForStyleEN2Qt8PenStyleE',
        style.value,
    )
    return QList[float]._cuteOwning(address)

  @staticmethod
  def repetitionLimit() -> int:
    """
    Calls Qt's 'int QDashStroker::repetitionLimit()'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#repetitionLimit
    """
    #  int QDashStroker::repetitionLimit()
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QDashStroker15repetitionLimitEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDashStroker'

  #  What C++ makes a QDashStroker of, unasked, where a QDashStroker is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QDashStroker is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QStroker',)

  #  A C++ QDashStroker Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDashStroker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDashStroker, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_stroker = Field()
  m_dashPattern = Field()
  m_dashOffset = Field()
  m_stroke_width = Field()
  m_miter_limit = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stroker.GET
  def _getM_stroker(self) -> Optional[QStroker]:
    """
    Reads Qt's data member 'QStroker * QDashStroker::m_stroker'.
    """
    #  reads the data member QStroker * QDashStroker::m_stroker
    address = self.uglySide.call('ritual_get_12QDashStroker9m_stroker')
    from . import QStroker
    return QStroker._cuteAt(address)

  @m_dashPattern.GET
  def _getM_dashPattern(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qfixed> QDashStroker::m_dashPattern' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDashStroker. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<qfixed> QDashStroker::m_dashPattern
    address = self.uglySide.call('ritual_get_12QDashStroker13m_dashPattern')
    return QList[float]._cuteInside(address, self)

  @m_dashOffset.GET
  def _getM_dashOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QDashStroker::m_dashOffset'.
    """
    #  reads the data member qreal QDashStroker::m_dashOffset
    return self.uglySide.call('ritual_get_12QDashStroker12m_dashOffset')

  @m_stroke_width.GET
  def _getM_stroke_width(self) -> float:
    """
    Reads Qt's data member 'qreal QDashStroker::m_stroke_width'.
    """
    #  reads the data member qreal QDashStroker::m_stroke_width
    return self.uglySide.call('ritual_get_12QDashStroker14m_stroke_width')

  @m_miter_limit.GET
  def _getM_miter_limit(self) -> float:
    """
    Reads Qt's data member 'qreal QDashStroker::m_miter_limit'.
    """
    #  reads the data member qreal QDashStroker::m_miter_limit
    return self.uglySide.call('ritual_get_12QDashStroker13m_miter_limit')

  def stroker(self) -> Optional[QStroker]:
    """
    Calls Qt's 'QStroker *QDashStroker::stroker() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#stroker

    Returns
    -------

    Optional[QStroker]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStroker *QDashStroker::stroker() const
    address = self.uglySide.call('ritual_ZNK12QDashStroker7strokerEv')
    from . import QStroker
    return QStroker._cuteAt(address)

  def dashPattern(self) -> QList[float]:
    """
    Calls Qt's 'QList<qfixed> QDashStroker::dashPattern() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#dashPattern

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qfixed> QDashStroker::dashPattern() const
    address = self.uglySide.call('ritual_ZNK12QDashStroker11dashPatternEv')
    return QList[float]._cuteOwning(address)

  def dashOffset(self) -> float:
    """
    Calls Qt's 'qreal QDashStroker::dashOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#dashOffset
    """
    #  qreal QDashStroker::dashOffset() const
    return self.uglySide.call('ritual_ZNK12QDashStroker10dashOffsetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_stroker.SET
  def _setM_stroker(self, value: QStroker) -> None:
    """
    Writes Qt's data member 'QStroker * QDashStroker::m_stroker'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QStroker
    if not isinstance(value, (QStroker, NoneType)):
      raise TypeException('m_stroker', value, QStroker, NoneType)
    #  writes the data member QStroker * QDashStroker::m_stroker
    self.uglySide.call(
        'ritual_set_12QDashStroker9m_stroker', self._addressOf(value),
    )

  @m_dashPattern.SET
  def _setM_dashPattern(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qfixed> QDashStroker::m_dashPattern'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_dashPattern', value, QList[float])
    #  writes the data member QList<qfixed> QDashStroker::m_dashPattern
    self.uglySide.call(
        'ritual_set_12QDashStroker13m_dashPattern', self._valueOf(value),
    )

  @m_dashOffset.SET
  def _setM_dashOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDashStroker::m_dashOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_dashOffset', value, int, float)
    #  writes the data member qreal QDashStroker::m_dashOffset
    self.uglySide.call('ritual_set_12QDashStroker12m_dashOffset', value)

  @m_stroke_width.SET
  def _setM_stroke_width(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDashStroker::m_stroke_width'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_stroke_width', value, int, float)
    #  writes the data member qreal QDashStroker::m_stroke_width
    self.uglySide.call('ritual_set_12QDashStroker14m_stroke_width', value)

  @m_miter_limit.SET
  def _setM_miter_limit(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDashStroker::m_miter_limit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_miter_limit', value, int, float)
    #  writes the data member qreal QDashStroker::m_miter_limit
    self.uglySide.call('ritual_set_12QDashStroker13m_miter_limit', value)

  @overload(QList[float])
  def setDashPattern(self, dashPattern: QList[float]) -> None:
    """
    Calls Qt's 'void QDashStroker::setDashPattern(const QList<qfixed>
    &dashPattern)'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#setDashPattern

    Parameters
    ----------

    dashPattern : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QDashStroker::setDashPattern(const QList<qfixed> &dashPattern)
    self.uglySide.call(
        'ritual_ZN12QDashStroker14setDashPatternERK5QListIdE',
        self._valueOf(dashPattern),
    )

  @overload(float)
  def setDashOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QDashStroker::setDashOffset(qreal offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#setDashOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QDashStroker::setDashOffset(qreal offset)
    self.uglySide.call('ritual_ZN12QDashStroker13setDashOffsetEd', offset)

  @overload(float)
  def setStrokeWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QDashStroker::setStrokeWidth(qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#setStrokeWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QDashStroker::setStrokeWidth(qreal width)
    self.uglySide.call('ritual_ZN12QDashStroker14setStrokeWidthEd', width)

  @overload(float)
  def setMiterLimit(self, limit: float) -> None:
    """
    Calls Qt's 'void QDashStroker::setMiterLimit(qreal limit)'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#setMiterLimit

    Parameters
    ----------

    limit : float
      Passed on as it is.
    """
    #  void QDashStroker::setMiterLimit(qreal limit)
    self.uglySide.call('ritual_ZN12QDashStroker13setMiterLimitEd', limit)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStroker)
  @overload(NoneType)
  def __init__(self, stroker: Optional[QStroker]) -> None:
    """
    Notes what was given, for Qt's 'QDashStroker::QDashStroker(QStroker
    *stroker)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#QDashStroker

    Parameters
    ----------

    stroker : Optional[QStroker]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDashStroker::QDashStroker(QStroker *stroker)
    self._noteCreation(QDashStroker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QDashStrokerC1EP8QStroker',
        self._addressOf(stroker),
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

  @overload(object)
  def begin(self, data: object) -> None:
    """
    Calls Qt's 'void QDashStroker::begin(void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#begin

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QDashStroker::begin(void *data)
    data = self._memoryOf(data, None, True)
    ritual = 'ritual_ZN12QDashStroker5beginEPv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QDashStroker5beginEPv'
    self.uglySide.call(ritual, data[0])

  def end(self) -> None:
    """
    Calls Qt's 'void QDashStroker::end()'.

    Qt's own words: https://doc.qt.io/qt-6/qdashstroker.html#end
    """
    #  void QDashStroker::end()
    ritual = 'ritual_ZN12QDashStroker3endEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QDashStroker3endEv'
    self.uglySide.call(ritual)

  def processCurrentSubpath(self) -> None:
    """
    Calls Qt's 'void QDashStroker::processCurrentSubpath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdashstroker.html#processCurrentSubpath
    """
    #  void QDashStroker::processCurrentSubpath()
    ritual = 'ritual_ZN12QDashStroker21processCurrentSubpathEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QDashStroker21processCurrentSubpathEv'
    self.uglySide.call(ritual)
