"""
Qt3DCore::BoundingVolumeCalculator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qgeometryview_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::BoundingVolumeCalculator to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QVector3D

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BoundingVolumeCalculator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::BoundingVolumeCalculator: a plain Python
  object standing in front of one C++ Qt3DCore::BoundingVolumeCalculator.

  C++ hands a Qt3DCore::BoundingVolumeCalculator around as a copy, so every
  C++ Qt3DCore::BoundingVolumeCalculator behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::BoundingVolumeCalculator that has a ritual
  and that Python can call so far, 6 names in all: 'min', 'max', 'center',
  'radius', 'isValid', 'apply'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's Qt3DCore::BoundingVolumeCalculator
  that Python can read are attributes, 4 in all: 'm_min', 'm_max',
  'm_center', 'm_radius'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::BoundingVolumeCalculator::~BoundingVolumeCalculator()':
    the destructor: Python removes its C++ Qt3DCore::BoundingVolumeCalculator
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::BoundingVolumeCalculator is created at the first use,
    not by 'Qt3DCore::BoundingVolumeCalculator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::BoundingVolumeCalculator back gives a copy
    the ritual made for Python, in a new cute
    Qt3DCore::BoundingVolumeCalculator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::BoundingVolumeCalculator'

  #  Qt's '~Qt3DCore::BoundingVolumeCalculator()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DCore::BoundingVolumeCalculator
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore24BoundingVolumeCalculatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::BoundingVolumeCalculator, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_min = Field()
  m_max = Field()
  m_center = Field()
  m_radius = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.GET
  def _getM_min(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeCalculator::m_min' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::BoundingVolumeCalculator. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::BoundingVolumeCalculator::m_min
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore24BoundingVolumeCalculator5m_min',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_max.GET
  def _getM_max(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeCalculator::m_max' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::BoundingVolumeCalculator. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::BoundingVolumeCalculator::m_max
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore24BoundingVolumeCalculator5m_max',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_center.GET
  def _getM_center(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeCalculator::m_center' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::BoundingVolumeCalculator. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::BoundingVolumeCalculator::m_center
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore24BoundingVolumeCalculator8m_center',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DCore::BoundingVolumeCalculator::m_radius'.
    """
    #  reads the data member float
    #      Qt3DCore::BoundingVolumeCalculator::m_radius
    return self.uglySide.call(
        'ritual_get_8Qt3DCore24BoundingVolumeCalculator8m_radius',
    )

  def min(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D Qt3DCore::BoundingVolumeCalculator::min()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html#min

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D Qt3DCore::BoundingVolumeCalculator::min() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore24BoundingVolumeCalculator3minEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def max(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D Qt3DCore::BoundingVolumeCalculator::max()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html#max

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D Qt3DCore::BoundingVolumeCalculator::max() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore24BoundingVolumeCalculator3maxEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def center(self) -> QVector3D:
    """
    Calls Qt's 'const QVector3D Qt3DCore::BoundingVolumeCalculator::center()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html#center

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  const QVector3D Qt3DCore::BoundingVolumeCalculator::center() const
    address = self.uglySide.call(
        'ritual_ZNK8Qt3DCore24BoundingVolumeCalculator6centerEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def radius(self) -> float:
    """
    Calls Qt's 'float Qt3DCore::BoundingVolumeCalculator::radius() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html#radius
    """
    #  float Qt3DCore::BoundingVolumeCalculator::radius() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore24BoundingVolumeCalculator6radiusEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::BoundingVolumeCalculator::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html#isValid
    """
    #  bool Qt3DCore::BoundingVolumeCalculator::isValid() const
    return self.uglySide.call(
        'ritual_ZNK8Qt3DCore24BoundingVolumeCalculator7isValidEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_min.SET
  def _setM_min(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeCalculator::m_min'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_min', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::BoundingVolumeCalculator::m_min
    self.uglySide.call(
        'ritual_set_8Qt3DCore24BoundingVolumeCalculator5m_min',
        self._valueOf(value),
    )

  @m_max.SET
  def _setM_max(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeCalculator::m_max'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_max', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::BoundingVolumeCalculator::m_max
    self.uglySide.call(
        'ritual_set_8Qt3DCore24BoundingVolumeCalculator5m_max',
        self._valueOf(value),
    )

  @m_center.SET
  def _setM_center(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::BoundingVolumeCalculator::m_center'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_center', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::BoundingVolumeCalculator::m_center
    self.uglySide.call(
        'ritual_set_8Qt3DCore24BoundingVolumeCalculator8m_center',
        self._valueOf(value),
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DCore::BoundingVolumeCalculator::m_radius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member float
    #      Qt3DCore::BoundingVolumeCalculator::m_radius
    self.uglySide.call(
        'ritual_set_8Qt3DCore24BoundingVolumeCalculator8m_radius', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BoundingVolumeCalculator:
    """
    Gives a new Qt3DCore::BoundingVolumeCalculator made by Qt's copy
    constructor: a C++ Qt3DCore::BoundingVolumeCalculator of its own, which
    Python owns, holding what this one holds.
    """
    return BoundingVolumeCalculator(self)

  def __deepcopy__(self, memo: dict) -> BoundingVolumeCalculator:
    """As '__copy__': C++ copies a Qt3DCore::BoundingVolumeCalculator whole."""
    return BoundingVolumeCalculator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html
    """
    #  Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator()
    self._noteCreation(BoundingVolumeCalculator, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore24BoundingVolumeCalculatorC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BoundingVolumeCalculator) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator(const
    Qt3DCore::BoundingVolumeCalculator &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html

    Parameters
    ----------

    other : BoundingVolumeCalculator
      Passed on as a value: Qt reads the C++
      Qt3DCore::BoundingVolumeCalculator, which stays Python's own.
    """
    #  Qt3DCore::BoundingVolumeCalculator::BoundingVolumeCalculator(const
    #      Qt3DCore::BoundingVolumeCalculator &other)
    self._noteCreation(BoundingVolumeCalculator, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore24BoundingVolumeCalculatorC1ERKS0_',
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

  @overload(
      WAIT['Qt3DCore.QAttribute'], WAIT['Qt3DCore.QAttribute'], int, bool,
      int,
  )
  @overload(WAIT['Qt3DCore.QAttribute'], NoneType, int, bool, int)
  @overload(NoneType, WAIT['Qt3DCore.QAttribute'], int, bool, int)
  @overload(NoneType, NoneType, int, bool, int)
  def apply(
      self,
      positionAttribute: Optional[Qt3DCore.QAttribute],
      indexAttribute: Optional[Qt3DCore.QAttribute],
      drawVertexCount: int,
      primitiveRestartEnabled: bool,
      primitiveRestartIndex: int,
  ) -> bool:
    """
    Calls Qt's 'bool Qt3DCore::BoundingVolumeCalculator::apply(QAttribute
    *positionAttribute, QAttribute *indexAttribute, int drawVertexCount, bool
    primitiveRestartEnabled, int primitiveRestartIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-boundingvolumecalculator.html#apply

    Parameters
    ----------

    positionAttribute : Optional[Qt3DCore.QAttribute]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indexAttribute : Optional[Qt3DCore.QAttribute]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    drawVertexCount : int
      Passed on as it is.

    primitiveRestartEnabled : bool
      Passed on as it is.

    primitiveRestartIndex : int
      Passed on as it is.
    """
    #  bool Qt3DCore::BoundingVolumeCalculator::apply(QAttribute
    #      *positionAttribute, QAttribute *indexAttribute, int
    #      drawVertexCount, bool primitiveRestartEnabled, int
    #      primitiveRestartIndex)
    return self.uglySide.call(
        'ritual_ZN8Qt3DCore24BoundingVolumeCalculator5applyEPNS_10QAttribut'
        'eES2_ibi',
        self._addressOf(positionAttribute), self._addressOf(indexAttribute),
        drawVertexCount, primitiveRestartEnabled, primitiveRestartIndex,
    )
