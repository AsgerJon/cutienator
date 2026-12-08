"""
QQmlFunctionSorterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionsorter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlFunctionSorterPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQmlRoleSorterPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlFunctionSorter


class QQmlFunctionSorterPrivate(QQmlRoleSorterPrivate):
  """
  The cute side of Qt's QQmlFunctionSorterPrivate: a plain Python object
  standing in front of one C++ QQmlFunctionSorterPrivate.

  It is built on the cute 'QQmlRoleSorterPrivate', as Qt's
  QQmlFunctionSorterPrivate is built on Qt's QQmlRoleSorterPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlFunctionSorterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlFunctionSorterPrivate that Python can read are attributes, 3 in all:
  'm_method', 'm_lhsParameterData', 'm_rhsParameterData'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlFunctionSorter *QQmlFunctionSorterPrivate::q_func()
    const': takes in Python what 'QQmlFunctionSorter
    *QQmlFunctionSorterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlFunctionSorterPrivate is created at the first use, not by
    'QQmlFunctionSorterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlFunctionSorterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlFunctionSorterPrivate'

  #  A C++ QQmlFunctionSorterPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlFunctionSorterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlFunctionSorterPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_method = Field()
  m_lhsParameterData = Field()
  m_rhsParameterData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_method.GET
  def _getM_method(self) -> QMetaMethod:
    """
    Reads Qt's data member 'QMetaMethod QQmlFunctionSorterPrivate::m_method'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlFunctionSorterPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaMethod QQmlFunctionSorterPrivate::m_method
    address = self.uglySide.call(
        'ritual_get_25QQmlFunctionSorterPrivate8m_method',
    )
    from ..QtCore import QMetaMethod
    return QMetaMethod._cuteInside(address, self)

  @m_lhsParameterData.GET
  def _getM_lhsParameterData(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QQmlFunctionSorterPrivate::m_lhsParameterData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlFunctionSorterPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant
    #      QQmlFunctionSorterPrivate::m_lhsParameterData
    address = self.uglySide.call(
        'ritual_get_25QQmlFunctionSorterPrivate18m_lhsParameterData',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_rhsParameterData.GET
  def _getM_rhsParameterData(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QQmlFunctionSorterPrivate::m_rhsParameterData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlFunctionSorterPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant
    #      QQmlFunctionSorterPrivate::m_rhsParameterData
    address = self.uglySide.call(
        'ritual_get_25QQmlFunctionSorterPrivate18m_rhsParameterData',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_method.SET
  def _setM_method(self, value: QMetaMethod) -> None:
    """
    Writes Qt's data member 'QMetaMethod
    QQmlFunctionSorterPrivate::m_method'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QMetaMethod
    if not isinstance(value, QMetaMethod):
      raise TypeException('m_method', value, QMetaMethod)
    #  writes the data member QMetaMethod QQmlFunctionSorterPrivate::m_method
    self.uglySide.call(
        'ritual_set_25QQmlFunctionSorterPrivate8m_method',
        self._valueOf(value),
    )

  @m_lhsParameterData.SET
  def _setM_lhsParameterData(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QQmlFunctionSorterPrivate::m_lhsParameterData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_lhsParameterData', value, QVariant)
    #  writes the data member QVariant
    #      QQmlFunctionSorterPrivate::m_lhsParameterData
    self.uglySide.call(
        'ritual_set_25QQmlFunctionSorterPrivate18m_lhsParameterData',
        self._valueOf(value),
    )

  @m_rhsParameterData.SET
  def _setM_rhsParameterData(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QQmlFunctionSorterPrivate::m_rhsParameterData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_rhsParameterData', value, QVariant)
    #  writes the data member QVariant
    #      QQmlFunctionSorterPrivate::m_rhsParameterData
    self.uglySide.call(
        'ritual_set_25QQmlFunctionSorterPrivate18m_rhsParameterData',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlFunctionSorterPrivate::QQmlFunctionSorterPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfunctionsorterprivate.html
    """
    #  QQmlFunctionSorterPrivate::QQmlFunctionSorterPrivate()
    self._noteCreation(QQmlFunctionSorterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN25QQmlFunctionSorterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlFunctionSorter]:
    """
    Calls Qt's 'QQmlFunctionSorter *QQmlFunctionSorterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlfunctionsorterprivate.html#q_func

    Returns
    -------

    Optional[QQmlFunctionSorter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlFunctionSorter *QQmlFunctionSorterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QQmlFunctionSorterPrivate6q_funcEv',
    )
    from . import QQmlFunctionSorter
    return QQmlFunctionSorter._cuteAt(address)
