"""
CommonUtils binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/commonutils_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means CommonUtils to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class CommonUtils(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's CommonUtils: a plain Python object standing in front
  of one C++ CommonUtils.

  C++ hands a CommonUtils around as a copy, so every C++ CommonUtils behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's CommonUtils yet. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'CommonUtils::~CommonUtils()': the destructor: Python removes its
    C++ CommonUtils by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ CommonUtils is created at the first use, not by
    'CommonUtils(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a CommonUtils back gives a copy the ritual made for
    Python, in a new cute CommonUtils.
  - Each name of Qt's CommonUtils that has no cute function yet,
    'maxTextureSize', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'CommonUtils'

  #  Qt's '~CommonUtils()'. Naming it makes this a value class: Python owns
  #  every C++ CommonUtils behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11CommonUtilsD1Ev'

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

  def __copy__(self) -> CommonUtils:
    """
    Gives a new CommonUtils made by Qt's copy constructor: a C++ CommonUtils
    of its own, which Python owns, holding what this one holds.
    """
    return CommonUtils(self)

  def __deepcopy__(self, memo: dict) -> CommonUtils:
    """As '__copy__': C++ copies a CommonUtils whole."""
    return CommonUtils(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'CommonUtils::CommonUtils()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/commonutils.html#CommonUtils
    """
    #  CommonUtils::CommonUtils()
    self._noteCreation(CommonUtils, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN11CommonUtilsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CommonUtils) -> None:
    """
    Notes what was given, for Qt's 'CommonUtils::CommonUtils(const
    CommonUtils &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/commonutils.html#CommonUtils

    Parameters
    ----------

    other : CommonUtils
      Passed on as a value: Qt reads the C++ CommonUtils, which stays
      Python's own.
    """
    #  CommonUtils::CommonUtils(const CommonUtils &other)
    self._noteCreation(CommonUtils, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN11CommonUtilsC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def maxTextureSize(*__, **_) -> Never:
    """
    Qt's 'qreal CommonUtils::maxTextureSize()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 's_maxTextureSize'; did you mean
    'maxTextureSize'?.
    """
    raise NotImplementedError(
        "'CommonUtils.maxTextureSize' has no cute function yet. Qt's 'qreal "
        "CommonUtils::maxTextureSize()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 's_maxTextureSize'; did you mean "
        "'maxTextureSize'?.")
