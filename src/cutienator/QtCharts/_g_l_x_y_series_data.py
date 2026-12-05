"""
GLXYSeriesData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/glxyseriesdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means GLXYSeriesData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QAbstractSeries


class GLXYSeriesData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's GLXYSeriesData: a plain Python object standing in
  front of one C++ GLXYSeriesData.

  C++ hands a GLXYSeriesData around as a copy, so every C++ GLXYSeriesData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's GLXYSeriesData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's GLXYSeriesData that Python
  can read are attributes, 9 in all: 'array', 'dirty', 'color', 'width',
  'type', 'min', 'delta', 'visible', 'matrix'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'GLXYSeriesData &GLXYSeriesData::operator=(const GLXYSeriesData
    &data)': assignment: Python binds a name and has no operator for it.
  - Qt's 'GLXYSeriesData::~GLXYSeriesData()': the destructor: Python removes
    its C++ GLXYSeriesData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ GLXYSeriesData is created at the first use, not by
    'GLXYSeriesData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a GLXYSeriesData back gives a copy the ritual made for
    Python, in a new cute GLXYSeriesData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'GLXYSeriesData'

  #  Qt's '~GLXYSeriesData()'. Naming it makes this a value class: Python
  #  owns every C++ GLXYSeriesData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14GLXYSeriesDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's GLXYSeriesData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  array = Field()
  dirty = Field()
  color = Field()
  width = Field()
  type = Field()
  min = Field()
  delta = Field()
  visible = Field()
  matrix = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.GET
  def _getArray(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float> GLXYSeriesData::array' in place:
    what it gives stands for the member itself, and a change made through it
    changes this GLXYSeriesData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<float> GLXYSeriesData::array
    address = self.uglySide.call('ritual_get_14GLXYSeriesData5array')
    return QList['float']._cuteInside(address, self)

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool GLXYSeriesData::dirty'.
    """
    #  reads the data member bool GLXYSeriesData::dirty
    return self.uglySide.call('ritual_get_14GLXYSeriesData5dirty')

  @color.GET
  def _getColor(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D GLXYSeriesData::color' in place: what
    it gives stands for the member itself, and a change made through it
    changes this GLXYSeriesData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D GLXYSeriesData::color
    address = self.uglySide.call('ritual_get_14GLXYSeriesData5color')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> float:
    """
    Reads Qt's data member 'float GLXYSeriesData::width'.
    """
    #  reads the data member float GLXYSeriesData::width
    return self.uglySide.call('ritual_get_14GLXYSeriesData5width')

  @type.GET
  def _getType(self) -> QAbstractSeries.SeriesType:
    """
    Reads Qt's data member 'QAbstractSeries::SeriesType
    GLXYSeriesData::type'.
    """
    #  reads the data member QAbstractSeries::SeriesType GLXYSeriesData::type
    return QAbstractSeries.SeriesType(self.uglySide.call(
        'ritual_get_14GLXYSeriesData4type',
    ))

  @min.GET
  def _getMin(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D GLXYSeriesData::min' in place: what it
    gives stands for the member itself, and a change made through it changes
    this GLXYSeriesData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector2D GLXYSeriesData::min
    address = self.uglySide.call('ritual_get_14GLXYSeriesData3min')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @delta.GET
  def _getDelta(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D GLXYSeriesData::delta' in place: what
    it gives stands for the member itself, and a change made through it
    changes this GLXYSeriesData. It keeps this object alive while it is held.
    """
    #  reads the data member QVector2D GLXYSeriesData::delta
    address = self.uglySide.call('ritual_get_14GLXYSeriesData5delta')
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @visible.GET
  def _getVisible(self) -> bool:
    """
    Reads Qt's data member 'bool GLXYSeriesData::visible'.
    """
    #  reads the data member bool GLXYSeriesData::visible
    return self.uglySide.call('ritual_get_14GLXYSeriesData7visible')

  @matrix.GET
  def _getMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 GLXYSeriesData::matrix' in place: what
    it gives stands for the member itself, and a change made through it
    changes this GLXYSeriesData. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4 GLXYSeriesData::matrix
    address = self.uglySide.call('ritual_get_14GLXYSeriesData6matrix')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.SET
  def _setArray(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float> GLXYSeriesData::array'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('array', value, QList['float'])
    #  writes the data member QList<float> GLXYSeriesData::array
    self.uglySide.call(
        'ritual_set_14GLXYSeriesData5array', self._valueOf(value),
    )

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool GLXYSeriesData::dirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool GLXYSeriesData::dirty
    self.uglySide.call('ritual_set_14GLXYSeriesData5dirty', value)

  @color.SET
  def _setColor(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D GLXYSeriesData::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('color', value, QVector3D)
    #  writes the data member QVector3D GLXYSeriesData::color
    self.uglySide.call(
        'ritual_set_14GLXYSeriesData5color', self._valueOf(value),
    )

  @width.SET
  def _setWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'float GLXYSeriesData::width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('width', value, int, float)
    #  writes the data member float GLXYSeriesData::width
    self.uglySide.call('ritual_set_14GLXYSeriesData5width', value)

  @type.SET
  def _setType(self, value: QAbstractSeries.SeriesType) -> None:
    """
    Writes Qt's data member 'QAbstractSeries::SeriesType
    GLXYSeriesData::type'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, QAbstractSeries.SeriesType):
      raise TypeException('type', value, QAbstractSeries.SeriesType)
    #  writes the data member QAbstractSeries::SeriesType
    #      GLXYSeriesData::type
    self.uglySide.call('ritual_set_14GLXYSeriesData4type', value.value)

  @min.SET
  def _setMin(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D GLXYSeriesData::min'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('min', value, QVector2D)
    #  writes the data member QVector2D GLXYSeriesData::min
    self.uglySide.call(
        'ritual_set_14GLXYSeriesData3min', self._valueOf(value),
    )

  @delta.SET
  def _setDelta(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D GLXYSeriesData::delta'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('delta', value, QVector2D)
    #  writes the data member QVector2D GLXYSeriesData::delta
    self.uglySide.call(
        'ritual_set_14GLXYSeriesData5delta', self._valueOf(value),
    )

  @visible.SET
  def _setVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool GLXYSeriesData::visible'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visible', value, bool)
    #  writes the data member bool GLXYSeriesData::visible
    self.uglySide.call('ritual_set_14GLXYSeriesData7visible', value)

  @matrix.SET
  def _setMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 GLXYSeriesData::matrix'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('matrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 GLXYSeriesData::matrix
    self.uglySide.call(
        'ritual_set_14GLXYSeriesData6matrix', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GLXYSeriesData:
    """
    Gives a new GLXYSeriesData made by Qt's copy constructor: a C++
    GLXYSeriesData of its own, which Python owns, holding what this one
    holds.
    """
    return GLXYSeriesData(self)

  def __deepcopy__(self, memo: dict) -> GLXYSeriesData:
    """As '__copy__': C++ copies a GLXYSeriesData whole."""
    return GLXYSeriesData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'GLXYSeriesData::GLXYSeriesData()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/glxyseriesdata.html#GLXYSeriesData
    """
    #  GLXYSeriesData::GLXYSeriesData()
    self._noteCreation(GLXYSeriesData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN14GLXYSeriesDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GLXYSeriesData) -> None:
    """
    Notes what was given, for Qt's 'GLXYSeriesData::GLXYSeriesData(const
    GLXYSeriesData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/glxyseriesdata.html#GLXYSeriesData

    Parameters
    ----------

    other : GLXYSeriesData
      Passed on as a value: Qt reads the C++ GLXYSeriesData, which stays
      Python's own.
    """
    #  GLXYSeriesData::GLXYSeriesData(const GLXYSeriesData &other)
    self._noteCreation(GLXYSeriesData, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN14GLXYSeriesDataC1ERKS_', self._valueOf(other),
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
