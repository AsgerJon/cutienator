"""
QFlickGesturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qflickgesture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QFlickGesturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt
from . import QGesturePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QFlickGesture

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFlickGesturePrivate(QGesturePrivate):
  """
  The cute side of Qt's QFlickGesturePrivate: a plain Python object standing
  in front of one C++ QFlickGesturePrivate.

  It is built on the cute 'QGesturePrivate', as Qt's QFlickGesturePrivate is
  built on Qt's QGesturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFlickGesturePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QFlickGesturePrivate that Python can read are attributes, 4 in all:
  'receiver', 'receiverScroller', 'button', 'macIgnoreWheel'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFlickGesture *QFlickGesturePrivate::q_func() const': takes
    in Python what 'QFlickGesture *QFlickGesturePrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QObject>
    QFlickGesturePrivate::receiver': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QFlickGesturePrivate is created at the first use, not by
    'QFlickGesturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFlickGesturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFlickGesturePrivate'

  #  A C++ QFlickGesturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFlickGesturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFlickGesturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  receiver = Field()
  receiverScroller = Field()
  button = Field()
  macIgnoreWheel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @receiver.GET
  def _getReceiver(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QFlickGesturePrivate::receiver'.
    """
    #  reads the data member QPointer<QObject> QFlickGesturePrivate::receiver
    address = self.uglySide.call(
        'ritual_get_20QFlickGesturePrivate8receiver',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @receiverScroller.GET
  def _getReceiverScroller(self) -> Optional[QScroller]:
    """
    Reads Qt's data member 'QScroller *
    QFlickGesturePrivate::receiverScroller'.
    """
    #  reads the data member QScroller *
    #      QFlickGesturePrivate::receiverScroller
    address = self.uglySide.call(
        'ritual_get_20QFlickGesturePrivate16receiverScroller',
    )
    from . import QScroller
    return QScroller._cuteAt(address)

  @button.GET
  def _getButton(self) -> Qt.MouseButton:
    """
    Reads Qt's data member 'Qt::MouseButton QFlickGesturePrivate::button'.
    """
    #  reads the data member Qt::MouseButton QFlickGesturePrivate::button
    return Qt.MouseButton(self.uglySide.call(
        'ritual_get_20QFlickGesturePrivate6button',
    ))

  @macIgnoreWheel.GET
  def _getMacIgnoreWheel(self) -> bool:
    """
    Reads Qt's data member 'bool QFlickGesturePrivate::macIgnoreWheel'.
    """
    #  reads the data member bool QFlickGesturePrivate::macIgnoreWheel
    return self.uglySide.call(
        'ritual_get_20QFlickGesturePrivate14macIgnoreWheel',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @receiverScroller.SET
  def _setReceiverScroller(self, value: QScroller) -> None:
    """
    Writes Qt's data member 'QScroller *
    QFlickGesturePrivate::receiverScroller'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QScroller
    if not isinstance(value, (QScroller, NoneType)):
      raise TypeException('receiverScroller', value, QScroller, NoneType)
    #  writes the data member QScroller *
    #      QFlickGesturePrivate::receiverScroller
    self.uglySide.call(
        'ritual_set_20QFlickGesturePrivate16receiverScroller',
        self._addressOf(value),
    )

  @button.SET
  def _setButton(self, value: Qt.MouseButton) -> None:
    """
    Writes Qt's data member 'Qt::MouseButton QFlickGesturePrivate::button'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButton):
      raise TypeException('button', value, Qt.MouseButton)
    #  writes the data member Qt::MouseButton QFlickGesturePrivate::button
    self.uglySide.call(
        'ritual_set_20QFlickGesturePrivate6button', value.value,
    )

  @macIgnoreWheel.SET
  def _setMacIgnoreWheel(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFlickGesturePrivate::macIgnoreWheel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('macIgnoreWheel', value, bool)
    #  writes the data member bool QFlickGesturePrivate::macIgnoreWheel
    self.uglySide.call(
        'ritual_set_20QFlickGesturePrivate14macIgnoreWheel', value,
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
    'QFlickGesturePrivate::QFlickGesturePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qflickgestureprivate.html#QFlickGesturePrivate
    """
    #  QFlickGesturePrivate::QFlickGesturePrivate()
    self._noteCreation(QFlickGesturePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QFlickGesturePrivateC1Ev',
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

  def q_func(self) -> Optional[QFlickGesture]:
    """
    Calls Qt's 'QFlickGesture *QFlickGesturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qflickgestureprivate.html#q_func

    Returns
    -------

    Optional[QFlickGesture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFlickGesture *QFlickGesturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QFlickGesturePrivate6q_funcEv')
    from . import QFlickGesture
    return QFlickGesture._cuteAt(address)
