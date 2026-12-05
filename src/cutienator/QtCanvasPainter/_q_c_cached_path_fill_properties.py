"""
QCCachedPathFillProperties binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QCCachedPathFillProperties to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCCachedPathFillProperties(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCCachedPathFillProperties: a plain Python object
  standing in front of one C++ QCCachedPathFillProperties.

  C++ hands a QCCachedPathFillProperties around as a copy, so every C++
  QCCachedPathFillProperties behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QCCachedPathFillProperties yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCCachedPathFillProperties that Python can read are attributes, 2 in all:
  'antialias', 'renderHints'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCCachedPathFillProperties::~QCCachedPathFillProperties()': the
    destructor: Python removes its C++ QCCachedPathFillProperties by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCCachedPathFillProperties is created at the first use, not by
    'QCCachedPathFillProperties(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCCachedPathFillProperties back gives a copy the
    ritual made for Python, in a new cute QCCachedPathFillProperties.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCCachedPathFillProperties'

  #  Qt's '~QCCachedPathFillProperties()'. Naming it makes this a value
  #  class: Python owns every C++ QCCachedPathFillProperties behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QCCachedPathFillPropertiesD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCCachedPathFillProperties, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  antialias = Field()
  renderHints = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @antialias.GET
  def _getAntialias(self) -> float:
    """
    Reads Qt's data member 'float QCCachedPathFillProperties::antialias'.
    """
    #  reads the data member float QCCachedPathFillProperties::antialias
    return self.uglySide.call(
        'ritual_get_26QCCachedPathFillProperties9antialias',
    )

  @renderHints.GET
  def _getRenderHints(self) -> int:
    """
    Reads Qt's data member 'int QCCachedPathFillProperties::renderHints'.
    """
    #  reads the data member int QCCachedPathFillProperties::renderHints
    return self.uglySide.call(
        'ritual_get_26QCCachedPathFillProperties11renderHints',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @antialias.SET
  def _setAntialias(self, value: float) -> None:
    """
    Writes Qt's data member 'float QCCachedPathFillProperties::antialias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('antialias', value, int, float)
    #  writes the data member float QCCachedPathFillProperties::antialias
    self.uglySide.call(
        'ritual_set_26QCCachedPathFillProperties9antialias', value,
    )

  @renderHints.SET
  def _setRenderHints(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCCachedPathFillProperties::renderHints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('renderHints', value, int)
    #  writes the data member int QCCachedPathFillProperties::renderHints
    self.uglySide.call(
        'ritual_set_26QCCachedPathFillProperties11renderHints', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCCachedPathFillProperties:
    """
    Gives a new QCCachedPathFillProperties made by Qt's copy constructor: a
    C++ QCCachedPathFillProperties of its own, which Python owns, holding
    what this one holds.
    """
    return QCCachedPathFillProperties(self)

  def __deepcopy__(self, memo: dict) -> QCCachedPathFillProperties:
    """As '__copy__': C++ copies a QCCachedPathFillProperties whole."""
    return QCCachedPathFillProperties(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCCachedPathFillProperties::QCCachedPathFillProperties()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qccachedpathfillproperties.html
    """
    #  QCCachedPathFillProperties::QCCachedPathFillProperties()
    self._noteCreation(QCCachedPathFillProperties, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN26QCCachedPathFillPropertiesC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCCachedPathFillProperties) -> None:
    """
    Notes what was given, for Qt's
    'QCCachedPathFillProperties::QCCachedPathFillProperties(const
    QCCachedPathFillProperties &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qccachedpathfillproperties.html

    Parameters
    ----------

    other : QCCachedPathFillProperties
      Passed on as a value: Qt reads the C++ QCCachedPathFillProperties,
      which stays Python's own.
    """
    #  QCCachedPathFillProperties::QCCachedPathFillProperties(const
    #      QCCachedPathFillProperties &other)
    self._noteCreation(QCCachedPathFillProperties, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN26QCCachedPathFillPropertiesC1ERKS_',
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
