"""
QCoapResourcePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapresource_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCoapResourcePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QCoapResourcePrivate(QSharedData):
  """
  The cute side of Qt's QCoapResourcePrivate: a plain Python object standing
  in front of one C++ QCoapResourcePrivate.

  It is built on the cute 'QSharedData', as Qt's QCoapResourcePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QCoapResourcePrivate around as a copy, so every C++
  QCoapResourcePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCoapResourcePrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QCoapResourcePrivate
  that Python can read are attributes, 8 in all: 'maximumSize',
  'contentFormat', 'resourceType', 'interface', 'host', 'path', 'title',
  'observable'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCoapResourcePrivate::~QCoapResourcePrivate()': the destructor:
    Python removes its C++ QCoapResourcePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QCoapResourcePrivate is created at the first use, not by
    'QCoapResourcePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCoapResourcePrivate back gives a copy the ritual
    made for Python, in a new cute QCoapResourcePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapResourcePrivate'

  #  Qt's '~QCoapResourcePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCoapResourcePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QCoapResourcePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapResourcePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  maximumSize = Field()
  contentFormat = Field()
  resourceType = Field()
  interface = Field()
  host = Field()
  path = Field()
  title = Field()
  observable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maximumSize.GET
  def _getMaximumSize(self) -> int:
    """
    Reads Qt's data member 'int QCoapResourcePrivate::maximumSize'.
    """
    #  reads the data member int QCoapResourcePrivate::maximumSize
    return self.uglySide.call(
        'ritual_get_20QCoapResourcePrivate11maximumSize',
    )

  @contentFormat.GET
  def _getContentFormat(self) -> int:
    """
    Reads Qt's data member 'uint QCoapResourcePrivate::contentFormat'.
    """
    #  reads the data member uint QCoapResourcePrivate::contentFormat
    return self.uglySide.call(
        'ritual_get_20QCoapResourcePrivate13contentFormat',
    )

  @resourceType.GET
  def _getResourceType(self) -> str:
    """
    Reads Qt's data member 'QString QCoapResourcePrivate::resourceType'.
    """
    #  reads the data member QString QCoapResourcePrivate::resourceType
    return self.uglySide.call(
        'ritual_get_20QCoapResourcePrivate12resourceType',
    )

  @interface.GET
  def _getInterface(self) -> str:
    """
    Reads Qt's data member 'QString QCoapResourcePrivate::interface'.
    """
    #  reads the data member QString QCoapResourcePrivate::interface
    return self.uglySide.call('ritual_get_20QCoapResourcePrivate9interface')

  @host.GET
  def _getHost(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QCoapResourcePrivate::host' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QCoapResourcePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHostAddress QCoapResourcePrivate::host
    address = self.uglySide.call('ritual_get_20QCoapResourcePrivate4host')
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString QCoapResourcePrivate::path'.
    """
    #  reads the data member QString QCoapResourcePrivate::path
    return self.uglySide.call('ritual_get_20QCoapResourcePrivate4path')

  @title.GET
  def _getTitle(self) -> str:
    """
    Reads Qt's data member 'QString QCoapResourcePrivate::title'.
    """
    #  reads the data member QString QCoapResourcePrivate::title
    return self.uglySide.call('ritual_get_20QCoapResourcePrivate5title')

  @observable.GET
  def _getObservable(self) -> bool:
    """
    Reads Qt's data member 'bool QCoapResourcePrivate::observable'.
    """
    #  reads the data member bool QCoapResourcePrivate::observable
    return self.uglySide.call(
        'ritual_get_20QCoapResourcePrivate10observable',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @maximumSize.SET
  def _setMaximumSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCoapResourcePrivate::maximumSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumSize', value, int)
    #  writes the data member int QCoapResourcePrivate::maximumSize
    self.uglySide.call(
        'ritual_set_20QCoapResourcePrivate11maximumSize', value,
    )

  @contentFormat.SET
  def _setContentFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QCoapResourcePrivate::contentFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contentFormat', value, int)
    #  writes the data member uint QCoapResourcePrivate::contentFormat
    self.uglySide.call(
        'ritual_set_20QCoapResourcePrivate13contentFormat', value,
    )

  @resourceType.SET
  def _setResourceType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCoapResourcePrivate::resourceType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('resourceType', value, str)
    #  writes the data member QString QCoapResourcePrivate::resourceType
    self.uglySide.call(
        'ritual_set_20QCoapResourcePrivate12resourceType', value,
    )

  @interface.SET
  def _setInterface(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCoapResourcePrivate::interface'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('interface', value, str)
    #  writes the data member QString QCoapResourcePrivate::interface
    self.uglySide.call('ritual_set_20QCoapResourcePrivate9interface', value)

  @host.SET
  def _setHost(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress QCoapResourcePrivate::host'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('host', value, QHostAddress)
    #  writes the data member QHostAddress QCoapResourcePrivate::host
    self.uglySide.call(
        'ritual_set_20QCoapResourcePrivate4host', self._valueOf(value),
    )

  @path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCoapResourcePrivate::path'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('path', value, str)
    #  writes the data member QString QCoapResourcePrivate::path
    self.uglySide.call('ritual_set_20QCoapResourcePrivate4path', value)

  @title.SET
  def _setTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCoapResourcePrivate::title'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('title', value, str)
    #  writes the data member QString QCoapResourcePrivate::title
    self.uglySide.call('ritual_set_20QCoapResourcePrivate5title', value)

  @observable.SET
  def _setObservable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCoapResourcePrivate::observable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('observable', value, bool)
    #  writes the data member bool QCoapResourcePrivate::observable
    self.uglySide.call(
        'ritual_set_20QCoapResourcePrivate10observable', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCoapResourcePrivate:
    """
    Gives a new QCoapResourcePrivate made by Qt's copy constructor: a C++
    QCoapResourcePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QCoapResourcePrivate(self)

  def __deepcopy__(self, memo: dict) -> QCoapResourcePrivate:
    """As '__copy__': C++ copies a QCoapResourcePrivate whole."""
    return QCoapResourcePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCoapResourcePrivate::QCoapResourcePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapresourceprivate.html#QCoapResourcePrivate
    """
    #  QCoapResourcePrivate::QCoapResourcePrivate()
    self._noteCreation(QCoapResourcePrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN20QCoapResourcePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCoapResourcePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCoapResourcePrivate::QCoapResourcePrivate(const QCoapResourcePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapresourceprivate.html#QCoapResourcePrivate

    Parameters
    ----------

    other : QCoapResourcePrivate
      Passed on as a value: Qt reads the C++ QCoapResourcePrivate, which
      stays Python's own.
    """
    #  QCoapResourcePrivate::QCoapResourcePrivate(const QCoapResourcePrivate
    #      &other)
    self._noteCreation(QCoapResourcePrivate, lambda: Rituals.callFrom(
        'QtCoap', 'ritual_ZN20QCoapResourcePrivateC1ERKS_',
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
