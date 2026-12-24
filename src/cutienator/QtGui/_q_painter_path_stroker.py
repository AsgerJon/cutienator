"""
QPainterPathStroker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpainterpath.h, Qt 6.12.0. Changes made here are lost, save
#  'setWidth', 'setCurveThreshold', 'setDashPattern', 'setDashOffset',
#  '__init__', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QPainterPath, QPen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainterPath = WAIT['QPainterPath']
  QPen = WAIT['QPen']


class QPainterPathStroker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterPathStroker: a plain Python object standing
  in front of one C++ QPainterPathStroker.

  Nothing of Qt takes a QPainterPathStroker over once a program made it, so
  the C++ QPainterPathStroker behind a cute one a program made is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when the
  cute object goes, and its destructor runs then, as it does in C++ at the
  end of a block. One handed to Qt by its address is Python's no more, and is
  never removed by Python.

  What exists
  -----------

  Every function of Qt's QPainterPathStroker that has a ritual and that
  Python can call so far, 15 names in all: 'setWidth', 'width',
  'setCapStyle', 'capStyle', 'setJoinStyle', 'joinStyle', 'setMiterLimit',
  'miterLimit', 'setCurveThreshold', 'curveThreshold', 'setDashPattern',
  'dashPattern', 'setDashOffset', 'dashOffset', 'createStroke'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterPathStroker::~QPainterPathStroker()': the destructor:
    Python removes its C++ QPainterPathStroker by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QPainterPathStroker is created by 'QPainterPathStroker(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QPainterPathStroker a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterPathStroker'

  #  Qt's '~QPainterPathStroker()'. C++ cannot copy the class, and nothing of
  #  Qt takes one over, so Python owns the C++ QPainterPathStroker behind a
  #  cute one a program made, and removes it by this ritual when the cute
  #  object goes.
  __delete_ritual__ = 'ritual_ZN19QPainterPathStrokerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def width(self) -> float:
    """
    Calls Qt's 'qreal QPainterPathStroker::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathstroker.html#width
    """
    #  qreal QPainterPathStroker::width() const
    return self.uglySide.call('ritual_ZNK19QPainterPathStroker5widthEv')

  def capStyle(self) -> Qt.PenCapStyle:
    """
    Calls Qt's 'Qt::PenCapStyle QPainterPathStroker::capStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathstroker.html#capStyle

    Returns
    -------

    Qt.PenCapStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenCapStyle(number)'
      gives.
    """
    #  Qt::PenCapStyle QPainterPathStroker::capStyle() const
    return Qt.PenCapStyle(self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker8capStyleEv',
    ))

  def joinStyle(self) -> Qt.PenJoinStyle:
    """
    Calls Qt's 'Qt::PenJoinStyle QPainterPathStroker::joinStyle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathstroker.html#joinStyle

    Returns
    -------

    Qt.PenJoinStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenJoinStyle(number)'
      gives.
    """
    #  Qt::PenJoinStyle QPainterPathStroker::joinStyle() const
    return Qt.PenJoinStyle(self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker9joinStyleEv',
    ))

  def miterLimit(self) -> float:
    """
    Calls Qt's 'qreal QPainterPathStroker::miterLimit() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#miterLimit
    """
    #  qreal QPainterPathStroker::miterLimit() const
    return self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker10miterLimitEv',
    )

  def curveThreshold(self) -> float:
    """
    Calls Qt's 'qreal QPainterPathStroker::curveThreshold() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#curveThreshold
    """
    #  qreal QPainterPathStroker::curveThreshold() const
    return self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker14curveThresholdEv',
    )

  def dashPattern(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> QPainterPathStroker::dashPattern() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#dashPattern

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> QPainterPathStroker::dashPattern() const
    address = self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker11dashPatternEv',
    )
    return QList[float]._cuteOwning(address)

  def dashOffset(self) -> float:
    """
    Calls Qt's 'qreal QPainterPathStroker::dashOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#dashOffset
    """
    #  qreal QPainterPathStroker::dashOffset() const
    return self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker10dashOffsetEv',
    )

  @overload(QPainterPath)
  def createStroke(self, path: QPainterPath) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPainterPathStroker::createStroke(const
    QPainterPath &path) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#createStroke

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPainterPathStroker::createStroke(const QPainterPath
    #      &path) const
    address = self.uglySide.call(
        'ritual_ZNK19QPainterPathStroker12createStrokeERK12QPainterPath',
        self._valueOf(path),
    )
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setWidth(qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterpathstroker.html#setWidth

    Parameters
    ----------

    width : float
      Passed on as it is.

    Raises
    ------

    ValueError
      It is 'nan' or 'inf': Qt never comes back from a stroke of dashes with
      it. By hand on 2026-12-24 (the ledger's P297).
    """
    self._checkFinite("'QPainterPathStroker.setWidth'", width)
    #  void QPainterPathStroker::setWidth(qreal width)
    self.uglySide.call('ritual_ZN19QPainterPathStroker8setWidthEd', width)

  @overload(Qt.PenCapStyle)
  def setCapStyle(self, style: Qt.PenCapStyle) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setCapStyle(Qt::PenCapStyle
    style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setCapStyle

    Parameters
    ----------

    style : Qt.PenCapStyle
      Passed on as its number.
    """
    #  void QPainterPathStroker::setCapStyle(Qt::PenCapStyle style)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker11setCapStyleEN2Qt11PenCapStyleE',
        style.value,
    )

  @overload(Qt.PenJoinStyle)
  def setJoinStyle(self, style: Qt.PenJoinStyle) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setJoinStyle(Qt::PenJoinStyle
    style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setJoinStyle

    Parameters
    ----------

    style : Qt.PenJoinStyle
      Passed on as its number.
    """
    #  void QPainterPathStroker::setJoinStyle(Qt::PenJoinStyle style)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker12setJoinStyleEN2Qt12PenJoinStyleE',
        style.value,
    )

  @overload(float)
  def setMiterLimit(self, length: float) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setMiterLimit(qreal length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setMiterLimit

    Parameters
    ----------

    length : float
      Passed on as it is.
    """
    #  void QPainterPathStroker::setMiterLimit(qreal length)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker13setMiterLimitEd', length,
    )

  @overload(float)
  def setCurveThreshold(self, threshold: float) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setCurveThreshold(qreal
    threshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setCurveThreshold

    Parameters
    ----------

    threshold : float
      Passed on as it is.

    Raises
    ------

    ValueError
      It is not above 0, or no finite number: Qt cuts each curve in smaller
      pieces for ever. By hand on 2026-12-24 (the ledger's P297).
    """
    name = "'QPainterPathStroker.setCurveThreshold'"
    self._checkFinite(name, threshold)
    if threshold <= 0:
      infoSpec = """%s was handed %r, and takes a number above 0: Qt would
      cut each curve in smaller pieces for ever."""
      raise ValueError(' '.join((infoSpec % (name, threshold)).split()))
    #  void QPainterPathStroker::setCurveThreshold(qreal threshold)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker17setCurveThresholdEd', threshold,
    )

  @overload(Qt.PenStyle)
  def setDashPattern(self, a0: Qt.PenStyle) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setDashPattern(Qt::PenStyle a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setDashPattern

    Parameters
    ----------

    a0 : Qt.PenStyle
      Passed on as its number.
    """
    #  void QPainterPathStroker::setDashPattern(Qt::PenStyle a0)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker14setDashPatternEN2Qt8PenStyleE',
        a0.value,
    )

  @overload(QList[float])
  def setDashPattern(self, dashPattern: QList[float]) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setDashPattern(const QList<qreal>
    &dashPattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setDashPattern

    Parameters
    ----------

    dashPattern : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Raises
    ------

    ValueError
      A number of it is 'nan' or 'inf': Qt never comes back from a stroke
      with it. By hand on 2026-12-24 (the ledger's P297).
    """
    self._checkFinite("'QPainterPathStroker.setDashPattern'", *dashPattern)
    #  void QPainterPathStroker::setDashPattern(const QList<qreal>
    #      &dashPattern)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker14setDashPatternERK5QListIdE',
        self._valueOf(dashPattern),
    )

  @overload(float)
  def setDashOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QPainterPathStroker::setDashOffset(qreal offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#setDashOffset

    Parameters
    ----------

    offset : float
      Passed on as it is.

    Raises
    ------

    ValueError
      It is 'nan' or 'inf': Qt never comes back from a stroke of dashes with
      it. By hand on 2026-12-24 (the ledger's P297).
    """
    self._checkFinite("'QPainterPathStroker.setDashOffset'", offset)
    #  void QPainterPathStroker::setDashOffset(qreal offset)
    self.uglySide.call(
        'ritual_ZN19QPainterPathStroker13setDashOffsetEd', offset,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPainterPathStroker::QPainterPathStroker()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#QPainterPathStroker
    """
    #  QPainterPathStroker::QPainterPathStroker()
    self._noteCreation(QPainterPathStroker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPainterPathStrokerC1Ev',
    ))

  @overload(QPen)
  def __init__(self, pen: QPen) -> None:
    """
    Calls Qt's 'QPainterPathStroker::QPainterPathStroker(const QPen &pen)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterpathstroker.html#QPainterPathStroker

    Parameters
    ----------

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.

    Raises
    ------

    ValueError
      Its width is 'nan' or 'inf'; see 'setWidth'.
    """
    self._checkFinite("The width of a 'QPainterPathStroker'", pen.widthF())
    #  QPainterPathStroker::QPainterPathStroker(const QPen &pen)
    self._noteCreation(QPainterPathStroker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QPainterPathStrokerC1ERK4QPen',
        self._valueOf(pen),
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
