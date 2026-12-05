"""
Qt3DRender::QLayerFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qlayerfilter_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QLayerFilterPrivate to be private: it declares the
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QLayerFilterPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QLayerFilterPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QLayerFilterPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QLayerFilterPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QLayerFilterPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QLayerFilterPrivate that Python can read are attributes, 2 in
  all: 'm_layers', 'm_filterMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QLayerFilter *Qt3DRender::QLayerFilterPrivate::q_func()
    const': takes in Python what 'QLayerFilter
    *Qt3DRender::QLayerFilterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QLayerFilterPrivate is created at the first use, not
    by 'Qt3DRender::QLayerFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QLayerFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QLayerFilterPrivate'

  #  A C++ Qt3DRender::QLayerFilterPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QLayerFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QLayerFilterPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_layers = Field()
  m_filterMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layers.GET
  def _getM_layers(self) -> QList[Qt3DRender.QLayer]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QLayer *>
    Qt3DRender::QLayerFilterPrivate::m_layers' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QLayerFilterPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QLayer *>
    #      Qt3DRender::QLayerFilterPrivate::m_layers
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender19QLayerFilterPrivate8m_layers',
    )
    return QList[Qt3DRender.QLayer]._cuteInside(address, self)

  @m_filterMode.GET
  def _getM_filterMode(self) -> Qt3DRender.QLayerFilter.FilterMode:
    """
    Reads Qt's data member 'Qt3DRender::QLayerFilter::FilterMode
    Qt3DRender::QLayerFilterPrivate::m_filterMode'.
    """
    #  reads the data member QLayerFilter::FilterMode
    #      Qt3DRender::QLayerFilterPrivate::m_filterMode
    return Qt3DRender.QLayerFilter.FilterMode(self.uglySide.call(
        'ritual_get_10Qt3DRender19QLayerFilterPrivate12m_filterMode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layers.SET
  def _setM_layers(self, value: QList[Qt3DRender.QLayer]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QLayer *>
    Qt3DRender::QLayerFilterPrivate::m_layers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QLayer](value)
    if not isinstance(value, QList[Qt3DRender.QLayer]):
      raise TypeException('m_layers', value, QList[Qt3DRender.QLayer])
    #  writes the data member QList<QLayer *>
    #      Qt3DRender::QLayerFilterPrivate::m_layers
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QLayerFilterPrivate8m_layers',
        self._valueOf(value),
    )

  @m_filterMode.SET
  def _setM_filterMode(
      self,
      value: Qt3DRender.QLayerFilter.FilterMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLayerFilter::FilterMode
    Qt3DRender::QLayerFilterPrivate::m_filterMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLayerFilter.FilterMode):
      raise TypeException(
          'm_filterMode', value, Qt3DRender.QLayerFilter.FilterMode)
    #  writes the data member QLayerFilter::FilterMode
    #      Qt3DRender::QLayerFilterPrivate::m_filterMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QLayerFilterPrivate12m_filterMode',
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
    'Qt3DRender::QLayerFilterPrivate::QLayerFilterPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlayerfilterprivate.html
    """
    #  Qt3DRender::QLayerFilterPrivate::QLayerFilterPrivate()
    self._noteCreation(QLayerFilterPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QLayerFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QLayerFilter]:
    """
    Calls Qt's 'QLayerFilter *Qt3DRender::QLayerFilterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlayerfilterprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QLayerFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayerFilter *Qt3DRender::QLayerFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender19QLayerFilterPrivate6q_funcEv',
    )
    return Qt3DRender.QLayerFilter._cuteAt(address)
