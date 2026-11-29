"""
QtROIoDeviceBasePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtROIoDeviceBasePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDataStream
  from . import QtROIoDeviceBase


class QtROIoDeviceBasePrivate(QObjectPrivate):
  """
  The cute side of Qt's QtROIoDeviceBasePrivate: a plain Python object
  standing in front of one C++ QtROIoDeviceBasePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QtROIoDeviceBasePrivate
  is built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtROIoDeviceBasePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'stream', 'q_func'. None can be
  made from Python: one comes out of a function of another class that gives
  one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QtROIoDeviceBase *QtROIoDeviceBasePrivate::q_func() const':
    takes in Python what 'QtROIoDeviceBase
    *QtROIoDeviceBasePrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QtROIoDeviceBasePrivate is created at the first use, not by
    'QtROIoDeviceBasePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtROIoDeviceBasePrivate.
  - Each name of Qt's QtROIoDeviceBasePrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROIoDeviceBasePrivate'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtROIoDeviceBasePrivate::QtROIoDeviceBasePrivate()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'dataStreamVersion'; did you
    mean 'QtRemoteObjects::dataStreamVersion'?.
    """
    raise NotImplementedError(
        "'QtROIoDeviceBasePrivate.__init__' has no cute function yet. Qt's "
        "'QtROIoDeviceBasePrivate::QtROIoDeviceBasePrivate()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'dataStreamVersion'; did you mean "
        "'QtRemoteObjects::dataStreamVersion'?.")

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

  def stream(self) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &QtROIoDeviceBasePrivate::stream()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroiodevicebaseprivate.html#stream

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &QtROIoDeviceBasePrivate::stream()
    address = self.uglySide.call(
        'ritual_ZN23QtROIoDeviceBasePrivate6streamEv',
    )
    from ..QtCore import QDataStream
    return QDataStream._cuteAt(address)

  def q_func(self) -> Optional[QtROIoDeviceBase]:
    """
    Calls Qt's 'QtROIoDeviceBase *QtROIoDeviceBasePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroiodevicebaseprivate.html#q_func

    Returns
    -------

    Optional[QtROIoDeviceBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtROIoDeviceBase *QtROIoDeviceBasePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QtROIoDeviceBasePrivate6q_funcEv',
    )
    from . import QtROIoDeviceBase
    return QtROIoDeviceBase._cuteAt(address)
