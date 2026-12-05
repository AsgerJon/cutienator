"""
QV4::CompiledData::Parameter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::Parameter to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class Parameter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::Parameter: a plain Python object
  standing in front of one C++ QV4::CompiledData::Parameter.

  C++ hands a QV4::CompiledData::Parameter around as a copy, so every C++
  QV4::CompiledData::Parameter behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::CompiledData::Parameter yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompiledData::Parameter that Python can read are attributes, 1 in all:
  'type'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::Parameter::~Parameter()': the destructor: Python
    removes its C++ QV4::CompiledData::Parameter by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::Parameter is created at the first use, not by
    'QV4::CompiledData::Parameter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::Parameter back gives a copy the
    ritual made for Python, in a new cute QV4::CompiledData::Parameter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::Parameter'

  #  Qt's '~QV4::CompiledData::Parameter()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::CompiledData::Parameter behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV412CompiledData9ParameterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::Parameter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QV4.CompiledData.ParameterType:
    """
    Reads Qt's data member 'QV4::CompiledData::ParameterType
    QV4::CompiledData::Parameter::type' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::CompiledData::Parameter. It keeps this object alive while it is
    held.
    """
    #  reads the data member ParameterType QV4::CompiledData::Parameter::type
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData9Parameter4type',
    )
    return QV4.CompiledData.ParameterType._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QV4.CompiledData.ParameterType) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::ParameterType
    QV4::CompiledData::Parameter::type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.ParameterType):
      raise TypeException('type', value, QV4.CompiledData.ParameterType)
    #  writes the data member ParameterType
    #      QV4::CompiledData::Parameter::type
    self.uglySide.call(
        'ritual_set_3QV412CompiledData9Parameter4type', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Parameter:
    """
    Gives a new QV4::CompiledData::Parameter made by Qt's copy constructor: a
    C++ QV4::CompiledData::Parameter of its own, which Python owns, holding
    what this one holds.
    """
    return Parameter(self)

  def __deepcopy__(self, memo: dict) -> Parameter:
    """As '__copy__': C++ copies a QV4::CompiledData::Parameter whole."""
    return Parameter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::Parameter::Parameter()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-parameter.html#Parameter
    """
    #  QV4::CompiledData::Parameter::Parameter()
    self._noteCreation(Parameter, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData9ParameterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Parameter) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::Parameter::Parameter(const
    QV4::CompiledData::Parameter &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-parameter.html#Parameter

    Parameters
    ----------

    other : Parameter
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Parameter,
      which stays Python's own.
    """
    #  QV4::CompiledData::Parameter::Parameter(const
    #      QV4::CompiledData::Parameter &other)
    self._noteCreation(Parameter, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV412CompiledData9ParameterC1ERKS1_',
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
