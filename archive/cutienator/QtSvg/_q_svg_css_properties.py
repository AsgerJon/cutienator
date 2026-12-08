"""
QSvgCssProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcssproperties_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSvgCssProperties to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from typing import Never

  from ..QtCore import QXmlStreamAttributes
  from . import QSvgOffsetProperty
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QXmlStreamAttributes = WAIT['QXmlStreamAttributes']


class QSvgCssProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSvgCssProperties: a plain Python object standing in
  front of one C++ QSvgCssProperties.

  C++ hands a QSvgCssProperties around as a copy, so every C++
  QSvgCssProperties behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSvgCssProperties that has a ritual and that Python
  can call so far, 2 names in all: 'offset', 'shortHandtoLonghandForm'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QSvgCssProperties that Python can read are attributes, 11 in all:
  'm_names', 'm_durations', 'm_delays', 'm_iterationCounts', 'm_directions',
  'm_timingFunctions', 'm_fillModes', 'm_playStates', 'm_offsetPath',
  'm_offsetDistance', 'm_offsetRotate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgCssProperties::~QSvgCssProperties()': the destructor: Python
    removes its C++ QSvgCssProperties by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSvgCssProperties is created at the first use, not by
    'QSvgCssProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSvgCssProperties back gives a copy the ritual made
    for Python, in a new cute QSvgCssProperties.
  - Each name of Qt's QSvgCssProperties that has no cute function yet,
    'animations', holds a function that raises 'NotImplementedError', and its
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
  __qt_class__ = 'QSvgCssProperties'

  #  What C++ makes a QSvgCssProperties of, unasked, where a
  #  QSvgCssProperties is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QSvgCssProperties is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QXmlStreamAttributes',)

  #  Qt's '~QSvgCssProperties()'. Naming it makes this a value class: Python
  #  owns every C++ QSvgCssProperties behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSvgCssPropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgCssProperties, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_names = Field()
  m_durations = Field()
  m_delays = Field()
  m_iterationCounts = Field()
  m_directions = Field()
  m_timingFunctions = Field()
  m_fillModes = Field()
  m_playStates = Field()
  m_offsetPath = Field()
  m_offsetDistance = Field()
  m_offsetRotate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_names.GET
  def _getM_names(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView> QSvgCssProperties::m_names' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSvgCssProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QStringView> QSvgCssProperties::m_names
    address = self.uglySide.call('ritual_get_17QSvgCssProperties7m_names')
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_durations.GET
  def _getM_durations(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_durations' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSvgCssProperties. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStringView>
    #      QSvgCssProperties::m_durations
    address = self.uglySide.call(
        'ritual_get_17QSvgCssProperties11m_durations',
    )
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_delays.GET
  def _getM_delays(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView> QSvgCssProperties::m_delays'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSvgCssProperties. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QStringView> QSvgCssProperties::m_delays
    address = self.uglySide.call('ritual_get_17QSvgCssProperties8m_delays')
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_iterationCounts.GET
  def _getM_iterationCounts(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_iterationCounts' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSvgCssProperties. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStringView>
    #      QSvgCssProperties::m_iterationCounts
    address = self.uglySide.call(
        'ritual_get_17QSvgCssProperties17m_iterationCounts',
    )
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_directions.GET
  def _getM_directions(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_directions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSvgCssProperties. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStringView>
    #      QSvgCssProperties::m_directions
    address = self.uglySide.call(
        'ritual_get_17QSvgCssProperties12m_directions',
    )
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_timingFunctions.GET
  def _getM_timingFunctions(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_timingFunctions' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSvgCssProperties. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStringView>
    #      QSvgCssProperties::m_timingFunctions
    address = self.uglySide.call(
        'ritual_get_17QSvgCssProperties17m_timingFunctions',
    )
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_fillModes.GET
  def _getM_fillModes(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_fillModes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSvgCssProperties. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStringView>
    #      QSvgCssProperties::m_fillModes
    address = self.uglySide.call(
        'ritual_get_17QSvgCssProperties11m_fillModes',
    )
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_playStates.GET
  def _getM_playStates(self) -> QList[QStringView]:
    """
    Reads Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_playStates' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSvgCssProperties. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QStringView>
    #      QSvgCssProperties::m_playStates
    address = self.uglySide.call(
        'ritual_get_17QSvgCssProperties12m_playStates',
    )
    from ..QtCore import QStringView
    return QList[QStringView]._cuteInside(address, self)

  @m_offsetPath.GET
  def _getM_offsetPath(self) -> str:
    """
    Reads Qt's data member 'QStringView QSvgCssProperties::m_offsetPath'.
    """
    #  reads the data member QStringView QSvgCssProperties::m_offsetPath
    return self.uglySide.call('ritual_get_17QSvgCssProperties12m_offsetPath')

  @m_offsetDistance.GET
  def _getM_offsetDistance(self) -> str:
    """
    Reads Qt's data member 'QStringView QSvgCssProperties::m_offsetDistance'.
    """
    #  reads the data member QStringView QSvgCssProperties::m_offsetDistance
    return self.uglySide.call(
        'ritual_get_17QSvgCssProperties16m_offsetDistance',
    )

  @m_offsetRotate.GET
  def _getM_offsetRotate(self) -> str:
    """
    Reads Qt's data member 'QStringView QSvgCssProperties::m_offsetRotate'.
    """
    #  reads the data member QStringView QSvgCssProperties::m_offsetRotate
    return self.uglySide.call(
        'ritual_get_17QSvgCssProperties14m_offsetRotate',
    )

  def offset(self) -> QSvgOffsetProperty:
    """
    Calls Qt's 'QSvgOffsetProperty QSvgCssProperties::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcssproperties.html#offset

    Returns
    -------

    QSvgOffsetProperty
      A new cute QSvgOffsetProperty around the copy Qt gave back. Python owns
      it.
    """
    #  QSvgOffsetProperty QSvgCssProperties::offset() const
    address = self.uglySide.call('ritual_ZNK17QSvgCssProperties6offsetEv')
    from . import QSvgOffsetProperty
    return QSvgOffsetProperty._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_names.SET
  def _setM_names(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView> QSvgCssProperties::m_names'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_names', value, QList[QStringView])
    #  writes the data member QList<QStringView> QSvgCssProperties::m_names
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties7m_names', self._valueOf(value),
    )

  @m_durations.SET
  def _setM_durations(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_durations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_durations', value, QList[QStringView])
    #  writes the data member QList<QStringView>
    #      QSvgCssProperties::m_durations
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties11m_durations', self._valueOf(value),
    )

  @m_delays.SET
  def _setM_delays(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView> QSvgCssProperties::m_delays'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_delays', value, QList[QStringView])
    #  writes the data member QList<QStringView> QSvgCssProperties::m_delays
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties8m_delays', self._valueOf(value),
    )

  @m_iterationCounts.SET
  def _setM_iterationCounts(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_iterationCounts'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_iterationCounts', value, QList[QStringView])
    #  writes the data member QList<QStringView>
    #      QSvgCssProperties::m_iterationCounts
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties17m_iterationCounts',
        self._valueOf(value),
    )

  @m_directions.SET
  def _setM_directions(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_directions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_directions', value, QList[QStringView])
    #  writes the data member QList<QStringView>
    #      QSvgCssProperties::m_directions
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties12m_directions', self._valueOf(value),
    )

  @m_timingFunctions.SET
  def _setM_timingFunctions(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_timingFunctions'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_timingFunctions', value, QList[QStringView])
    #  writes the data member QList<QStringView>
    #      QSvgCssProperties::m_timingFunctions
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties17m_timingFunctions',
        self._valueOf(value),
    )

  @m_fillModes.SET
  def _setM_fillModes(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_fillModes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_fillModes', value, QList[QStringView])
    #  writes the data member QList<QStringView>
    #      QSvgCssProperties::m_fillModes
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties11m_fillModes', self._valueOf(value),
    )

  @m_playStates.SET
  def _setM_playStates(self, value: QList[QStringView]) -> None:
    """
    Writes Qt's data member 'QList<QStringView>
    QSvgCssProperties::m_playStates'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QStringView
    if isinstance(value, (list, tuple)):
      value = QList[QStringView](value)
    if not isinstance(value, QList[QStringView]):
      raise TypeException('m_playStates', value, QList[QStringView])
    #  writes the data member QList<QStringView>
    #      QSvgCssProperties::m_playStates
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties12m_playStates', self._valueOf(value),
    )

  @m_offsetPath.SET
  def _setM_offsetPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QSvgCssProperties::m_offsetPath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_offsetPath', value, str)
    #  writes the data member QStringView QSvgCssProperties::m_offsetPath
    self.uglySide.call('ritual_set_17QSvgCssProperties12m_offsetPath', value)

  @m_offsetDistance.SET
  def _setM_offsetDistance(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QSvgCssProperties::m_offsetDistance'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_offsetDistance', value, str)
    #  writes the data member QStringView QSvgCssProperties::m_offsetDistance
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties16m_offsetDistance', value,
    )

  @m_offsetRotate.SET
  def _setM_offsetRotate(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView QSvgCssProperties::m_offsetRotate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_offsetRotate', value, str)
    #  writes the data member QStringView QSvgCssProperties::m_offsetRotate
    self.uglySide.call(
        'ritual_set_17QSvgCssProperties14m_offsetRotate', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSvgCssProperties:
    """
    Gives a new QSvgCssProperties made by Qt's copy constructor: a C++
    QSvgCssProperties of its own, which Python owns, holding what this one
    holds.
    """
    return QSvgCssProperties(self)

  def __deepcopy__(self, memo: dict) -> QSvgCssProperties:
    """As '__copy__': C++ copies a QSvgCssProperties whole."""
    return QSvgCssProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QXmlStreamAttributes)
  def __init__(self, attributes: QXmlStreamAttributes) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCssProperties::QSvgCssProperties(const QXmlStreamAttributes
    &attributes)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssproperties.html#QSvgCssProperties

    Parameters
    ----------

    attributes : QXmlStreamAttributes
      Passed on as a value: Qt reads the C++ QXmlStreamAttributes, which
      stays Python's own.
    """
    #  QSvgCssProperties::QSvgCssProperties(const QXmlStreamAttributes
    #      &attributes)
    self._noteCreation(QSvgCssProperties, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN17QSvgCssPropertiesC1ERK20QXmlStreamAttributes',
        self._valueOf(attributes),
    ))

  @overload(THIS)
  def __init__(self, other: QSvgCssProperties) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCssProperties::QSvgCssProperties(const QSvgCssProperties &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssproperties.html#QSvgCssProperties

    Parameters
    ----------

    other : QSvgCssProperties
      Passed on as a value: Qt reads the C++ QSvgCssProperties, which stays
      Python's own.
    """
    #  QSvgCssProperties::QSvgCssProperties(const QSvgCssProperties &other)
    self._noteCreation(QSvgCssProperties, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN17QSvgCssPropertiesC1ERKS_', self._valueOf(other),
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

  @overload(str)
  def shortHandtoLonghandForm(self, value: str) -> None:
    """
    Calls Qt's 'void QSvgCssProperties::shortHandtoLonghandForm(QStringView
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcssproperties.html#shortHandtoLonghandForm

    Parameters
    ----------

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSvgCssProperties::shortHandtoLonghandForm(QStringView value)
    self.uglySide.call(
        'ritual_ZN17QSvgCssProperties23shortHandtoLonghandFormE11QStringVie'
        'w',
        value,
    )

  @staticmethod
  def animations(*__, **_) -> Never:
    """
    Qt's 'QList<QSvgAnimationProperty> QSvgCssProperties::animations()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'EasingFunction'; did you mean 'QSvgCssValues::EasingFunction'?.
    """
    raise NotImplementedError(
        "'QSvgCssProperties.animations' has no cute function yet. Qt's "
        "'QList<QSvgAnimationProperty> QSvgCssProperties::animations() "
        "const': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'EasingFunction'; did you mean "
        "'QSvgCssValues::EasingFunction'?.")
