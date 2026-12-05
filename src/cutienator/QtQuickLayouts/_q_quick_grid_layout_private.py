"""
QQuickGridLayoutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklinearlayout_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickGridLayoutPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickGridLayout, QQuickGridLayoutBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQuickGridLayoutPrivate(QQuickGridLayoutBasePrivate):
  """
  The cute side of Qt's QQuickGridLayoutPrivate: a plain Python object
  standing in front of one C++ QQuickGridLayoutPrivate.

  It is built on the cute 'QQuickGridLayoutBasePrivate', as Qt's
  QQuickGridLayoutPrivate is built on Qt's QQuickGridLayoutBasePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickGridLayoutPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickGridLayoutPrivate that Python can read are attributes, 3 in all:
  'columns', 'rows', 'flow'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickGridLayout *QQuickGridLayoutPrivate::q_func() const':
    takes in Python what 'QQuickGridLayout
    *QQuickGridLayoutPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickGridLayoutPrivate is created at the first use, not by
    'QQuickGridLayoutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickGridLayoutPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickGridLayoutPrivate'

  #  A C++ QQuickGridLayoutPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickGridLayoutPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickGridLayoutPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  columns = Field()
  rows = Field()
  flow = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @columns.GET
  def _getColumns(self) -> int:
    """
    Reads Qt's data member 'int QQuickGridLayoutPrivate::columns'.
    """
    #  reads the data member int QQuickGridLayoutPrivate::columns
    return self.uglySide.call('ritual_get_23QQuickGridLayoutPrivate7columns')

  @rows.GET
  def _getRows(self) -> int:
    """
    Reads Qt's data member 'int QQuickGridLayoutPrivate::rows'.
    """
    #  reads the data member int QQuickGridLayoutPrivate::rows
    return self.uglySide.call('ritual_get_23QQuickGridLayoutPrivate4rows')

  @flow.GET
  def _getFlow(self) -> QQuickGridLayout.Flow:
    """
    Reads Qt's data member 'QQuickGridLayout::Flow
    QQuickGridLayoutPrivate::flow'.
    """
    #  reads the data member QQuickGridLayout::Flow
    #      QQuickGridLayoutPrivate::flow
    return QQuickGridLayout.Flow(self.uglySide.call(
        'ritual_get_23QQuickGridLayoutPrivate4flow',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @columns.SET
  def _setColumns(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGridLayoutPrivate::columns'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('columns', value, int)
    #  writes the data member int QQuickGridLayoutPrivate::columns
    self.uglySide.call('ritual_set_23QQuickGridLayoutPrivate7columns', value)

  @rows.SET
  def _setRows(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickGridLayoutPrivate::rows'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rows', value, int)
    #  writes the data member int QQuickGridLayoutPrivate::rows
    self.uglySide.call('ritual_set_23QQuickGridLayoutPrivate4rows', value)

  @flow.SET
  def _setFlow(self, value: QQuickGridLayout.Flow) -> None:
    """
    Writes Qt's data member 'QQuickGridLayout::Flow
    QQuickGridLayoutPrivate::flow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickGridLayout.Flow):
      raise TypeException('flow', value, QQuickGridLayout.Flow)
    #  writes the data member QQuickGridLayout::Flow
    #      QQuickGridLayoutPrivate::flow
    self.uglySide.call(
        'ritual_set_23QQuickGridLayoutPrivate4flow', value.value,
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
    'QQuickGridLayoutPrivate::QQuickGridLayoutPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgridlayoutprivate.html
    """
    #  QQuickGridLayoutPrivate::QQuickGridLayoutPrivate()
    self._noteCreation(QQuickGridLayoutPrivate, lambda: Rituals.callFrom(
        'QtQuickLayouts', 'ritual_ZN23QQuickGridLayoutPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickGridLayout]:
    """
    Calls Qt's 'QQuickGridLayout *QQuickGridLayoutPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickgridlayoutprivate.html#q_func

    Returns
    -------

    Optional[QQuickGridLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickGridLayout *QQuickGridLayoutPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QQuickGridLayoutPrivate6q_funcEv',
    )
    return QQuickGridLayout._cuteAt(address)
