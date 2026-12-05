"""
Qt3DRender::QRenderTargetSelectorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendertargetselector_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderTargetSelectorPrivate to be private: it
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
from ..QtCore import QList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRenderTargetSelectorPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderTargetSelectorPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QRenderTargetSelectorPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QRenderTargetSelectorPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderTargetSelectorPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderTargetSelectorPrivate that Python can read are
  attributes, 2 in all: 'm_target', 'm_outputs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRenderTargetSelector
    *Qt3DRender::QRenderTargetSelectorPrivate::q_func() const': takes in
    Python what 'QRenderTargetSelector
    *Qt3DRender::QRenderTargetSelectorPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderTargetSelectorPrivate is created at the first
    use, not by 'Qt3DRender::QRenderTargetSelectorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderTargetSelectorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderTargetSelectorPrivate'

  #  A C++ Qt3DRender::QRenderTargetSelectorPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderTargetSelectorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderTargetSelectorPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_target = Field()
  m_outputs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.GET
  def _getM_target(self) -> Optional[Qt3DRender.QRenderTarget]:
    """
    Reads Qt's data member 'Qt3DRender::QRenderTarget *
    Qt3DRender::QRenderTargetSelectorPrivate::m_target'.
    """
    #  reads the data member QRenderTarget *
    #      Qt3DRender::QRenderTargetSelectorPrivate::m_target
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QRenderTargetSelectorPrivate8m_target',
    )
    return Qt3DRender.QRenderTarget._cuteAt(address)

  @m_outputs.GET
  def _getM_outputs(
      self,
  ) -> QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]:
    """
    Reads Qt's data member
    'QList<Qt3DRender::QRenderTargetOutput::AttachmentPoint>
    Qt3DRender::QRenderTargetSelectorPrivate::m_outputs' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QRenderTargetSelectorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QRenderTargetOutput::AttachmentPoint>
    #      Qt3DRender::QRenderTargetSelectorPrivate::m_outputs
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender28QRenderTargetSelectorPrivate9m_outputs',
    )
    return QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_target.SET
  def _setM_target(self, value: Qt3DRender.QRenderTarget) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QRenderTarget *
    Qt3DRender::QRenderTargetSelectorPrivate::m_target'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QRenderTarget, NoneType)):
      raise TypeException(
          'm_target', value, Qt3DRender.QRenderTarget, NoneType)
    #  writes the data member QRenderTarget *
    #      Qt3DRender::QRenderTargetSelectorPrivate::m_target
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QRenderTargetSelectorPrivate8m_target',
        self._addressOf(value),
    )

  @m_outputs.SET
  def _setM_outputs(
      self,
      value: QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint],
  ) -> None:
    """
    Writes Qt's data member
    'QList<Qt3DRender::QRenderTargetOutput::AttachmentPoint>
    Qt3DRender::QRenderTargetSelectorPrivate::m_outputs'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint](value)
    if not isinstance(value, QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint]):
      raise TypeException(
          'm_outputs', value, QList[Qt3DRender.QRenderTargetOutput.AttachmentPoint])
    #  writes the data member QList<QRenderTargetOutput::AttachmentPoint>
    #      Qt3DRender::QRenderTargetSelectorPrivate::m_outputs
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QRenderTargetSelectorPrivate9m_outputs',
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
    'Qt3DRender::QRenderTargetSelectorPrivate::QRenderTargetSelectorPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendertargetselectorprivate.html
    """
    #  Qt3DRender::QRenderTargetSelectorPrivate::
    #      QRenderTargetSelectorPrivate()
    self._noteCreation(
        QRenderTargetSelectorPrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender28QRenderTargetSelectorPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QRenderTargetSelector]:
    """
    Calls Qt's 'QRenderTargetSelector
    *Qt3DRender::QRenderTargetSelectorPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendertargetselectorprivate.html

    Returns
    -------

    Optional[Qt3DRender.QRenderTargetSelector]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderTargetSelector
    #      *Qt3DRender::QRenderTargetSelectorPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender28QRenderTargetSelectorPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderTargetSelector._cuteAt(address)
