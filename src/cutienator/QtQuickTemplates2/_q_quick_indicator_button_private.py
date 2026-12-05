"""
QQuickIndicatorButtonPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickindicatorbutton_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickIndicatorButtonPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickIndicatorButton
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickIndicatorButton = WAIT['QQuickIndicatorButton']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickIndicatorButtonPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickIndicatorButtonPrivate: a plain Python object
  standing in front of one C++ QQuickIndicatorButtonPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickIndicatorButtonPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickIndicatorButtonPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'q_func', 'get',
  'cancelIndicator', 'executeIndicator'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuickIndicatorButtonPrivate
  that Python can read are attributes, 2 in all: 'pressed', 'hovered'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickIndicatorButton *QQuickIndicatorButtonPrivate::q_func()
    const': takes in Python what 'QQuickIndicatorButton
    *QQuickIndicatorButtonPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickIndicatorButtonPrivate is created at the first use, not by
    'QQuickIndicatorButtonPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickIndicatorButtonPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickIndicatorButton)
  @overload(NoneType)
  def get(
      button: Optional[QQuickIndicatorButton],
  ) -> Optional[QQuickIndicatorButtonPrivate]:
    """
    Calls Qt's 'QQuickIndicatorButtonPrivate
    *QQuickIndicatorButtonPrivate::get(QQuickIndicatorButton *button)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickindicatorbuttonprivate.html#get

    Parameters
    ----------

    button : Optional[QQuickIndicatorButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickIndicatorButtonPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickIndicatorButtonPrivate
    #      *QQuickIndicatorButtonPrivate::get(QQuickIndicatorButton *button)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN28QQuickIndicatorButtonPrivate3getEP21QQuickIndicatorButt'
        'on',
        CuteMixin._addressOf(button),
    )
    return QQuickIndicatorButtonPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickIndicatorButtonPrivate'

  #  A C++ QQuickIndicatorButtonPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickIndicatorButtonPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickIndicatorButtonPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  pressed = Field()
  hovered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pressed.GET
  def _getPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIndicatorButtonPrivate::pressed'.
    """
    #  reads the data member bool QQuickIndicatorButtonPrivate::pressed
    return self.uglySide.call(
        'ritual_get_28QQuickIndicatorButtonPrivate7pressed',
    )

  @hovered.GET
  def _getHovered(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickIndicatorButtonPrivate::hovered'.
    """
    #  reads the data member bool QQuickIndicatorButtonPrivate::hovered
    return self.uglySide.call(
        'ritual_get_28QQuickIndicatorButtonPrivate7hovered',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pressed.SET
  def _setPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIndicatorButtonPrivate::pressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressed', value, bool)
    #  writes the data member bool QQuickIndicatorButtonPrivate::pressed
    self.uglySide.call(
        'ritual_set_28QQuickIndicatorButtonPrivate7pressed', value,
    )

  @hovered.SET
  def _setHovered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickIndicatorButtonPrivate::hovered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hovered', value, bool)
    #  writes the data member bool QQuickIndicatorButtonPrivate::hovered
    self.uglySide.call(
        'ritual_set_28QQuickIndicatorButtonPrivate7hovered', value,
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
    'QQuickIndicatorButtonPrivate::QQuickIndicatorButtonPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickindicatorbuttonprivate.html
    """
    #  QQuickIndicatorButtonPrivate::QQuickIndicatorButtonPrivate()
    self._noteCreation(
        QQuickIndicatorButtonPrivate, lambda: Rituals.callFrom(
            'QtQuickTemplates2',
            'ritual_ZN28QQuickIndicatorButtonPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickIndicatorButton]:
    """
    Calls Qt's 'QQuickIndicatorButton
    *QQuickIndicatorButtonPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickindicatorbuttonprivate.html#q_func

    Returns
    -------

    Optional[QQuickIndicatorButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickIndicatorButton *QQuickIndicatorButtonPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QQuickIndicatorButtonPrivate6q_funcEv',
    )
    from . import QQuickIndicatorButton
    return QQuickIndicatorButton._cuteAt(address)

  def cancelIndicator(self) -> None:
    """
    Calls Qt's 'void QQuickIndicatorButtonPrivate::cancelIndicator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickindicatorbuttonprivate.html#cancelIndicator
    """
    #  void QQuickIndicatorButtonPrivate::cancelIndicator()
    self.uglySide.call(
        'ritual_ZN28QQuickIndicatorButtonPrivate15cancelIndicatorEv',
    )

  @overload()
  @overload(bool)
  def executeIndicator(self, complete: bool = False) -> None:
    """
    Calls Qt's 'void QQuickIndicatorButtonPrivate::executeIndicator(bool
    complete)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickindicatorbuttonprivate.html#executeIndicator

    Parameters
    ----------

    complete : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickIndicatorButtonPrivate::executeIndicator(bool complete)
    self.uglySide.call(
        'ritual_ZN28QQuickIndicatorButtonPrivate16executeIndicatorEb',
        complete,
    )
