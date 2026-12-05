"""
QQmlStringSorterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlstringsorter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlStringSorterPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQmlRoleSorterPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlStringSorter


class QQmlStringSorterPrivate(QQmlRoleSorterPrivate):
  """
  The cute side of Qt's QQmlStringSorterPrivate: a plain Python object
  standing in front of one C++ QQmlStringSorterPrivate.

  It is built on the cute 'QQmlRoleSorterPrivate', as Qt's
  QQmlStringSorterPrivate is built on Qt's QQmlRoleSorterPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlStringSorterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlStringSorterPrivate that Python can read are attributes, 1 in all:
  'm_collator'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlStringSorter *QQmlStringSorterPrivate::q_func() const':
    takes in Python what 'QQmlStringSorter
    *QQmlStringSorterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlStringSorterPrivate is created at the first use, not by
    'QQmlStringSorterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlStringSorterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlStringSorterPrivate'

  #  A C++ QQmlStringSorterPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlStringSorterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlStringSorterPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_collator = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_collator.GET
  def _getM_collator(self) -> QCollator:
    """
    Reads Qt's data member 'QCollator QQmlStringSorterPrivate::m_collator' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlStringSorterPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QCollator QQmlStringSorterPrivate::m_collator
    address = self.uglySide.call(
        'ritual_get_23QQmlStringSorterPrivate10m_collator',
    )
    from ..QtCore import QCollator
    return QCollator._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_collator.SET
  def _setM_collator(self, value: QCollator) -> None:
    """
    Writes Qt's data member 'QCollator QQmlStringSorterPrivate::m_collator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QCollator
    if not isinstance(value, QCollator):
      raise TypeException('m_collator', value, QCollator)
    #  writes the data member QCollator QQmlStringSorterPrivate::m_collator
    self.uglySide.call(
        'ritual_set_23QQmlStringSorterPrivate10m_collator',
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
    'QQmlStringSorterPrivate::QQmlStringSorterPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlstringsorterprivate.html
    """
    #  QQmlStringSorterPrivate::QQmlStringSorterPrivate()
    self._noteCreation(QQmlStringSorterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN23QQmlStringSorterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlStringSorter]:
    """
    Calls Qt's 'QQmlStringSorter *QQmlStringSorterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlstringsorterprivate.html#q_func

    Returns
    -------

    Optional[QQmlStringSorter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlStringSorter *QQmlStringSorterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QQmlStringSorterPrivate6q_funcEv',
    )
    from . import QQmlStringSorter
    return QQmlStringSorter._cuteAt(address)
