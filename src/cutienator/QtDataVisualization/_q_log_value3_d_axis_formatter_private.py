"""
QLogValue3DAxisFormatterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qlogvalue3daxisformatter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QLogValue3DAxisFormatterPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QValue3DAxisFormatterPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QLogValue3DAxisFormatter, QValue3DAxisFormatter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QValue3DAxisFormatter = WAIT['QtDataVisualization:QValue3DAxisFormatter']


class QLogValue3DAxisFormatterPrivate(QValue3DAxisFormatterPrivate):
  """
  The cute side of Qt's QLogValue3DAxisFormatterPrivate: a plain Python
  object standing in front of one C++ QLogValue3DAxisFormatterPrivate.

  It is built on the cute 'QValue3DAxisFormatterPrivate', as Qt's
  QLogValue3DAxisFormatterPrivate is built on Qt's
  QValue3DAxisFormatterPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLogValue3DAxisFormatterPrivate that has a ritual
  and that Python can call so far, 6 names in all: 'metaObject',
  'recalculate', 'populateCopy', 'positionAt', 'valueAt', 'qptr'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's QLogValue3DAxisFormatterPrivate that
  Python can read are attributes, 8 in all: 'm_base', 'm_logMin', 'm_logMax',
  'm_logRangeNormalizer', 'm_autoSubGrid', 'm_showEdgeLabels',
  'm_evenMinSegment', 'm_evenMaxSegment'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QLogValue3DAxisFormatterPrivate::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int QLogValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'QLogValue3DAxisFormatterPrivate::~QLogValue3DAxisFormatterPrivate()':
    the destructor: Python never removes a C++
    QLogValue3DAxisFormatterPrivate.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 2 not a gap; 2 leans on
  'QLogValue3DAxisFormatterPrivate.

  What to expect
  --------------

  - The C++ QLogValue3DAxisFormatterPrivate is created at the first use, not
    by 'QLogValue3DAxisFormatterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLogValue3DAxisFormatterPrivate.
  - Qt tells when it has removed the C++ QLogValue3DAxisFormatterPrivate.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QLogValue3DAxisFormatterPrivate that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'QLogValue3DAxisFormatterPrivate'

  #  A C++ QLogValue3DAxisFormatterPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLogValue3DAxisFormatterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLogValue3DAxisFormatterPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_base = Field()
  m_logMin = Field()
  m_logMax = Field()
  m_logRangeNormalizer = Field()
  m_autoSubGrid = Field()
  m_showEdgeLabels = Field()
  m_evenMinSegment = Field()
  m_evenMaxSegment = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_base.GET
  def _getM_base(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValue3DAxisFormatterPrivate::m_base'.
    """
    #  reads the data member qreal QLogValue3DAxisFormatterPrivate::m_base
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate6m_base',
    )

  @m_logMin.GET
  def _getM_logMin(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValue3DAxisFormatterPrivate::m_logMin'.
    """
    #  reads the data member qreal QLogValue3DAxisFormatterPrivate::m_logMin
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate8m_logMin',
    )

  @m_logMax.GET
  def _getM_logMax(self) -> float:
    """
    Reads Qt's data member 'qreal QLogValue3DAxisFormatterPrivate::m_logMax'.
    """
    #  reads the data member qreal QLogValue3DAxisFormatterPrivate::m_logMax
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate8m_logMax',
    )

  @m_logRangeNormalizer.GET
  def _getM_logRangeNormalizer(self) -> float:
    """
    Reads Qt's data member 'qreal
    QLogValue3DAxisFormatterPrivate::m_logRangeNormalizer'.
    """
    #  reads the data member qreal
    #      QLogValue3DAxisFormatterPrivate::m_logRangeNormalizer
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate20m_logRangeNormalizer',
    )

  @m_autoSubGrid.GET
  def _getM_autoSubGrid(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_autoSubGrid'.
    """
    #  reads the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_autoSubGrid
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate13m_autoSubGrid',
    )

  @m_showEdgeLabels.GET
  def _getM_showEdgeLabels(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_showEdgeLabels'.
    """
    #  reads the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_showEdgeLabels
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate16m_showEdgeLabels',
    )

  @m_evenMinSegment.GET
  def _getM_evenMinSegment(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_evenMinSegment'.
    """
    #  reads the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_evenMinSegment
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate16m_evenMinSegment',
    )

  @m_evenMaxSegment.GET
  def _getM_evenMaxSegment(self) -> bool:
    """
    Reads Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_evenMaxSegment'.
    """
    #  reads the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_evenMaxSegment
    return self.uglySide.call(
        'ritual_get_31QLogValue3DAxisFormatterPrivate16m_evenMaxSegment',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QLogValue3DAxisFormatterPrivate::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalue3daxisformatterprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QLogValue3DAxisFormatterPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK31QLogValue3DAxisFormatterPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(float)
  def positionAt(self, value: float) -> float:
    """
    Calls Qt's 'float QLogValue3DAxisFormatterPrivate::positionAt(float
    value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalue3daxisformatterprivate.html#positionAt

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  float QLogValue3DAxisFormatterPrivate::positionAt(float value) const
    return self.uglySide.call(
        'ritual_ZNK31QLogValue3DAxisFormatterPrivate10positionAtEf', value,
    )

  @overload(float)
  def valueAt(self, position: float) -> float:
    """
    Calls Qt's 'float QLogValue3DAxisFormatterPrivate::valueAt(float
    position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalue3daxisformatterprivate.html#valueAt

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  float QLogValue3DAxisFormatterPrivate::valueAt(float position) const
    return self.uglySide.call(
        'ritual_ZNK31QLogValue3DAxisFormatterPrivate7valueAtEf', position,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_base.SET
  def _setM_base(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QLogValue3DAxisFormatterPrivate::m_base'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_base', value, int, float)
    #  writes the data member qreal QLogValue3DAxisFormatterPrivate::m_base
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate6m_base', value,
    )

  @m_logMin.SET
  def _setM_logMin(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QLogValue3DAxisFormatterPrivate::m_logMin'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logMin', value, int, float)
    #  writes the data member qreal QLogValue3DAxisFormatterPrivate::m_logMin
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate8m_logMin', value,
    )

  @m_logMax.SET
  def _setM_logMax(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QLogValue3DAxisFormatterPrivate::m_logMax'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logMax', value, int, float)
    #  writes the data member qreal QLogValue3DAxisFormatterPrivate::m_logMax
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate8m_logMax', value,
    )

  @m_logRangeNormalizer.SET
  def _setM_logRangeNormalizer(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QLogValue3DAxisFormatterPrivate::m_logRangeNormalizer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_logRangeNormalizer', value, int, float)
    #  writes the data member qreal
    #      QLogValue3DAxisFormatterPrivate::m_logRangeNormalizer
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate20m_logRangeNormalizer',
        value,
    )

  @m_autoSubGrid.SET
  def _setM_autoSubGrid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_autoSubGrid'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_autoSubGrid', value, bool)
    #  writes the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_autoSubGrid
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate13m_autoSubGrid', value,
    )

  @m_showEdgeLabels.SET
  def _setM_showEdgeLabels(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_showEdgeLabels'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_showEdgeLabels', value, bool)
    #  writes the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_showEdgeLabels
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate16m_showEdgeLabels',
        value,
    )

  @m_evenMinSegment.SET
  def _setM_evenMinSegment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_evenMinSegment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_evenMinSegment', value, bool)
    #  writes the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_evenMinSegment
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate16m_evenMinSegment',
        value,
    )

  @m_evenMaxSegment.SET
  def _setM_evenMaxSegment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QLogValue3DAxisFormatterPrivate::m_evenMaxSegment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_evenMaxSegment', value, bool)
    #  writes the data member bool
    #      QLogValue3DAxisFormatterPrivate::m_evenMaxSegment
    self.uglySide.call(
        'ritual_set_31QLogValue3DAxisFormatterPrivate16m_evenMaxSegment',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QLogValue3DAxisFormatterPrivate::QLogValue3DAxisFormatterPrivate(
    QLogValue3DAxisFormatter *q)': leans on
    'QLogValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLogValue3DAxisFormatterPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QLogValue3DAxisFormatterPrivate::QLogValue3DAxisFormatterPrivate(Q"
        "LogValue3DAxisFormatter *q)': leans on "
        "'QLogValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def recalculate(self) -> None:
    """
    Calls Qt's 'void QLogValue3DAxisFormatterPrivate::recalculate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalue3daxisformatterprivate.html#recalculate
    """
    #  void QLogValue3DAxisFormatterPrivate::recalculate()
    self.uglySide.call(
        'ritual_ZN31QLogValue3DAxisFormatterPrivate11recalculateEv',
    )

  @overload(QValue3DAxisFormatter)
  def populateCopy(self, copy: QValue3DAxisFormatter) -> None:
    """
    Calls Qt's 'void
    QLogValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter
    &copy) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalue3daxisformatterprivate.html#populateCopy

    Parameters
    ----------

    copy : QValue3DAxisFormatter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QLogValue3DAxisFormatterPrivate::populateCopy(
    #      QValue3DAxisFormatter &copy) const
    self.uglySide.call(
        'ritual_ZNK31QLogValue3DAxisFormatterPrivate12populateCopyER21QValu'
        'e3DAxisFormatter',
        self._addressOf(copy),
    )

  def qptr(self) -> Optional[QLogValue3DAxisFormatter]:
    """
    Calls Qt's 'QLogValue3DAxisFormatter
    *QLogValue3DAxisFormatterPrivate::qptr()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlogvalue3daxisformatterprivate.html#qptr

    Returns
    -------

    Optional[QLogValue3DAxisFormatter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLogValue3DAxisFormatter *QLogValue3DAxisFormatterPrivate::qptr()
    address = self.uglySide.call(
        'ritual_ZN31QLogValue3DAxisFormatterPrivate4qptrEv',
    )
    from . import QLogValue3DAxisFormatter
    return QLogValue3DAxisFormatter._cuteAt(address)
