"""
QQmlRangeFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrangefilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlRangeFilterPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQmlRoleFilterPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlRangeFilter


class QQmlRangeFilterPrivate(QQmlRoleFilterPrivate):
  """
  The cute side of Qt's QQmlRangeFilterPrivate: a plain Python object
  standing in front of one C++ QQmlRangeFilterPrivate.

  It is built on the cute 'QQmlRoleFilterPrivate', as Qt's
  QQmlRangeFilterPrivate is built on Qt's QQmlRoleFilterPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlRangeFilterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlRangeFilterPrivate that Python can read are attributes, 4 in all:
  'm_minimum', 'm_maximum', 'm_minimumInclusive', 'm_maximumInclusive'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlRangeFilter *QQmlRangeFilterPrivate::q_func() const':
    takes in Python what 'QQmlRangeFilter *QQmlRangeFilterPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQmlRangeFilterPrivate is created at the first use, not by
    'QQmlRangeFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlRangeFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlRangeFilterPrivate'

  #  A C++ QQmlRangeFilterPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlRangeFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlRangeFilterPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_minimum = Field()
  m_maximum = Field()
  m_minimumInclusive = Field()
  m_maximumInclusive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_minimum.GET
  def _getM_minimum(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQmlRangeFilterPrivate::m_minimum' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlRangeFilterPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QQmlRangeFilterPrivate::m_minimum
    address = self.uglySide.call(
        'ritual_get_22QQmlRangeFilterPrivate9m_minimum',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_maximum.GET
  def _getM_maximum(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQmlRangeFilterPrivate::m_maximum' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlRangeFilterPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QQmlRangeFilterPrivate::m_maximum
    address = self.uglySide.call(
        'ritual_get_22QQmlRangeFilterPrivate9m_maximum',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_minimumInclusive.GET
  def _getM_minimumInclusive(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlRangeFilterPrivate::m_minimumInclusive'.
    """
    #  reads the data member bool QQmlRangeFilterPrivate::m_minimumInclusive
    return self.uglySide.call(
        'ritual_get_22QQmlRangeFilterPrivate18m_minimumInclusive',
    )

  @m_maximumInclusive.GET
  def _getM_maximumInclusive(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlRangeFilterPrivate::m_maximumInclusive'.
    """
    #  reads the data member bool QQmlRangeFilterPrivate::m_maximumInclusive
    return self.uglySide.call(
        'ritual_get_22QQmlRangeFilterPrivate18m_maximumInclusive',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_minimum.SET
  def _setM_minimum(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQmlRangeFilterPrivate::m_minimum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_minimum', value, QVariant)
    #  writes the data member QVariant QQmlRangeFilterPrivate::m_minimum
    self.uglySide.call(
        'ritual_set_22QQmlRangeFilterPrivate9m_minimum',
        self._valueOf(value),
    )

  @m_maximum.SET
  def _setM_maximum(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQmlRangeFilterPrivate::m_maximum'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_maximum', value, QVariant)
    #  writes the data member QVariant QQmlRangeFilterPrivate::m_maximum
    self.uglySide.call(
        'ritual_set_22QQmlRangeFilterPrivate9m_maximum',
        self._valueOf(value),
    )

  @m_minimumInclusive.SET
  def _setM_minimumInclusive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlRangeFilterPrivate::m_minimumInclusive'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_minimumInclusive', value, bool)
    #  writes the data member bool QQmlRangeFilterPrivate::m_minimumInclusive
    self.uglySide.call(
        'ritual_set_22QQmlRangeFilterPrivate18m_minimumInclusive', value,
    )

  @m_maximumInclusive.SET
  def _setM_maximumInclusive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlRangeFilterPrivate::m_maximumInclusive'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_maximumInclusive', value, bool)
    #  writes the data member bool QQmlRangeFilterPrivate::m_maximumInclusive
    self.uglySide.call(
        'ritual_set_22QQmlRangeFilterPrivate18m_maximumInclusive', value,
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
    'QQmlRangeFilterPrivate::QQmlRangeFilterPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlrangefilterprivate.html#QQmlRangeFilterPrivate
    """
    #  QQmlRangeFilterPrivate::QQmlRangeFilterPrivate()
    self._noteCreation(QQmlRangeFilterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN22QQmlRangeFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlRangeFilter]:
    """
    Calls Qt's 'QQmlRangeFilter *QQmlRangeFilterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlrangefilterprivate.html#q_func

    Returns
    -------

    Optional[QQmlRangeFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlRangeFilter *QQmlRangeFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQmlRangeFilterPrivate6q_funcEv',
    )
    from . import QQmlRangeFilter
    return QQmlRangeFilter._cuteAt(address)
