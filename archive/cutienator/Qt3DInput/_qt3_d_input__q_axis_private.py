"""
Qt3DInput::QAxisPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qaxis_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DInput::QAxisPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAxisPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DInput::QAxisPrivate: a plain Python object
  standing in front of one C++ Qt3DInput::QAxisPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DInput::QAxisPrivate is built on Qt's Qt3DCore::QNodePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QAxisPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'setValue'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QAxisPrivate that Python can read are attributes, 2 in all:
  'm_inputs', 'm_value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAxis *Qt3DInput::QAxisPrivate::q_func() const': takes in
    Python what 'QAxis *Qt3DInput::QAxisPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DInput::QAxisPrivate is created at the first use, not by
    'Qt3DInput::QAxisPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QAxisPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAxisPrivate'

  #  A C++ Qt3DInput::QAxisPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QAxisPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAxisPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_inputs = Field()
  m_value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputs.GET
  def _getM_inputs(self) -> QList[Qt3DInput.QAbstractAxisInput]:
    """
    Reads Qt's data member 'QList<Qt3DInput::QAbstractAxisInput *>
    Qt3DInput::QAxisPrivate::m_inputs' in place: what it gives stands for the
    member itself, and a change made through it changes this
    Qt3DInput::QAxisPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAxisInput *>
    #      Qt3DInput::QAxisPrivate::m_inputs
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput12QAxisPrivate8m_inputs',
    )
    return QList[Qt3DInput.QAbstractAxisInput]._cuteInside(address, self)

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'float Qt3DInput::QAxisPrivate::m_value'.
    """
    #  reads the data member float Qt3DInput::QAxisPrivate::m_value
    return self.uglySide.call('ritual_get_9Qt3DInput12QAxisPrivate7m_value')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputs.SET
  def _setM_inputs(self, value: QList[Qt3DInput.QAbstractAxisInput]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::QAbstractAxisInput *>
    Qt3DInput::QAxisPrivate::m_inputs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.QAbstractAxisInput](value)
    if not isinstance(value, QList[Qt3DInput.QAbstractAxisInput]):
      raise TypeException(
          'm_inputs', value, QList[Qt3DInput.QAbstractAxisInput])
    #  writes the data member QList<QAbstractAxisInput *>
    #      Qt3DInput::QAxisPrivate::m_inputs
    self.uglySide.call(
        'ritual_set_9Qt3DInput12QAxisPrivate8m_inputs', self._valueOf(value),
    )

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DInput::QAxisPrivate::m_value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member float Qt3DInput::QAxisPrivate::m_value
    self.uglySide.call('ritual_set_9Qt3DInput12QAxisPrivate7m_value', value)

  @overload(float)
  def setValue(self, value: float) -> None:
    """
    Calls Qt's 'void Qt3DInput::QAxisPrivate::setValue(float value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisprivate.html#setValue

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void Qt3DInput::QAxisPrivate::setValue(float value)
    self.uglySide.call('ritual_ZN9Qt3DInput12QAxisPrivate8setValueEf', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DInput::QAxisPrivate::QAxisPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qaxisprivate.html#QAxisPrivate
    """
    #  Qt3DInput::QAxisPrivate::QAxisPrivate()
    self._noteCreation(QAxisPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput12QAxisPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DInput.QAxis]:
    """
    Calls Qt's 'QAxis *Qt3DInput::QAxisPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dinput-qaxisprivate.html#q_func

    Returns
    -------

    Optional[Qt3DInput.QAxis]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAxis *Qt3DInput::QAxisPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput12QAxisPrivate6q_funcEv',
    )
    return Qt3DInput.QAxis._cuteAt(address)
