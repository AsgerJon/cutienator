"""
QQuickTimeLineValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktimeline_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTimeLineValue to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickTimeLineObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickTimeLine


class QQuickTimeLineValue(QQuickTimeLineObject):
  """
  The cute side of Qt's QQuickTimeLineValue: a plain Python object standing
  in front of one C++ QQuickTimeLineValue.

  It is built on the cute 'QQuickTimeLineObject', as Qt's QQuickTimeLineValue
  is built on Qt's QQuickTimeLineObject, and has everything that class has.

  C++ hands a QQuickTimeLineValue around as a copy, so every C++
  QQuickTimeLineValue behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickTimeLineValue that has a ritual and that
  Python can call so far, 3 names in all: 'value', 'setValue', 'timeLine'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQuickTimeLineValue that Python can read are attributes, 1 in all:
  '_v'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qreal QQuickTimeLineValue::operator double() const': an operator
    Python has no name for.
  - Qt's 'QQuickTimeLineValue &QQuickTimeLineValue::operator=(qreal v)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QQuickTimeLineValue::~QQuickTimeLineValue()': the destructor:
    Python removes its C++ QQuickTimeLineValue by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickTimeLineValue is created at the first use, not by
    'QQuickTimeLineValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickTimeLineValue back gives a copy the ritual made
    for Python, in a new cute QQuickTimeLineValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTimeLineValue'

  #  What C++ makes a QQuickTimeLineValue of, unasked, where a
  #  QQuickTimeLineValue is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickTimeLineValue is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('float',)

  #  The functions Qt calls itself that QQuickTimeLineValue is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'value': (
          ('_ZNK19QQuickTimeLineValue5valueEv',
           ('double', 'number', ''),
           ()),
      ),
      'setValue': (
          ('_ZN19QQuickTimeLineValue8setValueEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QQuickTimeLineValue()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickTimeLineValue behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QQuickTimeLineValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTimeLineValue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _v = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_v.GET
  def _getV(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickTimeLineValue::_v'.
    """
    #  reads the data member qreal QQuickTimeLineValue::_v
    return self.uglySide.call('ritual_get_19QQuickTimeLineValue2_v')

  def value(self) -> float:
    """
    Calls Qt's 'qreal QQuickTimeLineValue::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktimelinevalue.html#value
    """
    #  qreal QQuickTimeLineValue::value() const
    ritual = 'ritual_ZNK19QQuickTimeLineValue5valueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QQuickTimeLineValue5valueEv'
    return self.uglySide.call(ritual)

  def timeLine(self) -> Optional[QQuickTimeLine]:
    """
    Calls Qt's 'QQuickTimeLine *QQuickTimeLineValue::timeLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktimelinevalue.html#timeLine

    Returns
    -------

    Optional[QQuickTimeLine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTimeLine *QQuickTimeLineValue::timeLine() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickTimeLineValue8timeLineEv',
    )
    from . import QQuickTimeLine
    return QQuickTimeLine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_v.SET
  def _setV(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickTimeLineValue::_v'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_v', value, int, float)
    #  writes the data member qreal QQuickTimeLineValue::_v
    self.uglySide.call('ritual_set_19QQuickTimeLineValue2_v', value)

  @overload(float)
  def setValue(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickTimeLineValue::setValue(qreal v)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktimelinevalue.html#setValue

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickTimeLineValue::setValue(qreal v)
    ritual = 'ritual_ZN19QQuickTimeLineValue8setValueEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickTimeLineValue8setValueEd'
    self.uglySide.call(ritual, v)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickTimeLineValue:
    """
    Gives a new QQuickTimeLineValue made by Qt's copy constructor: a C++
    QQuickTimeLineValue of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickTimeLineValue(self)

  def __deepcopy__(self, memo: dict) -> QQuickTimeLineValue:
    """As '__copy__': C++ copies a QQuickTimeLineValue whole."""
    return QQuickTimeLineValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(float)
  def __init__(self, v: float = 0.0) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineValue::QQuickTimeLineValue(qreal v)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelinevalue.html#QQuickTimeLineValue

    Parameters
    ----------

    v : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.
    """
    #  QQuickTimeLineValue::QQuickTimeLineValue(qreal v)
    self._noteCreation(QQuickTimeLineValue, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickTimeLineValueC1Ed', v,
    ))

  @overload(THIS)
  def __init__(self, other: QQuickTimeLineValue) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTimeLineValue::QQuickTimeLineValue(const QQuickTimeLineValue
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktimelinevalue.html#QQuickTimeLineValue

    Parameters
    ----------

    other : QQuickTimeLineValue
      Passed on as a value: Qt reads the C++ QQuickTimeLineValue, which stays
      Python's own.
    """
    #  QQuickTimeLineValue::QQuickTimeLineValue(const QQuickTimeLineValue
    #      &other)
    self._noteCreation(QQuickTimeLineValue, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickTimeLineValueC1ERKS_',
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
