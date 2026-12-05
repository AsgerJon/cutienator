"""
Qt3DRender::QRenderPassFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrenderpassfilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderPassFilterPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRenderPassFilterPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderPassFilterPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QRenderPassFilterPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QRenderPassFilterPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderPassFilterPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderPassFilterPrivate that Python can read are attributes, 3
  in all: 'm_renderPassName', 'm_matchList', 'm_parameters'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRenderPassFilter
    *Qt3DRender::QRenderPassFilterPrivate::q_func() const': takes in Python
    what 'QRenderPassFilter *Qt3DRender::QRenderPassFilterPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderPassFilterPrivate is created at the first use,
    not by 'Qt3DRender::QRenderPassFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderPassFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderPassFilterPrivate'

  #  A C++ Qt3DRender::QRenderPassFilterPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderPassFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderPassFilterPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderPassName = Field()
  m_matchList = Field()
  m_parameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderPassName.GET
  def _getM_renderPassName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DRender::QRenderPassFilterPrivate::m_renderPassName'.
    """
    #  reads the data member QString
    #      Qt3DRender::QRenderPassFilterPrivate::m_renderPassName
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QRenderPassFilterPrivate16m_renderPassNam'
        'e',
    )

  @m_matchList.GET
  def _getM_matchList(self) -> QList[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QFilterKey *>
    Qt3DRender::QRenderPassFilterPrivate::m_matchList' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderPassFilterPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QFilterKey *>
    #      Qt3DRender::QRenderPassFilterPrivate::m_matchList
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QRenderPassFilterPrivate11m_matchList',
    )
    return QList[Qt3DRender.QFilterKey]._cuteInside(address, self)

  @m_parameters.GET
  def _getM_parameters(self) -> QList[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QRenderPassFilterPrivate::m_parameters' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderPassFilterPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QParameter *>
    #      Qt3DRender::QRenderPassFilterPrivate::m_parameters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QRenderPassFilterPrivate12m_parameters',
    )
    return QList[Qt3DRender.QParameter]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderPassName.SET
  def _setM_renderPassName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DRender::QRenderPassFilterPrivate::m_renderPassName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_renderPassName', value, str)
    #  writes the data member QString
    #      Qt3DRender::QRenderPassFilterPrivate::m_renderPassName
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QRenderPassFilterPrivate16m_renderPassNam'
        'e',
        value,
    )

  @m_matchList.SET
  def _setM_matchList(self, value: QList[Qt3DRender.QFilterKey]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QFilterKey *>
    Qt3DRender::QRenderPassFilterPrivate::m_matchList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QFilterKey](value)
    if not isinstance(value, QList[Qt3DRender.QFilterKey]):
      raise TypeException('m_matchList', value, QList[Qt3DRender.QFilterKey])
    #  writes the data member QList<QFilterKey *>
    #      Qt3DRender::QRenderPassFilterPrivate::m_matchList
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QRenderPassFilterPrivate11m_matchList',
        self._valueOf(value),
    )

  @m_parameters.SET
  def _setM_parameters(self, value: QList[Qt3DRender.QParameter]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QRenderPassFilterPrivate::m_parameters'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QParameter](value)
    if not isinstance(value, QList[Qt3DRender.QParameter]):
      raise TypeException(
          'm_parameters', value, QList[Qt3DRender.QParameter])
    #  writes the data member QList<QParameter *>
    #      Qt3DRender::QRenderPassFilterPrivate::m_parameters
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QRenderPassFilterPrivate12m_parameters',
        self._valueOf(value),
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
    'Qt3DRender::QRenderPassFilterPrivate::QRenderPassFilterPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilterprivate.html
    """
    #  Qt3DRender::QRenderPassFilterPrivate::QRenderPassFilterPrivate()
    self._noteCreation(QRenderPassFilterPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender24QRenderPassFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QRenderPassFilter]:
    """
    Calls Qt's 'QRenderPassFilter
    *Qt3DRender::QRenderPassFilterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrenderpassfilterprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderPassFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderPassFilter *Qt3DRender::QRenderPassFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender24QRenderPassFilterPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderPassFilter._cuteAt(address)
