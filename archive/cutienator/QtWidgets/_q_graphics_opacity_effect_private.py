"""
QGraphicsOpacityEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsOpacityEffectPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QGraphicsEffectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGraphicsOpacityEffect


class QGraphicsOpacityEffectPrivate(QGraphicsEffectPrivate):
  """
  The cute side of Qt's QGraphicsOpacityEffectPrivate: a plain Python object
  standing in front of one C++ QGraphicsOpacityEffectPrivate.

  It is built on the cute 'QGraphicsEffectPrivate', as Qt's
  QGraphicsOpacityEffectPrivate is built on Qt's QGraphicsEffectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsOpacityEffectPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsOpacityEffectPrivate that Python can read are attributes, 5 in
  all: 'opacity', 'opacityMask', 'isFullyTransparent', 'isFullyOpaque',
  'hasOpacityMask'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsOpacityEffect
    *QGraphicsOpacityEffectPrivate::q_func() const': takes in Python what
    'QGraphicsOpacityEffect *QGraphicsOpacityEffectPrivate::q_func()' takes.
  - Qt's 'QGraphicsOpacityEffectPrivate::~QGraphicsOpacityEffectPrivate()':
    the destructor: Python never removes a C++ QGraphicsOpacityEffectPrivate.

  What to expect
  --------------

  - The C++ QGraphicsOpacityEffectPrivate is created at the first use, not by
    'QGraphicsOpacityEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsOpacityEffectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsOpacityEffectPrivate'

  #  A C++ QGraphicsOpacityEffectPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsOpacityEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsOpacityEffectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  opacity = Field()
  opacityMask = Field()
  isFullyTransparent = Field()
  isFullyOpaque = Field()
  hasOpacityMask = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsOpacityEffectPrivate::opacity'.
    """
    #  reads the data member qreal QGraphicsOpacityEffectPrivate::opacity
    return self.uglySide.call(
        'ritual_get_29QGraphicsOpacityEffectPrivate7opacity',
    )

  @opacityMask.GET
  def _getOpacityMask(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush
    QGraphicsOpacityEffectPrivate::opacityMask' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsOpacityEffectPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QBrush
    #      QGraphicsOpacityEffectPrivate::opacityMask
    address = self.uglySide.call(
        'ritual_get_29QGraphicsOpacityEffectPrivate11opacityMask',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @isFullyTransparent.GET
  def _getIsFullyTransparent(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsOpacityEffectPrivate::isFullyTransparent'.
    """
    #  reads the data member uint
    #      QGraphicsOpacityEffectPrivate::isFullyTransparent
    return self.uglySide.call(
        'ritual_get_29QGraphicsOpacityEffectPrivate18isFullyTransparent',
    )

  @isFullyOpaque.GET
  def _getIsFullyOpaque(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsOpacityEffectPrivate::isFullyOpaque'.
    """
    #  reads the data member uint
    #      QGraphicsOpacityEffectPrivate::isFullyOpaque
    return self.uglySide.call(
        'ritual_get_29QGraphicsOpacityEffectPrivate13isFullyOpaque',
    )

  @hasOpacityMask.GET
  def _getHasOpacityMask(self) -> int:
    """
    Reads Qt's data member 'uint
    QGraphicsOpacityEffectPrivate::hasOpacityMask'.
    """
    #  reads the data member uint
    #      QGraphicsOpacityEffectPrivate::hasOpacityMask
    return self.uglySide.call(
        'ritual_get_29QGraphicsOpacityEffectPrivate14hasOpacityMask',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsOpacityEffectPrivate::opacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QGraphicsOpacityEffectPrivate::opacity
    self.uglySide.call(
        'ritual_set_29QGraphicsOpacityEffectPrivate7opacity', value,
    )

  @opacityMask.SET
  def _setOpacityMask(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush
    QGraphicsOpacityEffectPrivate::opacityMask'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('opacityMask', value, QBrush)
    #  writes the data member QBrush
    #      QGraphicsOpacityEffectPrivate::opacityMask
    self.uglySide.call(
        'ritual_set_29QGraphicsOpacityEffectPrivate11opacityMask',
        self._valueOf(value),
    )

  @isFullyTransparent.SET
  def _setIsFullyTransparent(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsOpacityEffectPrivate::isFullyTransparent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isFullyTransparent', value, int)
    #  writes the data member uint
    #      QGraphicsOpacityEffectPrivate::isFullyTransparent
    self.uglySide.call(
        'ritual_set_29QGraphicsOpacityEffectPrivate18isFullyTransparent',
        value,
    )

  @isFullyOpaque.SET
  def _setIsFullyOpaque(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsOpacityEffectPrivate::isFullyOpaque'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isFullyOpaque', value, int)
    #  writes the data member uint
    #      QGraphicsOpacityEffectPrivate::isFullyOpaque
    self.uglySide.call(
        'ritual_set_29QGraphicsOpacityEffectPrivate13isFullyOpaque', value,
    )

  @hasOpacityMask.SET
  def _setHasOpacityMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QGraphicsOpacityEffectPrivate::hasOpacityMask'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasOpacityMask', value, int)
    #  writes the data member uint
    #      QGraphicsOpacityEffectPrivate::hasOpacityMask
    self.uglySide.call(
        'ritual_set_29QGraphicsOpacityEffectPrivate14hasOpacityMask', value,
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
    'QGraphicsOpacityEffectPrivate::QGraphicsOpacityEffectPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsopacityeffectprivate.html
    """
    #  QGraphicsOpacityEffectPrivate::QGraphicsOpacityEffectPrivate()
    self._noteCreation(
        QGraphicsOpacityEffectPrivate, lambda: Rituals.callFrom(
            'QtWidgets', 'ritual_ZN29QGraphicsOpacityEffectPrivateC1Ev',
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

  def q_func(self) -> Optional[QGraphicsOpacityEffect]:
    """
    Calls Qt's 'QGraphicsOpacityEffect
    *QGraphicsOpacityEffectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsopacityeffectprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsOpacityEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsOpacityEffect *QGraphicsOpacityEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN29QGraphicsOpacityEffectPrivate6q_funcEv',
    )
    from . import QGraphicsOpacityEffect
    return QGraphicsOpacityEffect._cuteAt(address)
