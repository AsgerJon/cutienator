"""
QSpline3DSeriesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qspline3dseries_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSpline3DSeriesPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QScatter3DSeriesPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSpline3DSeries


class QSpline3DSeriesPrivate(QScatter3DSeriesPrivate):
  """
  The cute side of Qt's QSpline3DSeriesPrivate: a plain Python object
  standing in front of one C++ QSpline3DSeriesPrivate.

  It is built on the cute 'QScatter3DSeriesPrivate', as Qt's
  QSpline3DSeriesPrivate is built on Qt's QScatter3DSeriesPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSpline3DSeriesPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSpline3DSeriesPrivate that Python can read are attributes, 6 in all:
  'm_splineVisible', 'm_tension', 'm_knotting', 'm_looping', 'm_splineColor',
  'm_resolution'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSpline3DSeries *QSpline3DSeriesPrivate::q_func() const':
    takes in Python what 'QSpline3DSeries *QSpline3DSeriesPrivate::q_func()'
    takes.
  - Qt's 'QSpline3DSeriesPrivate::~QSpline3DSeriesPrivate()': the destructor:
    Python never removes a C++ QSpline3DSeriesPrivate.

  What to expect
  --------------

  - The C++ QSpline3DSeriesPrivate is created at the first use, not by
    'QSpline3DSeriesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSpline3DSeriesPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSpline3DSeriesPrivate'

  #  A C++ QSpline3DSeriesPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSpline3DSeriesPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSpline3DSeriesPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_splineVisible = Field()
  m_tension = Field()
  m_knotting = Field()
  m_looping = Field()
  m_splineColor = Field()
  m_resolution = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_splineVisible.GET
  def _getM_splineVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QSpline3DSeriesPrivate::m_splineVisible'.
    """
    #  reads the data member bool QSpline3DSeriesPrivate::m_splineVisible
    return self.uglySide.call(
        'ritual_get_22QSpline3DSeriesPrivate15m_splineVisible',
    )

  @m_tension.GET
  def _getM_tension(self) -> float:
    """
    Reads Qt's data member 'qreal QSpline3DSeriesPrivate::m_tension'.
    """
    #  reads the data member qreal QSpline3DSeriesPrivate::m_tension
    return self.uglySide.call(
        'ritual_get_22QSpline3DSeriesPrivate9m_tension',
    )

  @m_knotting.GET
  def _getM_knotting(self) -> float:
    """
    Reads Qt's data member 'qreal QSpline3DSeriesPrivate::m_knotting'.
    """
    #  reads the data member qreal QSpline3DSeriesPrivate::m_knotting
    return self.uglySide.call(
        'ritual_get_22QSpline3DSeriesPrivate10m_knotting',
    )

  @m_looping.GET
  def _getM_looping(self) -> bool:
    """
    Reads Qt's data member 'bool QSpline3DSeriesPrivate::m_looping'.
    """
    #  reads the data member bool QSpline3DSeriesPrivate::m_looping
    return self.uglySide.call(
        'ritual_get_22QSpline3DSeriesPrivate9m_looping',
    )

  @m_splineColor.GET
  def _getM_splineColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSpline3DSeriesPrivate::m_splineColor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSpline3DSeriesPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QSpline3DSeriesPrivate::m_splineColor
    address = self.uglySide.call(
        'ritual_get_22QSpline3DSeriesPrivate13m_splineColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_resolution.GET
  def _getM_resolution(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSpline3DSeriesPrivate::m_resolution'.
    """
    #  reads the data member qsizetype QSpline3DSeriesPrivate::m_resolution
    return self.uglySide.call(
        'ritual_get_22QSpline3DSeriesPrivate12m_resolution',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_splineVisible.SET
  def _setM_splineVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSpline3DSeriesPrivate::m_splineVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_splineVisible', value, bool)
    #  writes the data member bool QSpline3DSeriesPrivate::m_splineVisible
    self.uglySide.call(
        'ritual_set_22QSpline3DSeriesPrivate15m_splineVisible', value,
    )

  @m_tension.SET
  def _setM_tension(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpline3DSeriesPrivate::m_tension'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_tension', value, int, float)
    #  writes the data member qreal QSpline3DSeriesPrivate::m_tension
    self.uglySide.call(
        'ritual_set_22QSpline3DSeriesPrivate9m_tension', value,
    )

  @m_knotting.SET
  def _setM_knotting(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSpline3DSeriesPrivate::m_knotting'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_knotting', value, int, float)
    #  writes the data member qreal QSpline3DSeriesPrivate::m_knotting
    self.uglySide.call(
        'ritual_set_22QSpline3DSeriesPrivate10m_knotting', value,
    )

  @m_looping.SET
  def _setM_looping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSpline3DSeriesPrivate::m_looping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_looping', value, bool)
    #  writes the data member bool QSpline3DSeriesPrivate::m_looping
    self.uglySide.call(
        'ritual_set_22QSpline3DSeriesPrivate9m_looping', value,
    )

  @m_splineColor.SET
  def _setM_splineColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QSpline3DSeriesPrivate::m_splineColor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_splineColor', value, QColor)
    #  writes the data member QColor QSpline3DSeriesPrivate::m_splineColor
    self.uglySide.call(
        'ritual_set_22QSpline3DSeriesPrivate13m_splineColor',
        self._valueOf(value),
    )

  @m_resolution.SET
  def _setM_resolution(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSpline3DSeriesPrivate::m_resolution'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_resolution', value, int)
    #  writes the data member qsizetype QSpline3DSeriesPrivate::m_resolution
    self.uglySide.call(
        'ritual_set_22QSpline3DSeriesPrivate12m_resolution', value,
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
    'QSpline3DSeriesPrivate::QSpline3DSeriesPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qspline3dseriesprivate.html#QSpline3DSeriesPrivate
    """
    #  QSpline3DSeriesPrivate::QSpline3DSeriesPrivate()
    self._noteCreation(QSpline3DSeriesPrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN22QSpline3DSeriesPrivateC1Ev',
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

  def q_func(self) -> Optional[QSpline3DSeries]:
    """
    Calls Qt's 'QSpline3DSeries *QSpline3DSeriesPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qspline3dseriesprivate.html#q_func

    Returns
    -------

    Optional[QSpline3DSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpline3DSeries *QSpline3DSeriesPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QSpline3DSeriesPrivate6q_funcEv',
    )
    from . import QSpline3DSeries
    return QSpline3DSeries._cuteAt(address)
