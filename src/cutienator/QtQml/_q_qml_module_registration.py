"""
QQmlModuleRegistration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlmoduleregistration.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', '__named_modules__', '_noteName', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQmlModuleRegistration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlModuleRegistration: a plain Python object
  standing in front of one C++ QQmlModuleRegistration.

  Nothing of Qt takes a QQmlModuleRegistration over once a program made it,
  so the C++ QQmlModuleRegistration behind a cute one a program made is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes, and its destructor runs then, as it does in C++
  at the end of a block. One handed to Qt by its address is Python's no more,
  and is never removed by Python.

  What exists
  -----------

  No function of Qt's QQmlModuleRegistration yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlModuleRegistration::~QQmlModuleRegistration()': the destructor:
    Python removes its C++ QQmlModuleRegistration by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlModuleRegistration is created at the first use, not by
    'QQmlModuleRegistration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python removes the C++ QQmlModuleRegistration a program made when its
    cute object goes, unless Qt was handed its address. One Qt made and
    handed out is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlModuleRegistration'

  #  Qt's '~QQmlModuleRegistration()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QQmlModuleRegistration
  #  behind a cute one a program made, and removes it by this ritual when the
  #  cute object goes.
  __delete_ritual__ = 'ritual_ZN22QQmlModuleRegistrationD1Ev'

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

  @overload(str, int)
  def __init__(
      self,
      uri: str,
      registerFunction: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, void
    (*)() registerFunction)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmoduleregistration.html#QQmlModuleRegistration

    Parameters
    ----------

    uri : str
      Passed on as the bytes of the text.

    registerFunction : int
      The address of a 'void (*)()', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Raises
    ------

    ValueError
      There is one of that name already; see '_noteName'.
    """
    #  QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, void
    #      (*)() registerFunction)
    self._noteName(uri)
    self._noteCreation(QQmlModuleRegistration, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlModuleRegistrationC1EPKcPFvvE',
        self._bytesOf(uri), self._anAddress(registerFunction),
    ))

  @overload(str, int, int)
  def __init__(
      self,
      uri: str,
      majorVersion: int,
      registerFunction: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, int
    majorVersion, void (*)() registerFunction)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmoduleregistration.html#QQmlModuleRegistration

    Parameters
    ----------

    uri : str
      Passed on as the bytes of the text.

    majorVersion : int
      Passed on as it is.

    registerFunction : int
      The address of a 'void (*)()', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Raises
    ------

    ValueError
      There is one of that name already; see '_noteName'.
    """
    #  QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, int
    #      majorVersion, void (*)() registerFunction)
    self._noteName(uri)
    self._noteCreation(QQmlModuleRegistration, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlModuleRegistrationC1EPKciPFvvE',
        self._bytesOf(uri), majorVersion, self._anAddress(registerFunction),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Those there are, by the names of their modules, weakly: one that goes
  #  takes its name back.
  __named_modules__ = weakref.WeakValueDictionary()

  def _noteName(self, uri: str) -> None:
    """
    Refuses a second one for the same module: Qt ends the program there, with
    'Cannot add multiple registrations'. Written by hand on 2026-12-24 (the
    ledger's P274).

    Raises
    ------

    ValueError
      There is one of that name.
    """
    names = QQmlModuleRegistration.__named_modules__
    if names.get(uri, self) is not self:
      infoSpec = """The module '%s' has a %s already, and there may be one of
      it alone."""
      info = infoSpec % (uri, type(self).__name__)
      raise ValueError(' '.join(info.split()))
    names[uri] = self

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
