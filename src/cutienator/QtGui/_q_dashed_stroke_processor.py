"""
QDashedStrokeProcessor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtriangulatingstroker_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDashedStrokeProcessor to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QPainter, QPainterPath

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QRectF
  from . import QPen, QVectorPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPen = WAIT['QPen']
  QRectF = WAIT['QRectF']
  QVectorPath = WAIT['QVectorPath']


class QDashedStrokeProcessor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDashedStrokeProcessor: a plain Python object
  standing in front of one C++ QDashedStrokeProcessor.

  What exists
  -----------

  Every function of Qt's QDashedStrokeProcessor that has a ritual and that
  Python can call so far, 4 names in all: 'process', 'addElement',
  'elementCount', 'setInvScale'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QDashedStrokeProcessor that Python can
  read are attributes, 1 in all: 'm_inv_scale'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterPath::ElementType *QDashedStrokeProcessor::elementTypes()
    const': gives 'QPainterPath::ElementType', which has no cute class yet.

  What has no ritual
  ------------------

  1 of the 7 functions Qt declares: 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QDashedStrokeProcessor is created at the first use, not by
    'QDashedStrokeProcessor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDashedStrokeProcessor.
  - Each name of Qt's QDashedStrokeProcessor that has no cute function yet,
    'elementTypes', 'points', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDashedStrokeProcessor'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDashedStrokeProcessor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_inv_scale = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inv_scale.GET
  def _getM_inv_scale(self) -> float:
    """
    Reads Qt's data member 'qreal QDashedStrokeProcessor::m_inv_scale'.
    """
    #  reads the data member qreal QDashedStrokeProcessor::m_inv_scale
    return self.uglySide.call(
        'ritual_get_22QDashedStrokeProcessor11m_inv_scale',
    )

  def elementCount(self) -> int:
    """
    Calls Qt's 'int QDashedStrokeProcessor::elementCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdashedstrokeprocessor.html#elementCount
    """
    #  int QDashedStrokeProcessor::elementCount() const
    return self.uglySide.call(
        'ritual_ZNK22QDashedStrokeProcessor12elementCountEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inv_scale.SET
  def _setM_inv_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QDashedStrokeProcessor::m_inv_scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_inv_scale', value, int, float)
    #  writes the data member qreal QDashedStrokeProcessor::m_inv_scale
    self.uglySide.call(
        'ritual_set_22QDashedStrokeProcessor11m_inv_scale', value,
    )

  @overload(float)
  def setInvScale(self, invScale: float) -> None:
    """
    Calls Qt's 'void QDashedStrokeProcessor::setInvScale(qreal invScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdashedstrokeprocessor.html#setInvScale

    Parameters
    ----------

    invScale : float
      Passed on as it is.
    """
    #  void QDashedStrokeProcessor::setInvScale(qreal invScale)
    self.uglySide.call(
        'ritual_ZN22QDashedStrokeProcessor11setInvScaleEd', invScale,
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
    'QDashedStrokeProcessor::QDashedStrokeProcessor()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdashedstrokeprocessor.html#QDashedStrokeProcessor
    """
    #  QDashedStrokeProcessor::QDashedStrokeProcessor()
    self._noteCreation(QDashedStrokeProcessor, lambda: Rituals.call(
        'ritual_ZN22QDashedStrokeProcessorC1Ev',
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

  @overload(QVectorPath, QPen, QRectF, QPainter.RenderHints)
  def process(
      self,
      path: QVectorPath,
      pen: QPen,
      clip: QRectF,
      hints: QPainter.RenderHints,
  ) -> None:
    """
    Calls Qt's 'void QDashedStrokeProcessor::process(const QVectorPath &path,
    const QPen &pen, const QRectF &clip, QPainter::RenderHints hints)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdashedstrokeprocessor.html#process

    Parameters
    ----------

    path : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.

    clip : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    hints : QPainter.RenderHints
      Passed on as its number.
    """
    #  void QDashedStrokeProcessor::process(const QVectorPath &path, const
    #      QPen &pen, const QRectF &clip, QPainter::RenderHints hints)
    self.uglySide.call(
        'ritual_ZN22QDashedStrokeProcessor7processERK11QVectorPathRK4QPenRK'
        '6QRectF6QFlagsIN8QPainter10RenderHintEE',
        self._addressOf(path), self._valueOf(pen), self._valueOf(clip),
        hints.value,
    )

  @overload(QPainterPath.ElementType, float, float)
  def addElement(
      self,
      type: QPainterPath.ElementType,
      x: float,
      y: float,
  ) -> None:
    """
    Calls Qt's 'void
    QDashedStrokeProcessor::addElement(QPainterPath::ElementType type, qreal
    x, qreal y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdashedstrokeprocessor.html#addElement

    Parameters
    ----------

    type : QPainterPath.ElementType
      Passed on as its number.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.
    """
    #  void QDashedStrokeProcessor::addElement(QPainterPath::ElementType
    #      type, qreal x, qreal y)
    self.uglySide.call(
        'ritual_ZN22QDashedStrokeProcessor10addElementEN12QPainterPath11Ele'
        'mentTypeEdd',
        type.value, x, y,
    )

  @staticmethod
  def elementTypes(*__, **_) -> Never:
    """
    Qt's 'QPainterPath::ElementType *QDashedStrokeProcessor::elementTypes()
    const': gives 'QPainterPath::ElementType', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QDashedStrokeProcessor.elementTypes' has no cute function yet. "
        "Qt's 'QPainterPath::ElementType "
        "*QDashedStrokeProcessor::elementTypes() const': gives "
        "'QPainterPath::ElementType', which has no cute class yet.")

  @staticmethod
  def points(*__, **_) -> Never:
    """
    Qt's 'qreal *QDashedStrokeProcessor::points() const': takes or gives a
    type that cannot be passed yet: qreal *.
    """
    raise NotImplementedError(
        "'QDashedStrokeProcessor.points' has no cute function yet. Qt's "
        "'qreal *QDashedStrokeProcessor::points() const': takes or gives a "
        "type that cannot be passed yet: qreal *.")
