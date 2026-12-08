"""
Qt3DRender::QRenderPassPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrenderpass_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QRenderPassPrivate to be private: it declares the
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
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderPassPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderPassPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QRenderPassPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QRenderPassPrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderPassPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderPassPrivate that Python can read are attributes, 4 in
  all: 'm_filterKeyList', 'm_renderStates', 'm_parameters', 'm_shader'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRenderPass *Qt3DRender::QRenderPassPrivate::q_func() const':
    takes in Python what 'QRenderPass
    *Qt3DRender::QRenderPassPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderPassPrivate is created at the first use, not
    by 'Qt3DRender::QRenderPassPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderPassPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderPassPrivate'

  #  A C++ Qt3DRender::QRenderPassPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderPassPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderPassPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_filterKeyList = Field()
  m_renderStates = Field()
  m_parameters = Field()
  m_shader = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filterKeyList.GET
  def _getM_filterKeyList(self) -> QList[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QFilterKey *>
    Qt3DRender::QRenderPassPrivate::m_filterKeyList' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QRenderPassPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QFilterKey *>
    #      Qt3DRender::QRenderPassPrivate::m_filterKeyList
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QRenderPassPrivate15m_filterKeyList',
    )
    return QList[Qt3DRender.QFilterKey]._cuteInside(address, self)

  @m_renderStates.GET
  def _getM_renderStates(self) -> QList[Qt3DRender.QRenderState]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QRenderState *>
    Qt3DRender::QRenderPassPrivate::m_renderStates' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QRenderPassPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QRenderState *>
    #      Qt3DRender::QRenderPassPrivate::m_renderStates
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QRenderPassPrivate14m_renderStates',
    )
    return QList[Qt3DRender.QRenderState]._cuteInside(address, self)

  @m_parameters.GET
  def _getM_parameters(self) -> QList[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QRenderPassPrivate::m_parameters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QRenderPassPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QParameter *>
    #      Qt3DRender::QRenderPassPrivate::m_parameters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QRenderPassPrivate12m_parameters',
    )
    return QList[Qt3DRender.QParameter]._cuteInside(address, self)

  @m_shader.GET
  def _getM_shader(self) -> Optional[Qt3DRender.QShaderProgram]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DRender::QRenderPassPrivate::m_shader'.
    """
    #  reads the data member QShaderProgram *
    #      Qt3DRender::QRenderPassPrivate::m_shader
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QRenderPassPrivate8m_shader',
    )
    return Qt3DRender.QShaderProgram._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filterKeyList.SET
  def _setM_filterKeyList(self, value: QList[Qt3DRender.QFilterKey]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QFilterKey *>
    Qt3DRender::QRenderPassPrivate::m_filterKeyList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QFilterKey](value)
    if not isinstance(value, QList[Qt3DRender.QFilterKey]):
      raise TypeException(
          'm_filterKeyList', value, QList[Qt3DRender.QFilterKey])
    #  writes the data member QList<QFilterKey *>
    #      Qt3DRender::QRenderPassPrivate::m_filterKeyList
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QRenderPassPrivate15m_filterKeyList',
        self._valueOf(value),
    )

  @m_renderStates.SET
  def _setM_renderStates(
      self,
      value: QList[Qt3DRender.QRenderState],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QRenderState *>
    Qt3DRender::QRenderPassPrivate::m_renderStates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QRenderState](value)
    if not isinstance(value, QList[Qt3DRender.QRenderState]):
      raise TypeException(
          'm_renderStates', value, QList[Qt3DRender.QRenderState])
    #  writes the data member QList<QRenderState *>
    #      Qt3DRender::QRenderPassPrivate::m_renderStates
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QRenderPassPrivate14m_renderStates',
        self._valueOf(value),
    )

  @m_parameters.SET
  def _setM_parameters(self, value: QList[Qt3DRender.QParameter]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QRenderPassPrivate::m_parameters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QParameter](value)
    if not isinstance(value, QList[Qt3DRender.QParameter]):
      raise TypeException(
          'm_parameters', value, QList[Qt3DRender.QParameter])
    #  writes the data member QList<QParameter *>
    #      Qt3DRender::QRenderPassPrivate::m_parameters
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QRenderPassPrivate12m_parameters',
        self._valueOf(value),
    )

  @m_shader.SET
  def _setM_shader(self, value: Qt3DRender.QShaderProgram) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderProgram *
    Qt3DRender::QRenderPassPrivate::m_shader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderProgram, NoneType)):
      raise TypeException(
          'm_shader', value, Qt3DRender.QShaderProgram, NoneType)
    #  writes the data member QShaderProgram *
    #      Qt3DRender::QRenderPassPrivate::m_shader
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QRenderPassPrivate8m_shader',
        self._addressOf(value),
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
    'Qt3DRender::QRenderPassPrivate::QRenderPassPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassprivate.html
    """
    #  Qt3DRender::QRenderPassPrivate::QRenderPassPrivate()
    self._noteCreation(QRenderPassPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QRenderPassPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QRenderPass]:
    """
    Calls Qt's 'QRenderPass *Qt3DRender::QRenderPassPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderPass]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderPass *Qt3DRender::QRenderPassPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender18QRenderPassPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderPass._cuteAt(address)
