"""
Qt3DRender::QRenderCaptureReplyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapture_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QRenderCaptureReplyPrivate to be private: it declares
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
from ..QtCore import QObjectPrivate
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRenderCaptureReplyPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DRender::QRenderCaptureReplyPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QRenderCaptureReplyPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DRender::QRenderCaptureReplyPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QRenderCaptureReplyPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QRenderCaptureReplyPrivate that Python can read are attributes,
  3 in all: 'm_image', 'm_captureId', 'm_complete'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRenderCaptureReply
    *Qt3DRender::QRenderCaptureReplyPrivate::q_func() const': takes in Python
    what 'QRenderCaptureReply
    *Qt3DRender::QRenderCaptureReplyPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QRenderCaptureReplyPrivate is created at the first
    use, not by 'Qt3DRender::QRenderCaptureReplyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QRenderCaptureReplyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QRenderCaptureReplyPrivate'

  #  A C++ Qt3DRender::QRenderCaptureReplyPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QRenderCaptureReplyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QRenderCaptureReplyPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_image = Field()
  m_captureId = Field()
  m_complete = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage
    Qt3DRender::QRenderCaptureReplyPrivate::m_image' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QRenderCaptureReplyPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QImage
    #      Qt3DRender::QRenderCaptureReplyPrivate::m_image
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCaptureReplyPrivate7m_image',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_captureId.GET
  def _getM_captureId(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QRenderCaptureReplyPrivate::m_captureId'.
    """
    #  reads the data member int
    #      Qt3DRender::QRenderCaptureReplyPrivate::m_captureId
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCaptureReplyPrivate11m_captureId',
    )

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QRenderCaptureReplyPrivate::m_complete'.
    """
    #  reads the data member bool
    #      Qt3DRender::QRenderCaptureReplyPrivate::m_complete
    return self.uglySide.call(
        'ritual_get_10Qt3DRender26QRenderCaptureReplyPrivate10m_complete',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage
    Qt3DRender::QRenderCaptureReplyPrivate::m_image'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage
    #      Qt3DRender::QRenderCaptureReplyPrivate::m_image
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCaptureReplyPrivate7m_image',
        self._valueOf(value),
    )

  @m_captureId.SET
  def _setM_captureId(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QRenderCaptureReplyPrivate::m_captureId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_captureId', value, int)
    #  writes the data member int
    #      Qt3DRender::QRenderCaptureReplyPrivate::m_captureId
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCaptureReplyPrivate11m_captureId',
        value,
    )

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QRenderCaptureReplyPrivate::m_complete'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QRenderCaptureReplyPrivate::m_complete
    self.uglySide.call(
        'ritual_set_10Qt3DRender26QRenderCaptureReplyPrivate10m_complete',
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QRenderCaptureReplyPrivate::QRenderCaptureReplyPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapturereplyprivate.html
    """
    #  Qt3DRender::QRenderCaptureReplyPrivate::QRenderCaptureReplyPrivate()
    self._noteCreation(QRenderCaptureReplyPrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender26QRenderCaptureReplyPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QRenderCaptureReply]:
    """
    Calls Qt's 'QRenderCaptureReply
    *Qt3DRender::QRenderCaptureReplyPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qrendercapturereplyprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QRenderCaptureReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRenderCaptureReply *Qt3DRender::QRenderCaptureReplyPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender26QRenderCaptureReplyPrivate6q_funcEv',
    )
    return Qt3DRender.QRenderCaptureReply._cuteAt(address)
