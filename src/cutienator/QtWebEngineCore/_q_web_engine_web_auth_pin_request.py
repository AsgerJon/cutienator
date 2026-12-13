"""
QWebEngineWebAuthPinRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebenginewebauthuxrequest.h, Qt 6.12.0. Changes made here
#  are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QWebEngineWebAuthUxRequest


class QWebEngineWebAuthPinRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineWebAuthPinRequest: a plain Python object
  standing in front of one C++ QWebEngineWebAuthPinRequest.

  C++ hands a QWebEngineWebAuthPinRequest around as a copy, so every C++
  QWebEngineWebAuthPinRequest behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QWebEngineWebAuthPinRequest yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineWebAuthPinRequest that Python can read are attributes, 4 in all:
  'reason', 'error', 'minPinLength', 'remainingAttempts'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineWebAuthPinRequest::~QWebEngineWebAuthPinRequest()': the
    destructor: Python removes its C++ QWebEngineWebAuthPinRequest by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineWebAuthPinRequest is created by
    'QWebEngineWebAuthPinRequest(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineWebAuthPinRequest back gives a copy the
    ritual made for Python, in a new cute QWebEngineWebAuthPinRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineWebAuthPinRequest'

  #  Qt's '~QWebEngineWebAuthPinRequest()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineWebAuthPinRequest behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QWebEngineWebAuthPinRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineWebAuthPinRequest, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  reason = Field()
  error = Field()
  minPinLength = Field()
  remainingAttempts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reason.GET
  def _getReason(self) -> QWebEngineWebAuthUxRequest.PinEntryReason:
    """
    Reads Qt's data member 'QWebEngineWebAuthUxRequest::PinEntryReason
    QWebEngineWebAuthPinRequest::reason'.
    """
    #  reads the data member QWebEngineWebAuthUxRequest::PinEntryReason
    #      QWebEngineWebAuthPinRequest::reason
    return QWebEngineWebAuthUxRequest.PinEntryReason(self.uglySide.call(
        'ritual_get_27QWebEngineWebAuthPinRequest6reason',
    ))

  @error.GET
  def _getError(self) -> QWebEngineWebAuthUxRequest.PinEntryError:
    """
    Reads Qt's data member 'QWebEngineWebAuthUxRequest::PinEntryError
    QWebEngineWebAuthPinRequest::error'.
    """
    #  reads the data member QWebEngineWebAuthUxRequest::PinEntryError
    #      QWebEngineWebAuthPinRequest::error
    return QWebEngineWebAuthUxRequest.PinEntryError(self.uglySide.call(
        'ritual_get_27QWebEngineWebAuthPinRequest5error',
    ))

  @minPinLength.GET
  def _getMinPinLength(self) -> int:
    """
    Reads Qt's data member 'qint32
    QWebEngineWebAuthPinRequest::minPinLength'.
    """
    #  reads the data member qint32 QWebEngineWebAuthPinRequest::minPinLength
    return self.uglySide.call(
        'ritual_get_27QWebEngineWebAuthPinRequest12minPinLength',
    )

  @remainingAttempts.GET
  def _getRemainingAttempts(self) -> int:
    """
    Reads Qt's data member 'int
    QWebEngineWebAuthPinRequest::remainingAttempts'.
    """
    #  reads the data member int
    #      QWebEngineWebAuthPinRequest::remainingAttempts
    return self.uglySide.call(
        'ritual_get_27QWebEngineWebAuthPinRequest17remainingAttempts',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reason.SET
  def _setReason(
      self,
      value: QWebEngineWebAuthUxRequest.PinEntryReason,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineWebAuthUxRequest::PinEntryReason
    QWebEngineWebAuthPinRequest::reason'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineWebAuthUxRequest.PinEntryReason):
      raise TypeException(
          'reason', value, QWebEngineWebAuthUxRequest.PinEntryReason)
    #  writes the data member QWebEngineWebAuthUxRequest::PinEntryReason
    #      QWebEngineWebAuthPinRequest::reason
    self.uglySide.call(
        'ritual_set_27QWebEngineWebAuthPinRequest6reason', value.value,
    )

  @error.SET
  def _setError(
      self,
      value: QWebEngineWebAuthUxRequest.PinEntryError,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineWebAuthUxRequest::PinEntryError
    QWebEngineWebAuthPinRequest::error'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineWebAuthUxRequest.PinEntryError):
      raise TypeException(
          'error', value, QWebEngineWebAuthUxRequest.PinEntryError)
    #  writes the data member QWebEngineWebAuthUxRequest::PinEntryError
    #      QWebEngineWebAuthPinRequest::error
    self.uglySide.call(
        'ritual_set_27QWebEngineWebAuthPinRequest5error', value.value,
    )

  @minPinLength.SET
  def _setMinPinLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32
    QWebEngineWebAuthPinRequest::minPinLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minPinLength', value, int)
    #  writes the data member qint32
    #      QWebEngineWebAuthPinRequest::minPinLength
    self.uglySide.call(
        'ritual_set_27QWebEngineWebAuthPinRequest12minPinLength', value,
    )

  @remainingAttempts.SET
  def _setRemainingAttempts(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QWebEngineWebAuthPinRequest::remainingAttempts'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('remainingAttempts', value, int)
    #  writes the data member int
    #      QWebEngineWebAuthPinRequest::remainingAttempts
    self.uglySide.call(
        'ritual_set_27QWebEngineWebAuthPinRequest17remainingAttempts', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineWebAuthPinRequest:
    """
    Gives a new QWebEngineWebAuthPinRequest made by Qt's copy constructor: a
    C++ QWebEngineWebAuthPinRequest of its own, which Python owns, holding
    what this one holds.
    """
    return QWebEngineWebAuthPinRequest(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineWebAuthPinRequest:
    """As '__copy__': C++ copies a QWebEngineWebAuthPinRequest whole."""
    return QWebEngineWebAuthPinRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginewebauthpinrequest.html
    """
    #  QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest()
    self._noteCreation(QWebEngineWebAuthPinRequest, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN27QWebEngineWebAuthPinRequestC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWebEngineWebAuthPinRequest) -> None:
    """
    Calls Qt's
    'QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest(const
    QWebEngineWebAuthPinRequest &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginewebauthpinrequest.html

    Parameters
    ----------

    other : QWebEngineWebAuthPinRequest
      Passed on as a value: Qt reads the C++ QWebEngineWebAuthPinRequest,
      which stays Python's own.
    """
    #  QWebEngineWebAuthPinRequest::QWebEngineWebAuthPinRequest(const
    #      QWebEngineWebAuthPinRequest &other)
    self._noteCreation(QWebEngineWebAuthPinRequest, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN27QWebEngineWebAuthPinRequestC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
