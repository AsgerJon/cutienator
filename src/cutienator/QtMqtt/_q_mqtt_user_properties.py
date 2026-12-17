"""
QMqttUserProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMqtt/qmqtttype.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  '__empty_ritual__', written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QMqttStringPair
else:
  #  The cute class this file names and is not built on. It is brought in by
  #  the program that uses it, and whatever names it waits until then; see
  #  'WAIT'.
  QMqttStringPair = WAIT['QMqttStringPair']


class QMqttUserProperties(QList[QMqttStringPair]):
  """
  The cute side of Qt's QMqttUserProperties: a plain Python object standing
  in front of one C++ QMqttUserProperties.

  C++ hands a QMqttUserProperties around as a copy, so every C++
  QMqttUserProperties behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  It is a list of QMqttStringPair, as in Qt: 'append', 'len', '[0]', a loop
  and whatever else a 'QList[QMqttStringPair]' has, it has as well; see
  'QList'. A function taking such a list takes it too, and one taking a
  QMqttUserProperties takes a list or a tuple of Python.

  What exists
  -----------

  No function of Qt's QMqttUserProperties yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMqttUserProperties::~QMqttUserProperties()': the destructor:
    Python removes its C++ QMqttUserProperties by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QMqttUserProperties is created by 'QMqttUserProperties(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMqttUserProperties back gives a copy the ritual made
    for Python, in a new cute QMqttUserProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMqttUserProperties'

  #  Qt's '~QMqttUserProperties()'. Naming it makes this a value class:
  #  Python owns every C++ QMqttUserProperties behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QMqttUserPropertiesD1Ev'

  #  The ritual making an empty one, for what is made of a list of Python;
  #  see 'QList'. By hand, as is the class this one is built on.
  __empty_ritual__ = 'ritual_ZN19QMqttUserPropertiesC1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMqttUserProperties:
    """
    Gives a new QMqttUserProperties made by Qt's copy constructor: a C++
    QMqttUserProperties of its own, which Python owns, holding what this one
    holds.
    """
    return QMqttUserProperties(self)

  def __deepcopy__(self, memo: dict) -> QMqttUserProperties:
    """As '__copy__': C++ copies a QMqttUserProperties whole."""
    return QMqttUserProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QMqttUserProperties::QMqttUserProperties()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttuserproperties.html#QMqttUserProperties
    """
    #  QMqttUserProperties::QMqttUserProperties()
    self._noteCreation(QMqttUserProperties, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN19QMqttUserPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMqttUserProperties) -> None:
    """
    Calls Qt's 'QMqttUserProperties::QMqttUserProperties(const
    QMqttUserProperties &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmqttuserproperties.html#QMqttUserProperties

    Parameters
    ----------

    other : QMqttUserProperties
      Passed on as a value: Qt reads the C++ QMqttUserProperties, which stays
      Python's own.
    """
    #  QMqttUserProperties::QMqttUserProperties(const QMqttUserProperties
    #      &other)
    self._noteCreation(QMqttUserProperties, lambda: Rituals.callFrom(
        'QtMqtt', 'ritual_ZN19QMqttUserPropertiesC1ERKS_',
        self._valueOf(other),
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
