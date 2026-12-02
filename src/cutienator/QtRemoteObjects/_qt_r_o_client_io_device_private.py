"""
QtROClientIoDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtROClientIoDevicePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QtROIoDeviceBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QtROClientIoDevice


class QtROClientIoDevicePrivate(QtROIoDeviceBasePrivate):
  """
  The cute side of Qt's QtROClientIoDevicePrivate: a plain Python object
  standing in front of one C++ QtROClientIoDevicePrivate.

  It is built on the cute 'QtROIoDeviceBasePrivate', as Qt's
  QtROClientIoDevicePrivate is built on Qt's QtROIoDeviceBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtROClientIoDevicePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QtROClientIoDevicePrivate that Python can read are
  attributes, 1 in all: 'm_url'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QtROClientIoDevice *QtROClientIoDevicePrivate::q_func()
    const': takes in Python what 'QtROClientIoDevice
    *QtROClientIoDevicePrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 leans on 'QtROIoDeviceBasePrivate.

  What to expect
  --------------

  - The C++ QtROClientIoDevicePrivate is created at the first use, not by
    'QtROClientIoDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtROClientIoDevicePrivate.
  - Each name of Qt's QtROClientIoDevicePrivate that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROClientIoDevicePrivate'

  #  A C++ QtROClientIoDevicePrivate Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtROClientIoDevicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtROClientIoDevicePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_url = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_url.GET
  def _getM_url(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QtROClientIoDevicePrivate::m_url' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QtROClientIoDevicePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QtROClientIoDevicePrivate::m_url
    address = self.uglySide.call(
        'ritual_get_25QtROClientIoDevicePrivate5m_url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_url.SET
  def _setM_url(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QtROClientIoDevicePrivate::m_url'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_url', value, QUrl)
    #  writes the data member QUrl QtROClientIoDevicePrivate::m_url
    self.uglySide.call(
        'ritual_set_25QtROClientIoDevicePrivate5m_url', self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtROClientIoDevicePrivate::QtROClientIoDevicePrivate()': leans on
    'QtROIoDeviceBasePrivate::QtROIoDeviceBasePrivate()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QtROClientIoDevicePrivate.__init__' has no cute function yet. "
        "Qt's 'QtROClientIoDevicePrivate::QtROClientIoDevicePrivate()': "
        "leans on 'QtROIoDeviceBasePrivate::QtROIoDeviceBasePrivate()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  def q_func(self) -> Optional[QtROClientIoDevice]:
    """
    Calls Qt's 'QtROClientIoDevice *QtROClientIoDevicePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroclientiodeviceprivate.html#q_func

    Returns
    -------

    Optional[QtROClientIoDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROClientIoDevice *QtROClientIoDevicePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QtROClientIoDevicePrivate6q_funcEv',
    )
    from . import QtROClientIoDevice
    return QtROClientIoDevice._cuteAt(address)
