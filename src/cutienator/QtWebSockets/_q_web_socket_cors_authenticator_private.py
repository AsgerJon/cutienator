"""
QWebSocketCorsAuthenticatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebSockets/6.12.0/QtWebSockets/private/qwebsocketcorsauthenticator_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebSocketCorsAuthenticatorPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QWebSocketCorsAuthenticatorPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebSocketCorsAuthenticatorPrivate: a plain Python
  object standing in front of one C++ QWebSocketCorsAuthenticatorPrivate.

  C++ hands a QWebSocketCorsAuthenticatorPrivate around as a copy, so every
  C++ QWebSocketCorsAuthenticatorPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QWebSocketCorsAuthenticatorPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebSocketCorsAuthenticatorPrivate that Python can read are attributes, 2
  in all: 'm_origin', 'm_isAllowed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebSocketCorsAuthenticatorPrivate::~QWebSocketCorsAuthenticatorPrivate(
    )': the destructor: Python removes its C++
    QWebSocketCorsAuthenticatorPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebSocketCorsAuthenticatorPrivate is created at the first use,
    not by 'QWebSocketCorsAuthenticatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebSocketCorsAuthenticatorPrivate back gives a copy
    the ritual made for Python, in a new cute
    QWebSocketCorsAuthenticatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebSocketCorsAuthenticatorPrivate'

  #  Qt's '~QWebSocketCorsAuthenticatorPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QWebSocketCorsAuthenticatorPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN34QWebSocketCorsAuthenticatorPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebSocketCorsAuthenticatorPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_origin = Field()
  m_isAllowed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_origin.GET
  def _getM_origin(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebSocketCorsAuthenticatorPrivate::m_origin'.
    """
    #  reads the data member QString
    #      QWebSocketCorsAuthenticatorPrivate::m_origin
    return self.uglySide.call(
        'ritual_get_34QWebSocketCorsAuthenticatorPrivate8m_origin',
    )

  @m_isAllowed.GET
  def _getM_isAllowed(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWebSocketCorsAuthenticatorPrivate::m_isAllowed'.
    """
    #  reads the data member bool
    #      QWebSocketCorsAuthenticatorPrivate::m_isAllowed
    return self.uglySide.call(
        'ritual_get_34QWebSocketCorsAuthenticatorPrivate11m_isAllowed',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_origin.SET
  def _setM_origin(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebSocketCorsAuthenticatorPrivate::m_origin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_origin', value, str)
    #  writes the data member QString
    #      QWebSocketCorsAuthenticatorPrivate::m_origin
    self.uglySide.call(
        'ritual_set_34QWebSocketCorsAuthenticatorPrivate8m_origin', value,
    )

  @m_isAllowed.SET
  def _setM_isAllowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWebSocketCorsAuthenticatorPrivate::m_isAllowed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isAllowed', value, bool)
    #  writes the data member bool
    #      QWebSocketCorsAuthenticatorPrivate::m_isAllowed
    self.uglySide.call(
        'ritual_set_34QWebSocketCorsAuthenticatorPrivate11m_isAllowed',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebSocketCorsAuthenticatorPrivate:
    """
    Gives a new QWebSocketCorsAuthenticatorPrivate made by Qt's copy
    constructor: a C++ QWebSocketCorsAuthenticatorPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebSocketCorsAuthenticatorPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebSocketCorsAuthenticatorPrivate:
    """As '__copy__': C++ copies a QWebSocketCorsAuthenticatorPrivate whole."""
    return QWebSocketCorsAuthenticatorPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, bool)
  def __init__(self, origin: str, allowed: bool) -> None:
    """
    Notes what was given, for Qt's
    'QWebSocketCorsAuthenticatorPrivate::QWebSocketCorsAuthenticatorPrivate(
    const QString &origin, bool allowed)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketcorsauthenticatorprivate.html

    Parameters
    ----------

    origin : str
      Passed on as it is: a QString is made of it for the call.

    allowed : bool
      Passed on as it is.
    """
    #  QWebSocketCorsAuthenticatorPrivate::
    #      QWebSocketCorsAuthenticatorPrivate(const QString &origin, bool
    #      allowed)
    self._noteCreation(
        QWebSocketCorsAuthenticatorPrivate, lambda: Rituals.callFrom(
            'QtWebSockets',
            'ritual_ZN34QWebSocketCorsAuthenticatorPrivateC1ERK7QStringb',
            origin, allowed,
        ))

  @overload(THIS)
  def __init__(self, other: QWebSocketCorsAuthenticatorPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebSocketCorsAuthenticatorPrivate::QWebSocketCorsAuthenticatorPrivate(
    const QWebSocketCorsAuthenticatorPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebsocketcorsauthenticatorprivate.html

    Parameters
    ----------

    other : QWebSocketCorsAuthenticatorPrivate
      Passed on as a value: Qt reads the C++
      QWebSocketCorsAuthenticatorPrivate, which stays Python's own.
    """
    #  QWebSocketCorsAuthenticatorPrivate::
    #      QWebSocketCorsAuthenticatorPrivate(const
    #      QWebSocketCorsAuthenticatorPrivate &other)
    self._noteCreation(
        QWebSocketCorsAuthenticatorPrivate, lambda: Rituals.callFrom(
            'QtWebSockets',
            'ritual_ZN34QWebSocketCorsAuthenticatorPrivateC1ERKS_',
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
