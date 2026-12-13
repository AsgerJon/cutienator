"""
QOpcUaAxisInformation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuaaxisinformation.h, Qt 6.12.0. Changes made here are lost,
#  save 'axisStepsRef', written by hand on 2026-12-07, and '__init__',
#  '__doc__', written by hand on 2026-12-13, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QOpcUa

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QOpcUaEUInformation, QOpcUaLocalizedText, QOpcUaRange
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaEUInformation = WAIT['QOpcUaEUInformation']
  QOpcUaLocalizedText = WAIT['QOpcUaLocalizedText']
  QOpcUaRange = WAIT['QOpcUaRange']


class QOpcUaAxisInformation(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaAxisInformation: a plain Python object standing
  in front of one C++ QOpcUaAxisInformation.

  C++ hands a QOpcUaAxisInformation around as a copy, so every C++
  QOpcUaAxisInformation behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaAxisInformation that has a ritual and that
  Python can call so far, 12 names in all: '__eq__', 'engineeringUnits',
  'setEngineeringUnits', 'eURange', 'setEURange', 'title', 'setTitle',
  'axisScaleType', 'setAxisScaleType', 'axisSteps', 'setAxisSteps',
  'axisStepsRef'. It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpcUaAxisInformation &QOpcUaAxisInformation::operator=(const
    QOpcUaAxisInformation &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QVariant QOpcUaAxisInformation::operator QVariant() const': an
    operator Python has no name for.
  - Qt's 'QOpcUaAxisInformation::~QOpcUaAxisInformation()': the destructor:
    Python removes its C++ QOpcUaAxisInformation by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOpcUaAxisInformation is created at the first use, not by
    'QOpcUaAxisInformation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaAxisInformation back gives a copy the ritual
    made for Python, in a new cute QOpcUaAxisInformation.
  - Qt's 'axisStepsRef' is written by hand: it gives the cute
    'QList[float]' standing for the list this object holds, not a copy,
    and a change made through it changes this object, as C++'s reference
    does. As in C++, it is the list this object holds at the call: Qt
    shares what a copy of this object holds until one of the two is
    changed, so a list asked for before this object was copied and then
    changed stands for what the copy holds, and must not be used once the
    copy is gone.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaAxisInformation'

  #  Qt's '~QOpcUaAxisInformation()'. Naming it makes this a value class:
  #  Python owns every C++ QOpcUaAxisInformation behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QOpcUaAxisInformationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def engineeringUnits(self) -> QOpcUaEUInformation:
    """
    Calls Qt's 'QOpcUaEUInformation QOpcUaAxisInformation::engineeringUnits()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#engineeringUnits

    Returns
    -------

    QOpcUaEUInformation
      A new cute QOpcUaEUInformation around the copy Qt gave back. Python
      owns it.
    """
    #  QOpcUaEUInformation QOpcUaAxisInformation::engineeringUnits() const
    address = self.uglySide.call(
        'ritual_ZNK21QOpcUaAxisInformation16engineeringUnitsEv',
    )
    from . import QOpcUaEUInformation
    return QOpcUaEUInformation._cuteOwning(address)

  def eURange(self) -> QOpcUaRange:
    """
    Calls Qt's 'QOpcUaRange QOpcUaAxisInformation::eURange() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaaxisinformation.html#eURange

    Returns
    -------

    QOpcUaRange
      A new cute QOpcUaRange around the copy Qt gave back. Python owns it.
    """
    #  QOpcUaRange QOpcUaAxisInformation::eURange() const
    address = self.uglySide.call(
        'ritual_ZNK21QOpcUaAxisInformation7eURangeEv',
    )
    from . import QOpcUaRange
    return QOpcUaRange._cuteOwning(address)

  def title(self) -> QOpcUaLocalizedText:
    """
    Calls Qt's 'QOpcUaLocalizedText QOpcUaAxisInformation::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopcuaaxisinformation.html#title

    Returns
    -------

    QOpcUaLocalizedText
      A new cute QOpcUaLocalizedText around the copy Qt gave back. Python
      owns it.
    """
    #  QOpcUaLocalizedText QOpcUaAxisInformation::title() const
    address = self.uglySide.call('ritual_ZNK21QOpcUaAxisInformation5titleEv')
    from . import QOpcUaLocalizedText
    return QOpcUaLocalizedText._cuteOwning(address)

  def axisScaleType(self) -> QOpcUa.AxisScale:
    """
    Calls Qt's 'QOpcUa::AxisScale QOpcUaAxisInformation::axisScaleType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#axisScaleType

    Returns
    -------

    QOpcUa.AxisScale
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QOpcUa.AxisScale(number)'
      gives.
    """
    #  QOpcUa::AxisScale QOpcUaAxisInformation::axisScaleType() const
    return QOpcUa.AxisScale(self.uglySide.call(
        'ritual_ZNK21QOpcUaAxisInformation13axisScaleTypeEv',
    ))

  def axisSteps(self) -> QList[float]:
    """
    Calls Qt's 'QList<double> QOpcUaAxisInformation::axisSteps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#axisSteps

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<double> QOpcUaAxisInformation::axisSteps() const
    address = self.uglySide.call(
        'ritual_ZNK21QOpcUaAxisInformation9axisStepsEv',
    )
    return QList[float]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpcUaEUInformation)
  def setEngineeringUnits(
      self,
      engineeringUnits: QOpcUaEUInformation,
  ) -> None:
    """
    Calls Qt's 'void QOpcUaAxisInformation::setEngineeringUnits(const
    QOpcUaEUInformation &engineeringUnits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#setEngineeringUnits

    Parameters
    ----------

    engineeringUnits : QOpcUaEUInformation
      Passed on as a value: Qt reads the C++ QOpcUaEUInformation, which stays
      Python's own.
    """
    #  void QOpcUaAxisInformation::setEngineeringUnits(const
    #      QOpcUaEUInformation &engineeringUnits)
    self.uglySide.call(
        'ritual_ZN21QOpcUaAxisInformation19setEngineeringUnitsERK19QOpcUaEU'
        'Information',
        self._valueOf(engineeringUnits),
    )

  @overload(QOpcUaRange)
  def setEURange(self, eURange: QOpcUaRange) -> None:
    """
    Calls Qt's 'void QOpcUaAxisInformation::setEURange(const QOpcUaRange
    &eURange)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#setEURange

    Parameters
    ----------

    eURange : QOpcUaRange
      Passed on as a value: Qt reads the C++ QOpcUaRange, which stays
      Python's own.
    """
    #  void QOpcUaAxisInformation::setEURange(const QOpcUaRange &eURange)
    self.uglySide.call(
        'ritual_ZN21QOpcUaAxisInformation10setEURangeERK11QOpcUaRange',
        self._valueOf(eURange),
    )

  @overload(QOpcUaLocalizedText)
  def setTitle(self, title: QOpcUaLocalizedText) -> None:
    """
    Calls Qt's 'void QOpcUaAxisInformation::setTitle(const
    QOpcUaLocalizedText &title)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#setTitle

    Parameters
    ----------

    title : QOpcUaLocalizedText
      Passed on as a value: Qt reads the C++ QOpcUaLocalizedText, which stays
      Python's own.
    """
    #  void QOpcUaAxisInformation::setTitle(const QOpcUaLocalizedText &title)
    self.uglySide.call(
        'ritual_ZN21QOpcUaAxisInformation8setTitleERK19QOpcUaLocalizedText',
        self._valueOf(title),
    )

  @overload(QOpcUa.AxisScale)
  def setAxisScaleType(self, axisScaleType: QOpcUa.AxisScale) -> None:
    """
    Calls Qt's 'void
    QOpcUaAxisInformation::setAxisScaleType(QOpcUa::AxisScale
    axisScaleType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#setAxisScaleType

    Parameters
    ----------

    axisScaleType : QOpcUa.AxisScale
      Passed on as its number.
    """
    #  void QOpcUaAxisInformation::setAxisScaleType(QOpcUa::AxisScale
    #      axisScaleType)
    self.uglySide.call(
        'ritual_ZN21QOpcUaAxisInformation16setAxisScaleTypeEN6QOpcUa9AxisSc'
        'aleE',
        axisScaleType.value,
    )

  @overload(QList[float])
  def setAxisSteps(self, axisSteps: QList[float]) -> None:
    """
    Calls Qt's 'void QOpcUaAxisInformation::setAxisSteps(const QList<double>
    &axisSteps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#setAxisSteps

    Parameters
    ----------

    axisSteps : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QOpcUaAxisInformation::setAxisSteps(const QList<double>
    #      &axisSteps)
    self.uglySide.call(
        'ritual_ZN21QOpcUaAxisInformation12setAxisStepsERK5QListIdE',
        self._valueOf(axisSteps),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaAxisInformation:
    """
    Gives a new QOpcUaAxisInformation made by Qt's copy constructor: a C++
    QOpcUaAxisInformation of its own, which Python owns, holding what this
    one holds.
    """
    return QOpcUaAxisInformation(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaAxisInformation:
    """As '__copy__': C++ copies a QOpcUaAxisInformation whole."""
    return QOpcUaAxisInformation(self)

  @overload(THIS)
  def __eq__(self, rhs: QOpcUaAxisInformation) -> bool:
    """
    Calls Qt's 'bool QOpcUaAxisInformation::operator==(const
    QOpcUaAxisInformation &rhs) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#operator==

    Parameters
    ----------

    rhs : QOpcUaAxisInformation
      Passed on as a value: Qt reads the C++ QOpcUaAxisInformation, which
      stays Python's own.
    """
    #  bool QOpcUaAxisInformation::operator==(const QOpcUaAxisInformation
    #      &rhs) const
    return self.uglySide.call(
        'ritual_ZNK21QOpcUaAxisInformationeqERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaAxisInformation::QOpcUaAxisInformation()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#QOpcUaAxisInformation
    """
    #  QOpcUaAxisInformation::QOpcUaAxisInformation()
    self._noteCreation(QOpcUaAxisInformation, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN21QOpcUaAxisInformationC1Ev',
    ))

  @overload(
      QOpcUaEUInformation, QOpcUaRange, QOpcUaLocalizedText,
      QOpcUa.AxisScale, QList[float])
  def __init__(
      self,
      engineeringUnits: QOpcUaEUInformation,
      eURange: QOpcUaRange,
      title: QOpcUaLocalizedText,
      axisScaleType: QOpcUa.AxisScale,
      axisSteps: QList[float],
  ) -> None:
    """
    Calls Qt's 'QOpcUaAxisInformation::QOpcUaAxisInformation(const
    QOpcUaEUInformation &engineeringUnits, const QOpcUaRange &eURange, const
    QOpcUaLocalizedText &title, const QOpcUa::AxisScale &axisScaleType, const
    QList<double> &axisSteps)' at once, as C++ does: Qt reads what it is
    handed as it is now. Written by hand on 2026-12-13 (the ledger's P72):
    Qt takes the member by reference, and the ritual RitualGenerator writes
    takes it by its address, 'const QOpcUa::AxisScale *'. It is called here
    with the address of a C 'uint32_t' holding the number of the member: Qt
    declares AxisScale an 'enum class' of 'quint32', four bytes on every
    system.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#QOpcUaAxisInformation

    Parameters
    ----------

    engineeringUnits : QOpcUaEUInformation
      Passed on as a value: Qt reads the C++ QOpcUaEUInformation, which stays
      Python's own.

    eURange : QOpcUaRange
      Passed on as a value: Qt reads the C++ QOpcUaRange, which stays
      Python's own.

    title : QOpcUaLocalizedText
      Passed on as a value: Qt reads the C++ QOpcUaLocalizedText, which stays
      Python's own.

    axisScaleType : QOpcUa.AxisScale
      A member of QOpcUa.AxisScale, passed on as its number.

    axisSteps : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_uint32(axisScaleType.value)
    #  QOpcUaAxisInformation::QOpcUaAxisInformation(const QOpcUaEUInformation
    #      &engineeringUnits, const QOpcUaRange &eURange, const
    #      QOpcUaLocalizedText &title, const QOpcUa::AxisScale
    #      &axisScaleType, const QList<double> &axisSteps)
    self._noteCreation(QOpcUaAxisInformation, lambda: Rituals.callFrom(
        'QtOpcUa',
        'ritual_ZN21QOpcUaAxisInformationC1ERK19QOpcUaEUInformationRK11QOpc'
        'UaRangeRK19QOpcUaLocalizedTextRKN6QOpcUa9AxisScaleERK5QListIdE',
        self._valueOf(engineeringUnits), self._valueOf(eURange),
        self._valueOf(title), ctypes.addressof(number),
        self._valueOf(axisSteps),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, rhs: QOpcUaAxisInformation) -> None:
    """
    Calls Qt's 'QOpcUaAxisInformation::QOpcUaAxisInformation(const
    QOpcUaAxisInformation &a0)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#QOpcUaAxisInformation

    Parameters
    ----------

    rhs : QOpcUaAxisInformation
      Passed on as a value: Qt reads the C++ QOpcUaAxisInformation, which
      stays Python's own.
    """
    #  QOpcUaAxisInformation::QOpcUaAxisInformation(const
    #      QOpcUaAxisInformation &a0)
    self._noteCreation(QOpcUaAxisInformation, lambda: Rituals.callFrom(
        'QtOpcUa', 'ritual_ZN21QOpcUaAxisInformationC1ERKS_',
        self._valueOf(rhs),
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

  def axisStepsRef(self) -> QList[float]:
    """
    Calls Qt's 'QList<double> &QOpcUaAxisInformation::axisStepsRef()'.
    Written by hand on 2026-12-07: Qt gives the list this object holds, not
    a copy, and so does this function.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuaaxisinformation.html#axisStepsRef

    Returns
    -------

    QList[float]
      The cute list standing for the list this QOpcUaAxisInformation holds
      itself: a change made through it, as 'append', changes this
      QOpcUaAxisInformation, as in C++. It keeps this object alive while it
      is held, and Python never removes the C++ list.
    """
    #  QList<double> &QOpcUaAxisInformation::axisStepsRef()
    address = self.uglySide.call(
        'ritual_ZN21QOpcUaAxisInformation12axisStepsRefEv',
    )
    return QList[float]._cuteInside(address, self)
