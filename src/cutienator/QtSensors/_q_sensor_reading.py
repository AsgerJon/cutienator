"""
QSensorReading binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/qsensor.h, Qt 6.12.0. Changes made here are lost, save
#  'copyValuesFrom', written by hand on 2026-12-23, and
#  '__checked_class__', written by hand on 2026-12-26, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QVariant

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSensorReading(QObject):
  """
  The cute side of Qt's QSensorReading: a plain Python object standing in
  front of one C++ QSensorReading.

  It is built on the cute 'QObject', as Qt's QSensorReading is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSensorReading that has a ritual and that Python can
  call so far, 7 names in all: 'metaObject', 'tr', 'timestamp',
  'setTimestamp', 'valueCount', 'value', 'copyValuesFrom'. None can be made
  from Python: one comes out of a function of another class that gives one
  back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSensorReading::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QSensorReading::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QSensorReading::~QSensorReading()': the destructor: Python never
    removes a C++ QSensorReading.

  What has no ritual
  ------------------

  6 of the 16 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSensorReading is created by 'QSensorReading(...)' at once, as Qt
    watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QSensorReading.
  - Qt tells when it has removed the C++ QSensorReading. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QSensorReading::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSensorReading::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSensors', 'ritual_ZN14QSensorReading2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSensorReading'

  #  A filter for one kind of reading is handed whatever its sensor gives,
  #  cast to that kind without a look, and C++ reads past the end of a
  #  smaller one. Python hands the program the reading it is. By hand on
  #  2026-12-26 (the ledger's P388).
  __checked_class__ = True

  #  A C++ QSensorReading Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSensorReading'

  #  The functions Qt calls itself that QSensorReading is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'copyValuesFrom': (
          ('_ZN14QSensorReading14copyValuesFromEPS_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtSensors:QSensorReading'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSensorReading::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSensorReading::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QSensorReading10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def timestamp(self) -> int:
    """
    Calls Qt's 'quint64 QSensorReading::timestamp() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#timestamp
    """
    #  quint64 QSensorReading::timestamp() const
    return self.uglySide.call('ritual_ZNK14QSensorReading9timestampEv')

  def valueCount(self) -> int:
    """
    Calls Qt's 'int QSensorReading::valueCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#valueCount
    """
    #  int QSensorReading::valueCount() const
    return self.uglySide.call('ritual_ZNK14QSensorReading10valueCountEv')

  @overload(int)
  def value(self, index: int) -> QVariant:
    """
    Calls Qt's 'QVariant QSensorReading::value(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSensorReading::value(int index) const
    address = self.uglySide.call('ritual_ZNK14QSensorReading5valueEi', index)
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setTimestamp(self, timestamp: int) -> None:
    """
    Calls Qt's 'void QSensorReading::setTimestamp(quint64 timestamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#setTimestamp

    Parameters
    ----------

    timestamp : int
      Passed on as it is.
    """
    #  void QSensorReading::setTimestamp(quint64 timestamp)
    self.uglySide.call(
        'ritual_ZN14QSensorReading12setTimestampEy', timestamp,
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

  @overload(THIS)
  def copyValuesFrom(self, other: QSensorReading) -> None:
    """
    Calls Qt's 'void QSensorReading::copyValuesFrom(QSensorReading *other)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorreading.html#copyValuesFrom

    Parameters
    ----------

    other : QSensorReading
      Passed on as the address of its C++ object. It is of the class of Qt
      this one is of.

    Raises
    ------

    TypeException
      It is a reading of another sensor: Qt reads it as a reading of this
      one, beside what it has.
    """
    #  void QSensorReading::copyValuesFrom(QSensorReading *other)
    if not self.uglySide.isOurs() and not other.inherits(
        self.metaObject().className()):
      #  Qt then copies as the class of its own object does: by hand on
      #  2026-12-23 (the ledger's P247).
      raise TypeException('other', other, type(self))
    ritual = 'ritual_ZN14QSensorReading14copyValuesFromEPS_'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QSensorReading14copyValuesFromEPS_'
    self.uglySide.call(ritual, self._addressOf(other))
