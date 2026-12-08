"""
QVkConvenience binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qvkconvenience_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QVkConvenience to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QVkConvenience(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVkConvenience: a plain Python object standing in
  front of one C++ QVkConvenience.

  C++ hands a QVkConvenience around as a copy, so every C++ QVkConvenience
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QVkConvenience yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'VkFormat QVkConvenience::vkFormatFromGlFormat(uint glFormat)':
    gives a type Python has no way to take yet.
  - Qt's 'QVkConvenience::~QVkConvenience()': the destructor: Python removes
    its C++ QVkConvenience by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QVkConvenience is created at the first use, not by
    'QVkConvenience(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVkConvenience back gives a copy the ritual made for
    Python, in a new cute QVkConvenience.
  - Each name of Qt's QVkConvenience that has no cute function yet,
    'vkFormatFromGlFormat', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVkConvenience'

  #  Qt's '~QVkConvenience()'. Naming it makes this a value class: Python
  #  owns every C++ QVkConvenience behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QVkConvenienceD1Ev'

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

  def __copy__(self) -> QVkConvenience:
    """
    Gives a new QVkConvenience made by Qt's copy constructor: a C++
    QVkConvenience of its own, which Python owns, holding what this one
    holds.
    """
    return QVkConvenience(self)

  def __deepcopy__(self, memo: dict) -> QVkConvenience:
    """As '__copy__': C++ copies a QVkConvenience whole."""
    return QVkConvenience(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVkConvenience::QVkConvenience()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvkconvenience.html#QVkConvenience
    """
    #  QVkConvenience::QVkConvenience()
    self._noteCreation(QVkConvenience, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN14QVkConvenienceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVkConvenience) -> None:
    """
    Notes what was given, for Qt's 'QVkConvenience::QVkConvenience(const
    QVkConvenience &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvkconvenience.html#QVkConvenience

    Parameters
    ----------

    other : QVkConvenience
      Passed on as a value: Qt reads the C++ QVkConvenience, which stays
      Python's own.
    """
    #  QVkConvenience::QVkConvenience(const QVkConvenience &other)
    self._noteCreation(QVkConvenience, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN14QVkConvenienceC1ERKS_', self._valueOf(other),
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
  def vkFormatFromGlFormat(*__, **_) -> Never:
    """
    Qt's 'VkFormat QVkConvenience::vkFormatFromGlFormat(uint glFormat)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QVkConvenience.vkFormatFromGlFormat' has no cute function yet. "
        "Qt's 'VkFormat QVkConvenience::vkFormatFromGlFormat(uint "
        "glFormat)': gives a type Python has no way to take yet.")
