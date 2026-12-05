"""
ForeignWebEngineCertificateError binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means ForeignWebEngineCertificateError to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class ForeignWebEngineCertificateError(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's ForeignWebEngineCertificateError: a plain Python
  object standing in front of one C++ ForeignWebEngineCertificateError.

  C++ hands a ForeignWebEngineCertificateError around as a copy, so every C++
  ForeignWebEngineCertificateError behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's ForeignWebEngineCertificateError yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void ForeignWebEngineCertificateError::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's
    'ForeignWebEngineCertificateError::~ForeignWebEngineCertificateError()':
    the destructor: Python removes its C++ ForeignWebEngineCertificateError
    by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ ForeignWebEngineCertificateError is created at the first use, not
    by 'ForeignWebEngineCertificateError(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a ForeignWebEngineCertificateError back gives a copy
    the ritual made for Python, in a new cute
    ForeignWebEngineCertificateError.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'ForeignWebEngineCertificateError'

  #  Qt's '~ForeignWebEngineCertificateError()'. Naming it makes this a value
  #  class: Python owns every C++ ForeignWebEngineCertificateError behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32ForeignWebEngineCertificateErrorD1Ev'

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

  def __copy__(self) -> ForeignWebEngineCertificateError:
    """
    Gives a new ForeignWebEngineCertificateError made by Qt's copy
    constructor: a C++ ForeignWebEngineCertificateError of its own, which
    Python owns, holding what this one holds.
    """
    return ForeignWebEngineCertificateError(self)

  def __deepcopy__(self, memo: dict) -> ForeignWebEngineCertificateError:
    """As '__copy__': C++ copies a ForeignWebEngineCertificateError whole."""
    return ForeignWebEngineCertificateError(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'ForeignWebEngineCertificateError::ForeignWebEngineCertificateError()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/foreignwebenginecertificateerror.html
    """
    #  ForeignWebEngineCertificateError::ForeignWebEngineCertificateError()
    self._noteCreation(
        ForeignWebEngineCertificateError, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN32ForeignWebEngineCertificateErrorC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: ForeignWebEngineCertificateError) -> None:
    """
    Notes what was given, for Qt's
    'ForeignWebEngineCertificateError::ForeignWebEngineCertificateError(const
    ForeignWebEngineCertificateError &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/foreignwebenginecertificateerror.html

    Parameters
    ----------

    other : ForeignWebEngineCertificateError
      Passed on as a value: Qt reads the C++
      ForeignWebEngineCertificateError, which stays Python's own.
    """
    #  ForeignWebEngineCertificateError::
    #      ForeignWebEngineCertificateError(const
    #      ForeignWebEngineCertificateError &other)
    self._noteCreation(
        ForeignWebEngineCertificateError, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN32ForeignWebEngineCertificateErrorC1ERKS_',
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
