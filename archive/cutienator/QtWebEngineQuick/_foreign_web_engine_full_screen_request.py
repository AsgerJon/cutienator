"""
ForeignWebEngineFullScreenRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ForeignWebEngineFullScreenRequest to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ForeignWebEngineFullScreenRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ForeignWebEngineFullScreenRequest: a plain Python
  object standing in front of one C++ ForeignWebEngineFullScreenRequest.

  C++ hands a ForeignWebEngineFullScreenRequest around as a copy, so every
  C++ ForeignWebEngineFullScreenRequest behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's ForeignWebEngineFullScreenRequest yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void ForeignWebEngineFullScreenRequest::qt_qmlMarker_foreign()':
    one of Qt's own inner workings.
  - Qt's
    'ForeignWebEngineFullScreenRequest::~ForeignWebEngineFullScreenRequest(
    )': the destructor: Python removes its C++
    ForeignWebEngineFullScreenRequest by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ ForeignWebEngineFullScreenRequest is created at the first use,
    not by 'ForeignWebEngineFullScreenRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ForeignWebEngineFullScreenRequest back gives a copy
    the ritual made for Python, in a new cute
    ForeignWebEngineFullScreenRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ForeignWebEngineFullScreenRequest'

  #  Qt's '~ForeignWebEngineFullScreenRequest()'. Naming it makes this a
  #  value class: Python owns every C++ ForeignWebEngineFullScreenRequest
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33ForeignWebEngineFullScreenRequestD1Ev'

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

  def __copy__(self) -> ForeignWebEngineFullScreenRequest:
    """
    Gives a new ForeignWebEngineFullScreenRequest made by Qt's copy
    constructor: a C++ ForeignWebEngineFullScreenRequest of its own, which
    Python owns, holding what this one holds.
    """
    return ForeignWebEngineFullScreenRequest(self)

  def __deepcopy__(self, memo: dict) -> ForeignWebEngineFullScreenRequest:
    """As '__copy__': C++ copies a ForeignWebEngineFullScreenRequest whole."""
    return ForeignWebEngineFullScreenRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ForeignWebEngineFullScreenRequest::ForeignWebEngineFullScreenRequest()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/foreignwebenginefullscreenrequest.html
    """
    #  ForeignWebEngineFullScreenRequest::ForeignWebEngineFullScreenRequest()
    self._noteCreation(
        ForeignWebEngineFullScreenRequest, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN33ForeignWebEngineFullScreenRequestC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: ForeignWebEngineFullScreenRequest) -> None:
    """
    Notes what was given, for Qt's
    'ForeignWebEngineFullScreenRequest::ForeignWebEngineFullScreenRequest(
    const ForeignWebEngineFullScreenRequest &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/foreignwebenginefullscreenrequest.html

    Parameters
    ----------

    other : ForeignWebEngineFullScreenRequest
      Passed on as a value: Qt reads the C++
      ForeignWebEngineFullScreenRequest, which stays Python's own.
    """
    #  ForeignWebEngineFullScreenRequest::
    #      ForeignWebEngineFullScreenRequest(const
    #      ForeignWebEngineFullScreenRequest &other)
    self._noteCreation(
        ForeignWebEngineFullScreenRequest, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN33ForeignWebEngineFullScreenRequestC1ERKS_',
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
