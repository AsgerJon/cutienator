"""
Qt3DInput::QAbstractAxisInputPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qabstractaxisinput_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::QAbstractAxisInputPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAxisInputPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DInput::QAbstractAxisInputPrivate: a plain Python
  object standing in front of one C++ Qt3DInput::QAbstractAxisInputPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DInput::QAbstractAxisInputPrivate is built on Qt's
  Qt3DCore::QNodePrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DInput::QAbstractAxisInputPrivate yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::QAbstractAxisInputPrivate that Python can read are attributes, 1
  in all: 'm_sourceDevice'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DInput::QAbstractAxisInputPrivate is created at the first use,
    not by 'Qt3DInput::QAbstractAxisInputPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::QAbstractAxisInputPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QAbstractAxisInputPrivate'

  #  A C++ Qt3DInput::QAbstractAxisInputPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DInput_QAbstractAxisInputPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QAbstractAxisInputPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sourceDevice = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceDevice.GET
  def _getM_sourceDevice(
      self,
  ) -> Optional[Qt3DInput.QAbstractPhysicalDevice]:
    """
    Reads Qt's data member 'Qt3DInput::QAbstractPhysicalDevice *
    Qt3DInput::QAbstractAxisInputPrivate::m_sourceDevice'.
    """
    #  reads the data member QAbstractPhysicalDevice *
    #      Qt3DInput::QAbstractAxisInputPrivate::m_sourceDevice
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput25QAbstractAxisInputPrivate14m_sourceDevice',
    )
    return Qt3DInput.QAbstractPhysicalDevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceDevice.SET
  def _setM_sourceDevice(
      self,
      value: Qt3DInput.QAbstractPhysicalDevice,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QAbstractPhysicalDevice *
    Qt3DInput::QAbstractAxisInputPrivate::m_sourceDevice'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QAbstractPhysicalDevice, NoneType)):
      raise TypeException(
          'm_sourceDevice', value, Qt3DInput.QAbstractPhysicalDevice, NoneType)
    #  writes the data member QAbstractPhysicalDevice *
    #      Qt3DInput::QAbstractAxisInputPrivate::m_sourceDevice
    self.uglySide.call(
        'ritual_set_9Qt3DInput25QAbstractAxisInputPrivate14m_sourceDevice',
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
    'Qt3DInput::QAbstractAxisInputPrivate::QAbstractAxisInputPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qabstractaxisinputprivate.html
    """
    #  Qt3DInput::QAbstractAxisInputPrivate::QAbstractAxisInputPrivate()
    self._noteCreation(QAbstractAxisInputPrivate, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput25QAbstractAxisInputPrivateC1Ev',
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
