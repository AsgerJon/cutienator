"""
Qt3DInput::QLogicalDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qlogicaldevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QLogicalDevicePrivate to be private: it declares the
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
from ..Qt3DCore import Qt3DCore


class QLogicalDevicePrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DInput::QLogicalDevicePrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QLogicalDevicePrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DInput::QLogicalDevicePrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DInput::QLogicalDevicePrivate yet. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QLogicalDevicePrivate that Python can read are attributes, 2 in
  all: 'm_actions', 'm_axes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QLogicalDevicePrivate::~QLogicalDevicePrivate()': the
    destructor: Python never removes a C++ Qt3DInput::QLogicalDevicePrivate.

  What to expect
  --------------

  - The C++ Qt3DInput::QLogicalDevicePrivate is created at the first use, not
    by 'Qt3DInput::QLogicalDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QLogicalDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QLogicalDevicePrivate'

  #  A C++ Qt3DInput::QLogicalDevicePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QLogicalDevicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QLogicalDevicePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_actions = Field()
  m_axes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_actions.GET
  def _getM_actions(self) -> QList[Qt3DInput.QAction]:
    """
    Reads Qt's data member 'QList<Qt3DInput::QAction *>
    Qt3DInput::QLogicalDevicePrivate::m_actions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::QLogicalDevicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QAction *>
    #      Qt3DInput::QLogicalDevicePrivate::m_actions
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput21QLogicalDevicePrivate9m_actions',
    )
    return QList[Qt3DInput.QAction]._cuteInside(address, self)

  @m_axes.GET
  def _getM_axes(self) -> QList[Qt3DInput.QAxis]:
    """
    Reads Qt's data member 'QList<Qt3DInput::QAxis *>
    Qt3DInput::QLogicalDevicePrivate::m_axes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DInput::QLogicalDevicePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QAxis *>
    #      Qt3DInput::QLogicalDevicePrivate::m_axes
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput21QLogicalDevicePrivate6m_axes',
    )
    return QList[Qt3DInput.QAxis]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_actions.SET
  def _setM_actions(self, value: QList[Qt3DInput.QAction]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::QAction *>
    Qt3DInput::QLogicalDevicePrivate::m_actions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.QAction](value)
    if not isinstance(value, QList[Qt3DInput.QAction]):
      raise TypeException('m_actions', value, QList[Qt3DInput.QAction])
    #  writes the data member QList<QAction *>
    #      Qt3DInput::QLogicalDevicePrivate::m_actions
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QLogicalDevicePrivate9m_actions',
        self._valueOf(value),
    )

  @m_axes.SET
  def _setM_axes(self, value: QList[Qt3DInput.QAxis]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::QAxis *>
    Qt3DInput::QLogicalDevicePrivate::m_axes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.QAxis](value)
    if not isinstance(value, QList[Qt3DInput.QAxis]):
      raise TypeException('m_axes', value, QList[Qt3DInput.QAxis])
    #  writes the data member QList<QAxis *>
    #      Qt3DInput::QLogicalDevicePrivate::m_axes
    self.uglySide.call(
        'ritual_set_9Qt3DInput21QLogicalDevicePrivate6m_axes',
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
    'Qt3DInput::QLogicalDevicePrivate::QLogicalDevicePrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qlogicaldeviceprivate.html
    """
    #  Qt3DInput::QLogicalDevicePrivate::QLogicalDevicePrivate()
    self._noteCreation(QLogicalDevicePrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput21QLogicalDevicePrivateC1Ev',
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
