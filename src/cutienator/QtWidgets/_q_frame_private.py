"""
QFramePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qframe_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFramePrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QFrame


class QFramePrivate(QWidgetPrivate):
  """
  The cute side of Qt's QFramePrivate: a plain Python object standing in
  front of one C++ QFramePrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QFramePrivate is built on
  Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFramePrivate that has a ritual and that Python can
  call so far, 4 names in all: 'q_func', 'updateFrameWidth',
  'updateStyledFrameWidths', 'init'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QFramePrivate that Python can read
  are attributes, 9 in all: 'frect', 'frameStyle', 'lineWidth',
  'midLineWidth', 'frameWidth', 'leftFrameWidth', 'rightFrameWidth',
  'topFrameWidth', 'bottomFrameWidth'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QFrame *QFramePrivate::q_func() const': takes in Python what
    'QFrame *QFramePrivate::q_func()' takes.
  - Qt's 'QFramePrivate::~QFramePrivate()': the destructor: Python never
    removes a C++ QFramePrivate.

  What to expect
  --------------

  - The C++ QFramePrivate is created at the first use, not by
    'QFramePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFramePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFramePrivate'

  #  A C++ QFramePrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFramePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFramePrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  frect = Field()
  frameStyle = Field()
  lineWidth = Field()
  midLineWidth = Field()
  frameWidth = Field()
  leftFrameWidth = Field()
  rightFrameWidth = Field()
  topFrameWidth = Field()
  bottomFrameWidth = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @frect.GET
  def _getFrect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QFramePrivate::frect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QFramePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QFramePrivate::frect
    address = self.uglySide.call('ritual_get_13QFramePrivate5frect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @frameStyle.GET
  def _getFrameStyle(self) -> int:
    """
    Reads Qt's data member 'int QFramePrivate::frameStyle'.
    """
    #  reads the data member int QFramePrivate::frameStyle
    return self.uglySide.call('ritual_get_13QFramePrivate10frameStyle')

  @lineWidth.GET
  def _getLineWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::lineWidth'.
    """
    #  reads the data member short QFramePrivate::lineWidth
    return self.uglySide.call('ritual_get_13QFramePrivate9lineWidth')

  @midLineWidth.GET
  def _getMidLineWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::midLineWidth'.
    """
    #  reads the data member short QFramePrivate::midLineWidth
    return self.uglySide.call('ritual_get_13QFramePrivate12midLineWidth')

  @frameWidth.GET
  def _getFrameWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::frameWidth'.
    """
    #  reads the data member short QFramePrivate::frameWidth
    return self.uglySide.call('ritual_get_13QFramePrivate10frameWidth')

  @leftFrameWidth.GET
  def _getLeftFrameWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::leftFrameWidth'.
    """
    #  reads the data member short QFramePrivate::leftFrameWidth
    return self.uglySide.call('ritual_get_13QFramePrivate14leftFrameWidth')

  @rightFrameWidth.GET
  def _getRightFrameWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::rightFrameWidth'.
    """
    #  reads the data member short QFramePrivate::rightFrameWidth
    return self.uglySide.call('ritual_get_13QFramePrivate15rightFrameWidth')

  @topFrameWidth.GET
  def _getTopFrameWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::topFrameWidth'.
    """
    #  reads the data member short QFramePrivate::topFrameWidth
    return self.uglySide.call('ritual_get_13QFramePrivate13topFrameWidth')

  @bottomFrameWidth.GET
  def _getBottomFrameWidth(self) -> int:
    """
    Reads Qt's data member 'short QFramePrivate::bottomFrameWidth'.
    """
    #  reads the data member short QFramePrivate::bottomFrameWidth
    return self.uglySide.call('ritual_get_13QFramePrivate16bottomFrameWidth')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @frect.SET
  def _setFrect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QFramePrivate::frect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('frect', value, QRect)
    #  writes the data member QRect QFramePrivate::frect
    self.uglySide.call(
        'ritual_set_13QFramePrivate5frect', self._valueOf(value),
    )

  @frameStyle.SET
  def _setFrameStyle(self, value: int) -> None:
    """
    Writes Qt's data member 'int QFramePrivate::frameStyle'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameStyle', value, int)
    #  writes the data member int QFramePrivate::frameStyle
    self.uglySide.call('ritual_set_13QFramePrivate10frameStyle', value)

  @lineWidth.SET
  def _setLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::lineWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineWidth', value, int)
    #  writes the data member short QFramePrivate::lineWidth
    self.uglySide.call('ritual_set_13QFramePrivate9lineWidth', value)

  @midLineWidth.SET
  def _setMidLineWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::midLineWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('midLineWidth', value, int)
    #  writes the data member short QFramePrivate::midLineWidth
    self.uglySide.call('ritual_set_13QFramePrivate12midLineWidth', value)

  @frameWidth.SET
  def _setFrameWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::frameWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameWidth', value, int)
    #  writes the data member short QFramePrivate::frameWidth
    self.uglySide.call('ritual_set_13QFramePrivate10frameWidth', value)

  @leftFrameWidth.SET
  def _setLeftFrameWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::leftFrameWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('leftFrameWidth', value, int)
    #  writes the data member short QFramePrivate::leftFrameWidth
    self.uglySide.call('ritual_set_13QFramePrivate14leftFrameWidth', value)

  @rightFrameWidth.SET
  def _setRightFrameWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::rightFrameWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rightFrameWidth', value, int)
    #  writes the data member short QFramePrivate::rightFrameWidth
    self.uglySide.call('ritual_set_13QFramePrivate15rightFrameWidth', value)

  @topFrameWidth.SET
  def _setTopFrameWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::topFrameWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('topFrameWidth', value, int)
    #  writes the data member short QFramePrivate::topFrameWidth
    self.uglySide.call('ritual_set_13QFramePrivate13topFrameWidth', value)

  @bottomFrameWidth.SET
  def _setBottomFrameWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'short QFramePrivate::bottomFrameWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bottomFrameWidth', value, int)
    #  writes the data member short QFramePrivate::bottomFrameWidth
    self.uglySide.call('ritual_set_13QFramePrivate16bottomFrameWidth', value)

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
    Notes what was given, for Qt's 'QFramePrivate::QFramePrivate()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qframeprivate.html#QFramePrivate
    """
    #  QFramePrivate::QFramePrivate()
    self._noteCreation(QFramePrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN13QFramePrivateC1Ev',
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

  def q_func(self) -> Optional[QFrame]:
    """
    Calls Qt's 'QFrame *QFramePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qframeprivate.html#q_func

    Returns
    -------

    Optional[QFrame]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QFrame *QFramePrivate::q_func()
    address = self.uglySide.call('ritual_ZN13QFramePrivate6q_funcEv')
    from . import QFrame
    return QFrame._cuteAt(address)

  def updateFrameWidth(self) -> None:
    """
    Calls Qt's 'void QFramePrivate::updateFrameWidth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qframeprivate.html#updateFrameWidth
    """
    #  void QFramePrivate::updateFrameWidth()
    self.uglySide.call('ritual_ZN13QFramePrivate16updateFrameWidthEv')

  def updateStyledFrameWidths(self) -> None:
    """
    Calls Qt's 'void QFramePrivate::updateStyledFrameWidths()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qframeprivate.html#updateStyledFrameWidths
    """
    #  void QFramePrivate::updateStyledFrameWidths()
    self.uglySide.call('ritual_ZN13QFramePrivate23updateStyledFrameWidthsEv')

  def init(self) -> None:
    """
    Calls Qt's 'void QFramePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qframeprivate.html#init
    """
    #  void QFramePrivate::init()
    self.uglySide.call('ritual_ZN13QFramePrivate4initEv')
