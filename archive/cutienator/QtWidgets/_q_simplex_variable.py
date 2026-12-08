"""
QSimplexVariable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qsimplex_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSimplexVariable to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash, QList


class QSimplexVariable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSimplexVariable: a plain Python object standing in
  front of one C++ QSimplexVariable.

  C++ hands a QSimplexVariable around as a copy, so every C++
  QSimplexVariable behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSimplexVariable yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QSimplexVariable that Python
  can read are attributes, 2 in all: 'result', 'index'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSimplexVariable::~QSimplexVariable()': the destructor: Python
    removes its C++ QSimplexVariable by it, and has no other use for it.
  - Qt's 'QSimplexVariable::QSimplexVariable(QSimplexVariable &&a0)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QSimplexVariable &QSimplexVariable::operator=(const
    QSimplexVariable &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QSimplexVariable &QSimplexVariable::operator=(QSimplexVariable
    &&a0)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QSimplexVariable is created at the first use, not by
    'QSimplexVariable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSimplexVariable back gives a copy the ritual made
    for Python, in a new cute QSimplexVariable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSimplexVariable'

  #  Qt's '~QSimplexVariable()'. Naming it makes this a value class: Python
  #  owns every C++ QSimplexVariable behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSimplexVariableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSimplexVariable, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  result = Field()
  index = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @result.GET
  def _getResult(self) -> float:
    """
    Reads Qt's data member 'qreal QSimplexVariable::result'.
    """
    #  reads the data member qreal QSimplexVariable::result
    return self.uglySide.call('ritual_get_16QSimplexVariable6result')

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QSimplexVariable::index'.
    """
    #  reads the data member int QSimplexVariable::index
    return self.uglySide.call('ritual_get_16QSimplexVariable5index')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @result.SET
  def _setResult(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSimplexVariable::result'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('result', value, int, float)
    #  writes the data member qreal QSimplexVariable::result
    self.uglySide.call('ritual_set_16QSimplexVariable6result', value)

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSimplexVariable::index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QSimplexVariable::index
    self.uglySide.call('ritual_set_16QSimplexVariable5index', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSimplexVariable:
    """
    Gives a new QSimplexVariable made by Qt's copy constructor: a C++
    QSimplexVariable of its own, which Python owns, holding what this one
    holds.
    """
    return QSimplexVariable(self)

  def __deepcopy__(self, memo: dict) -> QSimplexVariable:
    """As '__copy__': C++ copies a QSimplexVariable whole."""
    return QSimplexVariable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSimplexVariable::QSimplexVariable()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsimplexvariable.html#QSimplexVariable
    """
    #  QSimplexVariable::QSimplexVariable()
    self._noteCreation(QSimplexVariable, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QSimplexVariableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, a0: QSimplexVariable) -> None:
    """
    Notes what was given, for Qt's 'QSimplexVariable::QSimplexVariable(const
    QSimplexVariable &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsimplexvariable.html#QSimplexVariable

    Parameters
    ----------

    a0 : QSimplexVariable
      Passed on as a value: Qt reads the C++ QSimplexVariable, which stays
      Python's own.
    """
    #  QSimplexVariable::QSimplexVariable(const QSimplexVariable &a0)
    self._noteCreation(QSimplexVariable, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QSimplexVariableC1ERKS_', self._valueOf(a0),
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


#  Qt's 'QList<QSimplexVariable *>': the list of QSimplexVariable, which
#  'QList[QSimplexVariable]' gives. It is made here, so that there is one as
#  soon as there can be a QSimplexVariable.
QList.createSpecialization(
    QSimplexVariable, 'address',
    make='ritual_list_make_QSimplexVariable_ptr',
    add='ritual_list_add_QSimplexVariable_ptr',
    size='ritual_list_size_QSimplexVariable_ptr',
    at='ritual_list_at_QSimplexVariable_ptr',
    drop='ritual_list_drop_QSimplexVariable_ptr',
)


#  Qt's 'QHash<QSimplexVariable *, qreal>', which 'QHash[QSimplexVariable,
#  float]' gives. It is completed here, in the file of the class whose
#  rituals it has.
QHash.createSpecialization(
    QSimplexVariable, float, 'number',
    keyCrossing='address',
    make='ritual_map_make_QHash_QSimplexVariable_ptr_qreal',
    put='ritual_map_put_QHash_QSimplexVariable_ptr_qreal',
    size='ritual_map_size_QHash_QSimplexVariable_ptr_qreal',
    key='ritual_map_key_QHash_QSimplexVariable_ptr_qreal',
    value='ritual_map_value_QHash_QSimplexVariable_ptr_qreal',
    has='ritual_map_has_QHash_QSimplexVariable_ptr_qreal',
    get='ritual_map_get_QHash_QSimplexVariable_ptr_qreal',
    drop='ritual_map_drop_QHash_QSimplexVariable_ptr_qreal',
)
