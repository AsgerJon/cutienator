"""
qoutputrange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/qsensor.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class qoutputrange(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qoutputrange: a plain Python object standing in front
  of one C++ qoutputrange.

  C++ hands a qoutputrange around as a copy, so every C++ qoutputrange behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's qoutputrange yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's qoutputrange that Python can
  read are attributes, 3 in all: 'minimum', 'maximum', 'accuracy'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qoutputrange::~qoutputrange()': the destructor: Python removes its
    C++ qoutputrange by it, and has no other use for it.

  What to expect
  --------------

  - The C++ qoutputrange is created by 'qoutputrange(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qoutputrange back gives a copy the ritual made for
    Python, in a new cute qoutputrange.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qoutputrange'

  #  Qt's '~qoutputrange()'. Naming it makes this a value class: Python owns
  #  every C++ qoutputrange behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12qoutputrangeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qoutputrange, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  minimum = Field()
  maximum = Field()
  accuracy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.GET
  def _getMinimum(self) -> float:
    """
    Reads Qt's data member 'qreal qoutputrange::minimum'.
    """
    #  reads the data member qreal qoutputrange::minimum
    return self.uglySide.call('ritual_get_12qoutputrange7minimum')

  @maximum.GET
  def _getMaximum(self) -> float:
    """
    Reads Qt's data member 'qreal qoutputrange::maximum'.
    """
    #  reads the data member qreal qoutputrange::maximum
    return self.uglySide.call('ritual_get_12qoutputrange7maximum')

  @accuracy.GET
  def _getAccuracy(self) -> float:
    """
    Reads Qt's data member 'qreal qoutputrange::accuracy'.
    """
    #  reads the data member qreal qoutputrange::accuracy
    return self.uglySide.call('ritual_get_12qoutputrange8accuracy')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @minimum.SET
  def _setMinimum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal qoutputrange::minimum'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minimum', value, int, float)
    #  writes the data member qreal qoutputrange::minimum
    self.uglySide.call('ritual_set_12qoutputrange7minimum', value)

  @maximum.SET
  def _setMaximum(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal qoutputrange::maximum'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maximum', value, int, float)
    #  writes the data member qreal qoutputrange::maximum
    self.uglySide.call('ritual_set_12qoutputrange7maximum', value)

  @accuracy.SET
  def _setAccuracy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal qoutputrange::accuracy'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('accuracy', value, int, float)
    #  writes the data member qreal qoutputrange::accuracy
    self.uglySide.call('ritual_set_12qoutputrange8accuracy', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> qoutputrange:
    """
    Gives a new qoutputrange made by Qt's copy constructor: a C++
    qoutputrange of its own, which Python owns, holding what this one holds.
    """
    return qoutputrange(self)

  def __deepcopy__(self, memo: dict) -> qoutputrange:
    """As '__copy__': C++ copies a qoutputrange whole."""
    return qoutputrange(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'qoutputrange::qoutputrange()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qoutputrange.html#qoutputrange
    """
    #  qoutputrange::qoutputrange()
    self._noteCreation(qoutputrange, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN12qoutputrangeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: qoutputrange) -> None:
    """
    Calls Qt's 'qoutputrange::qoutputrange(const qoutputrange &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qoutputrange.html#qoutputrange

    Parameters
    ----------

    other : qoutputrange
      Passed on as a value: Qt reads the C++ qoutputrange, which stays
      Python's own.
    """
    #  qoutputrange::qoutputrange(const qoutputrange &other)
    self._noteCreation(qoutputrange, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN12qoutputrangeC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<qoutputrange>': the list of qoutputrange, which
#  'QList[qoutputrange]' gives. It is made here, so that there is one as soon
#  as there can be a qoutputrange. Qt has a name of its own for it.
qoutputrangelist = QList.createSpecialization(
    qoutputrange, 'value',
    name='qoutputrangelist',
    make='ritual_list_make_qoutputrange',
    add='ritual_list_add_qoutputrange',
    size='ritual_list_size_qoutputrange',
    at='ritual_list_at_qoutputrange',
    drop='ritual_list_drop_qoutputrange',
)
