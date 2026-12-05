"""
Qt3DRender::QTechniquePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtechnique_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QTechniquePrivate to be private: it declares the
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


class QTechniquePrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QTechniquePrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QTechniquePrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QTechniquePrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QTechniquePrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func',
  '_q_graphicsApiFilterChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::QTechniquePrivate that
  Python can read are attributes, 3 in all: 'm_filterKeys', 'm_parameters',
  'm_renderPasses'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QTechniquePrivate::~QTechniquePrivate()': the
    destructor: Python never removes a C++ Qt3DRender::QTechniquePrivate.
  - Qt's 'const QTechnique *Qt3DRender::QTechniquePrivate::q_func() const':
    takes in Python what 'QTechnique
    *Qt3DRender::QTechniquePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QTechniquePrivate is created at the first use, not by
    'Qt3DRender::QTechniquePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QTechniquePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTechniquePrivate'

  #  A C++ Qt3DRender::QTechniquePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QTechniquePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QTechniquePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_filterKeys = Field()
  m_parameters = Field()
  m_renderPasses = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filterKeys.GET
  def _getM_filterKeys(self) -> QList[Qt3DRender.QFilterKey]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QFilterKey *>
    Qt3DRender::QTechniquePrivate::m_filterKeys' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QTechniquePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QFilterKey *>
    #      Qt3DRender::QTechniquePrivate::m_filterKeys
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QTechniquePrivate12m_filterKeys',
    )
    return QList[Qt3DRender.QFilterKey]._cuteInside(address, self)

  @m_parameters.GET
  def _getM_parameters(self) -> QList[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QTechniquePrivate::m_parameters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QTechniquePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QParameter *>
    #      Qt3DRender::QTechniquePrivate::m_parameters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QTechniquePrivate12m_parameters',
    )
    return QList[Qt3DRender.QParameter]._cuteInside(address, self)

  @m_renderPasses.GET
  def _getM_renderPasses(self) -> QList[Qt3DRender.QRenderPass]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QRenderPass *>
    Qt3DRender::QTechniquePrivate::m_renderPasses' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QTechniquePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QRenderPass *>
    #      Qt3DRender::QTechniquePrivate::m_renderPasses
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QTechniquePrivate14m_renderPasses',
    )
    return QList[Qt3DRender.QRenderPass]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_filterKeys.SET
  def _setM_filterKeys(self, value: QList[Qt3DRender.QFilterKey]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QFilterKey *>
    Qt3DRender::QTechniquePrivate::m_filterKeys'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QFilterKey](value)
    if not isinstance(value, QList[Qt3DRender.QFilterKey]):
      raise TypeException(
          'm_filterKeys', value, QList[Qt3DRender.QFilterKey])
    #  writes the data member QList<QFilterKey *>
    #      Qt3DRender::QTechniquePrivate::m_filterKeys
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QTechniquePrivate12m_filterKeys',
        self._valueOf(value),
    )

  @m_parameters.SET
  def _setM_parameters(self, value: QList[Qt3DRender.QParameter]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QTechniquePrivate::m_parameters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QParameter](value)
    if not isinstance(value, QList[Qt3DRender.QParameter]):
      raise TypeException(
          'm_parameters', value, QList[Qt3DRender.QParameter])
    #  writes the data member QList<QParameter *>
    #      Qt3DRender::QTechniquePrivate::m_parameters
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QTechniquePrivate12m_parameters',
        self._valueOf(value),
    )

  @m_renderPasses.SET
  def _setM_renderPasses(self, value: QList[Qt3DRender.QRenderPass]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QRenderPass *>
    Qt3DRender::QTechniquePrivate::m_renderPasses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QRenderPass](value)
    if not isinstance(value, QList[Qt3DRender.QRenderPass]):
      raise TypeException(
          'm_renderPasses', value, QList[Qt3DRender.QRenderPass])
    #  writes the data member QList<QRenderPass *>
    #      Qt3DRender::QTechniquePrivate::m_renderPasses
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QTechniquePrivate14m_renderPasses',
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
    'Qt3DRender::QTechniquePrivate::QTechniquePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniqueprivate.html
    """
    #  Qt3DRender::QTechniquePrivate::QTechniquePrivate()
    self._noteCreation(QTechniquePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QTechniquePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QTechnique]:
    """
    Calls Qt's 'QTechnique *Qt3DRender::QTechniquePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniqueprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QTechnique]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTechnique *Qt3DRender::QTechniquePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender17QTechniquePrivate6q_funcEv',
    )
    return Qt3DRender.QTechnique._cuteAt(address)

  def _q_graphicsApiFilterChanged(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QTechniquePrivate::_q_graphicsApiFilterChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtechniqueprivate.html
    """
    #  void Qt3DRender::QTechniquePrivate::_q_graphicsApiFilterChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender17QTechniquePrivate27_q_graphicsApiFilterChan'
        'gedEv',
    )
