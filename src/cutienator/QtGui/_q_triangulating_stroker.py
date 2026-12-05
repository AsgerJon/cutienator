"""
QTriangulatingStroker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtriangulatingstroker_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTriangulatingStroker to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QRectF
  from . import QPen, QVectorPath
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPen = WAIT['QPen']
  QRectF = WAIT['QRectF']
  QVectorPath = WAIT['QVectorPath']


class QTriangulatingStroker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTriangulatingStroker: a plain Python object standing
  in front of one C++ QTriangulatingStroker.

  What exists
  -----------

  Every function of Qt's QTriangulatingStroker that has a ritual and that
  Python can call so far, 12 names in all: 'process', 'vertexCount',
  'vertices', 'setInvScale', 'emitLineSegment', 'moveTo', 'lineTo',
  'cubicTo', 'join', 'normalVector', 'endCap', 'endCapOrJoinClosed'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QTriangulatingStroker that Python can read are attributes, 14 in all:
  'm_cx', 'm_cy', 'm_nvx', 'm_nvy', 'm_width', 'm_miter_limit',
  'm_roundness', 'm_sin_theta', 'm_cos_theta', 'm_inv_scale',
  'm_curvyness_mul', 'm_curvyness_add', 'm_join_style', 'm_cap_style'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QTriangulatingStroker::arcPoints(float cx, float cy, float
    fromX, float fromY, float toX, float toY, QVarLengthArray<float>
    &points)': names 'QVarLengthArray<float>', which has no cute class yet.

  What to expect
  --------------

  - The C++ QTriangulatingStroker is created at the first use, not by
    'QTriangulatingStroker(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTriangulatingStroker.
  - Each name of Qt's QTriangulatingStroker that has no cute function yet,
    'arcPoints', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTriangulatingStroker'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTriangulatingStroker, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_cx = Field()
  m_cy = Field()
  m_nvx = Field()
  m_nvy = Field()
  m_width = Field()
  m_miter_limit = Field()
  m_roundness = Field()
  m_sin_theta = Field()
  m_cos_theta = Field()
  m_inv_scale = Field()
  m_curvyness_mul = Field()
  m_curvyness_add = Field()
  m_join_style = Field()
  m_cap_style = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cx.GET
  def _getM_cx(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_cx'.
    """
    #  reads the data member float QTriangulatingStroker::m_cx
    return self.uglySide.call('ritual_get_21QTriangulatingStroker4m_cx')

  @m_cy.GET
  def _getM_cy(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_cy'.
    """
    #  reads the data member float QTriangulatingStroker::m_cy
    return self.uglySide.call('ritual_get_21QTriangulatingStroker4m_cy')

  @m_nvx.GET
  def _getM_nvx(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_nvx'.
    """
    #  reads the data member float QTriangulatingStroker::m_nvx
    return self.uglySide.call('ritual_get_21QTriangulatingStroker5m_nvx')

  @m_nvy.GET
  def _getM_nvy(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_nvy'.
    """
    #  reads the data member float QTriangulatingStroker::m_nvy
    return self.uglySide.call('ritual_get_21QTriangulatingStroker5m_nvy')

  @m_width.GET
  def _getM_width(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_width'.
    """
    #  reads the data member float QTriangulatingStroker::m_width
    return self.uglySide.call('ritual_get_21QTriangulatingStroker7m_width')

  @m_miter_limit.GET
  def _getM_miter_limit(self) -> float:
    """
    Reads Qt's data member 'qreal QTriangulatingStroker::m_miter_limit'.
    """
    #  reads the data member qreal QTriangulatingStroker::m_miter_limit
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker13m_miter_limit',
    )

  @m_roundness.GET
  def _getM_roundness(self) -> int:
    """
    Reads Qt's data member 'int QTriangulatingStroker::m_roundness'.
    """
    #  reads the data member int QTriangulatingStroker::m_roundness
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker11m_roundness',
    )

  @m_sin_theta.GET
  def _getM_sin_theta(self) -> float:
    """
    Reads Qt's data member 'qreal QTriangulatingStroker::m_sin_theta'.
    """
    #  reads the data member qreal QTriangulatingStroker::m_sin_theta
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker11m_sin_theta',
    )

  @m_cos_theta.GET
  def _getM_cos_theta(self) -> float:
    """
    Reads Qt's data member 'qreal QTriangulatingStroker::m_cos_theta'.
    """
    #  reads the data member qreal QTriangulatingStroker::m_cos_theta
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker11m_cos_theta',
    )

  @m_inv_scale.GET
  def _getM_inv_scale(self) -> float:
    """
    Reads Qt's data member 'qreal QTriangulatingStroker::m_inv_scale'.
    """
    #  reads the data member qreal QTriangulatingStroker::m_inv_scale
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker11m_inv_scale',
    )

  @m_curvyness_mul.GET
  def _getM_curvyness_mul(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_curvyness_mul'.
    """
    #  reads the data member float QTriangulatingStroker::m_curvyness_mul
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker15m_curvyness_mul',
    )

  @m_curvyness_add.GET
  def _getM_curvyness_add(self) -> float:
    """
    Reads Qt's data member 'float QTriangulatingStroker::m_curvyness_add'.
    """
    #  reads the data member float QTriangulatingStroker::m_curvyness_add
    return self.uglySide.call(
        'ritual_get_21QTriangulatingStroker15m_curvyness_add',
    )

  @m_join_style.GET
  def _getM_join_style(self) -> Qt.PenJoinStyle:
    """
    Reads Qt's data member 'Qt::PenJoinStyle
    QTriangulatingStroker::m_join_style'.
    """
    #  reads the data member Qt::PenJoinStyle
    #      QTriangulatingStroker::m_join_style
    return Qt.PenJoinStyle(self.uglySide.call(
        'ritual_get_21QTriangulatingStroker12m_join_style',
    ))

  @m_cap_style.GET
  def _getM_cap_style(self) -> Qt.PenCapStyle:
    """
    Reads Qt's data member 'Qt::PenCapStyle
    QTriangulatingStroker::m_cap_style'.
    """
    #  reads the data member Qt::PenCapStyle
    #      QTriangulatingStroker::m_cap_style
    return Qt.PenCapStyle(self.uglySide.call(
        'ritual_get_21QTriangulatingStroker11m_cap_style',
    ))

  def vertexCount(self) -> int:
    """
    Calls Qt's 'int QTriangulatingStroker::vertexCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#vertexCount
    """
    #  int QTriangulatingStroker::vertexCount() const
    return self.uglySide.call(
        'ritual_ZNK21QTriangulatingStroker11vertexCountEv',
    )

  def vertices(self) -> Optional[int]:
    """
    Calls Qt's 'const float *QTriangulatingStroker::vertices() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#vertices

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const float *', as a number; None when Qt
      gave back no address.
    """
    #  const float *QTriangulatingStroker::vertices() const
    return self.uglySide.call('ritual_ZNK21QTriangulatingStroker8verticesEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cx.SET
  def _setM_cx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_cx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_cx', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_cx
    self.uglySide.call('ritual_set_21QTriangulatingStroker4m_cx', value)

  @m_cy.SET
  def _setM_cy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_cy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_cy', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_cy
    self.uglySide.call('ritual_set_21QTriangulatingStroker4m_cy', value)

  @m_nvx.SET
  def _setM_nvx(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_nvx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_nvx', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_nvx
    self.uglySide.call('ritual_set_21QTriangulatingStroker5m_nvx', value)

  @m_nvy.SET
  def _setM_nvy(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_nvy'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_nvy', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_nvy
    self.uglySide.call('ritual_set_21QTriangulatingStroker5m_nvy', value)

  @m_width.SET
  def _setM_width(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_width'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_width', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_width
    self.uglySide.call('ritual_set_21QTriangulatingStroker7m_width', value)

  @m_miter_limit.SET
  def _setM_miter_limit(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTriangulatingStroker::m_miter_limit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_miter_limit', value, int, float)
    #  writes the data member qreal QTriangulatingStroker::m_miter_limit
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker13m_miter_limit', value,
    )

  @m_roundness.SET
  def _setM_roundness(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTriangulatingStroker::m_roundness'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_roundness', value, int)
    #  writes the data member int QTriangulatingStroker::m_roundness
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker11m_roundness', value,
    )

  @m_sin_theta.SET
  def _setM_sin_theta(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTriangulatingStroker::m_sin_theta'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sin_theta', value, int, float)
    #  writes the data member qreal QTriangulatingStroker::m_sin_theta
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker11m_sin_theta', value,
    )

  @m_cos_theta.SET
  def _setM_cos_theta(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTriangulatingStroker::m_cos_theta'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_cos_theta', value, int, float)
    #  writes the data member qreal QTriangulatingStroker::m_cos_theta
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker11m_cos_theta', value,
    )

  @m_inv_scale.SET
  def _setM_inv_scale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTriangulatingStroker::m_inv_scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_inv_scale', value, int, float)
    #  writes the data member qreal QTriangulatingStroker::m_inv_scale
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker11m_inv_scale', value,
    )

  @m_curvyness_mul.SET
  def _setM_curvyness_mul(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_curvyness_mul'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_curvyness_mul', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_curvyness_mul
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker15m_curvyness_mul', value,
    )

  @m_curvyness_add.SET
  def _setM_curvyness_add(self, value: float) -> None:
    """
    Writes Qt's data member 'float QTriangulatingStroker::m_curvyness_add'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_curvyness_add', value, int, float)
    #  writes the data member float QTriangulatingStroker::m_curvyness_add
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker15m_curvyness_add', value,
    )

  @m_join_style.SET
  def _setM_join_style(self, value: Qt.PenJoinStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenJoinStyle
    QTriangulatingStroker::m_join_style'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenJoinStyle):
      raise TypeException('m_join_style', value, Qt.PenJoinStyle)
    #  writes the data member Qt::PenJoinStyle
    #      QTriangulatingStroker::m_join_style
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker12m_join_style', value.value,
    )

  @m_cap_style.SET
  def _setM_cap_style(self, value: Qt.PenCapStyle) -> None:
    """
    Writes Qt's data member 'Qt::PenCapStyle
    QTriangulatingStroker::m_cap_style'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.PenCapStyle):
      raise TypeException('m_cap_style', value, Qt.PenCapStyle)
    #  writes the data member Qt::PenCapStyle
    #      QTriangulatingStroker::m_cap_style
    self.uglySide.call(
        'ritual_set_21QTriangulatingStroker11m_cap_style', value.value,
    )

  @overload(float)
  def setInvScale(self, invScale: float) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::setInvScale(qreal invScale)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#setInvScale

    Parameters
    ----------

    invScale : float
      Passed on as it is.
    """
    #  void QTriangulatingStroker::setInvScale(qreal invScale)
    self.uglySide.call(
        'ritual_ZN21QTriangulatingStroker11setInvScaleEd', invScale,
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
    'QTriangulatingStroker::QTriangulatingStroker()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#QTriangulatingStroker
    """
    #  QTriangulatingStroker::QTriangulatingStroker()
    self._noteCreation(QTriangulatingStroker, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QTriangulatingStrokerC1Ev',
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
    Calls Qt's 'void QTriangulatingStroker::process(const QVectorPath &path,
    const QPen &pen, const QRectF &clip, QPainter::RenderHints hints)'.

    Qt's own words: https://doc.qt.io/qt-6/qtriangulatingstroker.html#process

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
    #  void QTriangulatingStroker::process(const QVectorPath &path, const
    #      QPen &pen, const QRectF &clip, QPainter::RenderHints hints)
    self.uglySide.call(
        'ritual_ZN21QTriangulatingStroker7processERK11QVectorPathRK4QPenRK6'
        'QRectF6QFlagsIN8QPainter10RenderHintEE',
        self._addressOf(path), self._valueOf(pen), self._valueOf(clip),
        hints.value,
    )

  @overload(float, float, float, float)
  def emitLineSegment(
      self,
      x: float,
      y: float,
      nx: float,
      ny: float,
  ) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::emitLineSegment(float x, float y,
    float nx, float ny)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#emitLineSegment

    Parameters
    ----------

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    nx : float
      Passed on as it is.

    ny : float
      Passed on as it is.
    """
    #  void QTriangulatingStroker::emitLineSegment(float x, float y, float
    #      nx, float ny)
    self.uglySide.call(
        'ritual_ZN21QTriangulatingStroker15emitLineSegmentEffff',
        x, y, nx, ny,
    )

  @overload(object)
  def moveTo(self, pts: object) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::moveTo(const qreal *pts)'.

    Qt's own words: https://doc.qt.io/qt-6/qtriangulatingstroker.html#moveTo

    Parameters
    ----------

    pts : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QTriangulatingStroker::moveTo(const qreal *pts)
    pts = self._memoryOf(pts, ctypes.c_double, False)
    self.uglySide.call('ritual_ZN21QTriangulatingStroker6moveToEPKd', pts[0])

  @overload(object)
  def lineTo(self, pts: object) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::lineTo(const qreal *pts)'.

    Qt's own words: https://doc.qt.io/qt-6/qtriangulatingstroker.html#lineTo

    Parameters
    ----------

    pts : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QTriangulatingStroker::lineTo(const qreal *pts)
    pts = self._memoryOf(pts, ctypes.c_double, False)
    self.uglySide.call('ritual_ZN21QTriangulatingStroker6lineToEPKd', pts[0])

  @overload(object)
  def cubicTo(self, pts: object) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::cubicTo(const qreal *pts)'.

    Qt's own words: https://doc.qt.io/qt-6/qtriangulatingstroker.html#cubicTo

    Parameters
    ----------

    pts : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QTriangulatingStroker::cubicTo(const qreal *pts)
    pts = self._memoryOf(pts, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN21QTriangulatingStroker7cubicToEPKd', pts[0],
    )

  @overload(object)
  def join(self, pts: object) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::join(const qreal *pts)'.

    Qt's own words: https://doc.qt.io/qt-6/qtriangulatingstroker.html#join

    Parameters
    ----------

    pts : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QTriangulatingStroker::join(const qreal *pts)
    pts = self._memoryOf(pts, ctypes.c_double, False)
    self.uglySide.call('ritual_ZN21QTriangulatingStroker4joinEPKd', pts[0])

  @overload(float, float, float, float)
  def normalVector(
      self,
      x1: float,
      y1: float,
      x2: float,
      y2: float,
  ) -> Tuple[float, float]:
    """
    Calls Qt's 'void QTriangulatingStroker::normalVector(float x1, float y1,
    float x2, float y2, float *nx, float *ny)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#normalVector

    Parameters
    ----------

    x1 : float
      Passed on as it is.

    y1 : float
      Passed on as it is.

    x2 : float
      Passed on as it is.

    y2 : float
      Passed on as it is.

    Returns
    -------

    Tuple[float, float]
      What Qt left in 'nx' and 'ny', in that order.
    """
    #  void QTriangulatingStroker::normalVector(float x1, float y1, float x2,
    #      float y2, float *nx, float *ny)
    nx = ctypes.c_float()
    ny = ctypes.c_float()
    self.uglySide.call(
        'ritual_ZN21QTriangulatingStroker12normalVectorEffffPfS0_',
        x1, y1, x2, y2, ctypes.addressof(nx), ctypes.addressof(ny),
    )
    return nx.value, ny.value

  @overload(object)
  def endCap(self, pts: object) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::endCap(const qreal *pts)'.

    Qt's own words: https://doc.qt.io/qt-6/qtriangulatingstroker.html#endCap

    Parameters
    ----------

    pts : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void QTriangulatingStroker::endCap(const qreal *pts)
    pts = self._memoryOf(pts, ctypes.c_double, False)
    self.uglySide.call('ritual_ZN21QTriangulatingStroker6endCapEPKd', pts[0])

  @overload(object, object, bool, bool)
  def endCapOrJoinClosed(
      self,
      start: object,
      cur: object,
      implicitClose: bool,
      endsAtStart: bool,
  ) -> None:
    """
    Calls Qt's 'void QTriangulatingStroker::endCapOrJoinClosed(const qreal
    *start, const qreal *cur, bool implicitClose, bool endsAtStart)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtriangulatingstroker.html#endCapOrJoinClosed

    Parameters
    ----------

    start : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    cur : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    implicitClose : bool
      Passed on as it is.

    endsAtStart : bool
      Passed on as it is.
    """
    #  void QTriangulatingStroker::endCapOrJoinClosed(const qreal *start,
    #      const qreal *cur, bool implicitClose, bool endsAtStart)
    start = self._memoryOf(start, ctypes.c_double, False)
    cur = self._memoryOf(cur, ctypes.c_double, False)
    self.uglySide.call(
        'ritual_ZN21QTriangulatingStroker18endCapOrJoinClosedEPKdS1_bb',
        start[0], cur[0], implicitClose, endsAtStart,
    )

  @staticmethod
  def arcPoints(*__, **_) -> Never:
    """
    Qt's 'void QTriangulatingStroker::arcPoints(float cx, float cy, float
    fromX, float fromY, float toX, float toY, QVarLengthArray<float>
    &points)': names 'QVarLengthArray<float>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QTriangulatingStroker.arcPoints' has no cute function yet. Qt's "
        "'void QTriangulatingStroker::arcPoints(float cx, float cy, float "
        "fromX, float fromY, float toX, float toY, QVarLengthArray<float> "
        "&points)': names 'QVarLengthArray<float>', which has no cute class "
        "yet.")
