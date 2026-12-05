"""
QSplitterHandlePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qsplitter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSplitterHandlePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
  from . import QSplitterHandle
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSplitterHandlePrivate(QWidgetPrivate):
  """
  The cute side of Qt's QSplitterHandlePrivate: a plain Python object
  standing in front of one C++ QSplitterHandlePrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QSplitterHandlePrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSplitterHandlePrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'pick'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSplitterHandlePrivate that Python can read are attributes, 6 in all: 's',
  'orient', 'mouseOffset', 'opaq', 'hover', 'pressed'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSplitterHandle *QSplitterHandlePrivate::q_func() const':
    takes in Python what 'QSplitterHandle *QSplitterHandlePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QSplitterHandlePrivate is created at the first use, not by
    'QSplitterHandlePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSplitterHandlePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSplitterHandlePrivate'

  #  A C++ QSplitterHandlePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSplitterHandlePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSplitterHandlePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  s = Field()
  orient = Field()
  mouseOffset = Field()
  opaq = Field()
  hover = Field()
  pressed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @s.GET
  def _getS(self) -> Optional[QSplitter]:
    """
    Reads Qt's data member 'QSplitter * QSplitterHandlePrivate::s'.
    """
    #  reads the data member QSplitter * QSplitterHandlePrivate::s
    address = self.uglySide.call('ritual_get_22QSplitterHandlePrivate1s')
    from . import QSplitter
    return QSplitter._cuteAt(address)

  @orient.GET
  def _getOrient(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QSplitterHandlePrivate::orient'.
    """
    #  reads the data member Qt::Orientation QSplitterHandlePrivate::orient
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_22QSplitterHandlePrivate6orient',
    ))

  @mouseOffset.GET
  def _getMouseOffset(self) -> int:
    """
    Reads Qt's data member 'int QSplitterHandlePrivate::mouseOffset'.
    """
    #  reads the data member int QSplitterHandlePrivate::mouseOffset
    return self.uglySide.call(
        'ritual_get_22QSplitterHandlePrivate11mouseOffset',
    )

  @opaq.GET
  def _getOpaq(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterHandlePrivate::opaq'.
    """
    #  reads the data member bool QSplitterHandlePrivate::opaq
    return self.uglySide.call('ritual_get_22QSplitterHandlePrivate4opaq')

  @hover.GET
  def _getHover(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterHandlePrivate::hover'.
    """
    #  reads the data member bool QSplitterHandlePrivate::hover
    return self.uglySide.call('ritual_get_22QSplitterHandlePrivate5hover')

  @pressed.GET
  def _getPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QSplitterHandlePrivate::pressed'.
    """
    #  reads the data member bool QSplitterHandlePrivate::pressed
    return self.uglySide.call('ritual_get_22QSplitterHandlePrivate7pressed')

  @overload(QPoint)
  def pick(self, pos: QPoint) -> int:
    """
    Calls Qt's 'int QSplitterHandlePrivate::pick(const QPoint &pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterhandleprivate.html#pick

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  int QSplitterHandlePrivate::pick(const QPoint &pos) const
    return self.uglySide.call(
        'ritual_ZNK22QSplitterHandlePrivate4pickERK6QPoint',
        self._valueOf(pos),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @s.SET
  def _setS(self, value: QSplitter) -> None:
    """
    Writes Qt's data member 'QSplitter * QSplitterHandlePrivate::s'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSplitter
    if not isinstance(value, (QSplitter, NoneType)):
      raise TypeException('s', value, QSplitter, NoneType)
    #  writes the data member QSplitter * QSplitterHandlePrivate::s
    self.uglySide.call(
        'ritual_set_22QSplitterHandlePrivate1s', self._addressOf(value),
    )

  @orient.SET
  def _setOrient(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation QSplitterHandlePrivate::orient'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orient', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QSplitterHandlePrivate::orient
    self.uglySide.call(
        'ritual_set_22QSplitterHandlePrivate6orient', value.value,
    )

  @mouseOffset.SET
  def _setMouseOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSplitterHandlePrivate::mouseOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mouseOffset', value, int)
    #  writes the data member int QSplitterHandlePrivate::mouseOffset
    self.uglySide.call(
        'ritual_set_22QSplitterHandlePrivate11mouseOffset', value,
    )

  @opaq.SET
  def _setOpaq(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterHandlePrivate::opaq'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('opaq', value, bool)
    #  writes the data member bool QSplitterHandlePrivate::opaq
    self.uglySide.call('ritual_set_22QSplitterHandlePrivate4opaq', value)

  @hover.SET
  def _setHover(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterHandlePrivate::hover'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hover', value, bool)
    #  writes the data member bool QSplitterHandlePrivate::hover
    self.uglySide.call('ritual_set_22QSplitterHandlePrivate5hover', value)

  @pressed.SET
  def _setPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSplitterHandlePrivate::pressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressed', value, bool)
    #  writes the data member bool QSplitterHandlePrivate::pressed
    self.uglySide.call('ritual_set_22QSplitterHandlePrivate7pressed', value)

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
    'QSplitterHandlePrivate::QSplitterHandlePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsplitterhandleprivate.html#QSplitterHandlePrivate
    """
    #  QSplitterHandlePrivate::QSplitterHandlePrivate()
    self._noteCreation(QSplitterHandlePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QSplitterHandlePrivateC1Ev',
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

  def q_func(self) -> Optional[QSplitterHandle]:
    """
    Calls Qt's 'QSplitterHandle *QSplitterHandlePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsplitterhandleprivate.html#q_func

    Returns
    -------

    Optional[QSplitterHandle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSplitterHandle *QSplitterHandlePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QSplitterHandlePrivate6q_funcEv',
    )
    from . import QSplitterHandle
    return QSplitterHandle._cuteAt(address)
