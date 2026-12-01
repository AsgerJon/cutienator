"""
QValue3DAxisFormatterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qvalue3daxisformatter_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QValue3DAxisFormatterPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QObject, QStringList
from . import Utils

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import QValue3DAxisFormatter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QValue3DAxisFormatter = WAIT['QtDataVisualization:QValue3DAxisFormatter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QValue3DAxisFormatterPrivate(QObject):
  """
  The cute side of Qt's QValue3DAxisFormatterPrivate: a plain Python object
  standing in front of one C++ QValue3DAxisFormatterPrivate.

  It is built on the cute 'QObject', as Qt's QValue3DAxisFormatterPrivate is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QValue3DAxisFormatterPrivate that has a ritual and
  that Python can call so far, 9 names in all: 'metaObject', 'recalculate',
  'doRecalculate', 'populateCopy', 'doPopulateCopy', 'stringForValue',
  'positionAt', 'valueAt', 'markDirtyNoLabelChange'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QValue3DAxisFormatterPrivate that Python can read
  are attributes, 21 in all: 'q_ptr', 'm_needsRecalculate', 'm_min', 'm_max',
  'm_rangeNormalizer', 'm_gridPositions', 'm_subGridPositions',
  'm_labelPositions', 'm_labelStrings', 'm_axis', 'm_previousLabelFormat',
  'm_labelFormatArray', 'm_preparsedParamType', 'm_allowNegatives',
  'm_allowZero', 'm_locale', 'm_formatPreStr', 'm_formatPostStr',
  'm_formatPrecision', 'm_formatSpec', 'm_cLocaleInUse'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QValue3DAxisFormatterPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QValue3DAxisFormatterPrivate::~QValue3DAxisFormatterPrivate()': the
    destructor: Python never removes a C++ QValue3DAxisFormatterPrivate.
  - Qt's 'writes the data member char
    QValue3DAxisFormatterPrivate::m_formatSpec': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 18 functions Qt declares: 2 not a gap; 2 leans on
  'QValue3DAxisFormatterPrivate; 2 leans on 'QValue3DAxisPrivate.

  What to expect
  --------------

  - The C++ QValue3DAxisFormatterPrivate is created at the first use, not by
    'QValue3DAxisFormatterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QValue3DAxisFormatterPrivate.
  - Qt tells when it has removed the C++ QValue3DAxisFormatterPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QValue3DAxisFormatterPrivate that has no cute function
    yet, '__init__', 'markDirty', 'setAxis', holds a function that raises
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
  __qt_class__ = 'QValue3DAxisFormatterPrivate'

  #  A C++ QValue3DAxisFormatterPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QValue3DAxisFormatterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QValue3DAxisFormatterPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_needsRecalculate = Field()
  m_min = Field()
  m_max = Field()
  m_rangeNormalizer = Field()
  m_gridPositions = Field()
  m_subGridPositions = Field()
  m_labelPositions = Field()
  m_labelStrings = Field()
  m_axis = Field()
  m_previousLabelFormat = Field()
  m_labelFormatArray = Field()
  m_preparsedParamType = Field()
  m_allowNegatives = Field()
  m_allowZero = Field()
  m_locale = Field()
  m_formatPreStr = Field()
  m_formatPostStr = Field()
  m_formatPrecision = Field()
  m_formatSpec = Field()
  m_cLocaleInUse = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QValue3DAxisFormatter]:
    """
    Reads Qt's data member 'QValue3DAxisFormatter *
    QValue3DAxisFormatterPrivate::q_ptr'.
    """
    #  reads the data member QValue3DAxisFormatter *
    #      QValue3DAxisFormatterPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate5q_ptr',
    )
    from . import QValue3DAxisFormatter
    return QValue3DAxisFormatter._cuteAt(address)

  @m_needsRecalculate.GET
  def _getM_needsRecalculate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QValue3DAxisFormatterPrivate::m_needsRecalculate'.
    """
    #  reads the data member bool
    #      QValue3DAxisFormatterPrivate::m_needsRecalculate
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate18m_needsRecalculate',
    )

  @m_min.GET
  def _getM_min(self) -> float:
    """
    Reads Qt's data member 'float QValue3DAxisFormatterPrivate::m_min'.
    """
    #  reads the data member float QValue3DAxisFormatterPrivate::m_min
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate5m_min',
    )

  @m_max.GET
  def _getM_max(self) -> float:
    """
    Reads Qt's data member 'float QValue3DAxisFormatterPrivate::m_max'.
    """
    #  reads the data member float QValue3DAxisFormatterPrivate::m_max
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate5m_max',
    )

  @m_rangeNormalizer.GET
  def _getM_rangeNormalizer(self) -> float:
    """
    Reads Qt's data member 'float
    QValue3DAxisFormatterPrivate::m_rangeNormalizer'.
    """
    #  reads the data member float
    #      QValue3DAxisFormatterPrivate::m_rangeNormalizer
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate17m_rangeNormalizer',
    )

  @m_gridPositions.GET
  def _getM_gridPositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    QValue3DAxisFormatterPrivate::m_gridPositions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QValue3DAxisFormatterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<float>
    #      QValue3DAxisFormatterPrivate::m_gridPositions
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate15m_gridPositions',
    )
    return QList['float']._cuteInside(address, self)

  @m_subGridPositions.GET
  def _getM_subGridPositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    QValue3DAxisFormatterPrivate::m_subGridPositions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QValue3DAxisFormatterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<float>
    #      QValue3DAxisFormatterPrivate::m_subGridPositions
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate18m_subGridPositions',
    )
    return QList['float']._cuteInside(address, self)

  @m_labelPositions.GET
  def _getM_labelPositions(self) -> QList['float']:
    """
    Reads Qt's data member 'QList<float>
    QValue3DAxisFormatterPrivate::m_labelPositions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QValue3DAxisFormatterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<float>
    #      QValue3DAxisFormatterPrivate::m_labelPositions
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate16m_labelPositions',
    )
    return QList['float']._cuteInside(address, self)

  @m_labelStrings.GET
  def _getM_labelStrings(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QValue3DAxisFormatterPrivate::m_labelStrings' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QValue3DAxisFormatterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QValue3DAxisFormatterPrivate::m_labelStrings
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate14m_labelStrings',
    )
    return QStringList._cuteInside(address, self)

  @m_axis.GET
  def _getM_axis(self) -> Optional[QValue3DAxis]:
    """
    Reads Qt's data member 'QValue3DAxis *
    QValue3DAxisFormatterPrivate::m_axis'.
    """
    #  reads the data member QValue3DAxis *
    #      QValue3DAxisFormatterPrivate::m_axis
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate6m_axis',
    )
    from . import QValue3DAxis
    return QValue3DAxis._cuteAt(address)

  @m_previousLabelFormat.GET
  def _getM_previousLabelFormat(self) -> str:
    """
    Reads Qt's data member 'QString
    QValue3DAxisFormatterPrivate::m_previousLabelFormat'.
    """
    #  reads the data member QString
    #      QValue3DAxisFormatterPrivate::m_previousLabelFormat
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate21m_previousLabelFormat',
    )

  @m_labelFormatArray.GET
  def _getM_labelFormatArray(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QValue3DAxisFormatterPrivate::m_labelFormatArray' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QValue3DAxisFormatterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QValue3DAxisFormatterPrivate::m_labelFormatArray
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate18m_labelFormatArray',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_preparsedParamType.GET
  def _getM_preparsedParamType(self) -> Utils.ParamType:
    """
    Reads Qt's data member 'Utils::ParamType
    QValue3DAxisFormatterPrivate::m_preparsedParamType'.
    """
    #  reads the data member Utils::ParamType
    #      QValue3DAxisFormatterPrivate::m_preparsedParamType
    return Utils.ParamType(self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate20m_preparsedParamType',
    ))

  @m_allowNegatives.GET
  def _getM_allowNegatives(self) -> bool:
    """
    Reads Qt's data member 'bool
    QValue3DAxisFormatterPrivate::m_allowNegatives'.
    """
    #  reads the data member bool
    #      QValue3DAxisFormatterPrivate::m_allowNegatives
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate16m_allowNegatives',
    )

  @m_allowZero.GET
  def _getM_allowZero(self) -> bool:
    """
    Reads Qt's data member 'bool QValue3DAxisFormatterPrivate::m_allowZero'.
    """
    #  reads the data member bool QValue3DAxisFormatterPrivate::m_allowZero
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate11m_allowZero',
    )

  @m_locale.GET
  def _getM_locale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QValue3DAxisFormatterPrivate::m_locale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QValue3DAxisFormatterPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QLocale QValue3DAxisFormatterPrivate::m_locale
    address = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate8m_locale',
    )
    from ..QtCore import QLocale
    return QLocale._cuteInside(address, self)

  @m_formatPreStr.GET
  def _getM_formatPreStr(self) -> str:
    """
    Reads Qt's data member 'QString
    QValue3DAxisFormatterPrivate::m_formatPreStr'.
    """
    #  reads the data member QString
    #      QValue3DAxisFormatterPrivate::m_formatPreStr
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate14m_formatPreStr',
    )

  @m_formatPostStr.GET
  def _getM_formatPostStr(self) -> str:
    """
    Reads Qt's data member 'QString
    QValue3DAxisFormatterPrivate::m_formatPostStr'.
    """
    #  reads the data member QString
    #      QValue3DAxisFormatterPrivate::m_formatPostStr
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate15m_formatPostStr',
    )

  @m_formatPrecision.GET
  def _getM_formatPrecision(self) -> int:
    """
    Reads Qt's data member 'int
    QValue3DAxisFormatterPrivate::m_formatPrecision'.
    """
    #  reads the data member int
    #      QValue3DAxisFormatterPrivate::m_formatPrecision
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate17m_formatPrecision',
    )

  @m_formatSpec.GET
  def _getM_formatSpec(self) -> str:
    """
    Reads Qt's data member 'char QValue3DAxisFormatterPrivate::m_formatSpec'.
    """
    #  reads the data member char QValue3DAxisFormatterPrivate::m_formatSpec
    letter = self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate12m_formatSpec',
    )
    return letter.decode('latin-1')

  @m_cLocaleInUse.GET
  def _getM_cLocaleInUse(self) -> bool:
    """
    Reads Qt's data member 'bool
    QValue3DAxisFormatterPrivate::m_cLocaleInUse'.
    """
    #  reads the data member bool
    #      QValue3DAxisFormatterPrivate::m_cLocaleInUse
    return self.uglySide.call(
        'ritual_get_28QValue3DAxisFormatterPrivate14m_cLocaleInUse',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QValue3DAxisFormatterPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QValue3DAxisFormatterPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QValue3DAxisFormatterPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(float)
  def positionAt(self, value: float) -> float:
    """
    Calls Qt's 'float QValue3DAxisFormatterPrivate::positionAt(float value)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#positionAt

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  float QValue3DAxisFormatterPrivate::positionAt(float value) const
    return self.uglySide.call(
        'ritual_ZNK28QValue3DAxisFormatterPrivate10positionAtEf', value,
    )

  @overload(float)
  def valueAt(self, position: float) -> float:
    """
    Calls Qt's 'float QValue3DAxisFormatterPrivate::valueAt(float position)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#valueAt

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  float QValue3DAxisFormatterPrivate::valueAt(float position) const
    return self.uglySide.call(
        'ritual_ZNK28QValue3DAxisFormatterPrivate7valueAtEf', position,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QValue3DAxisFormatter) -> None:
    """
    Writes Qt's data member 'QValue3DAxisFormatter *
    QValue3DAxisFormatterPrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QValue3DAxisFormatter
    if not isinstance(value, (QValue3DAxisFormatter, NoneType)):
      raise TypeException('q_ptr', value, QValue3DAxisFormatter, NoneType)
    #  writes the data member QValue3DAxisFormatter *
    #      QValue3DAxisFormatterPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate5q_ptr',
        self._addressOf(value),
    )

  @m_needsRecalculate.SET
  def _setM_needsRecalculate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QValue3DAxisFormatterPrivate::m_needsRecalculate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsRecalculate', value, bool)
    #  writes the data member bool
    #      QValue3DAxisFormatterPrivate::m_needsRecalculate
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate18m_needsRecalculate',
        value,
    )

  @m_min.SET
  def _setM_min(self, value: float) -> None:
    """
    Writes Qt's data member 'float QValue3DAxisFormatterPrivate::m_min'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_min', value, int, float)
    #  writes the data member float QValue3DAxisFormatterPrivate::m_min
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate5m_min', value,
    )

  @m_max.SET
  def _setM_max(self, value: float) -> None:
    """
    Writes Qt's data member 'float QValue3DAxisFormatterPrivate::m_max'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_max', value, int, float)
    #  writes the data member float QValue3DAxisFormatterPrivate::m_max
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate5m_max', value,
    )

  @m_rangeNormalizer.SET
  def _setM_rangeNormalizer(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QValue3DAxisFormatterPrivate::m_rangeNormalizer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_rangeNormalizer', value, int, float)
    #  writes the data member float
    #      QValue3DAxisFormatterPrivate::m_rangeNormalizer
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate17m_rangeNormalizer',
        value,
    )

  @m_gridPositions.SET
  def _setM_gridPositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    QValue3DAxisFormatterPrivate::m_gridPositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_gridPositions', value, QList['float'])
    #  writes the data member QList<float>
    #      QValue3DAxisFormatterPrivate::m_gridPositions
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate15m_gridPositions',
        self._valueOf(value),
    )

  @m_subGridPositions.SET
  def _setM_subGridPositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    QValue3DAxisFormatterPrivate::m_subGridPositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_subGridPositions', value, QList['float'])
    #  writes the data member QList<float>
    #      QValue3DAxisFormatterPrivate::m_subGridPositions
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate18m_subGridPositions',
        self._valueOf(value),
    )

  @m_labelPositions.SET
  def _setM_labelPositions(self, value: QList['float']) -> None:
    """
    Writes Qt's data member 'QList<float>
    QValue3DAxisFormatterPrivate::m_labelPositions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['float'](value)
    if not isinstance(value, QList['float']):
      raise TypeException('m_labelPositions', value, QList['float'])
    #  writes the data member QList<float>
    #      QValue3DAxisFormatterPrivate::m_labelPositions
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate16m_labelPositions',
        self._valueOf(value),
    )

  @m_labelStrings.SET
  def _setM_labelStrings(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QValue3DAxisFormatterPrivate::m_labelStrings'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_labelStrings', value, QStringList)
    #  writes the data member QStringList
    #      QValue3DAxisFormatterPrivate::m_labelStrings
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate14m_labelStrings',
        self._valueOf(value),
    )

  @m_axis.SET
  def _setM_axis(self, value: QValue3DAxis) -> None:
    """
    Writes Qt's data member 'QValue3DAxis *
    QValue3DAxisFormatterPrivate::m_axis'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QValue3DAxis
    if not isinstance(value, (QValue3DAxis, NoneType)):
      raise TypeException('m_axis', value, QValue3DAxis, NoneType)
    #  writes the data member QValue3DAxis *
    #      QValue3DAxisFormatterPrivate::m_axis
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate6m_axis',
        self._addressOf(value),
    )

  @m_previousLabelFormat.SET
  def _setM_previousLabelFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QValue3DAxisFormatterPrivate::m_previousLabelFormat'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_previousLabelFormat', value, str)
    #  writes the data member QString
    #      QValue3DAxisFormatterPrivate::m_previousLabelFormat
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate21m_previousLabelFormat',
        value,
    )

  @m_labelFormatArray.SET
  def _setM_labelFormatArray(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QValue3DAxisFormatterPrivate::m_labelFormatArray'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_labelFormatArray', value, QByteArray)
    #  writes the data member QByteArray
    #      QValue3DAxisFormatterPrivate::m_labelFormatArray
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate18m_labelFormatArray',
        self._valueOf(value),
    )

  @m_preparsedParamType.SET
  def _setM_preparsedParamType(self, value: Utils.ParamType) -> None:
    """
    Writes Qt's data member 'Utils::ParamType
    QValue3DAxisFormatterPrivate::m_preparsedParamType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Utils.ParamType):
      raise TypeException('m_preparsedParamType', value, Utils.ParamType)
    #  writes the data member Utils::ParamType
    #      QValue3DAxisFormatterPrivate::m_preparsedParamType
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate20m_preparsedParamType',
        value.value,
    )

  @m_allowNegatives.SET
  def _setM_allowNegatives(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QValue3DAxisFormatterPrivate::m_allowNegatives'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_allowNegatives', value, bool)
    #  writes the data member bool
    #      QValue3DAxisFormatterPrivate::m_allowNegatives
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate16m_allowNegatives', value,
    )

  @m_allowZero.SET
  def _setM_allowZero(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QValue3DAxisFormatterPrivate::m_allowZero'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_allowZero', value, bool)
    #  writes the data member bool QValue3DAxisFormatterPrivate::m_allowZero
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate11m_allowZero', value,
    )

  @m_locale.SET
  def _setM_locale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QValue3DAxisFormatterPrivate::m_locale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('m_locale', value, QLocale)
    #  writes the data member QLocale QValue3DAxisFormatterPrivate::m_locale
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate8m_locale',
        self._valueOf(value),
    )

  @m_formatPreStr.SET
  def _setM_formatPreStr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QValue3DAxisFormatterPrivate::m_formatPreStr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_formatPreStr', value, str)
    #  writes the data member QString
    #      QValue3DAxisFormatterPrivate::m_formatPreStr
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate14m_formatPreStr', value,
    )

  @m_formatPostStr.SET
  def _setM_formatPostStr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QValue3DAxisFormatterPrivate::m_formatPostStr'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_formatPostStr', value, str)
    #  writes the data member QString
    #      QValue3DAxisFormatterPrivate::m_formatPostStr
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate15m_formatPostStr', value,
    )

  @m_formatPrecision.SET
  def _setM_formatPrecision(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QValue3DAxisFormatterPrivate::m_formatPrecision'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_formatPrecision', value, int)
    #  writes the data member int
    #      QValue3DAxisFormatterPrivate::m_formatPrecision
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate17m_formatPrecision',
        value,
    )

  @m_cLocaleInUse.SET
  def _setM_cLocaleInUse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QValue3DAxisFormatterPrivate::m_cLocaleInUse'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_cLocaleInUse', value, bool)
    #  writes the data member bool
    #      QValue3DAxisFormatterPrivate::m_cLocaleInUse
    self.uglySide.call(
        'ritual_set_28QValue3DAxisFormatterPrivate14m_cLocaleInUse', value,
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
    Qt's 'QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate(
    QValue3DAxisFormatter *q)': leans on
    'QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QValue3DAxisFormatterPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QValue3DAxisFormatterPrivate::QValue3DAxisFormatterPrivate(QValue3"
        "DAxisFormatter *q)': leans on "
        "'QValue3DAxisFormatterPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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
    Calls Qt's 'void QValue3DAxisFormatterPrivate::recalculate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#recalculate
    """
    #  void QValue3DAxisFormatterPrivate::recalculate()
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate11recalculateEv',
    )

  def doRecalculate(self) -> None:
    """
    Calls Qt's 'void QValue3DAxisFormatterPrivate::doRecalculate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#doRecalculate
    """
    #  void QValue3DAxisFormatterPrivate::doRecalculate()
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate13doRecalculateEv',
    )

  @overload(QValue3DAxisFormatter)
  def populateCopy(self, copy: QValue3DAxisFormatter) -> None:
    """
    Calls Qt's 'void
    QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter &copy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#populateCopy

    Parameters
    ----------

    copy : QValue3DAxisFormatter
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter
    #      &copy)
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate12populateCopyER21QValue3DA'
        'xisFormatter',
        self._addressOf(copy),
    )

  @overload(THIS)
  def doPopulateCopy(self, copy: QValue3DAxisFormatterPrivate) -> None:
    """
    Calls Qt's 'void
    QValue3DAxisFormatterPrivate::doPopulateCopy(QValue3DAxisFormatterPrivate
    &copy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#doPopulateCopy

    Parameters
    ----------

    copy : QValue3DAxisFormatterPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QValue3DAxisFormatterPrivate::doPopulateCopy(
    #      QValue3DAxisFormatterPrivate &copy)
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate14doPopulateCopyERS_',
        self._addressOf(copy),
    )

  @overload(float, str)
  def stringForValue(self, value: float, format: str) -> str:
    """
    Calls Qt's 'QString QValue3DAxisFormatterPrivate::stringForValue(qreal
    value, const QString &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html#stringForValue

    Parameters
    ----------

    value : float
      Passed on as it is.

    format : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QValue3DAxisFormatterPrivate::stringForValue(qreal value,
    #      const QString &format)
    return self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate14stringForValueEdRK7QStrin'
        'g',
        value, format,
    )

  def markDirtyNoLabelChange(self) -> None:
    """
    Calls Qt's 'void QValue3DAxisFormatterPrivate::markDirtyNoLabelChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvalue3daxisformatterprivate.html
    """
    #  void QValue3DAxisFormatterPrivate::markDirtyNoLabelChange()
    self.uglySide.call(
        'ritual_ZN28QValue3DAxisFormatterPrivate22markDirtyNoLabelChangeEv',
    )

  @staticmethod
  def markDirty(*__, **_) -> Never:
    """
    Qt's 'void QValue3DAxisFormatterPrivate::markDirty(bool labelsChange)':
    leans on 'QValue3DAxisPrivate::formatterDirty()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QValue3DAxisFormatterPrivate.markDirty' has no cute function yet. "
        "Qt's 'void QValue3DAxisFormatterPrivate::markDirty(bool "
        "labelsChange)': leans on 'QValue3DAxisPrivate::formatterDirty()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setAxis(*__, **_) -> Never:
    """
    Qt's 'void QValue3DAxisFormatterPrivate::setAxis(QValue3DAxis *axis)':
    leans on 'QValue3DAxisPrivate::formatterDirty()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QValue3DAxisFormatterPrivate.setAxis' has no cute function yet. "
        "Qt's 'void QValue3DAxisFormatterPrivate::setAxis(QValue3DAxis "
        "*axis)': leans on 'QValue3DAxisPrivate::formatterDirty()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
