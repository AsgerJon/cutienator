"""
QQmlModuleRegistration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlmoduleregistration.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlModuleRegistration(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlModuleRegistration: a plain Python object
  standing in front of one C++ QQmlModuleRegistration.

  What exists
  -----------

  No function of Qt's QQmlModuleRegistration yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QQmlModuleRegistration
  that Python can read are attributes, 1 in all: 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlModuleRegistration::~QQmlModuleRegistration()': the destructor:
    Python never removes a C++ QQmlModuleRegistration.
  - Qt's 'writes the data member QQmlModuleRegistrationPrivate *
    QQmlModuleRegistration::d': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  4 of the 7 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QQmlModuleRegistration is created at the first use, not by
    'QQmlModuleRegistration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlModuleRegistration.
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

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlModuleRegistration, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlModuleRegistrationPrivate *
    QQmlModuleRegistration::d'.
    """
    #  reads the data member QQmlModuleRegistrationPrivate *
    #      QQmlModuleRegistration::d
    return self.uglySide.call('ritual_get_22QQmlModuleRegistration1d')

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
  @overload(str, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      uri: Optional[str],
      registerFunction: Optional[int],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, void
    (*)() registerFunction)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlmoduleregistration.html#QQmlModuleRegistration

    Parameters
    ----------

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    registerFunction : Optional[int]
      The address of a 'void (*)()', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, void
    #      (*)() registerFunction)
    self._noteCreation(QQmlModuleRegistration, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlModuleRegistrationC1EPKcPFvvE',
        self._bytesOf(uri), registerFunction,
    ))

  @overload(str, int, int)
  @overload(str, int, NoneType)
  @overload(NoneType, int, int)
  @overload(NoneType, int, NoneType)
  def __init__(
      self,
      uri: Optional[str],
      majorVersion: int,
      registerFunction: Optional[int],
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

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    majorVersion : int
      Passed on as it is.

    registerFunction : Optional[int]
      The address of a 'void (*)()', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  QQmlModuleRegistration::QQmlModuleRegistration(const char *uri, int
    #      majorVersion, void (*)() registerFunction)
    self._noteCreation(QQmlModuleRegistration, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN22QQmlModuleRegistrationC1EPKciPFvvE',
        self._bytesOf(uri), majorVersion, registerFunction,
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
