"""
Qt3DInput::QInputDeviceIntegrationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qinputdeviceintegration_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::QInputDeviceIntegrationPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QInputDeviceIntegrationPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DInput::QInputDeviceIntegrationPrivate: a plain
  Python object standing in front of one C++
  Qt3DInput::QInputDeviceIntegrationPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DInput::QInputDeviceIntegrationPrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::QInputDeviceIntegrationPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QInputDeviceIntegrationPrivate that Python can read are
  attributes, 1 in all: 'm_aspect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QInputDeviceIntegration
    *Qt3DInput::QInputDeviceIntegrationPrivate::q_func() const': takes in
    Python what 'QInputDeviceIntegration
    *Qt3DInput::QInputDeviceIntegrationPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputDeviceIntegrationPrivate is created at the first
    use, not by 'Qt3DInput::QInputDeviceIntegrationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QInputDeviceIntegrationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputDeviceIntegrationPrivate'

  #  A C++ Qt3DInput::QInputDeviceIntegrationPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QInputDeviceIntegrationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QInputDeviceIntegrationPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_aspect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.GET
  def _getM_aspect(self) -> Optional[Qt3DInput.QInputAspect]:
    """
    Reads Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DInput::QInputDeviceIntegrationPrivate::m_aspect'.
    """
    #  reads the data member QInputAspect *
    #      Qt3DInput::QInputDeviceIntegrationPrivate::m_aspect
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput30QInputDeviceIntegrationPrivate8m_aspect',
    )
    return Qt3DInput.QInputAspect._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspect.SET
  def _setM_aspect(self, value: Qt3DInput.QInputAspect) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DInput::QInputDeviceIntegrationPrivate::m_aspect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QInputAspect, NoneType)):
      raise TypeException(
          'm_aspect', value, Qt3DInput.QInputAspect, NoneType)
    #  writes the data member QInputAspect *
    #      Qt3DInput::QInputDeviceIntegrationPrivate::m_aspect
    self.uglySide.call(
        'ritual_set_9Qt3DInput30QInputDeviceIntegrationPrivate8m_aspect',
        self._addressOf(value),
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
    'Qt3DInput::QInputDeviceIntegrationPrivate::
    QInputDeviceIntegrationPrivate()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputdeviceintegrationprivate.html
    """
    #  Qt3DInput::QInputDeviceIntegrationPrivate::
    #      QInputDeviceIntegrationPrivate()
    self._noteCreation(
        QInputDeviceIntegrationPrivate, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput30QInputDeviceIntegrationPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DInput.QInputDeviceIntegration]:
    """
    Calls Qt's 'QInputDeviceIntegration
    *Qt3DInput::QInputDeviceIntegrationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputdeviceintegrationprivate.html

    Returns
    -------

    Optional[Qt3DInput.QInputDeviceIntegration]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QInputDeviceIntegration
    #      *Qt3DInput::QInputDeviceIntegrationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN9Qt3DInput30QInputDeviceIntegrationPrivate6q_funcEv',
    )
    return Qt3DInput.QInputDeviceIntegration._cuteAt(address)
