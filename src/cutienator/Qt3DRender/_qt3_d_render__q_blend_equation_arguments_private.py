"""
Qt3DRender::QBlendEquationArgumentsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qblendequationarguments_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::QBlendEquationArgumentsPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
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


class QBlendEquationArgumentsPrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QBlendEquationArgumentsPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QBlendEquationArgumentsPrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QBlendEquationArgumentsPrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QBlendEquationArgumentsPrivate that has
  a ritual and that Python can call so far, 1 name in all: 'q_func'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QBlendEquationArgumentsPrivate that Python can read are
  attributes, 5 in all: 'm_sourceRgb', 'm_sourceAlpha', 'm_destinationRgb',
  'm_destinationAlpha', 'm_bufferIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QBlendEquationArguments
    *Qt3DRender::QBlendEquationArgumentsPrivate::q_func() const': takes in
    Python what 'QBlendEquationArguments
    *Qt3DRender::QBlendEquationArgumentsPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QBlendEquationArgumentsPrivate is created at the
    first use, not by 'Qt3DRender::QBlendEquationArgumentsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QBlendEquationArgumentsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QBlendEquationArgumentsPrivate'

  #  What C++ makes a Qt3DRender::QBlendEquationArgumentsPrivate of, unasked,
  #  where a Qt3DRender::QBlendEquationArgumentsPrivate is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a Qt3DRender::QBlendEquationArgumentsPrivate is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.Render.StateMask',)

  #  A C++ Qt3DRender::QBlendEquationArgumentsPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QBlendEquationArgumentsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QBlendEquationArgumentsPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_sourceRgb = Field()
  m_sourceAlpha = Field()
  m_destinationRgb = Field()
  m_destinationAlpha = Field()
  m_bufferIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceRgb.GET
  def _getM_sourceRgb(self) -> Qt3DRender.QBlendEquationArguments.Blending:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceRgb'.
    """
    #  reads the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceRgb
    return Qt3DRender.QBlendEquationArguments.Blending(self.uglySide.call(
        'ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate11m_sourceR'
        'gb',
    ))

  @m_sourceAlpha.GET
  def _getM_sourceAlpha(self) -> Qt3DRender.QBlendEquationArguments.Blending:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceAlpha'.
    """
    #  reads the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceAlpha
    return Qt3DRender.QBlendEquationArguments.Blending(self.uglySide.call(
        'ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate13m_sourceA'
        'lpha',
    ))

  @m_destinationRgb.GET
  def _getM_destinationRgb(
      self,
  ) -> Qt3DRender.QBlendEquationArguments.Blending:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationRgb'.
    """
    #  reads the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationRgb
    return Qt3DRender.QBlendEquationArguments.Blending(self.uglySide.call(
        'ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate16m_destina'
        'tionRgb',
    ))

  @m_destinationAlpha.GET
  def _getM_destinationAlpha(
      self,
  ) -> Qt3DRender.QBlendEquationArguments.Blending:
    """
    Reads Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationAlpha'.
    """
    #  reads the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationAlpha
    return Qt3DRender.QBlendEquationArguments.Blending(self.uglySide.call(
        'ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate18m_destina'
        'tionAlpha',
    ))

  @m_bufferIndex.GET
  def _getM_bufferIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QBlendEquationArgumentsPrivate::m_bufferIndex'.
    """
    #  reads the data member int
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_bufferIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender30QBlendEquationArgumentsPrivate13m_bufferI'
        'ndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sourceRgb.SET
  def _setM_sourceRgb(
      self,
      value: Qt3DRender.QBlendEquationArguments.Blending,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceRgb'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlendEquationArguments.Blending):
      raise TypeException(
          'm_sourceRgb', value, Qt3DRender.QBlendEquationArguments.Blending)
    #  writes the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceRgb
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate11m_sourceR'
        'gb',
        value.value,
    )

  @m_sourceAlpha.SET
  def _setM_sourceAlpha(
      self,
      value: Qt3DRender.QBlendEquationArguments.Blending,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceAlpha'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlendEquationArguments.Blending):
      raise TypeException(
          'm_sourceAlpha', value, Qt3DRender.QBlendEquationArguments.Blending)
    #  writes the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_sourceAlpha
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate13m_sourceA'
        'lpha',
        value.value,
    )

  @m_destinationRgb.SET
  def _setM_destinationRgb(
      self,
      value: Qt3DRender.QBlendEquationArguments.Blending,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationRgb'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlendEquationArguments.Blending):
      raise TypeException(
          'm_destinationRgb', value, Qt3DRender.QBlendEquationArguments.Blending)
    #  writes the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationRgb
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate16m_destina'
        'tionRgb',
        value.value,
    )

  @m_destinationAlpha.SET
  def _setM_destinationAlpha(
      self,
      value: Qt3DRender.QBlendEquationArguments.Blending,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QBlendEquationArguments::Blending
    Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationAlpha'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QBlendEquationArguments.Blending):
      raise TypeException(
          'm_destinationAlpha', value, Qt3DRender.QBlendEquationArguments.Blending)
    #  writes the data member QBlendEquationArguments::Blending
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_destinationAlpha
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate18m_destina'
        'tionAlpha',
        value.value,
    )

  @m_bufferIndex.SET
  def _setM_bufferIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QBlendEquationArgumentsPrivate::m_bufferIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bufferIndex', value, int)
    #  writes the data member int
    #      Qt3DRender::QBlendEquationArgumentsPrivate::m_bufferIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender30QBlendEquationArgumentsPrivate13m_bufferI'
        'ndex',
        value,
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
  @overload(Qt3DRender.Render.StateMask)
  def __init__(
      self,
      type: Qt3DRender.Render.StateMask = (
          Qt3DRender.Render.StateMask.BlendEquationArgumentsMask),
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QBlendEquationArgumentsPrivate::
    QBlendEquationArgumentsPrivate(Render::StateMask type)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qblendequationargumentsprivate.html

    Parameters
    ----------

    type : Qt3DRender.Render.StateMask
      Passed on as its number. May be left out, as in Qt: it is then
      Qt3DRender.Render.StateMask.BlendEquationArgumentsMask.
    """
    #  Qt3DRender::QBlendEquationArgumentsPrivate::
    #      QBlendEquationArgumentsPrivate(Render::StateMask type)
    self._noteCreation(
        QBlendEquationArgumentsPrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender30QBlendEquationArgumentsPrivateC1ENS_6Re'
            'nder9StateMaskE',
            type.value,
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

  def q_func(self) -> Optional[Qt3DRender.QBlendEquationArguments]:
    """
    Calls Qt's 'QBlendEquationArguments
    *Qt3DRender::QBlendEquationArgumentsPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qblendequationargumentsprivate.html

    Returns
    -------

    Optional[Qt3DRender.QBlendEquationArguments]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QBlendEquationArguments
    #      *Qt3DRender::QBlendEquationArgumentsPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender30QBlendEquationArgumentsPrivate6q_funcEv',
    )
    return Qt3DRender.QBlendEquationArguments._cuteAt(address)
