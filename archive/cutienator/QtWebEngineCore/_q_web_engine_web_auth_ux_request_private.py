"""
QWebEngineWebAuthUxRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginewebauthuxrequest_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineWebAuthUxRequestPrivate to be private: it declares the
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
from . import QWebEngineWebAuthUxRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineWebAuthUxRequestPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineWebAuthUxRequestPrivate: a plain Python
  object standing in front of one C++ QWebEngineWebAuthUxRequestPrivate.

  C++ hands a QWebEngineWebAuthUxRequestPrivate around as a copy, so every
  C++ QWebEngineWebAuthUxRequestPrivate behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QWebEngineWebAuthUxRequestPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineWebAuthUxRequestPrivate that Python can read are attributes, 2 in
  all: 'm_currentState', 'webAuthDialogController'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebEngineWebAuthUxRequestPrivate::~QWebEngineWebAuthUxRequestPrivate(
    )': the destructor: Python removes its C++
    QWebEngineWebAuthUxRequestPrivate by it, and has no other use for it.
  - Qt's 'writes the data member
    QtWebEngineCore::AuthenticatorRequestDialogController *
    QWebEngineWebAuthUxRequestPrivate::webAuthDialogController': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QWebEngineWebAuthUxRequestPrivate is created at the first use,
    not by 'QWebEngineWebAuthUxRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineWebAuthUxRequestPrivate back gives a copy
    the ritual made for Python, in a new cute
    QWebEngineWebAuthUxRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineWebAuthUxRequestPrivate'

  #  Qt's '~QWebEngineWebAuthUxRequestPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QWebEngineWebAuthUxRequestPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QWebEngineWebAuthUxRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineWebAuthUxRequestPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_currentState = Field()
  webAuthDialogController = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentState.GET
  def _getM_currentState(self) -> QWebEngineWebAuthUxRequest.WebAuthUxState:
    """
    Reads Qt's data member 'QWebEngineWebAuthUxRequest::WebAuthUxState
    QWebEngineWebAuthUxRequestPrivate::m_currentState'.
    """
    #  reads the data member QWebEngineWebAuthUxRequest::WebAuthUxState
    #      QWebEngineWebAuthUxRequestPrivate::m_currentState
    return QWebEngineWebAuthUxRequest.WebAuthUxState(self.uglySide.call(
        'ritual_get_33QWebEngineWebAuthUxRequestPrivate14m_currentState',
    ))

  @webAuthDialogController.GET
  def _getWebAuthDialogController(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QtWebEngineCore::AuthenticatorRequestDialogController *
    QWebEngineWebAuthUxRequestPrivate::webAuthDialogController'.
    """
    #  reads the data member
    #      QtWebEngineCore::AuthenticatorRequestDialogController *
    #      QWebEngineWebAuthUxRequestPrivate::webAuthDialogController
    return self.uglySide.call(
        'ritual_get_33QWebEngineWebAuthUxRequestPrivate23webAuthDialogContr'
        'oller',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_currentState.SET
  def _setM_currentState(
      self,
      value: QWebEngineWebAuthUxRequest.WebAuthUxState,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineWebAuthUxRequest::WebAuthUxState
    QWebEngineWebAuthUxRequestPrivate::m_currentState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineWebAuthUxRequest.WebAuthUxState):
      raise TypeException(
          'm_currentState', value, QWebEngineWebAuthUxRequest.WebAuthUxState)
    #  writes the data member QWebEngineWebAuthUxRequest::WebAuthUxState
    #      QWebEngineWebAuthUxRequestPrivate::m_currentState
    self.uglySide.call(
        'ritual_set_33QWebEngineWebAuthUxRequestPrivate14m_currentState',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineWebAuthUxRequestPrivate:
    """
    Gives a new QWebEngineWebAuthUxRequestPrivate made by Qt's copy
    constructor: a C++ QWebEngineWebAuthUxRequestPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineWebAuthUxRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineWebAuthUxRequestPrivate:
    """As '__copy__': C++ copies a QWebEngineWebAuthUxRequestPrivate whole."""
    return QWebEngineWebAuthUxRequestPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QWebEngineWebAuthUxRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineWebAuthUxRequestPrivate::QWebEngineWebAuthUxRequestPrivate(
    const QWebEngineWebAuthUxRequestPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginewebauthuxrequestprivate.html

    Parameters
    ----------

    other : QWebEngineWebAuthUxRequestPrivate
      Passed on as a value: Qt reads the C++
      QWebEngineWebAuthUxRequestPrivate, which stays Python's own.
    """
    #  QWebEngineWebAuthUxRequestPrivate::
    #      QWebEngineWebAuthUxRequestPrivate(const
    #      QWebEngineWebAuthUxRequestPrivate &other)
    self._noteCreation(
        QWebEngineWebAuthUxRequestPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN33QWebEngineWebAuthUxRequestPrivateC1ERKS_',
            self._valueOf(other),
        ))

  @overload(int)
  @overload(NoneType)
  def __init__(self, controller: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineWebAuthUxRequestPrivate::QWebEngineWebAuthUxRequestPrivate(
    QtWebEngineCore::AuthenticatorRequestDialogController *controller)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginewebauthuxrequestprivate.html

    Parameters
    ----------

    controller : Optional[int]
      The address of a
      'QtWebEngineCore::AuthenticatorRequestDialogController', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  QWebEngineWebAuthUxRequestPrivate::
    #      QWebEngineWebAuthUxRequestPrivate(QtWebEngineCore::
    #      AuthenticatorRequestDialogController *controller)
    self._noteCreation(
        QWebEngineWebAuthUxRequestPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN33QWebEngineWebAuthUxRequestPrivateC1EPN15QtWebEngine'
            'Core36AuthenticatorRequestDialogControllerE',
            controller,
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
