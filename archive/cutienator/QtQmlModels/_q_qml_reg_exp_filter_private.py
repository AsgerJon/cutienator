"""
QQmlRegExpFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlregexpfilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlRegExpFilterPrivate to be private: it declares the class in a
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

  from . import QQmlRegExpFilter


class QQmlRegExpFilterPrivate(QQmlRoleFilterPrivate):
  """
  The cute side of Qt's QQmlRegExpFilterPrivate: a plain Python object
  standing in front of one C++ QQmlRegExpFilterPrivate.

  It is built on the cute 'QQmlRoleFilterPrivate', as Qt's
  QQmlRegExpFilterPrivate is built on Qt's QQmlRoleFilterPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlRegExpFilterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlRegExpFilterPrivate that Python can read are attributes, 1 in all:
  'regExp'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func() const':
    takes in Python what 'QQmlRegExpFilter
    *QQmlRegExpFilterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlRegExpFilterPrivate is created at the first use, not by
    'QQmlRegExpFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlRegExpFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlRegExpFilterPrivate'

  #  A C++ QQmlRegExpFilterPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlRegExpFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlRegExpFilterPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  regExp = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @regExp.GET
  def _getRegExp(self) -> QRegularExpression:
    """
    Reads Qt's data member 'QRegularExpression
    QQmlRegExpFilterPrivate::regExp' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlRegExpFilterPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRegularExpression
    #      QQmlRegExpFilterPrivate::regExp
    address = self.uglySide.call(
        'ritual_get_23QQmlRegExpFilterPrivate6regExp',
    )
    from ..QtCore import QRegularExpression
    return QRegularExpression._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @regExp.SET
  def _setRegExp(self, value: QRegularExpression) -> None:
    """
    Writes Qt's data member 'QRegularExpression
    QQmlRegExpFilterPrivate::regExp'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QRegularExpression
    if not isinstance(value, QRegularExpression):
      raise TypeException('regExp', value, QRegularExpression)
    #  writes the data member QRegularExpression
    #      QQmlRegExpFilterPrivate::regExp
    self.uglySide.call(
        'ritual_set_23QQmlRegExpFilterPrivate6regExp', self._valueOf(value),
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
    'QQmlRegExpFilterPrivate::QQmlRegExpFilterPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlregexpfilterprivate.html
    """
    #  QQmlRegExpFilterPrivate::QQmlRegExpFilterPrivate()
    self._noteCreation(QQmlRegExpFilterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN23QQmlRegExpFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlRegExpFilter]:
    """
    Calls Qt's 'QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlregexpfilterprivate.html#q_func

    Returns
    -------

    Optional[QQmlRegExpFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlRegExpFilter *QQmlRegExpFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QQmlRegExpFilterPrivate6q_funcEv',
    )
    from . import QQmlRegExpFilter
    return QQmlRegExpFilter._cuteAt(address)
