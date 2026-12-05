"""
Qt3DRender::QViewportPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qviewport_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QViewportPrivate to be private: it declares the class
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QViewportPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QViewportPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QViewportPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QViewportPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QViewportPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QViewportPrivate that Python can read are attributes, 3 in all:
  'm_normalizedRect', 'm_clearColor', 'm_gamma'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QViewport *Qt3DRender::QViewportPrivate::q_func() const':
    takes in Python what 'QViewport *Qt3DRender::QViewportPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QViewportPrivate is created at the first use, not by
    'Qt3DRender::QViewportPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QViewportPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QViewportPrivate'

  #  A C++ Qt3DRender::QViewportPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QViewportPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QViewportPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_normalizedRect = Field()
  m_clearColor = Field()
  m_gamma = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_normalizedRect.GET
  def _getM_normalizedRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    Qt3DRender::QViewportPrivate::m_normalizedRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QViewportPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF
    #      Qt3DRender::QViewportPrivate::m_normalizedRect
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QViewportPrivate16m_normalizedRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_clearColor.GET
  def _getM_clearColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    Qt3DRender::QViewportPrivate::m_clearColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QViewportPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor
    #      Qt3DRender::QViewportPrivate::m_clearColor
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QViewportPrivate12m_clearColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_gamma.GET
  def _getM_gamma(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QViewportPrivate::m_gamma'.
    """
    #  reads the data member float Qt3DRender::QViewportPrivate::m_gamma
    return self.uglySide.call(
        'ritual_get_10Qt3DRender16QViewportPrivate7m_gamma',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_normalizedRect.SET
  def _setM_normalizedRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    Qt3DRender::QViewportPrivate::m_normalizedRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_normalizedRect', value, QRectF)
    #  writes the data member QRectF
    #      Qt3DRender::QViewportPrivate::m_normalizedRect
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QViewportPrivate16m_normalizedRect',
        self._valueOf(value),
    )

  @m_clearColor.SET
  def _setM_clearColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    Qt3DRender::QViewportPrivate::m_clearColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_clearColor', value, QColor)
    #  writes the data member QColor
    #      Qt3DRender::QViewportPrivate::m_clearColor
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QViewportPrivate12m_clearColor',
        self._valueOf(value),
    )

  @m_gamma.SET
  def _setM_gamma(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QViewportPrivate::m_gamma'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_gamma', value, int, float)
    #  writes the data member float Qt3DRender::QViewportPrivate::m_gamma
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QViewportPrivate7m_gamma', value,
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
    'Qt3DRender::QViewportPrivate::QViewportPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qviewportprivate.html#QViewportPrivate
    """
    #  Qt3DRender::QViewportPrivate::QViewportPrivate()
    self._noteCreation(QViewportPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender16QViewportPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QViewport]:
    """
    Calls Qt's 'QViewport *Qt3DRender::QViewportPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qviewportprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QViewport]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QViewport *Qt3DRender::QViewportPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender16QViewportPrivate6q_funcEv',
    )
    return Qt3DRender.QViewport._cuteAt(address)
