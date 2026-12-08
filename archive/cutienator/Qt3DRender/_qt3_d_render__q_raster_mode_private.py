"""
Qt3DRender::QRasterModePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrastermode_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QRasterModePrivate to be private: it declares the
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


class QRasterModePrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QRasterModePrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QRasterModePrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QRasterModePrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRasterModePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRasterModePrivate that Python can read are attributes, 2 in
  all: 'm_rasterMode', 'm_faceMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRasterMode *Qt3DRender::QRasterModePrivate::q_func() const':
    takes in Python what 'QRasterMode
    *Qt3DRender::QRasterModePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRasterModePrivate is created at the first use, not
    by 'Qt3DRender::QRasterModePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRasterModePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRasterModePrivate'

  #  A C++ Qt3DRender::QRasterModePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRasterModePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRasterModePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rasterMode = Field()
  m_faceMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rasterMode.GET
  def _getM_rasterMode(self) -> Qt3DRender.QRasterMode.RasterMode:
    """
    Reads Qt's data member 'Qt3DRender::QRasterMode::RasterMode
    Qt3DRender::QRasterModePrivate::m_rasterMode'.
    """
    #  reads the data member QRasterMode::RasterMode
    #      Qt3DRender::QRasterModePrivate::m_rasterMode
    return Qt3DRender.QRasterMode.RasterMode(self.uglySide.call(
        'ritual_get_10Qt3DRender18QRasterModePrivate12m_rasterMode',
    ))

  @m_faceMode.GET
  def _getM_faceMode(self) -> Qt3DRender.QRasterMode.FaceMode:
    """
    Reads Qt's data member 'Qt3DRender::QRasterMode::FaceMode
    Qt3DRender::QRasterModePrivate::m_faceMode'.
    """
    #  reads the data member QRasterMode::FaceMode
    #      Qt3DRender::QRasterModePrivate::m_faceMode
    return Qt3DRender.QRasterMode.FaceMode(self.uglySide.call(
        'ritual_get_10Qt3DRender18QRasterModePrivate10m_faceMode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rasterMode.SET
  def _setM_rasterMode(
      self,
      value: Qt3DRender.QRasterMode.RasterMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRasterMode::RasterMode
    Qt3DRender::QRasterModePrivate::m_rasterMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRasterMode.RasterMode):
      raise TypeException(
          'm_rasterMode', value, Qt3DRender.QRasterMode.RasterMode)
    #  writes the data member QRasterMode::RasterMode
    #      Qt3DRender::QRasterModePrivate::m_rasterMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QRasterModePrivate12m_rasterMode',
        value.value,
    )

  @m_faceMode.SET
  def _setM_faceMode(self, value: Qt3DRender.QRasterMode.FaceMode) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRasterMode::FaceMode
    Qt3DRender::QRasterModePrivate::m_faceMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QRasterMode.FaceMode):
      raise TypeException(
          'm_faceMode', value, Qt3DRender.QRasterMode.FaceMode)
    #  writes the data member QRasterMode::FaceMode
    #      Qt3DRender::QRasterModePrivate::m_faceMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QRasterModePrivate10m_faceMode',
        value.value,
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
    'Qt3DRender::QRasterModePrivate::QRasterModePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrastermodeprivate.html
    """
    #  Qt3DRender::QRasterModePrivate::QRasterModePrivate()
    self._noteCreation(QRasterModePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QRasterModePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QRasterMode]:
    """
    Calls Qt's 'QRasterMode *Qt3DRender::QRasterModePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrastermodeprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRasterMode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRasterMode *Qt3DRender::QRasterModePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender18QRasterModePrivate6q_funcEv',
    )
    return Qt3DRender.QRasterMode._cuteAt(address)
