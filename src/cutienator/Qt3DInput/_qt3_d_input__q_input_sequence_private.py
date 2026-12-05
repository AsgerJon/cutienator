"""
Qt3DInput::QInputSequencePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qinputsequence_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QInputSequencePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DInput


class QInputSequencePrivate(Qt3DInput.QAbstractActionInputPrivate):
  """
  The cute side of Qt's Qt3DInput::QInputSequencePrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QInputSequencePrivate.

  It is built on the cute 'Qt3DInput::QAbstractActionInputPrivate', as Qt's
  Qt3DInput::QInputSequencePrivate is built on Qt's
  Qt3DInput::QAbstractActionInputPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DInput::QInputSequencePrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QInputSequencePrivate that Python can read are attributes, 3 in
  all: 'm_timeout', 'm_buttonInterval', 'm_sequences'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputSequencePrivate is created at the first use, not
    by 'Qt3DInput::QInputSequencePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QInputSequencePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputSequencePrivate'

  #  A C++ Qt3DInput::QInputSequencePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QInputSequencePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QInputSequencePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_timeout = Field()
  m_buttonInterval = Field()
  m_sequences = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timeout.GET
  def _getM_timeout(self) -> int:
    """
    Reads Qt's data member 'int Qt3DInput::QInputSequencePrivate::m_timeout'.
    """
    #  reads the data member int Qt3DInput::QInputSequencePrivate::m_timeout
    return self.uglySide.call(
        'ritual_get_9Qt3DInput21QInputSequencePrivate9m_timeout',
    )

  @m_buttonInterval.GET
  def _getM_buttonInterval(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DInput::QInputSequencePrivate::m_buttonInterval'.
    """
    #  reads the data member int
    #      Qt3DInput::QInputSequencePrivate::m_buttonInterval
    return self.uglySide.call(
        'ritual_get_9Qt3DInput21QInputSequencePrivate16m_buttonInterval',
    )

  @m_sequences.GET
  def _getM_sequences(self) -> QList[Qt3DInput.QAbstractActionInput]:
    """
    Reads Qt's data member 'QList<Qt3DInput::QAbstractActionInput *>
    Qt3DInput::QInputSequencePrivate::m_sequences' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QInputSequencePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QAbstractActionInput *>
    #      Qt3DInput::QInputSequencePrivate::m_sequences
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput21QInputSequencePrivate11m_sequences',
    )
    return QList[Qt3DInput.QAbstractActionInput]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timeout.SET
  def _setM_timeout(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DInput::QInputSequencePrivate::m_timeout'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeout', value, int)
    #  writes the data member int Qt3DInput::QInputSequencePrivate::m_timeout
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QInputSequencePrivate9m_timeout', value,
    )

  @m_buttonInterval.SET
  def _setM_buttonInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DInput::QInputSequencePrivate::m_buttonInterval'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_buttonInterval', value, int)
    #  writes the data member int
    #      Qt3DInput::QInputSequencePrivate::m_buttonInterval
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QInputSequencePrivate16m_buttonInterval',
        value,
    )

  @m_sequences.SET
  def _setM_sequences(
      self,
      value: QList[Qt3DInput.QAbstractActionInput],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::QAbstractActionInput *>
    Qt3DInput::QInputSequencePrivate::m_sequences'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.QAbstractActionInput](value)
    if not isinstance(value, QList[Qt3DInput.QAbstractActionInput]):
      raise TypeException(
          'm_sequences', value, QList[Qt3DInput.QAbstractActionInput])
    #  writes the data member QList<QAbstractActionInput *>
    #      Qt3DInput::QInputSequencePrivate::m_sequences
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QInputSequencePrivate11m_sequences',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputSequencePrivate::QInputSequencePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsequenceprivate.html
    """
    #  Qt3DInput::QInputSequencePrivate::QInputSequencePrivate()
    self._noteCreation(QInputSequencePrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput21QInputSequencePrivateC1Ev',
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
