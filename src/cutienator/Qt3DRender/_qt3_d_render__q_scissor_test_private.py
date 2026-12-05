"""
Qt3DRender::QScissorTestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qscissortest_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QScissorTestPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class QScissorTestPrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QScissorTestPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QScissorTestPrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QScissorTestPrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QScissorTestPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QScissorTestPrivate that Python can read are attributes, 4 in
  all: 'm_left', 'm_bottom', 'm_width', 'm_height'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QScissorTest *Qt3DRender::QScissorTestPrivate::q_func()
    const': takes in Python what 'QScissorTest
    *Qt3DRender::QScissorTestPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QScissorTestPrivate is created at the first use, not
    by 'Qt3DRender::QScissorTestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QScissorTestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QScissorTestPrivate'

  #  A C++ Qt3DRender::QScissorTestPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QScissorTestPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QScissorTestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_left = Field()
  m_bottom = Field()
  m_width = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_left.GET
  def _getM_left(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_left'.
    """
    #  reads the data member int Qt3DRender::QScissorTestPrivate::m_left
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QScissorTestPrivate6m_left',
    )

  @m_bottom.GET
  def _getM_bottom(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_bottom'.
    """
    #  reads the data member int Qt3DRender::QScissorTestPrivate::m_bottom
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QScissorTestPrivate8m_bottom',
    )

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_width'.
    """
    #  reads the data member int Qt3DRender::QScissorTestPrivate::m_width
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QScissorTestPrivate7m_width',
    )

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_height'.
    """
    #  reads the data member int Qt3DRender::QScissorTestPrivate::m_height
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QScissorTestPrivate8m_height',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_left.SET
  def _setM_left(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_left'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_left', value, int)
    #  writes the data member int Qt3DRender::QScissorTestPrivate::m_left
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QScissorTestPrivate6m_left', value,
    )

  @m_bottom.SET
  def _setM_bottom(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_bottom'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bottom', value, int)
    #  writes the data member int Qt3DRender::QScissorTestPrivate::m_bottom
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QScissorTestPrivate8m_bottom', value,
    )

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int Qt3DRender::QScissorTestPrivate::m_width
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QScissorTestPrivate7m_width', value,
    )

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QScissorTestPrivate::m_height'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int Qt3DRender::QScissorTestPrivate::m_height
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QScissorTestPrivate8m_height', value,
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
    'Qt3DRender::QScissorTestPrivate::QScissorTestPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qscissortestprivate.html
    """
    #  Qt3DRender::QScissorTestPrivate::QScissorTestPrivate()
    self._noteCreation(QScissorTestPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QScissorTestPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QScissorTest]:
    """
    Calls Qt's 'QScissorTest *Qt3DRender::QScissorTestPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qscissortestprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QScissorTest]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScissorTest *Qt3DRender::QScissorTestPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender19QScissorTestPrivate6q_funcEv',
    )
    return Qt3DRender.QScissorTest._cuteAt(address)
