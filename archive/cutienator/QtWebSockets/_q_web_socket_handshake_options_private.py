"""
QWebSocketHandshakeOptionsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsockethandshakeoptions_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebSocketHandshakeOptionsPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData, QStringList


class QWebSocketHandshakeOptionsPrivate(QSharedData):
  """
  The cute side of Qt's QWebSocketHandshakeOptionsPrivate: a plain Python
  object standing in front of one C++ QWebSocketHandshakeOptionsPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QWebSocketHandshakeOptionsPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QWebSocketHandshakeOptionsPrivate around as a copy, so every
  C++ QWebSocketHandshakeOptionsPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QWebSocketHandshakeOptionsPrivate that has a ritual
  and that Python can call so far, 1 name in all: '__eq__'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebSocketHandshakeOptionsPrivate that Python can read are attributes, 1 in
  all: 'subprotocols'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebSocketHandshakeOptionsPrivate::~QWebSocketHandshakeOptionsPrivate(
    )': the destructor: Python removes its C++
    QWebSocketHandshakeOptionsPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebSocketHandshakeOptionsPrivate is created at the first use,
    not by 'QWebSocketHandshakeOptionsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebSocketHandshakeOptionsPrivate back gives a copy
    the ritual made for Python, in a new cute
    QWebSocketHandshakeOptionsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketHandshakeOptionsPrivate'

  #  Qt's '~QWebSocketHandshakeOptionsPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QWebSocketHandshakeOptionsPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QWebSocketHandshakeOptionsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketHandshakeOptionsPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  subprotocols = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subprotocols.GET
  def _getSubprotocols(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QWebSocketHandshakeOptionsPrivate::subprotocols' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QWebSocketHandshakeOptionsPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QStringList
    #      QWebSocketHandshakeOptionsPrivate::subprotocols
    address = self.uglySide.call(
        'ritual_get_33QWebSocketHandshakeOptionsPrivate12subprotocols',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @subprotocols.SET
  def _setSubprotocols(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QWebSocketHandshakeOptionsPrivate::subprotocols'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('subprotocols', value, QStringList)
    #  writes the data member QStringList
    #      QWebSocketHandshakeOptionsPrivate::subprotocols
    self.uglySide.call(
        'ritual_set_33QWebSocketHandshakeOptionsPrivate12subprotocols',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebSocketHandshakeOptionsPrivate:
    """
    Gives a new QWebSocketHandshakeOptionsPrivate made by Qt's copy
    constructor: a C++ QWebSocketHandshakeOptionsPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebSocketHandshakeOptionsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebSocketHandshakeOptionsPrivate:
    """As '__copy__': C++ copies a QWebSocketHandshakeOptionsPrivate whole."""
    return QWebSocketHandshakeOptionsPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QWebSocketHandshakeOptionsPrivate) -> bool:
    """
    Calls Qt's 'bool QWebSocketHandshakeOptionsPrivate::operator==(const
    QWebSocketHandshakeOptionsPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeoptionsprivate.html#operator==

    Parameters
    ----------

    other : QWebSocketHandshakeOptionsPrivate
      Passed on as a value: Qt reads the C++
      QWebSocketHandshakeOptionsPrivate, which stays Python's own.
    """
    #  bool QWebSocketHandshakeOptionsPrivate::operator==(const
    #      QWebSocketHandshakeOptionsPrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK33QWebSocketHandshakeOptionsPrivateeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebSocketHandshakeOptionsPrivate::QWebSocketHandshakeOptionsPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeoptionsprivate.html
    """
    #  QWebSocketHandshakeOptionsPrivate::QWebSocketHandshakeOptionsPrivate()
    self._noteCreation(
        QWebSocketHandshakeOptionsPrivate, lambda: Rituals.callFrom(
            'QtWebSockets',
            'ritual_ZN33QWebSocketHandshakeOptionsPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebSocketHandshakeOptionsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebSocketHandshakeOptionsPrivate::QWebSocketHandshakeOptionsPrivate(
    const QWebSocketHandshakeOptionsPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsockethandshakeoptionsprivate.html

    Parameters
    ----------

    other : QWebSocketHandshakeOptionsPrivate
      Passed on as a value: Qt reads the C++
      QWebSocketHandshakeOptionsPrivate, which stays Python's own.
    """
    #  QWebSocketHandshakeOptionsPrivate::
    #      QWebSocketHandshakeOptionsPrivate(const
    #      QWebSocketHandshakeOptionsPrivate &other)
    self._noteCreation(
        QWebSocketHandshakeOptionsPrivate, lambda: Rituals.callFrom(
            'QtWebSockets',
            'ritual_ZN33QWebSocketHandshakeOptionsPrivateC1ERKS_',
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
