"""
QQmlValueFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlvaluefilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlValueFilterPrivate to be private: it declares the class in a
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

  from . import QQmlValueFilter


class QQmlValueFilterPrivate(QQmlRoleFilterPrivate):
  """
  The cute side of Qt's QQmlValueFilterPrivate: a plain Python object
  standing in front of one C++ QQmlValueFilterPrivate.

  It is built on the cute 'QQmlRoleFilterPrivate', as Qt's
  QQmlValueFilterPrivate is built on Qt's QQmlRoleFilterPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlValueFilterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlValueFilterPrivate that Python can read are attributes, 1 in all:
  'm_value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlValueFilter *QQmlValueFilterPrivate::q_func() const':
    takes in Python what 'QQmlValueFilter *QQmlValueFilterPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQmlValueFilterPrivate is created at the first use, not by
    'QQmlValueFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlValueFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlValueFilterPrivate'

  #  A C++ QQmlValueFilterPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlValueFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlValueFilterPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_value.GET
  def _getM_value(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQmlValueFilterPrivate::m_value' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlValueFilterPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QQmlValueFilterPrivate::m_value
    address = self.uglySide.call(
        'ritual_get_22QQmlValueFilterPrivate7m_value',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_value.SET
  def _setM_value(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QQmlValueFilterPrivate::m_value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_value', value, QVariant)
    #  writes the data member QVariant QQmlValueFilterPrivate::m_value
    self.uglySide.call(
        'ritual_set_22QQmlValueFilterPrivate7m_value', self._valueOf(value),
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
    'QQmlValueFilterPrivate::QQmlValueFilterPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluefilterprivate.html#QQmlValueFilterPrivate
    """
    #  QQmlValueFilterPrivate::QQmlValueFilterPrivate()
    self._noteCreation(QQmlValueFilterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN22QQmlValueFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlValueFilter]:
    """
    Calls Qt's 'QQmlValueFilter *QQmlValueFilterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluefilterprivate.html#q_func

    Returns
    -------

    Optional[QQmlValueFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlValueFilter *QQmlValueFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQmlValueFilterPrivate6q_funcEv',
    )
    from . import QQmlValueFilter
    return QQmlValueFilter._cuteAt(address)
