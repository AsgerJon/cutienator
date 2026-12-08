"""
Qt3DRender::QEffectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qeffect_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::QEffectPrivate to be private: it declares the class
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
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QEffectPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QEffectPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QEffectPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QEffectPrivate is built on Qt's Qt3DCore::QNodePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QEffectPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QEffectPrivate that Python can read are attributes, 2 in all:
  'm_parameters', 'm_techniques'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QEffect *Qt3DRender::QEffectPrivate::q_func() const': takes
    in Python what 'QEffect *Qt3DRender::QEffectPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QEffectPrivate is created at the first use, not by
    'Qt3DRender::QEffectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QEffectPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QEffectPrivate'

  #  A C++ Qt3DRender::QEffectPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QEffectPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QEffectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_parameters = Field()
  m_techniques = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parameters.GET
  def _getM_parameters(self) -> QList[Qt3DRender.QParameter]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QEffectPrivate::m_parameters' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QParameter *>
    #      Qt3DRender::QEffectPrivate::m_parameters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QEffectPrivate12m_parameters',
    )
    return QList[Qt3DRender.QParameter]._cuteInside(address, self)

  @m_techniques.GET
  def _getM_techniques(self) -> QList[Qt3DRender.QTechnique]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QTechnique *>
    Qt3DRender::QEffectPrivate::m_techniques' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QEffectPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QTechnique *>
    #      Qt3DRender::QEffectPrivate::m_techniques
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender14QEffectPrivate12m_techniques',
    )
    return QList[Qt3DRender.QTechnique]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parameters.SET
  def _setM_parameters(self, value: QList[Qt3DRender.QParameter]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QParameter *>
    Qt3DRender::QEffectPrivate::m_parameters'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QParameter](value)
    if not isinstance(value, QList[Qt3DRender.QParameter]):
      raise TypeException(
          'm_parameters', value, QList[Qt3DRender.QParameter])
    #  writes the data member QList<QParameter *>
    #      Qt3DRender::QEffectPrivate::m_parameters
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QEffectPrivate12m_parameters',
        self._valueOf(value),
    )

  @m_techniques.SET
  def _setM_techniques(self, value: QList[Qt3DRender.QTechnique]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QTechnique *>
    Qt3DRender::QEffectPrivate::m_techniques'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QTechnique](value)
    if not isinstance(value, QList[Qt3DRender.QTechnique]):
      raise TypeException(
          'm_techniques', value, QList[Qt3DRender.QTechnique])
    #  writes the data member QList<QTechnique *>
    #      Qt3DRender::QEffectPrivate::m_techniques
    self.uglySide.call(
        'ritual_set_10Qt3DRender14QEffectPrivate12m_techniques',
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
    'Qt3DRender::QEffectPrivate::QEffectPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qeffectprivate.html#QEffectPrivate
    """
    #  Qt3DRender::QEffectPrivate::QEffectPrivate()
    self._noteCreation(QEffectPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender14QEffectPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QEffect]:
    """
    Calls Qt's 'QEffect *Qt3DRender::QEffectPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qeffectprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QEffect]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEffect *Qt3DRender::QEffectPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender14QEffectPrivate6q_funcEv',
    )
    return Qt3DRender.QEffect._cuteAt(address)
