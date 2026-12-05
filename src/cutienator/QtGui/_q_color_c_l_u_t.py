"""
QColorCLUT binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcolorclut_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QColorCLUT to be private: it declares the class in a header it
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
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QColorVector
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColorVector = WAIT['QColorVector']


class QColorCLUT(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QColorCLUT: a plain Python object standing in front
  of one C++ QColorCLUT.

  C++ hands a QColorCLUT around as a copy, so every C++ QColorCLUT behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QColorCLUT that has a ritual and that Python can
  call so far, 4 names in all: 'interpolate', 'interpolateIn', 'isEmpty',
  'apply'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QColorCLUT that Python can read are attributes, 5 in all:
  'gridPointsX', 'gridPointsY', 'gridPointsZ', 'gridPointsW', 'table'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QColorCLUT::~QColorCLUT()': the destructor: Python removes its C++
    QColorCLUT by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QColorCLUT is created at the first use, not by 'QColorCLUT(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QColorCLUT back gives a copy the ritual made for
    Python, in a new cute QColorCLUT.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QColorVector, QColorVector, float)
  def interpolate(
      a: QColorVector,
      b: QColorVector,
      t: float,
  ) -> QColorVector:
    """
    Calls Qt's 'QColorVector QColorCLUT::interpolate(const QColorVector &a,
    const QColorVector &b, float t)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorclut.html#interpolate

    Parameters
    ----------

    a : QColorVector
      Passed on as a value: Qt reads the C++ QColorVector, which stays
      Python's own.

    b : QColorVector
      Passed on as a value: Qt reads the C++ QColorVector, which stays
      Python's own.

    t : float
      Passed on as it is.

    Returns
    -------

    QColorVector
      A new cute QColorVector around the copy Qt gave back. Python owns it.
    """
    #  QColorVector QColorCLUT::interpolate(const QColorVector &a, const
    #      QColorVector &b, float t)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QColorCLUT11interpolateERK12QColorVectorS2_f',
        CuteMixin._valueOf(a), CuteMixin._valueOf(b), t,
    )
    from . import QColorVector
    return QColorVector._cuteOwning(address)

  @staticmethod
  @overload(QColorVector, QColorVector, float)
  def interpolateIn(a: QColorVector, b: QColorVector, t: float) -> None:
    """
    Calls Qt's 'void QColorCLUT::interpolateIn(QColorVector &a, const
    QColorVector &b, float t)'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorclut.html#interpolateIn

    Parameters
    ----------

    a : QColorVector
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    b : QColorVector
      Passed on as a value: Qt reads the C++ QColorVector, which stays
      Python's own.

    t : float
      Passed on as it is.
    """
    #  void QColorCLUT::interpolateIn(QColorVector &a, const QColorVector &b,
    #      float t)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN10QColorCLUT13interpolateInER12QColorVectorRKS0_f',
        CuteMixin._addressOf(a), CuteMixin._valueOf(b), t,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QColorCLUT'

  #  Qt's '~QColorCLUT()'. Naming it makes this a value class: Python owns
  #  every C++ QColorCLUT behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QColorCLUTD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QColorCLUT, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  gridPointsX = Field()
  gridPointsY = Field()
  gridPointsZ = Field()
  gridPointsW = Field()
  table = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gridPointsX.GET
  def _getGridPointsX(self) -> int:
    """
    Reads Qt's data member 'uint32_t QColorCLUT::gridPointsX'.
    """
    #  reads the data member uint32_t QColorCLUT::gridPointsX
    return self.uglySide.call('ritual_get_10QColorCLUT11gridPointsX')

  @gridPointsY.GET
  def _getGridPointsY(self) -> int:
    """
    Reads Qt's data member 'uint32_t QColorCLUT::gridPointsY'.
    """
    #  reads the data member uint32_t QColorCLUT::gridPointsY
    return self.uglySide.call('ritual_get_10QColorCLUT11gridPointsY')

  @gridPointsZ.GET
  def _getGridPointsZ(self) -> int:
    """
    Reads Qt's data member 'uint32_t QColorCLUT::gridPointsZ'.
    """
    #  reads the data member uint32_t QColorCLUT::gridPointsZ
    return self.uglySide.call('ritual_get_10QColorCLUT11gridPointsZ')

  @gridPointsW.GET
  def _getGridPointsW(self) -> int:
    """
    Reads Qt's data member 'uint32_t QColorCLUT::gridPointsW'.
    """
    #  reads the data member uint32_t QColorCLUT::gridPointsW
    return self.uglySide.call('ritual_get_10QColorCLUT11gridPointsW')

  @table.GET
  def _getTable(self) -> QList[QColorVector]:
    """
    Reads Qt's data member 'QList<QColorVector> QColorCLUT::table' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QColorCLUT. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QColorVector> QColorCLUT::table
    address = self.uglySide.call('ritual_get_10QColorCLUT5table')
    from . import QColorVector
    return QList[QColorVector]._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QColorCLUT::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorclut.html#isEmpty
    """
    #  bool QColorCLUT::isEmpty() const
    return self.uglySide.call('ritual_ZNK10QColorCLUT7isEmptyEv')

  @overload(QColorVector)
  def apply(self, v: QColorVector) -> QColorVector:
    """
    Calls Qt's 'QColorVector QColorCLUT::apply(const QColorVector &v) const'.

    Qt's own words: https://doc.qt.io/qt-6/qcolorclut.html#apply

    Parameters
    ----------

    v : QColorVector
      Passed on as a value: Qt reads the C++ QColorVector, which stays
      Python's own.

    Returns
    -------

    QColorVector
      A new cute QColorVector around the copy Qt gave back. Python owns it.
    """
    #  QColorVector QColorCLUT::apply(const QColorVector &v) const
    address = self.uglySide.call(
        'ritual_ZNK10QColorCLUT5applyERK12QColorVector', self._valueOf(v),
    )
    from . import QColorVector
    return QColorVector._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @gridPointsX.SET
  def _setGridPointsX(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QColorCLUT::gridPointsX'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gridPointsX', value, int)
    #  writes the data member uint32_t QColorCLUT::gridPointsX
    self.uglySide.call('ritual_set_10QColorCLUT11gridPointsX', value)

  @gridPointsY.SET
  def _setGridPointsY(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QColorCLUT::gridPointsY'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gridPointsY', value, int)
    #  writes the data member uint32_t QColorCLUT::gridPointsY
    self.uglySide.call('ritual_set_10QColorCLUT11gridPointsY', value)

  @gridPointsZ.SET
  def _setGridPointsZ(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QColorCLUT::gridPointsZ'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gridPointsZ', value, int)
    #  writes the data member uint32_t QColorCLUT::gridPointsZ
    self.uglySide.call('ritual_set_10QColorCLUT11gridPointsZ', value)

  @gridPointsW.SET
  def _setGridPointsW(self, value: int) -> None:
    """
    Writes Qt's data member 'uint32_t QColorCLUT::gridPointsW'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gridPointsW', value, int)
    #  writes the data member uint32_t QColorCLUT::gridPointsW
    self.uglySide.call('ritual_set_10QColorCLUT11gridPointsW', value)

  @table.SET
  def _setTable(self, value: QList[QColorVector]) -> None:
    """
    Writes Qt's data member 'QList<QColorVector> QColorCLUT::table'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QColorVector
    if isinstance(value, (list, tuple)):
      value = QList[QColorVector](value)
    if not isinstance(value, QList[QColorVector]):
      raise TypeException('table', value, QList[QColorVector])
    #  writes the data member QList<QColorVector> QColorCLUT::table
    self.uglySide.call('ritual_set_10QColorCLUT5table', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QColorCLUT:
    """
    Gives a new QColorCLUT made by Qt's copy constructor: a C++ QColorCLUT of
    its own, which Python owns, holding what this one holds.
    """
    return QColorCLUT(self)

  def __deepcopy__(self, memo: dict) -> QColorCLUT:
    """As '__copy__': C++ copies a QColorCLUT whole."""
    return QColorCLUT(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QColorCLUT::QColorCLUT()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolorclut.html#QColorCLUT
    """
    #  QColorCLUT::QColorCLUT()
    self._noteCreation(QColorCLUT, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QColorCLUTC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QColorCLUT) -> None:
    """
    Notes what was given, for Qt's 'QColorCLUT::QColorCLUT(const QColorCLUT
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcolorclut.html#QColorCLUT

    Parameters
    ----------

    other : QColorCLUT
      Passed on as a value: Qt reads the C++ QColorCLUT, which stays Python's
      own.
    """
    #  QColorCLUT::QColorCLUT(const QColorCLUT &other)
    self._noteCreation(QColorCLUT, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QColorCLUTC1ERKS_', self._valueOf(other),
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
