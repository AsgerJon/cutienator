"""
QScrollAreaPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qscrollarea_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QScrollAreaPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt
from . import QAbstractScrollAreaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QScrollArea


class QScrollAreaPrivate(QAbstractScrollAreaPrivate):
  """
  The cute side of Qt's QScrollAreaPrivate: a plain Python object standing in
  front of one C++ QScrollAreaPrivate.

  It is built on the cute 'QAbstractScrollAreaPrivate', as Qt's
  QScrollAreaPrivate is built on Qt's QAbstractScrollAreaPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QScrollAreaPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'updateScrollBars',
  'updateWidgetPosition'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QScrollAreaPrivate that Python can
  read are attributes, 4 in all: 'widget', 'widgetSize', 'resizable',
  'alignment'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QScrollArea *QScrollAreaPrivate::q_func() const': takes in
    Python what 'QScrollArea *QScrollAreaPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QWidget>
    QScrollAreaPrivate::widget': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QScrollAreaPrivate is created at the first use, not by
    'QScrollAreaPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScrollAreaPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScrollAreaPrivate'

  #  A C++ QScrollAreaPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScrollAreaPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScrollAreaPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  widget = Field()
  widgetSize = Field()
  resizable = Field()
  alignment = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QScrollAreaPrivate::widget'.
    """
    #  reads the data member QPointer<QWidget> QScrollAreaPrivate::widget
    address = self.uglySide.call('ritual_get_18QScrollAreaPrivate6widget')
    from . import QWidget
    return QWidget._cuteAt(address)

  @widgetSize.GET
  def _getWidgetSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QScrollAreaPrivate::widgetSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QScrollAreaPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QScrollAreaPrivate::widgetSize
    address = self.uglySide.call(
        'ritual_get_18QScrollAreaPrivate10widgetSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @resizable.GET
  def _getResizable(self) -> bool:
    """
    Reads Qt's data member 'bool QScrollAreaPrivate::resizable'.
    """
    #  reads the data member bool QScrollAreaPrivate::resizable
    return self.uglySide.call('ritual_get_18QScrollAreaPrivate9resizable')

  @alignment.GET
  def _getAlignment(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QScrollAreaPrivate::alignment'.
    """
    #  reads the data member Qt::Alignment QScrollAreaPrivate::alignment
    return Qt.Alignment(self.uglySide.call(
        'ritual_get_18QScrollAreaPrivate9alignment',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @widgetSize.SET
  def _setWidgetSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QScrollAreaPrivate::widgetSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('widgetSize', value, QSize)
    #  writes the data member QSize QScrollAreaPrivate::widgetSize
    self.uglySide.call(
        'ritual_set_18QScrollAreaPrivate10widgetSize', self._valueOf(value),
    )

  @resizable.SET
  def _setResizable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QScrollAreaPrivate::resizable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizable', value, bool)
    #  writes the data member bool QScrollAreaPrivate::resizable
    self.uglySide.call('ritual_set_18QScrollAreaPrivate9resizable', value)

  @alignment.SET
  def _setAlignment(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QScrollAreaPrivate::alignment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('alignment', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QScrollAreaPrivate::alignment
    self.uglySide.call(
        'ritual_set_18QScrollAreaPrivate9alignment', value.value,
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
    'QScrollAreaPrivate::QScrollAreaPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollareaprivate.html#QScrollAreaPrivate
    """
    #  QScrollAreaPrivate::QScrollAreaPrivate()
    self._noteCreation(QScrollAreaPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QScrollAreaPrivateC1Ev',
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

  def q_func(self) -> Optional[QScrollArea]:
    """
    Calls Qt's 'QScrollArea *QScrollAreaPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscrollareaprivate.html#q_func

    Returns
    -------

    Optional[QScrollArea]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScrollArea *QScrollAreaPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QScrollAreaPrivate6q_funcEv')
    from . import QScrollArea
    return QScrollArea._cuteAt(address)

  def updateScrollBars(self) -> None:
    """
    Calls Qt's 'void QScrollAreaPrivate::updateScrollBars()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollareaprivate.html#updateScrollBars
    """
    #  void QScrollAreaPrivate::updateScrollBars()
    self.uglySide.call('ritual_ZN18QScrollAreaPrivate16updateScrollBarsEv')

  def updateWidgetPosition(self) -> None:
    """
    Calls Qt's 'void QScrollAreaPrivate::updateWidgetPosition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscrollareaprivate.html#updateWidgetPosition
    """
    #  void QScrollAreaPrivate::updateWidgetPosition()
    self.uglySide.call(
        'ritual_ZN18QScrollAreaPrivate20updateWidgetPositionEv',
    )
