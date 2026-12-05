"""
ForeignWebEngineRegisterProtocolHandlerRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ForeignWebEngineRegisterProtocolHandlerRequest to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ForeignWebEngineRegisterProtocolHandlerRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ForeignWebEngineRegisterProtocolHandlerRequest: a
  plain Python object standing in front of one C++
  ForeignWebEngineRegisterProtocolHandlerRequest.

  C++ hands a ForeignWebEngineRegisterProtocolHandlerRequest around as a
  copy, so every C++ ForeignWebEngineRegisterProtocolHandlerRequest behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's ForeignWebEngineRegisterProtocolHandlerRequest yet. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    ForeignWebEngineRegisterProtocolHandlerRequest::qt_qmlMarker_foreign()':
    one of Qt's own inner workings.
  - Qt's 'ForeignWebEngineRegisterProtocolHandlerRequest::
    ~ForeignWebEngineRegisterProtocolHandlerRequest()': the destructor:
    Python removes its C++ ForeignWebEngineRegisterProtocolHandlerRequest by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ ForeignWebEngineRegisterProtocolHandlerRequest is created at the
    first use, not by 'ForeignWebEngineRegisterProtocolHandlerRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ForeignWebEngineRegisterProtocolHandlerRequest back
    gives a copy the ritual made for Python, in a new cute
    ForeignWebEngineRegisterProtocolHandlerRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ForeignWebEngineRegisterProtocolHandlerRequest'

  #  Qt's '~ForeignWebEngineRegisterProtocolHandlerRequest()'. Naming it
  #  makes this a value class: Python owns every C++
  #  ForeignWebEngineRegisterProtocolHandlerRequest behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequestD1Ev')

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

  def __copy__(self) -> ForeignWebEngineRegisterProtocolHandlerRequest:
    """
    Gives a new ForeignWebEngineRegisterProtocolHandlerRequest made by Qt's
    copy constructor: a C++ ForeignWebEngineRegisterProtocolHandlerRequest of
    its own, which Python owns, holding what this one holds.
    """
    return ForeignWebEngineRegisterProtocolHandlerRequest(self)

  def __deepcopy__(self, memo: dict) -> ForeignWebEngineRegisterProtocolHandlerRequest:
    """As '__copy__': C++ copies a ForeignWebEngineRegisterProtocolHandlerRequest whole."""
    return ForeignWebEngineRegisterProtocolHandlerRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ForeignWebEngineRegisterProtocolHandlerRequest::
    ForeignWebEngineRegisterProtocolHandlerRequest()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/foreignwebengineregisterprotocolhandlerrequest.html
    """
    #  ForeignWebEngineRegisterProtocolHandlerRequest::
    #      ForeignWebEngineRegisterProtocolHandlerRequest()
    self._noteCreation(
        ForeignWebEngineRegisterProtocolHandlerRequest,
        lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequestC1Ev',
        ))

  @overload(THIS)
  def __init__(
      self,
      other: ForeignWebEngineRegisterProtocolHandlerRequest,
  ) -> None:
    """
    Notes what was given, for Qt's
    'ForeignWebEngineRegisterProtocolHandlerRequest::
    ForeignWebEngineRegisterProtocolHandlerRequest(const
    ForeignWebEngineRegisterProtocolHandlerRequest &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/foreignwebengineregisterprotocolhandlerrequest.html

    Parameters
    ----------

    other : ForeignWebEngineRegisterProtocolHandlerRequest
      Passed on as a value: Qt reads the C++
      ForeignWebEngineRegisterProtocolHandlerRequest, which stays Python's
      own.
    """
    #  ForeignWebEngineRegisterProtocolHandlerRequest::
    #      ForeignWebEngineRegisterProtocolHandlerRequest(const
    #      ForeignWebEngineRegisterProtocolHandlerRequest &other)
    self._noteCreation(
        ForeignWebEngineRegisterProtocolHandlerRequest,
        lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN46ForeignWebEngineRegisterProtocolHandlerRequestC1ERK'
            'S_',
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
