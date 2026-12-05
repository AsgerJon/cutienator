"""
GradientHolder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/gradientholder_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means GradientHolder to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GradientHolder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's GradientHolder: a plain Python object standing in
  front of one C++ GradientHolder.

  C++ hands a GradientHolder around as a copy, so every C++ GradientHolder
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's GradientHolder yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's GradientHolder that Python
  can read are attributes, 3 in all: 'm_baseGradient',
  'm_singleHighlightGradient', 'm_multiHighlightGradient'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'GradientHolder::~GradientHolder()': the destructor: Python removes
    its C++ GradientHolder by it, and has no other use for it.

  What to expect
  --------------

  - The C++ GradientHolder is created at the first use, not by
    'GradientHolder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a GradientHolder back gives a copy the ritual made for
    Python, in a new cute GradientHolder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'GradientHolder'

  #  Qt's '~GradientHolder()'. Naming it makes this a value class: Python
  #  owns every C++ GradientHolder behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14GradientHolderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's GradientHolder, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_baseGradient = Field()
  m_singleHighlightGradient = Field()
  m_multiHighlightGradient = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseGradient.GET
  def _getM_baseGradient(self) -> Optional[QQuickGradient]:
    """
    Reads Qt's data member 'QQuickGradient * GradientHolder::m_baseGradient'.
    """
    #  reads the data member QQuickGradient * GradientHolder::m_baseGradient
    address = self.uglySide.call(
        'ritual_get_14GradientHolder14m_baseGradient',
    )
    from ..QtQuick import QQuickGradient
    return QQuickGradient._cuteAt(address)

  @m_singleHighlightGradient.GET
  def _getM_singleHighlightGradient(self) -> Optional[QQuickGradient]:
    """
    Reads Qt's data member 'QQuickGradient *
    GradientHolder::m_singleHighlightGradient'.
    """
    #  reads the data member QQuickGradient *
    #      GradientHolder::m_singleHighlightGradient
    address = self.uglySide.call(
        'ritual_get_14GradientHolder25m_singleHighlightGradient',
    )
    from ..QtQuick import QQuickGradient
    return QQuickGradient._cuteAt(address)

  @m_multiHighlightGradient.GET
  def _getM_multiHighlightGradient(self) -> Optional[QQuickGradient]:
    """
    Reads Qt's data member 'QQuickGradient *
    GradientHolder::m_multiHighlightGradient'.
    """
    #  reads the data member QQuickGradient *
    #      GradientHolder::m_multiHighlightGradient
    address = self.uglySide.call(
        'ritual_get_14GradientHolder24m_multiHighlightGradient',
    )
    from ..QtQuick import QQuickGradient
    return QQuickGradient._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseGradient.SET
  def _setM_baseGradient(self, value: QQuickGradient) -> None:
    """
    Writes Qt's data member 'QQuickGradient *
    GradientHolder::m_baseGradient'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QQuickGradient
    if not isinstance(value, (QQuickGradient, NoneType)):
      raise TypeException('m_baseGradient', value, QQuickGradient, NoneType)
    #  writes the data member QQuickGradient * GradientHolder::m_baseGradient
    self.uglySide.call(
        'ritual_set_14GradientHolder14m_baseGradient',
        self._addressOf(value),
    )

  @m_singleHighlightGradient.SET
  def _setM_singleHighlightGradient(self, value: QQuickGradient) -> None:
    """
    Writes Qt's data member 'QQuickGradient *
    GradientHolder::m_singleHighlightGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickGradient
    if not isinstance(value, (QQuickGradient, NoneType)):
      raise TypeException(
          'm_singleHighlightGradient', value, QQuickGradient, NoneType)
    #  writes the data member QQuickGradient *
    #      GradientHolder::m_singleHighlightGradient
    self.uglySide.call(
        'ritual_set_14GradientHolder25m_singleHighlightGradient',
        self._addressOf(value),
    )

  @m_multiHighlightGradient.SET
  def _setM_multiHighlightGradient(self, value: QQuickGradient) -> None:
    """
    Writes Qt's data member 'QQuickGradient *
    GradientHolder::m_multiHighlightGradient'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickGradient
    if not isinstance(value, (QQuickGradient, NoneType)):
      raise TypeException(
          'm_multiHighlightGradient', value, QQuickGradient, NoneType)
    #  writes the data member QQuickGradient *
    #      GradientHolder::m_multiHighlightGradient
    self.uglySide.call(
        'ritual_set_14GradientHolder24m_multiHighlightGradient',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> GradientHolder:
    """
    Gives a new GradientHolder made by Qt's copy constructor: a C++
    GradientHolder of its own, which Python owns, holding what this one
    holds.
    """
    return GradientHolder(self)

  def __deepcopy__(self, memo: dict) -> GradientHolder:
    """As '__copy__': C++ copies a GradientHolder whole."""
    return GradientHolder(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'GradientHolder::GradientHolder()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/gradientholder.html#GradientHolder
    """
    #  GradientHolder::GradientHolder()
    self._noteCreation(GradientHolder, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN14GradientHolderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: GradientHolder) -> None:
    """
    Notes what was given, for Qt's 'GradientHolder::GradientHolder(const
    GradientHolder &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/gradientholder.html#GradientHolder

    Parameters
    ----------

    other : GradientHolder
      Passed on as a value: Qt reads the C++ GradientHolder, which stays
      Python's own.
    """
    #  GradientHolder::GradientHolder(const GradientHolder &other)
    self._noteCreation(GradientHolder, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN14GradientHolderC1ERKS_', self._valueOf(other),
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
