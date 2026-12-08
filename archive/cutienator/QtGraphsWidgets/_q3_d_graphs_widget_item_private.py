"""
Q3DGraphsWidgetItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphsWidgets/6.12.0/QtGraphsWidgets/private/q3dgraphswidgetitem_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Q3DGraphsWidgetItemPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick import QQuickWheelEvent
  from . import Q3DGraphsWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWheelEvent = WAIT['QQuickWheelEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Q3DGraphsWidgetItemPrivate(QObjectPrivate):
  """
  The cute side of Qt's Q3DGraphsWidgetItemPrivate: a plain Python object
  standing in front of one C++ Q3DGraphsWidgetItemPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Q3DGraphsWidgetItemPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Q3DGraphsWidgetItemPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'createGraph', 'onWheel',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Q3DGraphsWidgetItemPrivate that Python can read are
  attributes, 2 in all: 'm_widget', 'm_graphType'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Q3DGraphsWidgetItem *Q3DGraphsWidgetItemPrivate::q_func()
    const': takes in Python what 'Q3DGraphsWidgetItem
    *Q3DGraphsWidgetItemPrivate::q_func()' takes.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ Q3DGraphsWidgetItemPrivate is created at the first use, not by
    'Q3DGraphsWidgetItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Q3DGraphsWidgetItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DGraphsWidgetItemPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DGraphsWidgetItemPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_widget = Field()
  m_graphType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.GET
  def _getM_widget(self) -> Optional[QQuickWidget]:
    """
    Reads Qt's data member 'QQuickWidget *
    Q3DGraphsWidgetItemPrivate::m_widget'.
    """
    #  reads the data member QQuickWidget *
    #      Q3DGraphsWidgetItemPrivate::m_widget
    address = self.uglySide.call(
        'ritual_get_26Q3DGraphsWidgetItemPrivate8m_widget',
    )
    from ..QtQuickWidgets import QQuickWidget
    return QQuickWidget._cuteAt(address)

  @m_graphType.GET
  def _getM_graphType(self) -> str:
    """
    Reads Qt's data member 'QString Q3DGraphsWidgetItemPrivate::m_graphType'.
    """
    #  reads the data member QString Q3DGraphsWidgetItemPrivate::m_graphType
    return self.uglySide.call(
        'ritual_get_26Q3DGraphsWidgetItemPrivate11m_graphType',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_widget.SET
  def _setM_widget(self, value: QQuickWidget) -> None:
    """
    Writes Qt's data member 'QQuickWidget *
    Q3DGraphsWidgetItemPrivate::m_widget'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuickWidgets import QQuickWidget
    if not isinstance(value, (QQuickWidget, NoneType)):
      raise TypeException('m_widget', value, QQuickWidget, NoneType)
    #  writes the data member QQuickWidget *
    #      Q3DGraphsWidgetItemPrivate::m_widget
    self.uglySide.call(
        'ritual_set_26Q3DGraphsWidgetItemPrivate8m_widget',
        self._addressOf(value),
    )

  @m_graphType.SET
  def _setM_graphType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Q3DGraphsWidgetItemPrivate::m_graphType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_graphType', value, str)
    #  writes the data member QString Q3DGraphsWidgetItemPrivate::m_graphType
    self.uglySide.call(
        'ritual_set_26Q3DGraphsWidgetItemPrivate11m_graphType', value,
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
    'Q3DGraphsWidgetItemPrivate::Q3DGraphsWidgetItemPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dgraphswidgetitemprivate.html
    """
    #  Q3DGraphsWidgetItemPrivate::Q3DGraphsWidgetItemPrivate()
    self._noteCreation(Q3DGraphsWidgetItemPrivate, lambda: Rituals.callFrom(
        'QtGraphsWidgets', 'ritual_ZN26Q3DGraphsWidgetItemPrivateC1Ev',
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

  def createGraph(self) -> None:
    """
    Calls Qt's 'void Q3DGraphsWidgetItemPrivate::createGraph()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dgraphswidgetitemprivate.html#createGraph
    """
    #  void Q3DGraphsWidgetItemPrivate::createGraph()
    self.uglySide.call(
        'ritual_ZN26Q3DGraphsWidgetItemPrivate11createGraphEv',
    )

  @overload(QQuickWheelEvent)
  @overload(NoneType)
  def onWheel(self, event: Optional[QQuickWheelEvent]) -> None:
    """
    Calls Qt's 'void Q3DGraphsWidgetItemPrivate::onWheel(QQuickWheelEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dgraphswidgetitemprivate.html#onWheel

    Parameters
    ----------

    event : Optional[QQuickWheelEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Q3DGraphsWidgetItemPrivate::onWheel(QQuickWheelEvent *event)
    self.uglySide.call(
        'ritual_ZN26Q3DGraphsWidgetItemPrivate7onWheelEP16QQuickWheelEvent',
        self._addressOf(event),
    )

  def q_func(self) -> Optional[Q3DGraphsWidgetItem]:
    """
    Calls Qt's 'Q3DGraphsWidgetItem *Q3DGraphsWidgetItemPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dgraphswidgetitemprivate.html#q_func

    Returns
    -------

    Optional[Q3DGraphsWidgetItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Q3DGraphsWidgetItem *Q3DGraphsWidgetItemPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26Q3DGraphsWidgetItemPrivate6q_funcEv',
    )
    from . import Q3DGraphsWidgetItem
    return Q3DGraphsWidgetItem._cuteAt(address)
