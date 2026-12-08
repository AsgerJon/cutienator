"""
QQuickVerticalHeaderViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickheaderview_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickVerticalHeaderViewPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickHeaderViewBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickVerticalHeaderView


class QQuickVerticalHeaderViewPrivate(QQuickHeaderViewBasePrivate):
  """
  The cute side of Qt's QQuickVerticalHeaderViewPrivate: a plain Python
  object standing in front of one C++ QQuickVerticalHeaderViewPrivate.

  It is built on the cute 'QQuickHeaderViewBasePrivate', as Qt's
  QQuickVerticalHeaderViewPrivate is built on Qt's
  QQuickHeaderViewBasePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickVerticalHeaderViewPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickVerticalHeaderViewPrivate that Python can read are attributes, 1 in
  all: 'm_movableRows'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickVerticalHeaderView
    *QQuickVerticalHeaderViewPrivate::q_func() const': takes in Python what
    'QQuickVerticalHeaderView *QQuickVerticalHeaderViewPrivate::q_func()'
    takes.
  - Qt's
    'QQuickVerticalHeaderViewPrivate::~QQuickVerticalHeaderViewPrivate()':
    the destructor: Python never removes a C++
    QQuickVerticalHeaderViewPrivate.

  What to expect
  --------------

  - The C++ QQuickVerticalHeaderViewPrivate is created at the first use, not
    by 'QQuickVerticalHeaderViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickVerticalHeaderViewPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickVerticalHeaderViewPrivate'

  #  A C++ QQuickVerticalHeaderViewPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickVerticalHeaderViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickVerticalHeaderViewPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_movableRows = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_movableRows.GET
  def _getM_movableRows(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickVerticalHeaderViewPrivate::m_movableRows'.
    """
    #  reads the data member bool
    #      QQuickVerticalHeaderViewPrivate::m_movableRows
    return self.uglySide.call(
        'ritual_get_31QQuickVerticalHeaderViewPrivate13m_movableRows',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_movableRows.SET
  def _setM_movableRows(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickVerticalHeaderViewPrivate::m_movableRows'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_movableRows', value, bool)
    #  writes the data member bool
    #      QQuickVerticalHeaderViewPrivate::m_movableRows
    self.uglySide.call(
        'ritual_set_31QQuickVerticalHeaderViewPrivate13m_movableRows', value,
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
    'QQuickVerticalHeaderViewPrivate::QQuickVerticalHeaderViewPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickverticalheaderviewprivate.html
    """
    #  QQuickVerticalHeaderViewPrivate::QQuickVerticalHeaderViewPrivate()
    self._noteCreation(
        QQuickVerticalHeaderViewPrivate, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN31QQuickVerticalHeaderViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickVerticalHeaderView]:
    """
    Calls Qt's 'QQuickVerticalHeaderView
    *QQuickVerticalHeaderViewPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickverticalheaderviewprivate.html#q_func

    Returns
    -------

    Optional[QQuickVerticalHeaderView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickVerticalHeaderView *QQuickVerticalHeaderViewPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN31QQuickVerticalHeaderViewPrivate6q_funcEv',
    )
    from . import QQuickVerticalHeaderView
    return QQuickVerticalHeaderView._cuteAt(address)
